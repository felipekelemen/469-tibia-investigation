from itertools import combinations
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_reddit_circle import all_cuts, compatible, digit_sum, digital_root, global_choice_possible, letter_roots

PAIRS = {str(n): list(pair) for n, pair in enumerate(["", "BC", "DE", "FG", "HI", "KL", "MN", "OP", "QR", "ST"]) if n}


class CircleAuditTests(unittest.TestCase):
    def test_digital_root_zero_leading_zeros_and_known_steps(self):
        self.assertEqual(digit_sum("1180"), 10)
        self.assertEqual([digital_root(s) for s in ("0", "000", "009", "1180", "85726118", "6876")], [0, 0, 9, 1, 2, 9])

    def test_roots_preserve_sum_residue_under_every_short_partition(self):
        for raw in ("486486", "100203", "987654"):
            for k in range(1, len(raw)+1):
                seq, _, count, _ = all_cuts(raw, k)
                self.assertEqual(count, len(list(combinations(range(1, len(raw)), k-1))))
                self.assertTrue(all(sum(s) % 9 == digit_sum(raw) % 9 for s in seq))

    def test_kill_is_valid_in_model_but_not_for_claimed_ciphertext(self):
        inverse = letter_roots(PAIRS); target = tuple(inverse[c] for c in "KILL")
        self.assertTrue(compatible([5, 4, 5, 5], "KILL", PAIRS))
        self.assertIn(target, all_cuts("5455", 4)[0])
        self.assertNotEqual(sum(target) % 9, digit_sum("486486") % 9)
        self.assertNotIn(tuple(sorted(target)), all_cuts("486486", 4)[1])

    def test_north_requires_swap_at_the_posted_cuts(self):
        self.assertTrue(compatible([6, 8, 7, 9, 4], "NROTH", PAIRS))
        self.assertFalse(compatible([6, 8, 7, 9, 4], "NORTH", PAIRS))
        self.assertTrue(compatible([6, 7, 8, 9, 4], "NORTH", PAIRS))

    def test_global_choice_and_per_occurrence_choice_are_different(self):
        inverse = letter_roots(PAIRS)
        self.assertFalse(global_choice_possible("CHING", inverse))
        self.assertFalse(global_choice_possible("PROBLEM", inverse))
        self.assertTrue(global_choice_possible("NORTH", inverse))

    def test_zero_deletion_is_explicit_and_only_one_zero_group(self):
        ordered, _, examined, eligible = all_cuts("102", 3, True)
        self.assertEqual((examined, eligible), (1, 1))
        self.assertEqual(list(ordered), [(1, 2)])
        self.assertFalse(all_cuts("1002", 4, True)[0])
        self.assertFalse(all_cuts("102", 3, False)[0])

    def test_mapped_alphabet_has_no_j_or_z_and_zero_has_no_letter(self):
        inverse = letter_roots(PAIRS)
        self.assertNotIn("J", inverse); self.assertNotIn("Z", inverse)
        self.assertFalse(compatible([0], "A", PAIRS))


if __name__ == "__main__":
    unittest.main()
