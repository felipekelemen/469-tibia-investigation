#!/usr/bin/env python3
"""Independent negative certificates using exhaustive boundary lengths and a DP.

No imports from round42_matcher. This only checks a necessary condition.
"""
from collections import Counter
import json

from round41_experiment import ROOT, load, verify
from round42_qualification import independent_relaxation


def table_possible(plain, cipher, mapping):
    table = [[False] * (len(cipher) + 1) for _ in range(len(plain) + 1)]
    table[0][0] = True
    for i, symbol in enumerate(plain, 1):
        if symbol in mapping:
            image = mapping[symbol]
            width = len(image)
            for j in range(width, len(cipher) + 1):
                table[i][j] = table[i - 1][j - width] and cipher[j - width:j] == image
        else:
            for j in range(1, len(cipher) + 1):
                # Start a nonempty image or extend the current occurrence.
                table[i][j] = table[i - 1][j - 1] or table[i][j - 1]
    return table[-1][-1]


def enumerate_pairs(plain, cipher, side):
    assert side in ['prefix', 'suffix'] and len(plain) >= 2
    outer, inner = plain[:2] if side == 'prefix' else plain[-1:-3:-1]
    assert outer != inner
    counts = Counter(plain)
    slack = len(cipher) - len(plain)
    rows = []
    for first_width in range(1, 2 + slack // counts[outer]):
        left_slack = slack - counts[outer] * (first_width - 1)
        for second_width in range(1, 2 + left_slack // counts[inner]):
            if side == 'prefix':
                mapping = {outer: cipher[:first_width],
                           inner: cipher[first_width:first_width + second_width]}
            else:
                mapping = {outer: cipher[-first_width:],
                           inner: cipher[-first_width - second_width:-first_width]}
            assert all(mapping.values())
            rows.append(dict(outer_width=first_width, inner_width=second_width,
                             mapping=mapping, relaxation_possible=table_possible(plain, cipher, mapping)))
    return dict(side=side, outer=outer, inner=inner, outer_count=counts[outer],
                inner_count=counts[inner], length_slack=slack, cases=rows,
                proves_unsat=not any(r['relaxation_possible'] for r in rows))


def calculate():
    verify('data/round42_certificate_manifest.json')
    fixtures = load('data/round42_fixtures.json')
    small_checks = []
    for row in fixtures['relaxed']:
        got = table_possible(row['plain'], row['cipher'], row['mapping'])
        expected = independent_relaxation(row['plain'], row['cipher'], row['mapping'])
        assert got == expected
        small_checks.append(dict(row, expected=expected, table_result=got))
    positive_checks = []
    for row in fixtures['positive'] + fixtures['edge_positive']:
        for side in ['prefix', 'suffix']:
            letters = row['plain'][:2] if side == 'prefix' else row['plain'][-2:]
            mapping = {c: row['generating_key'][c] for c in letters}
            answer = table_possible(row['plain'], row['cipher'], mapping)
            assert answer
            positive_checks.append(dict(plain=row['plain'], cipher=row['cipher'],
                                        side=side, mapping=mapping, accepted=answer))
    claims = {r['id']: r for r in load('data/round42_claim_fixtures.json')['real']}
    certificates = []
    for selected in load('data/round42_certificate_protocol.json')['selection']:
        row = claims[selected['id']]
        boundary = row['plain'][:2] if selected['side'] == 'prefix' else row['plain'][-2:]
        assert boundary == selected['boundary']
        certificates.append(dict(id=row['id'], plain=row['plain'], cipher=row['cipher'],
                                 **enumerate_pairs(row['plain'], row['cipher'], selected['side'])))
    return dict(round=42, small_checks=small_checks, positive_checks=positive_checks,
                certificates=certificates,
                all_negatives_certified=all(r['proves_unsat'] for r in certificates),
                scope='Post hoc verification of exact supplied prose in the fixed non-erasing letter-code model only.')


if __name__ == '__main__':
    result = calculate()
    with (ROOT / 'results/round42_certificates.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(dict(all_negatives_certified=result['all_negatives_certified'],
                         certificates=[dict(id=r['id'], outer=r['outer'], inner=r['inner'],
                                            length_pairs=len(r['cases']),
                                            surviving_pairs=sum(c['relaxation_possible'] for c in r['cases']))
                                       for r in result['certificates']]), indent=2))
