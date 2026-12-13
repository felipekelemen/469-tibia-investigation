import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from audit_hellgate_moves_20261213 import check_moves, run


def fixture(source, target, cuts):
    return {'case_id': 'mechanical_fixture', 'role': 'unit_test',
            'sources': [{'id': 'source', 'digits': source}],
            'target': {'id': 'target', 'digits': target},
            'moves': [{'source_id': 'source', 'start': a, 'stop': b} for a, b in cuts]}


class ExactMoveTests(unittest.TestCase):
    def test_published_control_and_single_digit_negative(self):
        result = run()
        positive, negative = result['replays']
        self.assertTrue(positive['zero_loss_exact_replay'])
        self.assertEqual(positive['source_checks'][0]['used_once_count'], 272)
        self.assertEqual(positive['source_checks'][0]['cut_boundaries'], [0, 141, 193, 272])
        self.assertEqual([m['output_stop'] - m['output_start'] for m in positive['moves_in_output_order']], [52, 141, 79])
        self.assertFalse(negative['zero_loss_exact_replay'])
        self.assertEqual(negative['mismatch_positions'], [52])
        self.assertEqual(negative['mutation']['before'], '8')
        self.assertEqual(negative['mutation']['after'], '9')
        self.assertTrue(negative['each_declared_input_position_used_exactly_once'])

    def test_equal_output_with_reused_positions_does_not_pass(self):
        result = check_moves(fixture('123123', '123123', [(0, 3), (0, 3)]))
        self.assertTrue(result['exact_output_equality'])
        self.assertFalse(result['zero_loss_exact_replay'])
        self.assertEqual(result['source_checks'][0]['unused_spans'], [[3, 6]])
        self.assertEqual(result['source_checks'][0]['reused_spans'], [[0, 3]])

    def test_equal_output_with_leftovers_does_not_pass(self):
        result = check_moves(fixture('1234', '123', [(0, 3)]))
        self.assertTrue(result['exact_output_equality'])
        self.assertFalse(result['each_declared_input_position_used_exactly_once'])

    def test_unknown_source_and_invalid_cuts_are_rejected(self):
        cases = [fixture('1234', '1234', [cut]) for cut in [(-1, 4), (0, 5), (2, 2), (3, 1), (False, 4)]]
        other = fixture('1234', '1234', [(0, 4)])
        other['moves'][0]['source_id'] = 'undeclared'
        cases.append(other)
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                check_moves(case)

    def test_target_identity_and_copy_lineage_are_flagged(self):
        case = fixture('1234', '1234', [(0, 4)])
        self.assertEqual(check_moves(case)['circular_source_flags'], ['source'])
        case = fixture('3412', '1234', [(2, 4), (0, 2)])
        case['sources'][0]['derived_from_ids'] = ['target']
        result = check_moves(case)
        self.assertTrue(result['zero_loss_exact_replay'])
        self.assertEqual(result['circular_source_flags'], ['source'])
        self.assertFalse(result['historical_direction_established'])

    def test_all_declared_inputs_must_be_consumed(self):
        case = fixture('12', '12', [(0, 2)])
        case['sources'].append({'id': 'unused_input', 'digits': '34'})
        self.assertFalse(check_moves(case)['zero_loss_exact_replay'])
        case['sources'][1]['id'] = 'source'
        with self.assertRaises(ValueError):
            check_moves(case)

    def test_no_silent_digit_normalization(self):
        for source in ('12 34', '１２３４', '1234\n', ''):
            with self.subTest(source=source), self.assertRaises(ValueError):
                check_moves(fixture(source, '1234', [(0, 4)]))


if __name__ == '__main__':
    unittest.main()
