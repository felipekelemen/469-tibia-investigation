#!/usr/bin/env python3
"""Retrieve exact LFS objects; inspect XLSX XML without executing formulas/macros."""
import argparse
import hashlib
import json
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
CACHE=ROOT/'data/private/information_v5/workbooks'
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch():
    CACHE.mkdir(parents=True,exist_ok=True);rows=[]
    for source in json.loads((ROOT/'data/information_v5/workbook_sources.json').read_text()):
        p=CACHE/Path(source['upstream_path']).name
        record={'upstream_path':source['upstream_path'],'url':source['url']}
        try:
            if not p.exists():
                with urllib.request.urlopen(source['url'],timeout=30) as response:
                    record['status']=response.status
                    content=response.read(source['bytes']+1)
                assert len(content)==source['bytes'] and hashlib.sha256(content).hexdigest()==source['sha256']
                p.write_bytes(content)
            assert p.stat().st_size==source['bytes'] and sha(p)==source['sha256']
            record.update(verified=True,bytes=p.stat().st_size,sha256=sha(p))
        except Exception as exc:
            record.update(verified=False,error_type=type(exc).__name__)
        rows.append(record);print(json.dumps(record),flush=True)
    dest=ROOT/'results/information_v5_workbook_fetch.json'
    if not dest.exists():dest.write_text(json.dumps(rows,indent=2)+'\n')


def shared_strings(z):
    if 'xl/sharedStrings.xml' not in z.namelist():return []
    return [''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS)]


def sheets(z):
    rel={x.attrib['Id']:x.attrib['Target'] for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out=[]
    for x in ET.fromstring(z.read('xl/workbook.xml')).findall('s:sheets/s:sheet',NS):
        t=rel[x.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']]
        out.append((x.attrib['name'],t.lstrip('/') if t.startswith('/') else 'xl/'+t))
    return out


def rows(z,path,strings):
    # Preserve cell reference/type/formula. Never convert long digit strings to floats.
    with z.open(path) as stream:
        for event,e in ET.iterparse(stream,events=['end']):
            if e.tag!='{'+NS['s']+'}row':continue
            cells={}
            for c in e.findall('s:c',NS):
                typ=c.get('t','n');v=c.find('s:v',NS);value=None if v is None else v.text
                if typ=='s' and value is not None:value=strings[int(value)]
                elif typ=='inlineStr':
                    inline=c.find('s:is',NS)
                    value=None if inline is None else ''.join(t.text or '' for t in inline.findall('.//s:t',NS))
                formula=c.find('s:f',NS)
                cells[c.attrib['r']]={'type':typ,'value':value,'formula':None if formula is None else formula.text}
            yield {'row':int(e.attrib['r']),'cells':cells}
            e.clear()


def inventory():
    out=[]
    for source in json.loads((ROOT/'data/information_v5/workbook_sources.json').read_text()):
        p=CACHE/Path(source['upstream_path']).name
        if not p.exists():continue
        assert sha(p)==source['sha256']
        with zipfile.ZipFile(p) as z:
            strings=shared_strings(z);ss=[]
            for name,path in sheets(z):
                first=[]
                for row in rows(z,path,strings):
                    first.append(row)
                    if len(first)==2:break
                ss.append({'name':name,'xml_path':path,'xml_bytes':z.getinfo(path).file_size,'first_rows':first})
        out.append({'source':source['upstream_path'],'sha256':sha(p),'sheets':ss})
    return out


def extract():
    """Only provenance-relevant cells, not the workbook's proposed translations."""
    out=[]
    wanted={'Books':{'BookID','ClusterID','DigitsLen','Digits','InsertedZeros','BaseLen','DecodedBase'},
            'DigitCodeMap_Auto':{'Iteration','Code','Letter','Count'}}
    for source in json.loads((ROOT/'data/information_v5/workbook_sources.json').read_text()):
        p=CACHE/Path(source['upstream_path']).name
        assert p.exists() and sha(p)==source['sha256'],str(p)
        with zipfile.ZipFile(p) as z:
            strings=shared_strings(z);all_sheets=sheets(z);selected=[]
            for name,path in all_sheets:
                if name not in wanted:continue
                rr=rows(z,path,strings);header=next(rr)
                names={ref.rstrip('0123456789'):cell['value'] for ref,cell in header['cells'].items()}
                cells=[]
                for row in rr:
                    keep={ref:dict(cell,column_name=names[ref.rstrip('0123456789')])
                          for ref,cell in row['cells'].items()
                          if names.get(ref.rstrip('0123456789')) in wanted[name]}
                    if any(c['value'] is not None for c in keep.values()):cells.append({'row':row['row'],'cells':keep})
                selected.append({'name':name,'xml_path':path,'xml_sha256':hashlib.sha256(z.read(path)).hexdigest(),'rows':cells})
        out.append({'upstream_path':source['upstream_path'],'sha256':sha(p),'sheet_count':len(all_sheets),'selected_sheets':selected})
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--fetch',action='store_true');ap.add_argument('--extract',action='store_true');a=ap.parse_args()
    if a.fetch:fetch()
    elif a.extract:print(json.dumps(extract(),ensure_ascii=False,indent=2))
    else:print(json.dumps(inventory(),ensure_ascii=False,indent=2))
