#!/usr/bin/env python3
"""Audit all saved controls and sources, optionally repeat the original sampling."""
import argparse
from collections import Counter
import hashlib
import json
import random

from round37_sources import collect_queries
from round43_experiment import ROOT, compact, generate_null, load, scan, tokenize, verify, wilson


def check_correction():
    correction = load('data/round43_correction.json')
    initial = load('data/round43_reference/initial_execution_manifest.json')
    for path, expected in initial['sha256'].items():
        original = correction['initial_snapshots'].get(path,path)
        assert hashlib.sha256((ROOT/original).read_bytes()).hexdigest() == expected
    check = load('results/round43_correction_check.json')
    assert check['all_other_compacted_data_identical'] and check['random_samples_counts_and_scores_unchanged']
    old = load('results/round43_initial_arithmetic.log')
    new = load('results/round43_arithmetic.log')
    for row in old['summaries']:
        for metric in row['metrics'].values():
            metric['wilson95'] = wilson(metric['hits'],row['samples'])
    assert old == new


def audit():
    for name in ['input','execution','result']:
        verify(f'data/round43_{name}_manifest.json')
    check_correction()
    discovery = load('data/round43_discovery_log.json')
    queries = []; pages = 0
    for call in discovery['calls']:
        params = call['params']
        queries.extend(r['q'] for r in params.get('system2_search_query',[]))
        pages += sum(len(params.get(k,[])) for k in ['open','find','click','screenshot'])
    assert queries == discovery['queries'] and len(set(queries)) == len(queries) == 6 and pages == 4
    protocol = load('data/round43_protocol.json')
    assert queries[:4] == protocol['initial_queries']
    prior = set()
    for path in protocol['prior_query_inventory']['paths']:prior.update(collect_queries(load(path)))
    assert len(prior) == 133 and not prior & set(queries)
    assert discovery['counts'] == dict(text_queries=6,page_operations=4,direct_http_attempts=0)
    for key,value in discovery['counts'].items():assert value <= protocol['limits'][key]
    cached_metadata = {r['id']:r for r in load('data/round32_http.json')}
    for row in load('data/round43_cached_review.json'):
        assert row['body_sha256'] == cached_metadata[row['id']]['sha256']
        assert row['memento_matches'] and row['literal_469_matches'] == 0
    result = load('results/round43_arithmetic.json')
    claims = load('data/round43_claims.json')
    groups = tokenize(claims['raw']);assert groups == claims['groups'] and len(groups) == 20
    real = scan(groups)
    assert real == result['real']
    assert real['rows'][11]['positions'] == [4,13,14,20]
    assert [real['rows'][d-2]['count'] for d in [2,3,13]] == [8,7,4]
    config = load('data/round43_experiment_protocol.json')
    rng = random.Random(config['seed']);expected_records = []
    for family in config['null_families']:
        for index in range(config['nulls_per_family']):
            expected_records.append((family,index,generate_null(groups,family,rng)))
    assert len(expected_records) == len(result['controls']) == 2997
    for row,(family,index,sample) in zip(result['controls'],expected_records):
        assert (row['family'],row['index'],row['groups']) == (family,index,sample)
        independent = scan(sample,crosscheck=False)
        assert row['counts'] == [r['count'] for r in independent['rows']]
        assert row['self_divisors'] == [r['divisor'] for r in independent['rows'] if r['self_index']]
        for key,value in independent.items():
            if key != 'rows':assert row[key] == value
    for summary in result['summaries']:
        rows = [r for r in result['controls'] if r['family'] == summary['family']]
        assert len(rows) == summary['samples'] == 999
        for name,metric in summary['metrics'].items():
            hits = sum(r[name] >= real['rows'][11]['score'] if name == 'maximum_count_score' else r[name] for r in rows)
            assert metric == dict(hits=hits,fraction=hits/999,wilson95=wilson(hits,999))
    assert result['exact_order_permutation_self_probability'] == dict(numerator=1,denominator=5)
    assert result['fixed_product'] == 637 and result['offsets'] == {'639':2,'677':40}
    assert result['suffix'] == dict(concatenated='0111',claimed='011',equal=False)
    assert not load('data/plan_progress_round43.json')['translation_validated']
    return dict(round=43,text_queries=6,page_operations=4,reused_archived_interviews=3,
                complete_decoders_recovered=0,authenticated_new_number_english_pairs=0,
                groups=20,divisors_scanned=99,verified_multiples_of_13=4,null_controls=2997,
                fixed_count_null_hits=[s['metrics']['fixed_count']['hits'] for s in result['summaries']],
                selected_score_null_hits=[s['metrics']['maximum_count_score']['hits'] for s in result['summaries']],
                exact_order_only_probability='1/5',suffix_concatenation_matches=False,
                documented_rounding_correction=True,new_validated_translation=None,mission_outcome='I_inconclusive')


if __name__ == '__main__':
    parser = argparse.ArgumentParser();parser.add_argument('--full',action='store_true');parser.add_argument('--check-private',action='store_true');args=parser.parse_args()
    result = audit()
    if args.full:
        from round43_experiment import calculate
        assert compact(calculate()) == load('results/round43_arithmetic.json')
        result['all_2997_controls_and_qualification_repeated'] = True
    if args.check_private:
        from round43_sources import check_private
        result['private_captures'] = check_private()
    print(json.dumps(result,indent=2))
