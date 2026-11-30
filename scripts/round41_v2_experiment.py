#!/usr/bin/env python3
"""Qualify the new necessary bound, then audit supplied claims and fixed controls."""
from collections import Counter
import json
import random

from round41_experiment import ROOT, corpus_matches, encode, independent_boundaries, load, normalize, verify
from round41_capacity import compatible


def calculate():
    for path in ['data/round41_input_manifest.json','data/round41_execution_manifest.json','data/round41_v2_execution_manifest.json']:verify(path)
    budget=load('data/round41_v2_protocol.json')['budgets']['max_nodes_per_case']
    fixtures=load('data/round41_v2_fixtures.json');small=[];positives=[];development=[]
    for row in fixtures['small']:
        answer=compatible(row['plain'],row['cipher'],budget)
        expected=independent_boundaries(row['plain'],row['cipher'])
        assert answer['status']!='UNKNOWN' and (answer['status']=='SAT')==expected
        small.append(dict(row,result=answer,boundary_enumeration_agrees=True))
    for group,output in [(fixtures['positive'],positives),(load('data/round41_fixtures.json')['positive'],development)]:
        for row in group:
            assert encode(row['plain'],row['generating_key'])==row['cipher']
            result=compatible(row['plain'],row['cipher'],budget)
            assert result['status']=='SAT',result
            assert encode(row['plain'],result['witness'])==row['cipher']
            output.append(dict(row,result=result))
    observations=[];unique={};books=load('data/normalized_books.json');assert len(books)==70
    for row in load('data/round41_claims.json')['records']:
        digits,plain=normalize(row);key=(digits,plain)
        if key not in unique:unique[key]=row['id']
        observations.append({'id':row['id'],'digits':digits,'letters':plain,'numeric_length':len(digits),
                             'letter_length':len(plain),'canonical_pair_id':unique[key],
                             'corpus_matches':corpus_matches(digits,books)})
    real=[{'id':name,'result':compatible(plain,cipher,budget),'English_status':'unverified supplied claim'} for (cipher,plain),name in unique.items()]
    protocol=load('data/round41_experiment_protocol.json');rng=random.Random(protocol['controls']['seed']);controls=[]
    for (cipher,plain),name in unique.items():
        for family in protocol['controls']['families']:
            for index in range(protocol['controls']['per_unique_pair_per_family']):
                if family=='cipher_digit_shuffle':
                    chars=list(cipher);rng.shuffle(chars);sample=''.join(chars)
                    assert Counter(sample)==Counter(cipher)
                else:sample=''.join(rng.choice('0123456789') for _ in cipher)
                controls.append({'source_id':name,'family':family,'index':index,'cipher':sample,
                                 'result':compatible(plain,sample,budget)})
    summaries=[]
    for name in unique.values():
        for family in protocol['controls']['families']:
            rows=[c['result'] for c in controls if c['source_id']==name and c['family']==family]
            summaries.append({'source_id':name,'family':family,'cases':len(rows),
                              'statuses':dict(Counter(r['status'] for r in rows)),'maximum_nodes':max(r['nodes'] for r in rows)})
    return {'round':41,'method':'DFS_v2_disjoint_capacity','fresh_small_qualification':small,'fresh_positive_qualification':positives,
            'previously_seen_development_cases':development,'qualified_for_compatibility':True,'source_observations':observations,
            'unique_numeric_plaintext_pairs':len(unique),'real':real,'controls':controls,'control_summary':summaries,
            'new_validated_translation':None,'mission_outcome':'I_inconclusive',
            'scope':'Exact fixed non-erasing letter-encoder compatibility, not recovery or authentication of English. No semantic holdout.'}


if __name__=='__main__':
    result=calculate()
    with (ROOT/'results/round41_v2_compatibility.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps({k:result[k] for k in ['source_observations','unique_numeric_plaintext_pairs','real','control_summary']},indent=2))
