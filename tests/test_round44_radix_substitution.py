import itertools
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from round44_radix_substitution import CONFIGS, PatternBank, attack, decode_number, encode_word, pattern, solve


class Round44Tests(unittest.TestCase):
    def test_radix_roundtrip(self):
        rng = random.Random(4401)
        key = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"); rng.shuffle(key)
        for codec, reverse in CONFIGS:
            for _ in range(100):
                word = "".join(rng.choices(key, k=rng.randrange(1, 15)))
                try:
                    raw = encode_word(word, key, codec, reverse)
                except ValueError:
                    self.assertEqual(codec, "canonical26")
                    self.assertEqual(word[-1 if reverse else 0], key[0])
                    continue
                self.assertEqual("".join(key[x] for x in decode_number(raw, codec, reverse)), word)

    def test_zero_and_leading_zero(self):
        self.assertEqual(decode_number("0000", "canonical26"), (0,))
        self.assertIsNone(decode_number("0", "bijective26"))
        self.assertEqual(decode_number("003478", "canonical26"), decode_number("3478", "canonical26"))
        with self.assertRaises(ValueError):
            encode_word("AB", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "canonical26")

    def test_inverse_conflict_and_repeated_words(self):
        bank = PatternBank(["AA", "AB", "BA"])
        self.assertEqual(solve([(0, 0), (1, 1)], bank)["status"], "unsat")
        result = solve([(0, 1), (0, 1)], bank)
        self.assertTrue(result["complete"])
        self.assertEqual({tuple(s["words"]) for s in result["solutions"]}, {("AB", "AB"), ("BA", "BA")})

    def test_pattern(self):
        self.assertEqual(pattern("BANANA"), (0, 1, 2, 1, 2, 1))

    def test_limits_are_not_unsat(self):
        bank = PatternBank(["AB", "BA", "CD", "DC"])
        a = solve([(0, 1)], bank, max_nodes=1)
        b = solve([(0, 1)], bank, max_solutions=1)
        self.assertEqual(a["status"], "node_limit")
        self.assertEqual(b["status"], "solution_limit")
        self.assertFalse(a["complete"] or b["complete"])

    def test_exhaustive_tiny_oracle(self):
        """Independent enumerate-all-injections oracle, no shared CSP pruning."""
        rng = random.Random(4402)
        universe = ["".join(w) for n in (1, 2, 3) for w in itertools.product("ABC", repeat=n)]
        for _ in range(400):
            lexicon = set(rng.sample(universe, rng.randrange(1, 20)))
            words = [tuple(rng.choices(range(3), k=rng.randrange(1, 4))) for _ in range(rng.randrange(1, 5))]
            symbols = sorted({x for w in words for x in w})
            expected = set()
            for values in itertools.permutations("ABC", len(symbols)):
                key = dict(zip(symbols, values))
                plain = tuple("".join(key[x] for x in w) for w in words)
                if all(w in lexicon for w in plain):
                    expected.add(plain)
            actual = solve(words, PatternBank(lexicon))
            self.assertTrue(actual["complete"])
            self.assertEqual({tuple(s["words"]) for s in actual["solutions"]}, expected)


if __name__ == "__main__":
    unittest.main()
