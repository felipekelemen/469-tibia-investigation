from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from round41_experiment import independent_boundaries
from round42_matcher import compatible, relaxed_possible


class BidirectionalMatcherTests(unittest.TestCase):
    def test_empty_and_single_symbol(self):
        for plain, cipher in [('', ''), ('', '0'), ('A', ''), ('A', '0123'),
                              ('AA', '012012'), ('AA', '01201')]:
            self.assertEqual(compatible(plain, cipher)['status'] == 'SAT',
                             independent_boundaries(plain, cipher))

    def test_nonprefix_colliding_and_long_images(self):
        for plain, cipher in [('ABBA', '001010'), ('ABAA', '0000'),
                              ('AAA', '123451234512345')]:
            result = compatible(plain, cipher)
            self.assertEqual(result['status'], 'SAT')
            self.assertEqual(''.join(result['witness'][c] for c in plain), cipher)

    def test_relaxation_retains_interior_assigned_occurrences(self):
        self.assertTrue(relaxed_possible('ABA', '0010', {'B': '01'}))
        self.assertFalse(relaxed_possible('ABA', '0000', {'B': '01'}))
        # Unknown A occurrences are independent only inside the relaxation.
        self.assertTrue(relaxed_possible('ABA', '0100', {'B': '1'}))
        self.assertFalse(relaxed_possible('ABA', '10', {'B': '1'}))

    def test_unknown_is_never_unsat(self):
        result = compatible('ABA', '010', max_nodes=1)
        self.assertEqual(result['status'], 'UNKNOWN')
        self.assertFalse(result['search_exhausted'])
        self.assertIsNone(result['witness'])

    def test_exact_repeated_letter_obligations(self):
        for plain in ['AAB', 'BAA', 'ABBA', 'ABABA', 'ABCBA']:
            for cipher in ['00', '010', '0110', '010010', '012210', '0000100']:
                self.assertEqual(compatible(plain, cipher)['status'] == 'SAT',
                                 independent_boundaries(plain, cipher))


if __name__ == '__main__':
    unittest.main()
