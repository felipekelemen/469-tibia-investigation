#!/usr/bin/env python3
"""Audit or fully reproduce R42 without web access or private captures."""
import argparse
from collections import Counter
import json

from round41_experiment import encode, independent_boundaries, load, verify
from round42_claims import prepare_fixtures as claim_fixtures
from round42_fixtures import prepare_fixtures
from round42_qualification import independent_relaxation, words


def audit():
    for name in ['input', 'development', 'qualification', 'claim', 'certificate', 'result']:
        verify(f'data/round42_{name}_manifest.json')
    fixtures = load('data/round42_fixtures.json')
    assert fixtures == prepare_fixtures()
    assert load('data/round42_claim_fixtures.json') == claim_fixtures()
    development = load('results/round42_development.json')
    qualification = load('results/round42_qualification.json')
    assert development['all_recovered'] and qualification['gate_passed']
    old = load('data/round41_fixtures.json')['positive'] + load('data/round41_v2_fixtures.json')['positive']
    assert [{k:r[k] for k in ['plain','cipher','generating_key']} for r in development['rows']] == old
    for group in ['positive', 'edge_positive']:
        assert [{k:r[k] for k in ['plain','cipher','generating_key']}
                for r in qualification[group]] == fixtures[group]
    positives = development['rows'] + qualification['positive'] + qualification['edge_positive']
    assert len(positives) == 132 and len({(r['plain'],r['cipher']) for r in positives}) == 132
    for row in positives:
        assert encode(row['plain'], row['generating_key']) == row['cipher']
        result = row['result']
        assert result['status'] == 'SAT' and all(result['witness'].values())
        assert encode(row['plain'], result['witness']) == row['cipher']
    expected_small = [(p,c) for p in words('AB',4) for c in words('01',7)]
    assert [(r['plain'],r['cipher']) for r in qualification['small']] == expected_small
    assert len(expected_small) == 7905
    for row in qualification['small']:
        assert row['agrees'] and row['status'] != 'UNKNOWN'
        assert independent_boundaries(row['plain'],row['cipher']) == row['expected'] == (row['status']=='SAT')
    assert [{k:r[k] for k in ['plain','cipher','mapping']}
            for r in qualification['relaxed']] == fixtures['relaxed']
    for row in qualification['relaxed']:
        assert row['agrees'] and row['answer'] == row['expected'] == independent_relaxation(row['plain'],row['cipher'],row['mapping'])
    claims = load('results/round42_claims.json')
    for group in ['real','controls']:
        assert [{k:v for k,v in r.items() if k!='result'} for r in claims[group]] == claim_fixtures()[group]
        for row in claims[group]:
            assert row['result']['status'] == 'UNSAT' and row['result']['search_exhausted']
            assert row['result']['witness'] is None
    assert len(claims['real']) == 2 and len(claims['controls']) == 396
    for summary in claims['summaries']:
        rows = [r for r in claims['controls'] if r['source_id']==summary['id'] and r['family']==summary['family']]
        assert summary['cases'] == len(rows) == 99
        assert summary['statuses'] == dict(Counter(r['result']['status'] for r in rows))
        assert summary['max_nodes'] == max(r['result']['nodes'] for r in rows)
    from round42_certificates import calculate as certificates
    certified = certificates()
    assert certified == load('results/round42_certificates.json') and certified['all_negatives_certified']
    assert [len(r['cases']) for r in certified['certificates']] == [117,175]
    assert not load('data/plan_progress_round42.json')['translation_validated']
    return dict(round=42, development_positives=60, fresh_positives=60, edge_positives=12,
                all_positive_encodings_recovered=True, exhaustive_small_checks=7905,
                relaxation_oracle_cases=300, gate_passed=True, real_pairs_tested=2,
                real_conditional_unsat=2, null_controls=396, null_unsat=396, limited_cases=0,
                independent_boundary_pairs=292, both_negatives_certified=True,
                web_queries=0, new_validated_translation=None, mission_outcome='I_inconclusive')


def replay():
    from round42_development import calculate as development
    from round42_qualification import calculate as qualification
    from round42_claims import calculate as claims
    from round42_certificates import calculate as certificates
    for name, function in [('development',development),('qualification',qualification),
                           ('claims',claims),('certificates',certificates)]:
        assert function() == load(f'results/round42_{name}.json')
    return dict(development_repeated=True, qualification_repeated=True,
                real_and_controls_repeated=True, independent_certificates_repeated=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    result = audit()
    if args.full:
        result['replay'] = replay()
    print(json.dumps(result, indent=2))
