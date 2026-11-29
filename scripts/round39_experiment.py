#!/usr/bin/env python3
"""Exact numeric-envelope coverage; explicitly not a Culper/Tibia translator."""
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT/path).read_text())


def verify(path):
    for name, expected in load(path)['sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,name


def is_code(raw):
    return bool(re.fullmatch('[1-9][0-9]{0,2}',raw)) and int(raw)<=763


def paths(raw):
    if not raw or not re.fullmatch('[0-9]+',raw):
        raise ValueError('Nonempty decimal group required')
    ways=[0]*(len(raw)+1);ways[0]=1
    for end in range(1,len(raw)+1):
        ways[end]=sum(ways[start] for start in range(max(0,end-3),end) if is_code(raw[start:end]))
    return ways[-1]


def brute(raw):
    # Enumerate cuts without importing the code-membership function or DP.
    vocabulary={str(n) for n in range(1,764)}
    count=0
    for cuts in itertools.product([False,True],repeat=len(raw)-1):
        parts=[];start=0
        for i,cut in enumerate(cuts,1):
            if cut:parts.append(raw[start:i]);start=i
        parts.append(raw[start:])
        count+=all(part in vocabulary for part in parts)
    return count


def describe(groups):
    rows=[{'raw':raw,'one_code':is_code(raw),'split_paths':paths(raw)} for raw in groups]
    total=1
    for row in rows:total*=row['split_paths']
    return {'groups':rows,'whole_group_compatible':all(r['one_code'] for r in rows),
            'split_compatible':total>0,'complete_numeric_decompositions':str(total)}


def generate_controls(records, protocol):
    rng=random.Random(protocol['controls']['seed'])
    byid={r['id']:r for r in records}
    out=[]
    for name in protocol['controls']['priority_ids']:
        original=byid[name]['groups']
        for family in protocol['controls']['families']:
            for index in range(protocol['controls']['per_family_per_priority_record']):
                if family=='within_group_shuffle':
                    mapping={}
                    for raw in dict.fromkeys(original):
                        chars=list(raw);rng.shuffle(chars);mapping[raw]=''.join(chars)
                    groups=[mapping[raw] for raw in original]
                    assert all(Counter(a)==Counter(b) for a,b in zip(groups,original))
                else:
                    groups=[''.join(rng.choice('0123456789') for _ in raw) for raw in original]
                assert list(map(len,groups))==list(map(len,original))
                out.append({'id':name+'_'+family+'_'+str(index),'source_id':name,'family':family,'groups':groups})
    return out


def calculate():
    verify('data/round39_input_manifest.json')
    verify('data/round39_execution_manifest.json')
    protocol=load('data/round39_structural_protocol.json')
    rng=random.Random(protocol['qualification_seed']);qualification=[]
    for i in range(200):
        raw=''.join(rng.choice('0123456789') for _ in range(rng.randint(1,10)))
        actual,expected=paths(raw),brute(raw)
        assert actual==expected
        qualification.append({'raw':raw,'paths':actual,'all_boundary_sets_checked':True})
    positives=[]
    for codes in protocol['positive_control_codes']:
        assert all(is_code(str(c)) for c in codes)
        raw=''.join(map(str,codes));count=paths(raw)
        assert count>0
        positives.append({'codes':codes,'raw':raw,'at_least_one_known_path_retained':True,'total_paths':count})
    records=[]
    for row in load('data/source_validation_inventory.json'):
        if row['canonical_candidate']:
            groups=re.findall('[0-9]+',row['text'])
            records.append({'id':row['id'],'source_group':row['source_group'],'text':row['text'],
                            **describe(groups)})
    inputs=[dict(r,groups=[g['raw'] for g in r['groups']]) for r in records]
    controls=[]
    for fixture in generate_controls(inputs,protocol):
        result=describe(fixture['groups'])
        controls.append(dict(fixture,result={k:v for k,v in result.items() if k!='groups'}))
    summaries=[]
    for name in protocol['controls']['priority_ids']:
        for family in protocol['controls']['families']:
            rows=[r['result'] for r in controls if r['source_id']==name and r['family']==family]
            summaries.append({'source_id':name,'family':family,'cases':len(rows),
                              'whole_group_compatible':sum(r['whole_group_compatible'] for r in rows),
                              'split_compatible':sum(r['split_compatible'] for r in rows),
                              'maximum_numeric_decompositions':str(max(int(r['complete_numeric_decompositions']) for r in rows))})
    coverage={str(n):sum(is_code(''.join(chars)) for chars in itertools.product('0123456789',repeat=n))
              for n in [1,2,3]}
    return {'round':39,'qualification':qualification,'positive_numeric_controls':positives,
            'envelope_coverage_all_fixed_width_decimal_strings':coverage,
            'real':records,'controls':controls,'control_summary':summaries,
            'semantic_scope':'Numeric envelope only. Each split is an available code-number sequence, not English text or semantic evidence. No missing historical gloss was invented.',
            'new_validated_translation':None,'mission_outcome':'I_inconclusive'}


if __name__=='__main__':
    result=calculate();path=ROOT/'results/round39_numeric_compatibility.json'
    with path.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'round':39,'qualification':len(result['qualification']),
                      'controls':len(result['controls']),'control_summary':result['control_summary']},indent=2))
