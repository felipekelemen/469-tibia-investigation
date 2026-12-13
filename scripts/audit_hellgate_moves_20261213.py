#!/usr/bin/env python3
"""Replay declared forward cuts exactly. No cut search or language scoring."""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/hellgate_moves_20261213'


def digest(text):
    return hashlib.sha256(text.encode('ascii')).hexdigest()


def spans(indices):
    """Represent sorted positions as half-open runs."""
    runs = []
    for i in indices:
        if runs and runs[-1][1] == i:
            runs[-1][1] = i + 1
        else:
            runs.append([i, i + 1])
    return runs


def check_moves(case):
    sources = case['sources']
    target = case['target']
    if not sources or len({s['id'] for s in sources}) != len(sources):
        raise ValueError('Sources must have unique IDs and include at least one input')
    for item in sources + [target]:
        if not re.fullmatch('[0-9]+', item['digits']):
            raise ValueError('Inputs must be nonempty literal ASCII digit strings')
    by_id = {s['id']: s for s in sources}
    consumption = {s['id']: [0] * len(s['digits']) for s in sources}
    boundaries = {s['id']: {0, len(s['digits'])} for s in sources}
    output_parts, moves = [], []
    output_start = 0
    for move in case['moves']:
        name, start, stop = move['source_id'], move['start'], move['stop']
        if name not in by_id:
            raise ValueError('Unknown source ID')
        if type(start) is not int or type(stop) is not int or not 0 <= start < stop <= len(by_id[name]['digits']):
            raise ValueError('Cut must be a nonempty in-range half-open interval')
        piece = by_id[name]['digits'][start:stop]
        for i in range(start, stop):
            consumption[name][i] += 1
        boundaries[name].update((start, stop))
        moves.append({**move, 'output_start': output_start,
                      'output_stop': output_start + len(piece),
                      'digits': piece, 'sha256': digest(piece)})
        output_start += len(piece)
        output_parts.append(piece)
    output = ''.join(output_parts)
    source_checks = []
    for source in sources:
        counts = consumption[source['id']]
        source_checks.append({
            'id': source['id'], 'reference_id': source.get('reference_id'),
            'normalized_id': source.get('normalized_id'),
            'length': len(counts), 'sha256': digest(source['digits']),
            'cut_boundaries': sorted(boundaries[source['id']]),
            'unused_spans': spans(i for i, n in enumerate(counts) if n == 0),
            'reused_spans': spans(i for i, n in enumerate(counts) if n > 1),
            'used_once_count': counts.count(1),
            'same_id_as_target': source['id'] == target['id'],
            'identical_full_string_to_target': source['digits'] == target['digits'],
            'declared_descendant_of_target': target['id'] in source.get('derived_from_ids', []),
            'copy_ancestry': source.get('copy_ancestry', 'unknown'),
        })
    conserved = all(s['used_once_count'] == s['length'] for s in source_checks)
    equal = output == target['digits']
    return {
        'case_id': case['case_id'], 'role': case['role'],
        'source_checks': source_checks,
        'target': {k: target[k] for k in ('id', 'reference_id', 'normalized_id') if k in target}
                  | {'length': len(target['digits']), 'sha256': digest(target['digits'])},
        'moves_in_output_order': moves,
        'each_declared_input_position_used_exactly_once': conserved,
        'output': output, 'output_length': len(output), 'output_sha256': digest(output),
        'exact_output_equality': equal, 'zero_loss_exact_replay': conserved and equal,
        'mismatch_positions': [i for i in range(max(len(output), len(target['digits'])))
                               if output[i:i+1] != target['digits'][i:i+1]],
        'circular_source_flags': [s['id'] for s in source_checks
                                  if s['same_id_as_target'] or s['identical_full_string_to_target']
                                  or s['declared_descendant_of_target']],
        'author_labels_pair_copies': case.get('source_document_labels_pair_copies', False),
        'copy_ancestry_independently_authenticated': False,
        'historical_direction_established': False,
    }


