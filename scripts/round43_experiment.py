#!/usr/bin/env python3
"""Literal Avar Tar divisibility audit with the entire declared search in nulls."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def verify(path):
    for name, expected in load(path)['sha256'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def tokenize(raw):
    if not re.fullmatch(r'[0-9\s,!]+', raw):
        raise ValueError('Unexpected character, no silent numeric repair')
    groups = re.findall(r'[0-9]+', raw)
    if not groups:
        raise ValueError('No numeric groups')
    return groups


def remainder(digits, divisor):
    if divisor < 1 or not digits or any(c not in '0123456789' for c in digits):
        raise ValueError('Expected nonempty ASCII digits and positive divisor')
    value = 0
    for char in digits:
        value = (value * 10 + ord(char) - ord('0')) % divisor
    return value


def scan(groups, crosscheck=True):
    values = [int(g) for g in groups]
    rows = []
    for divisor in range(2, 101):
        bits = [v % divisor == 0 for v in values]
        if crosscheck:
            assert bits == [remainder(g, divisor) == 0 for g in groups]
        positions = [i + 1 for i, yes in enumerate(bits) if yes]
        n = len(groups)
        score = (len(positions) - n / divisor) / math.sqrt(n / divisor * (1 - 1 / divisor))
        rows.append(dict(divisor=divisor, count=len(positions), positions=positions,
                         self_index=divisor <= n and bits[divisor - 1], score=score))
    chosen = rows[11]
    assert chosen['divisor'] == 13
    return dict(rows=rows, fixed_count=chosen['count'] >= 4,
                fixed_self=chosen['self_index'],
                fixed_joint=chosen['count'] >= 4 and chosen['self_index'],
                scan_joint=any(r['count'] >= 4 and r['self_index'] for r in rows),
                maximum_count_score=max(r['score'] for r in rows))


def same_equality_partition(a, b):
    return all((a[i] == a[j]) == (b[i] == b[j])
               for i in range(len(a)) for j in range(len(a)))


def generate_null(groups, family, rng):
    if family == 'word_order_permutation':
        sample = groups.copy()
        rng.shuffle(sample)
        assert Counter(sample) == Counter(groups)
        return sample
    mapping = {}
    for group in dict.fromkeys(groups):
        while True:
            if family == 'within_word_digit_shuffle_equal_groups_together':
                chars = list(group)
                rng.shuffle(chars)
                value = ''.join(chars)
            elif family == 'uniform_lengths_equal_groups_together':
                value = rng.choice('123456789') + ''.join(rng.choice('0123456789') for _ in group[1:])
            else:
                raise ValueError(family)
            if value[0] != '0' and value not in mapping.values():
                mapping[group] = value
                break
    sample = [mapping[g] for g in groups]
    assert list(map(len, sample)) == list(map(len, groups))
    assert same_equality_partition(groups, sample)
    if family == 'within_word_digit_shuffle_equal_groups_together':
        assert all(Counter(a) == Counter(b) for a, b in zip(groups, sample))
    return sample


def qualification(protocol, groups):
    rng = random.Random(protocol['seed'] + 1)
    rows = []
    for _ in range(protocol['qualification']['random_remainders']):
        digits = ''.join(rng.choice('0123456789') for _ in range(rng.randint(1, 200)))
        values = [remainder(digits, d) for d in range(2, 101)]
        assert values == [int(digits) % d for d in range(2, 101)]
        rows.append(dict(digits=digits, remainders=values))
    positives = []
    for index in range(30):
        expected = [0, 4, 20][index % 3]
        wanted = set() if expected == 0 else {4, 13, 14, 20} if expected == 4 else set(range(1, 21))
        mapping = {}
        for pos, original in enumerate(groups, 1):
            if original in mapping:
                assert (int(mapping[original]) % 13 == 0) == (pos in wanted)
                continue
            minimum, maximum = 10 ** (len(original) - 1), 10 ** len(original) - 1
            while True:
                candidate = rng.randint(minimum, maximum)
                if (candidate % 13 == 0) == (pos in wanted) and str(candidate) not in mapping.values():
                    mapping[original] = str(candidate)
                    break
        sample = [mapping[g] for g in groups]
        result = scan(sample)
        assert result['rows'][11]['count'] == expected
        assert result['fixed_joint'] == (expected >= 4)
        positives.append(dict(expected_count=expected, groups=sample, scan=result))
    return dict(random_remainder_checks=rows, known_count_cases=positives)


def wilson(successes, total):
    # Descriptive uncertainty for a simulated proportion; not semantic certainty.
    z = 1.959963984540054
    p = successes / total
    denom = 1 + z * z / total
    center = (p + z * z / (2 * total)) / denom
    radius = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denom
    return [0.0 if successes == 0 else max(0.0, center - radius),
            1.0 if successes == total else min(1.0, center + radius)]


def calculate():
    verify('data/round43_input_manifest.json')
    verify('data/round43_execution_manifest.json')
    claims = load('data/round43_claims.json')
    protocol = load('data/round43_experiment_protocol.json')
    groups = tokenize(claims['raw'])
    assert groups == claims['groups'] and len(groups) == 20
    qualified = qualification(protocol, groups)
    real = scan(groups)
    assert real['rows'][11]['positions'] == claims['reported_divisible_positions']
    for pos, quotient in zip(claims['reported_divisible_positions'], claims['reported_quotients']):
        assert int(groups[pos - 1]) == 13 * quotient
    rng = random.Random(protocol['seed'])
    controls = []
    summaries = []
    for family in protocol['null_families']:
        family_rows = []
        for index in range(protocol['nulls_per_family']):
            sample = generate_null(groups, family, rng)
            result = scan(sample)
            if family == 'word_order_permutation':
                assert [r['count'] for r in result['rows']] == [r['count'] for r in real['rows']]
            row = dict(family=family, index=index, groups=sample, scan=result)
            family_rows.append(row)
            controls.append(row)
        summary = dict(family=family, samples=len(family_rows), metrics={})
        for metric in ['fixed_count', 'fixed_self', 'fixed_joint', 'scan_joint', 'maximum_count_score']:
            hits = sum(r['scan'][metric] >= real['rows'][11]['score'] if metric == 'maximum_count_score'
                       else r['scan'][metric] for r in family_rows)
            summary['metrics'][metric] = dict(hits=hits, fraction=hits/len(family_rows),
                                              wilson95=wilson(hits, len(family_rows)))
        summaries.append(summary)
    conditional = Fraction(real['rows'][11]['count'], len(groups))
    return dict(round=43, qualification=qualified, real=real, controls=controls, summaries=summaries,
                exact_order_permutation_self_probability=dict(numerator=conditional.numerator, denominator=conditional.denominator),
                fixed_product=49*13, offsets={key:int(key)-49*13 for key in claims['root_offsets']},
                suffix=dict(concatenated=''.join(claims['suffix_claim']['pair_codes']),
                            claimed=claims['suffix_claim']['digits'],
                            equal=''.join(claims['suffix_claim']['pair_codes']) == claims['suffix_claim']['digits']),
                new_validated_translation=None, mission_outcome='I_inconclusive',
                scope=protocol['reporting'])


def compact(result):
    """Keep every sample/count; full positions are recoverable from its groups."""
    output = {k:v for k,v in result.items() if k != 'controls'}
    output['control_schema'] = dict(counts='Divisors 2..100 inclusive, in order',
                                    self_divisors='Divisors whose own one-based position is divisible',
                                    omitted='Per-divisor positions and scores are recomputable from groups; no sample or count omitted.')
    output['controls'] = []
    for row in result['controls']:
        scanned = row['scan']
        output['controls'].append(dict(family=row['family'], index=row['index'], groups=row['groups'],
                                       counts=[r['count'] for r in scanned['rows']],
                                       self_divisors=[r['divisor'] for r in scanned['rows'] if r['self_index']],
                                       **{k:v for k,v in scanned.items() if k != 'rows'}))
    return output


if __name__ == '__main__':
    result = calculate()
    with (ROOT / 'results/round43_arithmetic.json').open('x') as stream:
        json.dump(compact(result), stream, separators=(',', ':'))
        stream.write('\n')
    print(json.dumps(dict(real_13=result['real']['rows'][11], summaries=result['summaries'],
                         exact_order=result['exact_order_permutation_self_probability'],
                         suffix=result['suffix']), indent=2))
