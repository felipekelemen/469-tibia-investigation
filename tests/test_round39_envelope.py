from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from round39_experiment import brute, describe, is_code, paths


class NumericEnvelopeTests(unittest.TestCase):
    def test_zero_and_bounds_are_not_silently_normalized(self):
        for raw in ['0','00','0345','764','999','-1',' 1','1.','1x']:
            self.assertFalse(is_code(raw),raw)
        for raw in ['1','10','345','763']:
            self.assertTrue(is_code(raw),raw)

    def test_ambiguous_splits_match_all_cuts(self):
        for raw in ['111','345','763','764','100','1010','90871','000','3478']:
            self.assertEqual(paths(raw),brute(raw))
        self.assertEqual(paths('111'),4)
        self.assertEqual(paths('100'),1)
        self.assertEqual(paths('000'),0)
        with self.assertRaises(ValueError):paths('')

    def test_group_boundaries_cannot_be_erased_to_repair_zero(self):
        self.assertFalse(describe(['1','0'])['split_compatible'])
        self.assertTrue(describe(['10'])['split_compatible'])
        self.assertTrue(describe(['345'])['whole_group_compatible'])
        self.assertGreater(int(describe(['345'])['complete_numeric_decompositions']),1)


if __name__=='__main__':
    unittest.main()
