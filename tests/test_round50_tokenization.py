import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from round50_tokenization import (Token, copy_masks, descriptive, dictionary,
                                  layouts, null_strings, predictive_score,
                                  regression, segment, shuffle_tokens)


class TokenizationDiagnostics(unittest.TestCase):
    def test_all_segmenters_preserve_every_digit_including_zeros_and_tails(self):
        text = "001239011234567"
        cmap = {f"{i:02d}": str(i % 14) for i in range(100) if i != 39}
        families = [f"fixed{w}_{m}" for w in range(2, 7) for m in ("literal", "integer")]
        families += ["imported_codes", "imported_labels", "greedy", "frequency_dp", "repetition"]
        for f in families:
            rows = segment(text, f, dictionary([text]*3, f), [1, 2, 2, 2, 2, 2, 2, 2], cmap)
            self.assertEqual("".join(t.surface for t in rows), text, f)
            self.assertEqual([(t.start, t.end) for t in rows][0][0], 0)
            self.assertEqual(rows[-1].end, len(text))

    def test_integer_labels_do_not_delete_zeros_or_merge_partial_tail(self):
        result = segment("00010", "fixed2_integer", {}, [], {})
        self.assertEqual([t.label for t in result], ["C:0", "C:1", "T:0"])
        self.assertEqual("".join(t.surface for t in result), "00010")

    def test_imported_missing_map_value_is_explicit(self):
        row = segment("039", "imported_labels", {}, [1, 2], {"00": "STAR"})
        self.assertEqual([t.label for t in row], ["STAR", "UNKNOWN:39"])

    def test_token_shuffle_cannot_change_rank_distribution_or_book_membership(self):
        frames = [[Token(c, c, i, i+1) for i, c in enumerate(s)] for s in ("000123", "001244", "112233")]
        original = descriptive(frames)
        for seed in range(10):
            shuffled = descriptive(shuffle_tokens(frames, seed))
            self.assertEqual(shuffled["rank_frequency"], original["rank_frequency"])
            self.assertEqual(shuffled["types_in_at_least_books"], original["types_in_at_least_books"])

    def test_copy_mask_counts_other_books_not_repetition_within_one_book(self):
        self.assertEqual(copy_masks(["12121212", "9999"], 4)[0], [False]*8)
        self.assertEqual(copy_masks(["12121", "121"], 3), [[True]*5, [True]*3])
        self.assertEqual(copy_masks(["9123458", "12345"], 5)[0], [False]+[True]*5+[False])

    def test_learned_boundary_dictionary_excludes_held_book(self):
        strings = ["123456", "123456", "999999"]
        whole, folds = layouts(strings, "frequency_dp", [[]]*3, {})
        self.assertEqual(len(whole[0]), 1)
        self.assertEqual(len(folds[0][0]), 6)
        self.assertEqual(len(folds[0][1]), 6)

    def test_repetition_uses_absolute_offset_and_two_training_owners(self):
        fit = dictionary(["1234567", "1234568"], "repetition")
        self.assertEqual([t.surface for t in segment("1234569", "repetition", fit, [], {})], ["123456", "9"])
        self.assertEqual([t.surface for t in segment("9123456", "repetition", fit, [], {})], ["9123456"])

    def test_lobo_does_not_train_on_test_transitions_or_cross_book_edges(self):
        frames = [[Token(c, c, i, i+1) for i, c in enumerate(s)] for s in ("12", "11")]
        result = predictive_score(frames, [[False]*2]*2)
        # Hold out 12: train on 11 only. Hold out 11: train on 12 only.
        pu0 = .5/3; pb0 = (10*pu0)/11
        pu1 = 1.5/3.5; pb1 = (10*pu1)/11
        self.assertEqual(result["all"]["transitions"], 2)
        self.assertAlmostEqual(result["all"]["bigram_nats_per_token"], -(math.log(pb0)+math.log(pb1))/2)
        self.assertEqual(result["all"], result["copy_adjusted"])

    def test_all_copied_transitions_produce_abstention_not_zero_surprise(self):
        frames = [[Token("a", "123456", 0, 6), Token("b", "789012", 6, 12)]]*2
        result = predictive_score(frames, copy_masks(["123456789012"]*2))
        self.assertEqual(result["copy_adjusted"]["transitions"], 0)
        self.assertIsNone(result["copy_adjusted"]["order_gain_nats_per_token"])

    def test_control_lengths_marginals_and_seed_are_preserved(self):
        strings = ["0001223456789", "111222000"]
        for name in ("shuffle_digits", "iid_digits", "copied_numeric"):
            result = null_strings(strings, name, 3)
            self.assertEqual(list(map(len, result)), list(map(len, strings)))
            self.assertEqual(result, null_strings(strings, name, 3))
        self.assertEqual([sorted(s) for s in null_strings(strings, "shuffle_digits", 3)], [sorted(s) for s in strings])

    def test_constant_rank_counts_do_not_get_a_fabricated_perfect_fit(self):
        self.assertIsNone(regression([0, 1, 2], [1, 1, 1])["r_squared"])


if __name__ == "__main__":
    unittest.main()
