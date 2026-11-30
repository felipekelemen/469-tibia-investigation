#!/usr/bin/env python3
"""Apply the qualified checker to unchanged claims and frozen null controls."""
from collections import Counter
import json
import random

from round41_experiment import ROOT, encode, load, normalize, verify
from round42_matcher import compatible


def prepare_fixtures():
    unique = {}
    observations = []
    for record in load('data/round41_claims.json')['records']:
        cipher, plain = normalize(record)
        unique.setdefault((cipher, plain), record['id'])
        observations.append(dict(id=record['id'], canonical_id=unique[cipher, plain]))
    real = [dict(id=name, plain=plain, cipher=cipher)
            for (cipher, plain), name in unique.items()]
    protocol = load('data/round41_experiment_protocol.json')['controls']
    rng = random.Random(protocol['seed'])
    controls = []
    for row in real:
        for family in protocol['families']:
            for index in range(protocol['per_unique_pair_per_family']):
                if family == 'cipher_digit_shuffle':
                    chars = list(row['cipher'])
                    rng.shuffle(chars)
                    sample = ''.join(chars)
                    assert Counter(sample) == Counter(row['cipher'])
                else:
                    sample = ''.join(rng.choice('0123456789') for _ in row['cipher'])
                assert len(sample) == len(row['cipher'])
                controls.append(dict(source_id=row['id'], plain=row['plain'],
                                     family=family, index=index, cipher=sample))
    return dict(observations=observations, real=real, controls=controls)


def calculate():
    for path in ['data/round42_input_manifest.json', 'data/round42_development_manifest.json',
                 'data/round42_qualification_manifest.json', 'data/round42_claim_manifest.json']:
        verify(path)
    assert load('results/round42_development.json')['all_recovered']
    assert load('results/round42_qualification.json')['gate_passed']
    fixtures = load('data/round42_claim_fixtures.json')
    assert fixtures == prepare_fixtures()
    outputs = {}
    for group in ['real', 'controls']:
        rows = []
        for row in fixtures[group]:
            answer = compatible(row['plain'], row['cipher'])
            if answer['status'] == 'SAT':
                assert encode(row['plain'], answer['witness']) == row['cipher']
            rows.append(dict(row, result=answer))
        outputs[group] = rows
    summaries = []
    for row in fixtures['real']:
        for family in load('data/round41_experiment_protocol.json')['controls']['families']:
            selected = [r for r in outputs['controls'] if r['source_id'] == row['id'] and r['family'] == family]
            summaries.append(dict(id=row['id'], family=family, cases=len(selected),
                                  statuses=dict(Counter(r['result']['status'] for r in selected)),
                                  max_nodes=max(r['result']['nodes'] for r in selected)))
    return dict(round=42, **outputs, summaries=summaries, observations=fixtures['observations'],
                new_validated_translation=None, mission_outcome='I_inconclusive',
                scope='Exact conditional letter-code compatibility of unverified supplied prose; not translation or a semantic significance test.')


if __name__ == '__main__':
    result = calculate()
    with (ROOT / 'results/round42_claims.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(dict(real=result['real'], summaries=result['summaries']), indent=2))
