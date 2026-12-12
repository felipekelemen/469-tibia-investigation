#!/usr/bin/env python3
"""Post-run mechanical checks; no fitting, selection, or new model search."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import math
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from hellgate_assembly_v1 import DATA, OUT, load, dump, digest, verify_frozen, make_case


def main():
    verify_frozen()
    books={b['id']:b['digits'] for b in load(DATA/'books.json')}
    sources=load(DATA/'sources.json');split=load(DATA/'split.json')
    maps=load(OUT/'fragment_map.json.gz');records=0
    for bid,text in books.items():
        expected=set()
        # Independently enumerate source substrings, then find all book offsets.
        for name,source in sources.items():
            for offset in range(len(source)):
                for length in range(1,len(source)-offset+1):
                    needle=source[offset:offset+length];position=text.find(needle)
                    while position>=0:
                        expected.add((position,name,offset,length))
                        position=text.find(needle,position+1)
        actual=set(map(tuple,maps[bid]['matches']))
        assert expected==actual,bid
        assert len(actual)==len(maps[bid]['matches']),bid
        records+=len(actual)
    dev={bid for f in split['groups'] if f['role']=='development' for bid in f['books']}
    reserved={bid for f in split['groups'] if f['role']=='reserved' for bid in f['books']}
    assert dev.isdisjoint(reserved) and dev|reserved==set(books)
    role={bid:f['role'] for f in split['groups'] for bid in f['books']}
    assert all(role[a]==role[b] for a,b,_ in split['edges'])
    windows={g:set() for g in (1,2)}
    for bid in dev:
        text=books[bid]
        for gap in windows:
            for i in range(6,len(text)-gap-5):windows[gap].add((text[i-6:i],text[i+gap:i+gap+6]))
    inputs=load(OUT/'masked_inputs.json');gold=load(OUT/'gold.json')
    poison_checks=0
    for case in inputs:
        assert case['book_id'] in reserved
        text=books[case['book_id']];i=case['start'];g=case['length']
        assert gold[case['id']]==text[i:i+g]
        original=make_case(case['book_id'],text,i,g,sources,windows)
        assert {k:v for k,v in case.items() if k!='family'}==original
        for replacement in product('0123456789',repeat=g):
            poisoned=text[:i]+''.join(replacement)+text[i+g:]
            assert make_case(case['book_id'],poisoned,i,g,sources,windows)==original
            poison_checks+=1
    rows=load(OUT/'heldout_predictions.json.gz');saved=load(OUT/'heldout_scores.json')
    assert [r['id'] for r in rows]==[r['id'] for r in inputs]
    checked=0
    for r in rows:
        if r['veto_development_copy']:continue
        assert r['truth']==gold[r['id']]
        for name in ['copy_splice','iid','markov2','uniform_source']:
            m=r[name];p=m['probabilities'];assert len(p)==10**r['length']
            assert all(x>=0 for x in p) and abs(sum(p)-1)<1e-12
            maximum=max(p);ties=[i for i,x in enumerate(p) if abs(x-maximum)<=1e-12]
            assert m['exact']==(len(ties)==1 and ties[0]==int(r['truth']))
            assert m['top']==str(ties[0]).zfill(r['length'])
            assert abs(m['logp_per_digit']-math.log(p[int(r['truth'])])/r['length'])<1e-12
            checked+=1
    for category,label in [('primary','primary'),('interior','interior')]:
        selected=[r for r in rows if not r['veto_development_copy'] and
                  ((r['class']=='interior') if category=='interior' else (r['class']!='interior'))]
        fam=defaultdict(list)
        for r in selected:fam[r['family']].append(r)
        assert saved[label]['cases']==len(selected) and saved[label]['families']==len(fam)
        for name in ['copy_splice','iid','markov2','uniform_source']:
            for metric,key in [('exact','exact'),('logp_per_digit','logp_per_digit')]:
                value=sum(sum(r[name][metric] for r in rr)/len(rr) for rr in fam.values())/len(fam) if fam else None
                expected=saved[label]['models'][name][key]
                assert value==expected if value is None else abs(value-expected)<1e-12
    controls=load(OUT/'control_scores.json.gz');decision=load(OUT/'decision.json')
    assert len(controls)==30
    assert sum(c['message_gate_passed'] for c in controls)==decision['message_qualification_passes']
    for c in controls:
        for condition in ['planted','source_only']:
            s=c[condition]['split'];roles={bid:f['role'] for f in s['groups'] for bid in f['books']}
            assert all(roles[a]==roles[b] for a,b,_ in s['edges'])
        assert all(g['plant_oracle_verified'] for g in c['generation'])
    result={'all_passed':True,'map_matches_independently_enumerated':records,
            'masked_inputs':len(inputs),'hidden_digit_poison_checks':poison_checks,
            'probability_vectors_checked':checked,'family_macro_metrics_recomputed':True,
            'control_pairs_checked':30,'historical_rounds_rerun':False,
            'checker_sha256':digest(Path(__file__).read_bytes())}
    dump(OUT/'mechanical_checks.json',result);print(result)


if __name__=='__main__':main()
