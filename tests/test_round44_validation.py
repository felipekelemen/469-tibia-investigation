from collections import Counter
import itertools
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from round28_radix import values
from round44_certificates import independent
from round44_experiment import null_sample
from round44_radix_substitution import decode_number


class Round44ValidationTests(unittest.TestCase):
    def test_separate_verifier_matches_injection_oracle(self):
        rng = random.Random(4440)
        universe = ["".join(w) for n in (1,2,3) for w in itertools.product("ABC",repeat=n)]
        for _ in range(200):
            lexicon = set(rng.sample(universe, rng.randrange(1,20)))
            cipher = [tuple(rng.choices(range(3),k=rng.randrange(1,4))) for _ in range(rng.randrange(1,5))]
            symbols = sorted({s for w in cipher for s in w})
            expected = False
            for perm in itertools.permutations("ABC",len(symbols)):
                key = dict(zip(symbols,perm))
                if all("".join(key[s] for s in w) in lexicon for w in cipher):
                    expected = True; break
            self.assertEqual(independent(cipher,lexicon)["status"], "sat" if expected else "unsat")

    def test_separate_verifier_preserves_limit(self):
        result = independent([(0,1),(1,2)], {"AB","BC","CA"},limit=1)
        self.assertEqual(result["status"],"limited")

    def test_matched_controls(self):
        rng = random.Random(4441)
        original = ["29639","677","677","80322429","0"]
        for family in ("within_group_digit_shuffle","uniform_digits"):
            for _ in range(100):
                sample = null_sample(original,family,rng)
                self.assertEqual(list(map(len,sample)),list(map(len,original)))
                self.assertEqual(sample[1],sample[2])
                self.assertEqual(sample[-1],"0")
                self.assertTrue(all(w[0]!="0" for w in sample[:-1]))
                if family == "within_group_digit_shuffle":
                    self.assertEqual([Counter(w) for w in original],[Counter(w) for w in sample])

    def test_independent_legacy_radix_agreement(self):
        for n in list(range(2000))+[26**20-1,26**21+25]:
            for codec in ("canonical26","bijective26"):
                old = values(str(n),codec)
                self.assertEqual(decode_number(str(n),codec),old)
                self.assertEqual(decode_number(str(n),codec,True),None if old is None else old[::-1])


if __name__ == "__main__": unittest.main()
