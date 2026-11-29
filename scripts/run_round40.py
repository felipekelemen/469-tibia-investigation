#!/usr/bin/env python3
"""Offline reproduction of R40, including exact-source result consistency."""
import argparse
from collections import Counter
import hashlib
import json

from round37_sources import collect_queries
from round40_experiment import ROOT, calculate, load, verify


def audit():
    for path in ['data/round40_input_manifest.json','data/round40_execution_manifest.json','data/round40_result_manifest.json']:
        verify(path)
    baseline=load('data/round40_prior_hypotheses.json')
    assert load('docs/hypotheses.json')[:len(baseline)]==baseline
    discovery=load('data/round40_discovery_log.json');counts=Counter();queries=[]
    for call in discovery['calls']:
        if call['tool'].startswith('mcp__codex_apps__github_'):
            counts['github_read_calls']+=1
        else:
            params=call['params'];queries.extend(row['q'] for row in params.get('system2_search_query',[]))
            counts['text_queries']+=len(params.get('system2_search_query',[]))
            counts['web_page_operations']+=sum(len(params.get(k,[])) for k in ['open','find','click','screenshot'])
    counts['page_operations']=counts['web_page_operations']+counts['github_read_calls']
    counts['direct_http_attempts']=len(discovery['http'])
    assert dict(counts)==discovery['counts']
    protocol=load('data/round40_protocol.json')
    assert queries==discovery['queries'] and queries[:8]==protocol['initial_queries']
    assert len(set(queries))==counts['text_queries']==12
    prior=set()
    for path in protocol['prior_query_inventory']['paths']:prior.update(collect_queries(load(path)))
    assert len(prior)==protocol['prior_query_inventory']['count']==109
    assert not set(queries)&prior
    for key in ['text_queries','page_operations','direct_http_attempts']:
        assert counts[key]<=protocol['limits'][key]
    assert counts['page_operations']==4 and counts['direct_http_attempts']==4
    assert discovery['http']==load('data/round40_http1.json')
    result=calculate()
    assert result==load('results/round40_mechanical_audit.json')
    assert len(result['qualification'])==426 and all(r['scalar_agrees'] for r in result['qualification'])
    assert len(result['controls'])==792 and len(result['real'])==16
    for record in result['inverse_certificates'].values():
        assert all(r['residual_gcd']==1 for r in record.values())
    assert all(not r['matches_claim'] for r in result['knightmare_claim_comparisons'])
    assert all(not r['matches_BEHOLDER'] for r in result['forced_crib_checks'].values())
    sources=load('data/round40_code_sources.json')
    source_runs=load('results/round40_exact_source_runs.json')
    for source,run in zip(sources,source_runs['source_scripts']):
        assert source['variant']==run['variant'] and source['sha256']==run['source_sha256']
        observed=run['observed']
        reproduced=next(row['result'] for row in result['real'] if row['source_id']=='knightmare_2012' and
                        row['representation']=='literal' and row['variant']==run['variant'])
        assert observed['ok']==reproduced['ok']
        if observed['ok']:
            assert observed['stdout']==reproduced['output']+'\n'
            assert observed['codepoints']==reproduced['codepoints']+[10]
        else:assert observed['exception']==reproduced['exception']
    assert len(sources)==len(source_runs['source_scripts'])==2
    grid=result['coordinate_checks']
    assert len(grid)==4 and all(r['all25cells_verified'] for r in grid)
    assert all(not r['pair78']['ok'] and r['pair34']['output']!='G' for r in grid)
    progress=load('data/plan_progress_round40.json')
    assert progress['mission_outcome']=='I_inconclusive' and not progress['translation_validated']
    return {'round':40,**dict(counts),'source_scripts_reproduced':2,'implementation_agreement_cases':426,
            'real_diagnostic_rows':16,'control_inputs':792,'control_algorithm_evaluations':1584,
            'control_evaluations_completed':sum(x['ok'] for c in result['controls'] for x in c['outcomes'].values()),
            'control_evaluations_overflow':sum(not x['ok'] for c in result['controls'] for x in c['outcomes'].values()),
            'matrix_inverse_exclusion_certificates':4,'coordinate_conventions_checked':4,
            'claimed_Knightmare_translation_reproduced':False,'new_validated_translation':None,'mission_outcome':'I_inconclusive'}


def private_audit():
    discovery=load('data/round40_discovery_log.json');records=discovery['calls']+discovery['http']
    present=missing=0
    for row in records:
        path=ROOT/row.get('path_local_ignored',row.get('body_local_ignored'))
        if path.exists():
            assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256'];present+=1
        else:missing+=1
    sources=load('data/round40_code_sources.json')
    rerun=False
    if all((ROOT/r['ignored_code_path']).exists() for r in sources):
        from round40_source_replay import run
        assert run()==load('results/round40_exact_source_runs.json');rerun=True
    return {'captures_checked':present,'optional_captures_missing':missing,'exact_source_scripts_rerun':rerun}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check-private',action='store_true');args=parser.parse_args()
    result=audit()
    if args.check_private:result['private_verification']=private_audit()
    print(json.dumps(result,indent=2))
