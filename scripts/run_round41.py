#!/usr/bin/env python3
"""Audit R41 sources and benchmark gates; full mode repeats both bounded solvers."""
import argparse
from collections import Counter
import hashlib
import json
import random
import re

from round37_sources import collect_queries
from round41_experiment import ROOT, encode, independent_boundaries, load, prepare_fixtures, verify
from round41_corpus import calculate as corpus


def status_counts(rows):return dict(Counter(r['result']['status'] for r in rows))


def verify_fresh_fixtures():
    protocol=load('data/round41_v2_protocol.json')['fresh_qualification'];rng=random.Random(protocol['seed'])
    small=[];positive=[]
    for index in range(protocol['small_cases']):
        plain=''.join(rng.choice('ABC') for _ in range(rng.randint(1,6)))
        if index%2:
            key={c:''.join(rng.choice('012') for _ in range(rng.randint(1,2))) for c in sorted(set(plain))}
            cipher=encode(plain,key)
        else:cipher=''.join(rng.choice('012') for _ in range(rng.randint(1,12)))
        small.append({'plain':plain,'cipher':cipher})
    for index in range(protocol['positive_cases']):
        plain=protocol['texts'][index%len(protocol['texts'])].replace(' ','')
        key={c:''.join(rng.choice('0123456789') for _ in range(rng.randint(1,4))) for c in sorted(set(plain))}
        positive.append({'plain':plain,'cipher':encode(plain,key),'generating_key':key})
    assert {'small':small,'positive':positive}==load('data/round41_v2_fixtures.json')


def audit():
    for path in ['data/round41_input_manifest.json','data/round41_execution_manifest.json',
                 'data/round41_v2_execution_manifest.json','data/round41_result_manifest.json']:verify(path)
    discovery=load('data/round41_discovery_log.json');queries=[];pages=0
    for call in discovery['calls']:
        params=call['params'];queries.extend(q['q'] for q in params.get('system2_search_query',[]))
        pages+=sum(len(params.get(k,[])) for k in ['open','find','click','screenshot'])
    assert queries==discovery['queries'] and len(queries)==len(set(queries))==12 and pages==7
    protocol=load('data/round41_protocol.json');assert queries[:8]==protocol['initial_queries']
    prior=set()
    for path in protocol['prior_query_inventory']['paths']:prior.update(collect_queries(load(path)))
    assert len(prior)==protocol['prior_query_inventory']['count']==121 and not prior&set(queries)
    expected_http=[dict(r,capture_manifest=f'data/round41_http{n}.json') for n in [1,2] for r in load(f'data/round41_http{n}.json')]
    assert discovery['http']==expected_http and len(expected_http)==9
    assert discovery['counts']=={'text_queries':12,'page_operations':7,'direct_http_attempts':9}
    for key,value in discovery['counts'].items():assert value<=protocol['limits'][key]
    assert load('data/round41_fixtures.json')==prepare_fixtures();verify_fresh_fixtures()
    first=load('results/round41_dfs_qualification.json');second=load('results/round41_capacity_qualification.json')
    assert status_counts(first['positive'])=={'SAT':25,'UNKNOWN':5}
    assert status_counts(second['fresh_positive'])=={'SAT':29,'UNKNOWN':1}
    assert status_counts(second['previously_seen_development'])=={'SAT':28,'UNKNOWN':2}
    assert not first['qualified'] and not second['fresh_gate_passed']
    all_small=first['small']+second['fresh_small'];assert len(all_small)==400
    for row in all_small:
        assert row['result']['status']!='UNKNOWN'
        assert independent_boundaries(row['plain'],row['cipher'])==(row['result']['status']=='SAT')
    positives=first['positive']+second['fresh_positive']+second['previously_seen_development'];assert len(positives)==90
    for row in positives:
        assert encode(row['plain'],row['generating_key'])==row['cipher']
        result=row['result']
        if result['status']=='SAT':assert all(result['witness'].values()) and encode(row['plain'],result['witness'])==row['cipher']
        else:assert result['status']=='UNKNOWN' and result['nodes']==2000000 and not result['search_exhausted'] and result['witness'] is None
    initial=load('data/round41_initial_execution.json')['observed']
    assert initial==next(r['result'] for r in first['positive'] if r['result']['status']=='UNKNOWN')
    initial2=load('data/round41_v2_initial_execution.json')['observed']
    first_limit=next(r['result'] for r in second['fresh_positive'] if r['result']['status']=='UNKNOWN')
    assert all(first_limit[k]==v for k,v in initial2.items())
    identity=corpus();assert identity==load('results/round41_corpus_identity.json')
    assert identity['unique_numeric_plaintext_pairs']==2
    assert load('data/plan_progress_round41.json')['translation_validated'] is False
    assert not (ROOT/'results/round41_claim_compatibility.json').exists()
    assert not (ROOT/'results/round41_v2_compatibility.json').exists()
    return {'round':41,'text_queries':12,'page_operations':7,'direct_http_attempts':9,
            'source_observations':3,'unique_numeric_plaintext_pairs':2,'whole_book_ids':['12','38'],
            'small_independent_partition_checks':400,'positive_solver_evaluations':90,'distinct_positive_encoding_fixtures':60,
            'v1_positive_sat':25,'v1_positive_unknown':5,'v2_fresh_positive_sat':29,'v2_fresh_positive_unknown':1,
            'v2_development_sat':28,'v2_development_unknown':2,'real_claim_solver_fits':0,'planned_large_null_controls_executed':0,
            'new_validated_translation':None,'mission_outcome':'I_inconclusive'}


def replay():
    from round41_qualification import calculate as first
    from round41_v2_qualification import calculate as second
    assert first()==load('results/round41_dfs_qualification.json')
    assert second()==load('results/round41_capacity_qualification.json')
    return {'all_small_and_positive_cases_repeated':True,'all_limit_outcomes_identical':True}


def private_check():
    present=absent=0;discovery=load('data/round41_discovery_log.json')
    for row in discovery['calls']+discovery['http']:
        path=ROOT/row.get('path_local_ignored',row.get('body_local_ignored'))
        if path.exists():assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'];present+=1
        else:absent+=1
    for row in load('data/round41_claims.json')['records']:
        path=ROOT/row['capture']
        if path.exists():
            text='\n'.join(c.get('text','') for c in json.loads(path.read_text())['result']['content'])
            text=re.sub(r'(?m)^L\d+:\s?','',text);text=re.sub(r'(?m)^>\s?','',text)
            assert row['numeric_raw'] in text and row['alleged_english'] in text
    return {'captured_files_hash_checked':present,'optional_captures_absent':absent,
            'note':'Byte/excerpt consistency does not authenticate source authorship or semantics.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');parser.add_argument('--check-private',action='store_true');args=parser.parse_args()
    result=audit()
    if args.full:result['replay']=replay()
    if args.check_private:result['private_captures']=private_check()
    print(json.dumps(result,indent=2))
