#!/usr/bin/env python3
"""Check literal claims in the supplied Serpentine Tower post. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
import hashlib
import html
from itertools import combinations, permutations
import json
from pathlib import Path
import re

from book_metadata_audit import parse_listing

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data/serpentine_20261220'
CAPTURES = ROOT / 'data/private/serpentine_20261220'
OUT = ROOT / 'results/serpentine_20261220.json'
SHELF = ROOT / 'data/metadata_reference/arturo/docs/archive/Hellgate_Library.txt'
ASSEMBLY = ROOT / 'data/hellgate_assembly_v1'
BOOK_PAGES = """br1 br2 br3 br4 br5 br6 book7 br8 br9 br10 book11 br12 br13
                short210 long281 br38 br43 br44 br45 br143 br145a
                br145b br174 br294 brking kharos secretlib""".split()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, what):
    if not ok:
        raise ValueError(what)


def plain(source):
    source = re.sub(r'<(script|style)\b.*?</\1>', '', source, flags=re.I | re.S)
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', source)).split())


def records_from_local_captures():
    """Optional provenance check. Publish only extracted fields and short excerpts."""
    records = {}
    for path in sorted(CAPTURES.glob('*.json')):
        tag, meta = path.stem, read(path)
        raw = path.with_suffix('.body').read_bytes()
        require(digest(raw) == meta['sha256'] and len(raw) == meta['size'], tag)
        row = records[tag] = {k: meta[k] for k in ('url', 'retrieved_utc', 'status', 'sha256')}
        if meta['status'] != 200:
            continue
        source = raw.decode('latin1' if tag == 'archived1612' else 'utf8', errors='replace')
        text = plain(source.split('mw-parser-output">', 1)[-1].split('<!-- NewPP')[0])
        if 'tibiawiki.com.br/' in meta['url']:
            row['revision'] = int(re.search(r'wgRevisionId":(\d+)', source)[1])
        if tag == 'brlib':
            row['papers'] = re.findall(r'Researchpaper (\d\d-\d\d [A-Z]) \(Book\)', text)
        if tag in BOOK_PAGES or tag.startswith('paper'):
            original = text.split('Original: ', 1)[1].split(' Você lê', 1)[0]
            row['original_sha256_normalized_whitespace'] = digest(original.encode())
            if tag in BOOK_PAGES:
                require(re.fullmatch('[0-9 ]+', original), tag)
                row['original'] = original
                if tag == 'br174':
                    row['community_gloss'] = text.split('Tradução: ')[1].split(' Disponível')[0]
            else:
                row['paper_id'] = re.match(r'Researchpaper (\d\d-\d\d [A-Z])', original)[1]
                row['markers'] = re.findall(
                    r'X{5,}|stopped the research|All research was destroyed|'
                    r'Even the side reports were destroyed|cat-eye spell|see in the dark|'
                    r'\b469\b|bonelords?|beholders?|secret door|blink\w*|7464834943',
                    original, re.I)
        excerpts = {
            'archived1612': ['Mar 07 2011 - Serpentine Tower - Myths and Theories',
                             'fully conceived by members of the Tibia community',
                             'Someone had told me that if I was able to understand that language, '
                             'I would be able to solve the Serpentine Tower.',
                             'he did not manage to get any valuable information out of it yet'],
            'lore': ['It was me who assisted the great calculator to assemble the bonelords language.'],
            'bon': ['only to be spoken by entities with enough eyes to blink it.'],
            'br': ['O rigor desta página é contestado.'],
            'brking': ['Isle of the Kings'],
            'snake': ['hidden lever on the statue'],
            'secret141': ['2023-05-13 Written by: Meadek', 'personal ideas and theories'],
            'mirror': ['07 mar 2011', 'totalmente concebidas pelos membros da comunidade do Tibia'],
            'qa': ['fully conceived by members of the Tibia community'],
        }
        if tag in excerpts:
            require(all(e in text for e in excerpts[tag]), tag)
            row['excerpts'] = excerpts[tag]
        if tag.startswith('duck'):
            row['no_results_page'] = 'No results found for' in text
    return records


def positions(s, w):
    return [m.start() for m in re.finditer('(?=' + re.escape(w) + ')', s)]


def contains_words(s, phrase):
    return ' ' + phrase + ' ' in ' ' + ' '.join(re.findall('[a-z]+', s.lower())) + ' '


def windows(s):
    return {s[i:i + 12] for i in range(len(s) - 11)}


def incidence(pairs, families, tests):
    result = []
    for seed, token, phrase in tests:
        source, source_digits, english = pairs[seed]
        require(token in source_digits and contains_words(english, phrase), 'proxy seed mismatch')
        cells = {k: [] for k in ('both', 'digits_only', 'phrase_only', 'neither')}
        strict = {k: [] for k in cells}
        removed = {}
        for post, (book, digits, wording) in pairs.items():
            if post == seed:
                continue
            flag = (token in digits, contains_words(wording, phrase))
            cell = {(True, True): 'both', (True, False): 'digits_only',
                    (False, True): 'phrase_only', (False, False): 'neither'}[flag]
            cells[cell].append(post)
            if families[book] == families[source]:
                removed[post] = 'same family'
            elif windows(digits) & windows(source_digits):
                removed[post] = 'shared 12-digit span'
            else:
                strict[cell].append(post)
        result.append(dict(seed=seed, digits=token, proxy=phrase, other_posts=cells,
                           excluded_from_strict=removed, strict=strict,
                           strict_joint_families=sorted({families[pairs[p][0]] for p in strict['both']})))
    return result


def frame_patterns(books):
    """Enumerate all nonempty X Y Y Z Z X decompositions, allowing equal labels."""
    hits = []
    for book, s in books.items():
        if len(s) % 2:
            continue
        half = len(s) // 2
        for a in range(1, half - 1):
            if s[:a] != s[-a:]:
                continue
            for b in range(1, half - a):
                c = half - a - b
                x, y = s[:a], s[a:a+b]
                z = s[a+2*b:a+2*b+c]
                if x + y * 2 + z * 2 + x == s:
                    hits.append(dict(id=book, lengths=[a, b, c], X=x, Y=y, Z=z))
    return hits


def boundary_check(books, pairs, families):
    """Check for a right-truncated copy before treating nested roots as distinct."""
    short, long = '43485', '434856'
    followers = defaultdict(Counter)
    for digits in books.values():
        for j in range(len(digits) - 4):
            followers[digits[j:j+5]][digits[j+5:j+6] or 'end'] += 1
    eligible = {k: v for k, v in followers.items() if 'end' in v and len(v) > 1}
    witnesses = []
    for i, s in books.items():
        if not s.endswith(short):
            continue
        for start in range(len(s) - len(short) + 1):
            w = s[start:] + '6'
            hits = [{'id': j, 'start': pos, 'family': families[j]} for j, t in books.items()
                    if j != i for pos in positions(t, w)]
            if hits:
                witnesses.append(dict(id=i, start=start, length=len(w)-1, followed_by_6_in=hits))
                break
    conflicts = []
    for p, (_, s, t) in pairs.items():
        if not all(contains_words(t, word) for word in ('night', 'voices')):
            continue
        if not any(a + len(short) <= b or b + len(long) <= a
                   for a in positions(s, short) for b in positions(s, long)):
            conflicts.append(dict(post=p, night_offsets=positions(s, short),
                                  voices_offsets=positions(s, long)))
    return dict(followers=followers[short], after_long=Counter(
        s[i+6:i+7] or 'end' for s in books.values() for i in positions(s, long)),
        terminal_copy_witnesses=witnesses, no_disjoint_pair=conflicts,
        five_digit_types_seen_both_interior_and_terminal=len(eligible),
        such_types_with_only_one_interior_follower=sum(len(v) == 2 for v in eligible.values()),
        unit='All occurrences in 70 distinct texts. Shared spans are dependent.')


def tower(pages):
    papers = {p['paper_id']: p['markers'] for p in pages.values() if 'paper_id' in p}
    require(len(papers) == 8 and sorted(papers) == sorted(pages['brlib']['papers']), 'Tower catalog')
    totals = {k: int(k[:2]) + int(k[3:5]) for k in papers}
    total = sum(totals.values())
    subsets = [list(chosen) for n in range(9) for chosen in combinations(totals, n)
               if sum(totals[k] for k in chosen) == 469]
    redacted = [k for k in papers if 'XXXXXX' in papers[k]]
    stopped = [k for k in papers if 'stopped the research' in papers[k]]
    require(len(redacted) == 1, 'uniquely redacted heading')
    left = [int(k[:2]) for k in papers]
    right = [int(k[3:5]) for k in papers]
    # The marked document stays fixed. Vary labels only, without replacement.
    nulls = {
        'omit_one_whole_paper': [total - n for n in totals.values()],
        'reassign_right_field_to_redacted': [total - int(redacted[0][:2]) - y for y in right],
        'reassign_both_fields_independently_to_redacted':
            [total - x - y for x in left for y in right],
    }
    return dict(papers=papers, id_sums=totals, all_eight=total, redacted=redacted, stopped=stopped,
                excluding_stopped=total - sum(totals[k] for k in stopped),
                subsets_checked=2**len(totals), subsets_hitting_469=subsets,
                omit_one={k: total - v for k, v in totals.items()},
                sensitivity={k: dict(hits=v.count(469), assignments=len(v)) for k, v in nulls.items()},
                caveat='Post hoc arithmetic sensitivities only. No model of author intent.')


def audit(pages):
    claims = read(BASE / 'claims.json')
    books = {int(o['id']): o['digits'] for o in read(ASSEMBLY / 'books.json')}
    sources = read(ASSEMBLY / 'sources.json')
    families = {int(book): g['id'] for g in read(ASSEMBLY / 'split.json')['groups'] for book in g['books']}
    by_text = {s: i for i, s in books.items()}
    shelf = [by_text[o['digits']] for o in parse_listing(SHELF.read_text())]
    require(len(books) == len(by_text) == 70 and set(shelf) == set(books) == set(families), 'population')
    require(len(shelf) == 71, 'shelf listing')
    sizes = claims['lengths_by_post_number_1_based']
    require(len(sizes) == len(shelf), 'post length count')
    actual = sorted(len(books[i]) for i in shelf)
    match_count = sum((Counter(actual) & Counter(sizes)).values())
    by_length = {n: [i for i, s in books.items() if len(s) == n] for n in set(actual + sizes)}
    crosswalk = {p: by_length[n] for p, n in enumerate(sizes, 1)}
    pairs = {}
    for p, text in enumerate(claims['first_thirteen_english'], 1):
        ids = crosswalk[p]
        require(len(ids) == 1 and sizes.count(sizes[p-1]) == 1, 'first 13 must be unique')
        pairs[p] = (ids[0], books[ids[0]], text)

    wiki = {}
    for name in BOOK_PAGES:
        digits = pages[name]['original'].replace(' ', '')
        location = by_text.get(digits)
        wiki[name] = dict(id=location, length=len(digits), revision=pages[name]['revision'])
        if name not in ('kharos', 'secretlib'):
            require(location is not None, name + ' differs from corpus')
    require({p[0] for p in pairs.values()} <= {v['id'] for v in wiki.values()}, 'first 13 corroboration')
    literal = []
    for p, w, constraint in claims['literal_checks']:
        hits = {}
        for i in crosswalk[p]:
            at = positions(books[i], w)
            valid = {'present': bool(at), 'prefix': books[i].startswith(w),
                     'suffix': books[i].endswith(w), 'four': len(at) == 4,
                     'frame': books[i].startswith(w) and books[i].endswith(w),
                     'repeated': len(at) > 1}[constraint]
            hits[i] = dict(offsets=at, satisfies=valid)
        literal.append(dict(post=p, token=w, constraint=constraint, candidates=hits,
                            in_calculator={k: positions(v, w) for k, v in sources.items() if w in v}))

    door = claims['secret_door']
    word = door['digits']
    occurrences = {i: dict(offsets=positions(s, word), length=len(s), family=families[i],
                           shelf_copies=shelf.count(i)) for i, s in books.items() if word in s}
    mentioned = Counter(sizes[p-1] for p in door['post_numbers_with_literal_secret_door'])
    possible = Counter(len(books[i]) for i in shelf if i in occurrences)
    door_test = dict(occurrences=occurrences, mentioned_by_length=mentioned,
                     shelf_hits_by_length=possible, any_numbering_upper_bound=sum(possible.values()),
                     preserving_length_upper_bound=sum((possible & mentioned).values()),
                     first_63=positions(pairs[4][1], word),
                     reconstruction_prefix=sources['A'][0:4] + sources['B'][3:14])
    require(pairs[4][1].startswith(door_test['reconstruction_prefix']), 'published prefix')
    permutations_by_length = {}
    for size in [140, 151]:
        checks = []
        for i, j in combinations(by_length[size], 2):
            s, t = books[i], books[j]
            checks.append(dict(ids=[i, j], same_digit_counts=Counter(s) == Counter(t),
                               cyclic_shifts=[k for k in range(1, size) if s[k:]+s[:k] == t]))
        permutations_by_length[size] = checks

    hits = frame_patterns(books)
    witness, = [h for h in hits if h['id'] == pairs[10][0]]
    x, y, z = [witness[k] for k in 'XYZ']
    mantra = pairs[9][1]
    four = set()
    for width in range(1, len(mantra)//4 + 1):
        words = {mantra[i:i+width] for i in range(len(mantra)-width+1)}
        candidates = {w for w in words if mantra.count(w) >= 4}
        if candidates:
            four = candidates
    def locate(w):
        return {i: positions(s, w) for i, s in books.items() if w in s}
    frame = dict(all_whole_text_parses=hits, collapsed=locate(x+y+z),
                 all_X=locate(x), all_Y=locate(y), all_Z=locate(z),
                 longest_four_nonoverlapping={w: positions(mantra, w) for w in sorted(four)},
                 collapsed_plus_four={w: locate(x+y+z+w) for w in sorted(four)})
    frame['overlap_witnesses'] = [
        dict(left=i, right=j, length=n, equal=books[i][-n:] == books[j][:n])
        for i, j, n in [(39, 15, 52), (15, 16, 106)]]
    # A repeated template constrains equality, never a particular choice of words.
    pattern = 'XYYZZX'
    frame['distinct_relabelings_with_same_equality'] = sum(
        all((i == j) == (rename[i] == rename[j]) for i in pattern for j in pattern)
        for labels in permutations('XYZ') for rename in [dict(zip('XYZ', labels))])
    copies = []
    for a, b, start_a, start_b, n in [(1, 3, 0, 4, 35), (2, 4, 0, 12, 51),
                                       (5, 13, 3, 0, 89), (6, 7, 60, 0, 33)]:
        left = pairs[a][1][start_a:start_a+n]
        right = pairs[b][1][start_b:start_b+n]
        copies.append(dict(posts=[a, b], offsets=[start_a, start_b], length=n,
                           exact=left == right and len(left) == n))
    # Check the extra base-conversion claim made in the wiki's short description.
    d = pages['br174']['original'].replace(' ', '')
    raw = int(d).to_bytes((int(d).bit_length()+7)//8, 'big')
    gloss = pages['br174']['community_gloss']
    decimal = dict(byte_length=len(raw), first_bytes_hex=raw[:8].hex(),
                   printable_ascii=sum(32 <= i <= 126 for i in raw), claim_length=len(gloss),
                   letters_only=len(re.findall('[a-zA-Z]', gloss)),
                   exact_ascii=raw == gloss.encode('ascii'))
    inputs = [BASE / 'claims.json', BASE / 'evidence.json', SHELF, ASSEMBLY / 'books.json',
              ASSEMBLY / 'sources.json', ASSEMBLY / 'split.json', Path(__file__).with_name('book_metadata_audit.py')]
    return dict(inputs={str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in inputs},
                post_total=sum(sizes), shelf_total=sum(actual), sorted_shelf_lengths=actual,
                exact_sorted_ranks=[i for i, (a, b) in enumerate(zip(actual, sizes), 1) if a == b],
                best_length_assignment=match_count, minimum_incompatible=len(shelf)-match_count,
                duplicate_ids={i: n for i, n in Counter(shelf).items() if n > 1},
                candidates_by_post=crosswalk, wiki_checks=wiki, literal_tests=literal,
                door=door_test, equal_length_pairs=permutations_by_length,
                selected_copy_witnesses=copies, frame=frame, tower=tower(pages),
                nested_roots=boundary_check(books, pairs, families),
                wiki_174_whole_integer_ascii=decimal,
                gloss_checks=incidence(pairs, families, claims['diagnostic_mapping_seed_digits_english_proxy']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--captures', action='store_true', help='Also verify ignored HTML if available')
    parser.add_argument('--save', action='store_true', help='Create previously absent snapshots only')
    args = parser.parse_args()
    evidence = BASE / 'evidence.json'
    if args.captures:
        records = records_from_local_captures()
        if args.save and not evidence.exists():
            evidence.write_text(json.dumps(records, indent=2, ensure_ascii=False) + '\n')
        require(records == read(evidence), 'capture mismatch')
    data = audit(read(evidence))
    payload = (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode()
    if args.save and not OUT.exists():
        OUT.write_bytes(payload)
    require(OUT.read_bytes() == payload, 'result mismatch')
    print('Verified offline audit', digest(payload))
    print('Maximum matching shelf lengths', data['best_length_assignment'], '/ 71')
    print('Door upper bounds unrestricted and by length', data['door']['any_numbering_upper_bound'],
          data['door']['preserving_length_upper_bound'])
    print('Whole-text XYYZZX matches', len(data['frame']['all_whole_text_parses']))


if __name__ == '__main__':
    main()
