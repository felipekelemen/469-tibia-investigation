#!/usr/bin/env python3
"""Replay all numeric diagnostics and audit the bounded provenance record offline."""
import argparse
import json

from round39_experiment import calculate, load, verify
from round39_sources import account, private_check


def audit():
    for path in ['data/round39_input_manifest.json','data/round39_execution_manifest.json',
                 'data/round39_result_manifest.json']:
        verify(path)
    discovery = load('data/round39_discovery_log.json')
    rebuilt = account(discovery['calls'],discovery['http'])
    assert all(discovery[k]==v for k,v in rebuilt.items())
    counts = discovery['counts']; protocol = load('data/round39_protocol.json'); limits = protocol['limits']
    assert counts['system2_search_query']==discovery['distinct_text_queries']==12
    assert counts['image_query']==2
    assert counts['web_operations_including_failed_screenshot']==15
    assert counts['direct_http_attempts']==9
    assert counts['system2_search_query']<=limits['text_search_queries']
    assert counts['image_query']<=limits['image_search_queries']
    assert counts['web_operations_including_failed_screenshot']<=limits['web_open_find_click']
    assert counts['direct_http_attempts']<=limits['direct_http_attempts']
    assert discovery['queries'][:8]==protocol['initial_queries']
    assert discovery['prior_query_inventory']['count']==protocol['prior_literal_query_count']==95
    assert not discovery['prior_query_inventory']['literal_repeats']
    assert discovery['adaptive_passes']==limits['adaptive_passes']==1
    expected_http = [dict(row,capture_manifest=f'data/round39_http{n}.json')
                     for n in range(1,4) for row in load(f'data/round39_http{n}.json')]
    assert discovery['http']==expected_http
    sources = load('data/round39_sources.json')
    assert sources['findings']['historical_mapping_visually_confirmed']=={'345':'knowledge'}
    assert sources['findings']['institutional_transcription_entry']=={'345':'know'}
    assert sources['findings']['forum_attachment_identity']=='unresolved'
    assert sources['findings']['new_authenticated_tibia_gloss'] is None
    assert load('data/round39_visual_record.json')['visually_read_mapping']=={'345':'knowledge'}
    result = calculate()
    assert result==load('results/round39_numeric_compatibility.json')
    assert len(result['qualification'])==200 and len(result['positive_numeric_controls'])==4
    assert len(result['controls'])==792 and len(result['real'])==15
    targets = {row['id']:row for row in result['real']}
    assert not targets['knightmare_2012']['split_compatible']
    assert any(g['raw']=='0' and g['split_paths']==0 for g in targets['knightmare_2012']['groups'])
    progress = load('data/plan_progress_round39.json')
    assert progress['mission_outcome']==result['mission_outcome']=='I_inconclusive'
    assert progress['v3_cycle_remains_closed'] and not progress['translation_validated']
    return {'round':39,'text_queries':12,'image_queries':2,'web_operations':15,'direct_http_attempts':9,
            'all_numeric_results_recomputed':True,'independent_boundary_checks':200,
            'positive_numeric_controls':4,'numeric_controls':792,'real_records':15,
            'whole_group_compatible_real_records':sum(r['whole_group_compatible'] for r in result['real']),
            'split_compatible_real_records':sum(r['split_compatible'] for r in result['real']),
            'split_compatible_controls':sum(r['result']['split_compatible'] for r in result['controls']),
            'new_validated_translation':None,'mission_outcome':'I_inconclusive'}


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check-private',action='store_true')
    args = parser.parse_args()
    result = audit()
    if args.check_private:
        result['private_captures']=private_check(load('data/round39_discovery_log.json'))
    print(json.dumps(result,indent=2))
