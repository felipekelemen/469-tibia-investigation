import sys
from pathlib import Path
import unittest
from decimal import Decimal

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from audit_calculator_source import CoverageIndex, calculator_values, significant, source_strings


class CalculatorAuditTests(unittest.TestCase):
    def test_coverage_merges_overlaps_and_respects_book_edges(self):
        index = CoverageIndex(['12345', '67'], [2, 3])
        self.assertEqual(index.covered(['123', '345'], 3), 5)
        self.assertEqual(index.covered(['56'], 2), 0)
        self.assertEqual(index.covered(['12', '12'], 2), 2)

    def test_relabelling_inverse_is_equivalent_to_forward_corpus_change(self):
        texts = ['1223456678', '90123456']
        sources = ['2345', '6678']
        alphabet, perm = '0123456789', '2034567891'
        forward = str.maketrans(alphabet, perm); inverse = str.maketrans(perm, alphabet)
        for n in (2, 3, 4):
            real = CoverageIndex(texts, [n]).covered([s.translate(inverse) for s in sources], n)
            control = CoverageIndex([s.translate(forward) for s in texts], [n]).covered(sources, n)
            self.assertEqual(real, control)

    def test_rounding_known_half_up_and_negative(self):
        self.assertEqual(significant(Decimal('0.0012345'), 4), '1235')
        self.assertEqual(significant(Decimal('-9.118003646724353452756019968477089'), 33),
                         '911800364672435345275601996847709')

    def test_chain_has_known_prefix_and_small_angle_dms_factor(self):
        values = calculator_values(90)
        self.assertTrue(str(values['A']).startswith('0.017455064928217585765'))
        self.assertTrue(str(values['B']).startswith('0.000304648349434350816'))
        self.assertEqual(significant(values['C']/values['B'], 2), '36')
        self.assertEqual(source_strings(values, 33)['D'], '911800364672435345275601996847709')


if __name__ == '__main__':
    unittest.main()
