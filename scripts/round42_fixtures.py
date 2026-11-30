#!/usr/bin/env python3
"""Regenerate the exact frozen qualification fixtures from their seed and texts."""
import random

from round41_experiment import load


def prepare_fixtures():
    protocol = load('data/round42_qualification_protocol.json')
    rng = random.Random(protocol['seed'])
    spec = protocol['relaxation_checks']
    relaxed = []
    for _ in range(spec['cases']):
        plain = ''.join(rng.choice(spec['plain_alphabet'])
                        for _ in range(rng.randint(0, spec['max_plain_length'])))
        cipher = ''.join(rng.choice(spec['cipher_alphabet'])
                         for _ in range(rng.randint(0, spec['max_cipher_length'])))
        mapping = {c: ''.join(rng.choice('012') for _ in range(rng.randint(1, 4)))
                   for c in sorted(set(plain)) if rng.randrange(2)}
        relaxed.append(dict(plain=plain, cipher=cipher, mapping=mapping))
    spec = protocol['fresh_positive']
    positive = []
    for i in range(spec['cases']):
        plain = spec['texts'][i % len(spec['texts'])].replace(' ', '')
        key = {c: ''.join(rng.choice(spec['digits']) for _ in range(rng.randint(1, 4)))
               for c in sorted(set(plain))}
        positive.append(dict(plain=plain, cipher=''.join(key[c] for c in plain), generating_key=key))
    edges = [('', {}), ('A', {'A': '0000000000'}), ('AAA', {'A': '1234567890'}),
             ('ABAB', {'A': '0', 'B': '0'}), ('ABBA', {'A': '0', 'B': '01'}),
             ('ABCBA', {'A': '00', 'B': '001', 'C': '0010'}),
             ('AABBAABB', {'A': '1', 'B': '111111'}),
             ('ABCABC', {'A': '001234', 'B': '00001', 'C': '0'}),
             ('ABCDEFGHIJKL', {c: str(i % 10) for i, c in enumerate('ABCDEFGHIJKL')}),
             ('AAAAAAAAAA', {'A': '01'}), ('BAAAAB', {'A': '0', 'B': '10000001'}),
             ('ABCCBAABCCBA', {'A': '12', 'B': '1', 'C': '121'})]
    return dict(relaxed=relaxed, positive=positive,
                edge_positive=[dict(plain=p, cipher=''.join(k[c] for c in p), generating_key=k)
                               for p, k in edges])
