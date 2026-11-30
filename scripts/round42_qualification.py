#!/usr/bin/env python3
"""Fresh exhaustive and positive checks of the frozen R42 matcher."""
import itertools
import json

from round41_experiment import ROOT, encode, independent_boundaries, load, verify
from round42_matcher import compatible, relaxed_possible


def words(alphabet, maximum):
    return [''.join(row) for n in range(maximum + 1)
            for row in itertools.product(alphabet, repeat=n)]


def independent_relaxation(plain, cipher, mapping):
    if not plain:
        return not cipher
    if len(plain) > len(cipher):
        return False
    for cuts in itertools.combinations(range(1, len(cipher)), len(plain) - 1):
        ends = (0,) + cuts + (len(cipher),)
        if all(c not in mapping or cipher[a:b] == mapping[c]
               for c, a, b in zip(plain, ends, ends[1:])):
            return True
    return False


def calculate():
    for path in ['data/round42_input_manifest.json', 'data/round42_development_manifest.json',
                 'data/round42_qualification_manifest.json']:
        verify(path)
    fixtures = load('data/round42_fixtures.json')
    protocol = load('data/round42_qualification_protocol.json')
    budget = protocol['max_nodes_per_case']
    small = []
    spec = protocol['small_exhaustive']
    for plain in words(spec['plain_alphabet'], spec['max_plain_length']):
        for cipher in words(spec['cipher_alphabet'], spec['max_cipher_length']):
            answer = compatible(plain, cipher, budget)
            expected = independent_boundaries(plain, cipher)
            small.append(dict(plain=plain, cipher=cipher, expected=expected,
                              status=answer['status'], nodes=answer['nodes'],
                              agrees=answer['status'] != 'UNKNOWN' and
                              (answer['status'] == 'SAT') == expected))
    relaxed = []
    for row in fixtures['relaxed']:
        answer = relaxed_possible(row['plain'], row['cipher'], row['mapping'])
        expected = independent_relaxation(row['plain'], row['cipher'], row['mapping'])
        relaxed.append(dict(row, answer=answer, expected=expected, agrees=answer == expected))
    positives = {}
    for group in ['positive', 'edge_positive']:
        rows = []
        for fixture in fixtures[group]:
            assert encode(fixture['plain'], fixture['generating_key']) == fixture['cipher']
            result = compatible(fixture['plain'], fixture['cipher'], budget)
            valid = result['status'] == 'SAT' and encode(fixture['plain'], result['witness']) == fixture['cipher']
            rows.append(dict(fixture, result=result, valid_witness=valid))
        positives[group] = rows
    passed = (all(r['agrees'] for r in small + relaxed) and
              all(r['valid_witness'] for rows in positives.values() for r in rows) and
              load('results/round42_development.json')['all_recovered'])
    return dict(round=42, small=small, relaxed=relaxed, **positives,
                gate_passed=passed, scope=protocol['scope'])


if __name__ == '__main__':
    result = calculate()
    with (ROOT / 'results/round42_qualification.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(dict(gate_passed=result['gate_passed'],
                         small=len(result['small']), relaxed=len(result['relaxed']),
                         positive_statuses=[r['result']['status'] for r in result['positive']],
                         edge_statuses=[r['result']['status'] for r in result['edge_positive']]), indent=2))
