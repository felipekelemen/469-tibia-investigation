#!/usr/bin/env python3
"""Independent, bounded audit of the externally supplied calculator-source claim.

Standard library only. Gauss-Legendre pi and recurrence-based trigonometry;
coverage uses indexed position bitsets rather than the source kit's scans.
"""
from collections import Counter, defaultdict
from decimal import Decimal, localcontext, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data/calculator_source_20261212'
RESULT = ROOT / 'results/calculator_source_20261212/independent.json'


def calculator_values(precision=260):
    with localcontext() as ctx:
        ctx.prec = precision
        one = Decimal(1)
        a, b, t, p = one, one / Decimal(2).sqrt(), one / 4, one
        for _ in range(12):
            nxt = (a + b) / 2
            b = (a * b).sqrt()
            t -= p * (a - nxt) ** 2
            a = nxt
            p *= 2
        pi = (a + b) ** 2 / (4 * t)

        def trig(x):
            sine, cosine, st, ct = x, one, x, one
            for k in range(1, precision):
                st *= -x * x / ((2 * k) * (2 * k + 1))
                ct *= -x * x / ((2 * k - 1) * (2 * k))
                ns, nc = sine + st, cosine + ct
                if (ns, nc) == (sine, cosine):
                    break
                sine, cosine = ns, nc
            return sine, cosine

        s, c = trig(pi / 180)
        av = s / c
        bv = trig(av * pi / 180)[0]
        # For this angle both the integer degree and minute parts are zero.
        assert 0 <= bv < one / 60
        cv = bv * Decimal('0.36')
        return dict(A=av, B=bv, C=cv, D=cv.ln())


def significant(value, count):
    with localcontext() as ctx:
        ctx.prec = max(count + 20, len(value.as_tuple().digits) + 10)
        x = abs(value)
        unit = Decimal(1).scaleb(x.adjusted() - count + 1)
        rounded = x.quantize(unit, rounding=ROUND_HALF_UP)
        return ''.join(map(str, rounded.as_tuple().digits))


def source_strings(values, count):
    return {k: ('0' if k == 'A' else '') + significant(v, count)
            for k, v in values.items()}


class CoverageIndex:
    def __init__(self, texts, lengths):
        self.total = sum(map(len, texts))
        self.tables = {n: defaultdict(int) for n in lengths}
        offset = 0
        for text in texts:
            for n, table in self.tables.items():
                bitrun = (1 << n) - 1
                for i in range(len(text) - n + 1):
                    table[text[i:i+n]] |= bitrun << (offset+i)
            offset += len(text)

    def covered(self, sources, n):
        bits = 0
        for source in sources:
            for i in range(len(source)-n+1):
                bits |= self.tables[n].get(source[i:i+n], 0)
        return bits.bit_count()


def longest(source, texts):
    for n in range(len(source), 0, -1):
        hits = {source[i:i+n] for i in range(len(source)-n+1)
                if any(source[i:i+n] in text for text in texts)}
        if hits:
            return {'length': n, 'pieces': sorted(hits)}


def summary(counts, real, total):
    return {'replicates': len(counts), 'covered_counts': counts,
            'mean_percent': 100*sum(counts)/len(counts)/total,
            'max_percent': 100*max(counts)/total,
            'at_least_real': sum(c >= real for c in counts)}


def calculate():
    protocol = json.loads((BASE/'protocol.json').read_text())
    manifest = json.loads((BASE/'input_manifest.json').read_text())
    for name, expected in manifest['sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, name
    books = json.loads((ROOT/'data/normalized_books.json').read_text())
    reference = json.loads((BASE/'reference/hellgate_books.json').read_text())
    texts = [b['digits'] for b in books]
    assert Counter(texts) == Counter(b['digits'] for b in reference)
    values = calculator_values()
    assert source_strings(values, 33) == protocol['sources_33']
    assert source_strings(calculator_values(300), 200) == source_strings(values, 200)
    lengths = protocol['minimum_piece_lengths']
    index = CoverageIndex(texts, lengths)
    rng = random.Random(protocol['control_seed'])
    inverses = []
    for _ in range(protocol['controls_per_family']):
        perm = list('0123456789'); rng.shuffle(perm)
        inverses.append(str.maketrans(''.join(perm), '0123456789'))
    profiles = {}
    for digits in (33, 200):
        sources = source_strings(values, digits)
        real = {n: index.covered(sources.values(), n) for n in lengths}
        renamed = {n: [] for n in lengths}
        iid = {n: [] for n in lengths}
        for inverse in inverses:
            transformed = [s.translate(inverse) for s in sources.values()]
            for n in lengths:
                renamed[n].append(index.covered(transformed, n))
        for _ in range(protocol['controls_per_family']):
            fake = [''.join(rng.choices('0123456789', k=len(s))) for s in sources.values()]
            for n in lengths:
                iid[n].append(index.covered(fake, n))
        profiles[digits] = {'sources': sources, 'coverage': {
            n: {'covered_digits': real[n], 'percent': 100*real[n]/index.total,
                'unrestricted_relabelling': summary(renamed[n], real[n], index.total),
                'iid_uniform_sources': summary(iid[n], real[n], index.total)} for n in lengths}}
    sources = profiles[33]['sources']
    tails = ['2197278', '88952197278', '561145', '847709', '8477089',
             '219728', '56115', '84771', '21972782', '9561145', '442012', '521973', '0304648']
    pieces = [('A',1,4), ('B',4,14), ('A',11,15), ('A',33,34), ('B',1,3),
              ('A',18,32), ('stray','5'), ('stray','1'), ('B',15,18),
              ('A',16,17), ('A',5,10), ('D',1,9)]
    rebuilt = ''; used = defaultdict(list)
    for piece in pieces:
        if piece[0] == 'stray':
            rebuilt += piece[1]
        else:
            name, start, end = piece
            rebuilt += sources[name][start-1:end]
            used[name].extend(range(start, end+1))
    book = next(b for b in books if b['digits'].startswith('0174648349'))
    assert rebuilt == book['digits']
    assert sorted(used['A']) == list(range(1,35))
    assert sorted(used['B']) == list(range(1,19))
    return {'audit': 'calculator_source_20261212', 'same_corpus_multiset': True,
            'book_count': len(books), 'total_digits': index.total, 'profiles': profiles,
            'longest_runs': {k: longest(s, texts) for k, s in sources.items()},
            'suffix_counts': {s: sum(t.count(s) for t in texts) for s in tails},
            'whole_book': {'local_id': book['id'], 'digits': rebuilt, 'pieces': pieces,
                           'A_positions_exactly_once': True, 'B_1_to_18_exactly_once': True},
            'implementation_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'inference': protocol['inference'], 'windows_emulation_performed': False,
            'translation_validated': False, 'all_external_searches_replayed': False}


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('--write', action='store_true'); args = ap.parse_args()
    result = json.loads(json.dumps(calculate()))
    if args.write:
        with RESULT.open('x') as f:
            json.dump(result, f, indent=2); f.write('\n')
    else:
        assert result == json.loads(RESULT.read_text())
    for digits, profile in result['profiles'].items():
        for n, v in profile['coverage'].items():
            print(digits, n, f"real={v['percent']:.4f}%",
                  f"rename_max={v['unrestricted_relabelling']['max_percent']:.4f}%",
                  f"iid_mean={v['iid_uniform_sources']['mean_percent']:.4f}%")
    print('Longest runs:', result['longest_runs'])
    print('Whole-book reconstruction:', result['whole_book']['local_id'], len(result['whole_book']['digits']))
