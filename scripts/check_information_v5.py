#!/usr/bin/env python3
"""Second raw matching method and full XML-tree checks of workbook extracts."""
import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
import zipfile
from information_v5_audit import ROOT,load,calculate


def verify_hashes(path):
    for file,want in load(path)['sha256'].items():
        assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==want,file


def brute_reuse(strings,k):
    n=len(strings);adj=[[i==j for j in range(n)] for i in range(n)];covered=[]
    for i,s in enumerate(strings):
        positions=set()
        for j,t in enumerate(strings):
            if i==j:continue
            for start in range(len(s)-k+1):
                if s[start:start+k] in t:positions.update(range(start,start+k));adj[i][j]=True
        covered.append(len(positions))
    for bridge in range(n):
        for a in range(n):
            if adj[a][bridge]:
                for b in range(n):adj[a][b]=adj[a][b] or adj[bridge][b]
    groups=sorted({tuple(j for j in range(n) if adj[i][j]) for i in range(n)},key=lambda x:(-len(x),x))
    return covered,[list(g) for g in groups]


def brute_mask(strings,train,test,k):
    result=[]
    for b in test:
        s=strings[b];positions=set()
        for a in range(len(s)-k+1):
            if any(s[a:a+k] in strings[t] for t in train):positions|=set(range(a,a+k))
        result.append(len(positions))
    return result


def xml_check():
    # Deliberately uses full XML tree and indexed cell lookup, not row iterparse.
    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'};checked=0
    for w in load('data/information_v5/workbook_extracts.json'):
        file=ROOT/'data/private/information_v5/workbooks'/w['upstream_path'].split('/')[-1]
        assert file.exists(),'Download the declared LFS files with information_v5_workbooks.py --fetch first.'
        assert hashlib.sha256(file.read_bytes()).hexdigest()==w['sha256']
        with zipfile.ZipFile(file) as z:
            ss=[]
            if 'xl/sharedStrings.xml' in z.namelist():
                ss=[''.join(t.text or '' for t in x.findall('.//s:t',ns)) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',ns)]
            for selected in w['selected_sheets']:
                data=z.read(selected['xml_path']);assert hashlib.sha256(data).hexdigest()==selected['xml_sha256']
                sheet=ET.fromstring(data);cells={c.attrib['r']:c for c in sheet.findall('s:sheetData/s:row/s:c',ns)}
                for row in selected['rows']:
                    for ref,want in row['cells'].items():
                        c=cells[ref];typ=c.get('t','n');v=c.find('s:v',ns);value=None if v is None else v.text
                        if typ=='s' and value is not None:value=ss[int(value)]
                        if typ=='inlineStr':
                            inline=c.find('s:is',ns);value=None if inline is None else ''.join(t.text or '' for t in inline.findall('.//s:t',ns))
                        f=c.find('s:f',ns);formula=None if f is None else f.text
                        assert (value,typ,formula)==(want['value'],want['type'],want['formula']);checked+=1
    return checked


def main(workbooks=False):
    verify_hashes('data/information_v5/input_manifest.json')
    expected=load('results/information_v5_audit.json');assert calculate()==expected
    strings=load('data/round30_reference/s2ward_books.json');strings=strings if isinstance(strings,list) else [strings[str(i)] for i in range(len(strings))]
    for r in expected['reuse']:
        counts,groups=brute_reuse(strings,r['k']);assert counts==r['per_book_covered'];assert groups==r['components']
    for r in expected['splits']:
        assert brute_mask(strings,r['train_ids'],r['test_ids'],r['k'])==[x['covered_digits'] for x in r['rows']]
    original=load('results/audit.json')
    assert expected['containments']==original['containment_pairs']
    assert expected['raw_books']==70 and expected['raw_digits']==11263
    for w in expected['workbooks']:
        assert w['books']==70 and w['all_ids_once'] and not w['book_value_mismatches']
        assert not w['map_label_mismatches'] and not w['map_count_mismatches']
        if w['map_rows']:assert w['map_all_codes_once'] and w['map_rows']==99
    result={'mechanical_audit_reproduced':True,'independent_pairwise_coverage_checks':4*70,'independent_heldout_mask_checks':sum(len(r['rows']) for r in expected['splits']),
            'original_xlsx_cells_checked':xml_check() if workbooks else None,'xlsx_bytes_available':workbooks,
            'origin_classified':False,'translation_validated':False,'external_review':False}
    print(json.dumps(result,indent=2));return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--workbooks',action='store_true');a=ap.parse_args();main(a.workbooks)
