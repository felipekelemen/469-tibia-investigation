#!/usr/bin/env python3
"""Offline provenance comparisons and article-specification audit; no cipher search."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from extract_priority_sources_20261213 import extract

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/priority_audit_20261213'


def sha(body):
    return hashlib.sha256(body).hexdigest()


def representation(literal):
    groups = re.findall(r'\d+', literal)
    offset = 0
    boundaries = []
    for group in groups[:-1]:
        offset += len(group)
        boundaries.append(offset)
    return {
        'groups': groups, 'group_count': len(groups),
        'digits': ''.join(groups), 'digit_count': sum(map(len, groups)),
        'punctuation': re.findall(r'[^\d\s]', literal),
        'boundaries': boundaries,
    }


def compare(canonical, variant):
    a, b = representation(canonical), representation(variant)
    same_digits = a['digits'] == b['digits']
    return {
        'literal_equal': canonical == variant,
        'groups_equal': a['groups'] == b['groups'],
        'digits_equal': same_digits,
        'group_count': b['group_count'], 'digit_count': b['digit_count'],
        'punctuation_equal': a['punctuation'] == b['punctuation'],
        'literal_4378_preserved': '4378' in b['groups'],
        'added_boundaries_if_same_digits': sorted(set(b['boundaries']) - set(a['boundaries'])) if same_digits else None,
        'removed_boundaries_if_same_digits': sorted(set(a['boundaries']) - set(b['boundaries'])) if same_digits else None,
        'changed_groups_1based': [
            {'position': i + 1, 'canonical': x, 'variant': y}
            for i, (x, y) in enumerate(zip(a['groups'], b['groups'])) if x != y
        ] if a['group_count'] == b['group_count'] else None,
    }


def audit(verify_private=False):
    inputs = json.loads((DATA / 'inputs.json').read_text())
    judgments = json.loads((DATA / 'provenance_judgments.json').read_text())
    for name, expected in inputs['input_sha256'].items():
        assert sha((ROOT / name).read_bytes()) == expected, name
    canonical = inputs['canonical_avar']
    inventory = json.loads((ROOT / 'data/source_validation_inventory.json').read_text())
    assert canonical == next(x['source_literal'] for x in inventory if x['id'] == 'avar_tar_poem')
    assert representation(canonical)['group_count'] == 20
    assert representation(canonical)['groups'][14] == '4378'

    records = json.loads((DATA / 'source_excerpts.json').read_text())
    poems, snapshots, private_checks = [], [], 0
    for record in records:
        if verify_private:
            body = (ROOT / 'data/private/priority_sources_20261213' / (record['id'] + '.body')).read_bytes()
            assert sha(body) == record['sha256'], record['id']
            if 'poems' in record:
                assert extract(body)['poems'] == record['poems'], record['id']
            private_checks += 1
        if 'poems' not in record:
            continue
        if record['actual_capture_timestamp']:
            snapshots.append({
                'source_id': record['id'], 'capture': record['actual_capture_timestamp'],
                'revision_id': record['revision_id'], 'poem_occurrences': len(record['poems']),
                'url': record.get('final_url', record['url']),
            })
        for index, poem in enumerate(record['poems']):
            poems.append({
                'source_id': record['id'], 'occurrence': index, 'location': poem['location'],
                'actual_capture_timestamp': record['actual_capture_timestamp'],
                'comparison': compare(canonical, poem['literal']),
            })
    dates = [p['actual_capture_timestamp'] for p in poems
             if p['actual_capture_timestamp'] and p['comparison']['literal_equal']]
    books = json.loads((ROOT / 'data/normalized_books.json').read_text())
    assert len(books) == len({b['digits'] for b in books}) == 70
    assert sum(len(b['digits']) for b in books) == 11263
    by_id = {b['id']: b['digits'] for b in books}
    locations = json.loads((ROOT / 'data/book_location_listing.json').read_text())['locations']
    shelf = next(x['origin_book_id'] for x in locations if x['library_number'] == 5)
    candidate_numberings = []
    for scheme, identifier in [('local_zero_based_id_5', '5'), ('one_based_corpus_item_5', '4'), ('frozen_shelf_library_number_5', shelf)]:
        digits = by_id[identifier]
        candidate_numberings.append({'scheme': scheme, 'local_id': identifier,
                                     'digits': digits, 'length': len(digits), 'sha256': sha(digits.encode())})
    unresolved = []
    for case in inputs['article_cases']:
        missing = [key for key, value in case.items() if key != 'name' and value is None]
        # This audit does not invent inputs/moves or run an optimization to fit them.
        if not missing:
            raise ValueError('A supplied witness needs a new explicit cut-check implementation and provenance review; do not silently mark it verified.')
        unresolved.append({'name': case['name'], 'status': 'not_assessed_missing_article_specification', 'missing_fields': missing})
    result = {
        'scope': 'Bounded source audit; no R1-R50, masked-gap experiment, cipher or coverage rerun',
        'base_commit': inputs['base_commit'],
        'avar': {
            'canonical': canonical, 'representation': representation(canonical),
            'source_comparisons': poems, 'archive_page_observations': snapshots,
            'earliest_recovered_exact_poem_capture': min(dates),
            'earliest_game_introduction_date_established': False,
            'authenticated_meaning_or_authoring_rule_found': judgments['avar_authenticated_meaning_or_rule_found'],
            'semantic_status_basis': 'Manual source assessment in provenance_judgments.json, not a programmatic authenticity test.',
            'rule_test_opened': inputs['rule_test_opened'],
            'verdict': 'No new constrained prediction; preserve canonical poem and stop without cipher search.',
        },
        'hellgate': {
            'distinct_books': 70, 'total_digits': 11263,
            'article_status': inputs['article_status'],
            'book5_numbering_candidates_not_resolved_article_ids': candidate_numberings,
            'kharos_reference': inputs['kharos_reference'],
            'kharos_complete_string_matches_in_frozen_70': [b['id'] for b in books if b['digits'] == inputs['kharos_reference']['digits']],
            'article_cases': unresolved, 'verified_rearrangements_this_audit': 0,
            'rearrangements_refuted_this_audit': 0,
            'historical_copy_direction_established': False, 'coverage_84_percent_verified': False,
        },
        'limits': ['Source snapshots and matching text do not authenticate game authorship.',
                   'Omitted dialogue does not establish absence in the game.',
                   'Digit-source evidence, assembly compatibility and semantic content remain separate.',
                   'Unavailable article means unassessed claims, not failed constructions.'],
    }
    if verify_private:
        print(f'Private hashes checked: {private_checks}')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/priority_audit_20261213.json')
    parser.add_argument('--verify-private', action='store_true')
    args = parser.parse_args()
    result = audit(args.verify_private)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print('Avar:', result['avar']['verdict'])
    print('Earliest recovered exact poem capture:', result['avar']['earliest_recovered_exact_poem_capture'])
    print('Hellgate: 0 assessed article rearrangements; inputs/moves unavailable.')


if __name__ == '__main__':
    main()
