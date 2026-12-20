"""Independently enumerate v6 interval tables and check control accounting."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from html.parser import HTMLParser
from itertools import combinations
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/cycle_v6'
OUT = ROOT / 'results/cycle_v6'


def read(path):
    return json.loads(path.read_bytes())


def verify_table(books):
    table = json.loads(gzip.decompress((OUT / 'intervals.json.gz').read_bytes()))
    expected, joins = [], []
    for (i, s), (j, t) in combinations(sorted(books.items()), 2):
        for a in range(len(s)-11):
            fragment = s[a:a+12]
            b = t.find(fragment)
            while b != -1:
                if not a or not b or s[a-1] != t[b-1]:
                    n = 12
                    while n < min(len(s)-a, len(t)-b) and s[a:a+n+1] == t[b:b+n+1]:
                        n += 1
                    expected.append([i, a, j, b, n])
                b = t.find(fragment, b+1)
    assert sorted(expected) == sorted(table['matches'])
    assert len(table['terminal_witnesses']) == len(books)
    for i, s in books.items():
        # A terminal match is also maximal at its right edge.
        hits = []
        for x, a, y, b, n in expected:
            if x == i and a+n == len(s):
                hits.append([y, b+n-12, n, books[y][b+n:b+n+6]])
            if y == i and b+n == len(s):
                hits.append([x, a+n-12, n, books[x][a+n:a+n+6]])
        assert sorted(hits) == sorted(table['terminal_witnesses'][str(i)])
        for j, u in books.items():
            if i == j:
                continue
            cross = s[-6:] + u[:6]
            for k, t in books.items():
                if k in (i, j):
                    continue
                b = t.find(cross)
                while b != -1:
                    p = b+6
                    left = max(r for r in range(6, min(p, len(s))+1) if s[-r:] == t[p-r:p])
                    right = max(r for r in range(6, min(len(t)-p, len(u))+1)
                                if u[:r] == t[p:p+r])
                    joins.append([i, j, k, p, left, right])
                    b = t.find(cross, b+1)
    assert sorted(joins) == sorted(table['joins'])
    return {'matches': len(expected), 'joins': len(joins), 'terminal_lists': len(books)}


def diagnostics():
    d = read(OUT / 'duplication.json')
    assert len(d["trials"]) == 30 and not d['qualified']
    assert not d['reserved']['scored']
    counts = {}
    for mode in ('double', 'local', 'distant'):
        totals = Counter()
        for t in d['trials']:
            r = t[mode]
            counts_by_family = r['observed']['counts']
            rates = [v.get('double', 0) / sum(v.values()) for v in counts_by_family.values()]
            assert abs(sum(rates)/len(rates) - r['observed']['macro']) < 1e-12
            comparisons = list(r['nulls'].values())
            if min(null['n'] for null in comparisons) < 99:
                assert r['status'] == 'unassessable'
                totals['no_sites' if not r['replacement_count'] else 'insufficient_nulls'] += 1
            else:
                assert len(counts_by_family) == 4
                totals['assessable'] += 1
                ok = sum(x > 0 for x in rates) >= 2
                for c in comparisons:
                    nulls = [x for x, count in c['distribution'] for _ in range(count)]
                    assert len(nulls) == 99
                    m = r['observed']['macro']
                    p = (1+sum(x >= m for x in nulls))/100
                    assert p == c['p']
                    ok &= m - sum(nulls)/99 >= read(DATA / 'pilot.json')['minimum_excess'] and p <= .05
                assert r['status'] == ('detected' if ok else 'miss')
                totals['detected'] += int(ok)
        for key in ('assessable', 'detected'):
            assert totals[key] == d['summary'][mode][key]
        counts[mode] = dict(totals)
    c = read(OUT / 'continuation_controls.json')
    assert len(c['trials']) == 30 and not c['qualified']
    for key, name in [('positive', 'detected'), ('negative', 'false_alarm')]:
        for case in c['trials']:
            tails = [hit[-1] for hit in case[key]]
            longest = max(tails, key=len, default='')
            assert case[name] == (len(longest) == 6 and all(longest.startswith(x) for x in tails))
    assert sum(case['detected'] for case in c['trials']) == c['detected']
    assert sum(case['false_alarm'] for case in c['trials']) == c['false_alarms']
    counts['identical_observations_different_history'] = sum(
        case['positive'] == case['negative'] for case in c['trials'])
    counts['posthoc_plant_retention'] = retention(d['trials'])
    return counts


def retention(trials):
    """Trace the frozen selector only on planted controls. No rule changes."""
    if __package__:
        from . import cycle_v6 as v
    else:
        import cycle_v6 as v
    books, dev, _ = v.inputs()
    blocked = v.veto(books)
    reasons, hits = Counter(), Counter()
    for trial in trials:
        families = {}
        for f, (i, a, j, y, b, *_) in trial["truth"].items():
            families[f] = dict(dev[f])
            t = dev[f][j]
            assert t[y-9:y] == b == dev[f][i][a+6:a+15]
            families[f][j] = t[:y] + b + t[y:]
        log = []
        rows = v.select(families, blocked, log)
        assert v.score(families, rows) == trial['double']['observed']
        for f, (i, a, j, y, b, *_) in trial["truth"].items():
            planted = (i, a, j, y-9, y+9, b)
            why = next((x[-1] for x in log if x[0] == f and tuple(x[1:7]) == planted), None)
            reason = 'retained' if planted in rows[f] else why or 'no_anchors'
            reasons[reason] += 1
            for _, _, k, start, end, word in rows[f]:
                if (k == j and start < y+9 and end > y and v.canonical(word) == v.canonical(b)
                        and families[f][k][start:end] == word*2):
                    hits[reason] += 1
                    break
    return {'original_sites': dict(reasons), 'double_at_same_or_shifted_site': dict(hits)}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def capture_text(path, info):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == info['sha256'], path
    parser = Text()
    parser.feed(raw.decode(info.get('encoding', 'utf-8'), 'replace'))
    parser.close()
    return ' '.join(' '.join(parser.parts).split())


def ordered(text, excerpts):
    start = 0
    for phrase in excerpts:
        start = text.index(phrase, start) + len(phrase)


def verify_sources(captures):
    data = read(DATA / 'evidence.json')
    old = read(ROOT / 'data/serpentine_20261220/evidence.json')
    loc = data['positions_in_wiki_revision_406768']
    assert len(loc) == 8
    for label in loc:
        assert label.replace(' ', '_') in old['paper'+label[:2]]['url']
    assert sorted(data['new_paths']) == ['O1', 'O2', 'O3', 'T1', 'T2', 'T3']
    for key, info in data['new_paths'].items():
        assert info['status'] == ('404' if key == 'T1' else '200')
        if captures:
            text = capture_text(ROOT / f'data/private/cycle_v6/{key}.html', info)
            ordered(text, info['extracts_in_order'])
    if captures:
        for key, excerpts in data['existing_tower_records'].items():
            text = capture_text(ROOT / f'data/private/serpentine_20261220/{key}.body', old[key])
            ordered(text, excerpts)
            if key == 'brlib':
                context = text[text.index('Serpentine Tower I', text.index('33148,32867,6:2')-100):]
                for paper, shelf in loc.items():
                    prefix = context[:context.index('Researchpaper '+paper)]
                    assert re.findall(r'(?:Estante|Mesa|Cômoda) [0-9]{2}', prefix)[-1] == shelf
    return {'new_sources': 6, 'shelf_ids': len(loc), 'raw_captures_checked': captures}


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--captures', action='store_true', help='Check original local HTTP captures, if available')
    opt = args.parse_args()
    for rel, digest in read(DATA / 'freeze.json')['sha256'].items():
        assert sha256((ROOT/rel).read_bytes()).hexdigest() == digest
    books = {int(b['id']): b['digits'] for b in read(ROOT / 'data/hellgate_assembly_v1/books.json')}
    print(json.dumps({'table': verify_table(books), 'controls': diagnostics(),
                      'evidence': verify_sources(opt.captures)}, indent=2))


if __name__ == '__main__':
    main()
