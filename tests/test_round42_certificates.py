from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from round41_experiment import independent_boundaries
from round42_certificates import enumerate_pairs, table_possible
from round42_qualification import independent_relaxation


class BoundaryCertificateTests(unittest.TestCase):
    def test_table_matches_all_partitions_with_partial_keys(self):
        for plain in ['', 'A', 'AB', 'ABA', 'ABCBA']:
            for cipher in ['', '0', '01', '0100', '012210']:
                for mapping in [{}, {'A':'0'}, {'B':'1'}, {'A':'0','B':'01'}]:
                    self.assertEqual(table_possible(plain, cipher, mapping),
                                     independent_relaxation(plain, cipher, mapping))

    def test_boundary_enumeration_is_exact_for_two_symbol_plaintexts(self):
        for plain in ['AB', 'ABA', 'BAB', 'ABBA', 'BAAB', 'ABAB']:
            for cipher in ['', '0', '01', '0000', '001010', '010010']:
                for side in ['prefix', 'suffix']:
                    proof = enumerate_pairs(plain, cipher, side)
                    self.assertEqual(not proof['proves_unsat'], independent_boundaries(plain, cipher))


if __name__ == '__main__':
    unittest.main()
