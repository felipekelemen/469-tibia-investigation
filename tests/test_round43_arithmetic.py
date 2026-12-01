from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from round43_experiment import generate_null, remainder, same_equality_partition, scan, tokenize, wilson


class DivisibilityAuditTests(unittest.TestCase):
    def test_streaming_modulo_handles_zeros_and_long_integers(self):
        for digits in ['0','000013','9'*200,'123456789012345678901234567890']:
            for divisor in [2,3,13,97,100]:
                self.assertEqual(remainder(digits,divisor),int(digits)%divisor)
        with self.assertRaises(ValueError):remainder('12x',13)

    def test_no_silent_input_repairs(self):
        self.assertEqual(tokenize('0013 26! 39, 52'),['0013','26','39','52'])
        with self.assertRaises(ValueError):tokenize('13 is a clue')

    def test_complete_divisor_scan_and_one_based_identity(self):
        result=scan(['13']*20)
        self.assertEqual([r['divisor'] for r in result['rows']],list(range(2,101)))
        self.assertEqual(result['rows'][11]['positions'],list(range(1,21)))
        self.assertTrue(result['fixed_joint'])
        self.assertFalse(scan(['1']*20)['fixed_joint'])

    def test_nulls_preserve_declared_dependencies(self):
        groups=['677','1203','677','903'];rng=random.Random(11)
        for family in ['within_word_digit_shuffle_equal_groups_together','uniform_lengths_equal_groups_together']:
            for _ in range(10):
                sample=generate_null(groups,family,rng)
                self.assertTrue(same_equality_partition(groups,sample))
                self.assertEqual(list(map(len,groups)),list(map(len,sample)))
                self.assertTrue(all(not x.startswith('0') for x in sample))

    def test_simulation_intervals_include_observed_fraction(self):
        for hits in [0,1,200,998,999]:
            lower,upper=wilson(hits,999)
            self.assertLessEqual(lower,hits/999)
            self.assertGreaterEqual(upper,hits/999)


if __name__=='__main__':unittest.main()