def run():
    inputs = json.loads((DATA / 'inputs.json').read_text())
    for name, expected in inputs['pinned_file_sha256'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    refs = json.loads((ROOT / 'data/calculator_source_20261212/reference/hellgate_books.json').read_text())
    normalized = json.loads((ROOT / 'data/normalized_books.json').read_text())
    assert len(refs) == len(normalized) == 70
    assert len({r['digits'] for r in refs}) == 70
    by_ref = {r['id']: r['digits'] for r in refs}
    by_normalized = {r['id']: r['digits'] for r in normalized}
    control = inputs['control']
    for item in control['sources'] + [control['target'], inputs['b71_candidate']['book']]:
        assert item['digits'] == by_ref[item['reference_id']] == by_normalized[item['normalized_id']]
        assert digest(item['digits']) == item['sha256']
    excerpt = (DATA / 'b42_b43_excerpt.txt').read_text()
    whole = dict(re.findall(r'^\[(B\d+)\]\s+([0-9]+)\s*$', excerpt, re.M))
    assert whole == {'B42': by_ref[59], 'B43': by_ref[60]}
    partition = {}
    for label, raw in re.findall(r'^\[(B\d+)\]\s+([0-9 |]+\|[0-9 |]+)$', excerpt, re.M):
        partition[label] = raw.replace(' ', '').split('|')
    b = by_ref[60]
    assert partition['B43'] == [b[:141], b[141:193], b[193:]]
    assert partition['B42'] == [b[141:193], b[:141], b[193:]]
    positive = check_moves(control)
    assert positive['zero_loss_exact_replay']

    negative = copy.deepcopy(control)
    negative.update(case_id='B43_single_digit_mutation', role='synthetic_negative_control')
    mutation = inputs['negative_control']
    source = next(s for s in negative['sources'] if s['id'] == mutation['source_id'])
    at = mutation['index']
    before = source['digits'][at]
    after = str((int(before) + 1) % 10)
    source['digits'] = source['digits'][:at] + after + source['digits'][at+1:]
    negative_result = check_moves(negative)
    negative_result['mutation'] = {'source_id': source['id'], 'index': at, 'before': before, 'after': after,
                                   'parent_source_sha256': digest(b), 'synthetic_input_digits': source['digits']}
    assert not negative_result['exact_output_equality']
    assert negative_result['each_declared_input_position_used_exactly_once']

    b71 = re.match(r'\[B71\]\s+([0-9]+)\s+--\s+469\b', (DATA / 'b71_excerpt.txt').read_text())
    assert b71 and b71.group(1) == by_ref[5]
    return {
        'base_commit': inputs['base_commit'], 'resume_commit': inputs['resume_commit'],
        'control_document_whole_strings_and_printed_partitions_match': True,
        'replays': [positive, negative_result],
        'verified_documented_rearrangements': ['B43 to B42 (positive control)'],
        'refuted_published_recipes': [],
        'synthetic_negative_rejected': True,
        'unassessed_article_claims': inputs['article_cases'],
        'b71_identification': {'old_label': 'B71', 'reference_id': 5, 'normalized_id': '4',
                               'length': len(by_ref[5]), 'sha256': digest(by_ref[5]),
                               'full_string_matches_2022_row': True, 'source_tag_469_confirmed': True,
                               'december_article_crosswalk_confirmed': False},
        'kharos_reference': {'length': len(inputs['kharos_reference']['digits']),
                            'sha256': digest(inputs['kharos_reference']['digits']),
                            'full_string_matches_in_reference_70': [r['id'] for r in refs if r['digits'] == inputs['kharos_reference']['digits']],
                            'december_article_identity_confirmed': False},
        'interpretation': 'One exact documented permutation, no authenticated historical direction or semantic conclusion. Article recipes remain unassessed.',
        'focused_article_access': json.loads((DATA / 'http_access.json').read_text()),
        'focused_artifact_access': json.loads((DATA / 'artifact_access.json').read_text()),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/hellgate_moves_20261213.json')
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print('Verified documented rearrangements: 1; refuted published recipes: 0; unassessed article claims: 2.')
    print('One-digit negative rejected. No historical direction or meaning established.')
