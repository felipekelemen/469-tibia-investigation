"""Small unit tests. No reserved-world outcomes are used as fixtures."""
from itertools import combinations
import unittest

from scripts import cycle_v6 as v


class RepeatTests(unittest.TestCase):
    left = "123456"
    block = "398472615"
    right = "609832"

    def setUp(self):
        self.ref = self.left + self.block + self.right
        self.double = self.left + self.block * 2 + self.right

    def test_locate_blind_to_interior(self):
        for gap in [self.block, self.block * 2, "", "076"]:
            hits = v.locate(self.ref, self.left + gap + self.right)
            self.assertEqual([(a, b, d) for a, b, c, d, k in hits], [(0, 6, self.block)])

    def test_anchor_ambiguity_including_overlap(self):
        self.assertEqual(v.locate(self.ref, self.double + self.left), [])
        self.assertEqual(v.anchors("1111111")["111111"], -1)
        self.assertEqual(v.locate(self.ref, self.right + self.left), [])

    def test_repeated_alignment_and_veto(self):
        g = {"A": {1: self.ref, 2: self.double, 3: self.double}}
        rows = v.select(g, set())
        self.assertEqual(len(rows["A"]), 1)
        self.assertEqual(v.score(g, rows)["macro"], 1)
        blocked = v.veto({i: self.block for i in v.DISCOVERY})
        self.assertEqual(v.select(g, blocked), {})
        self.assertIn(self.block[4:] + self.block[:4], blocked)
        self.assertEqual(v.select(g | {"B": g["A"]}, set()), {})
        self.assertEqual(v.canonical("123456789"), v.canonical("234567891"))

    def test_strict(self):
        for gap, label in [(self.block, "single"), ("", "deletion"),
                           (self.block*3, "higher"), (self.block*2, "double"),
                           (self.block*2+"9", "other")]:
            self.assertEqual(v.classify(self.block, gap), label)

    def test_nonoverlapping_replacements(self):
        sites = {"x": [(1, 0, 2, x, x + 18, self.block) for x in (6, 7, 15)]}
        self.assertEqual([row[-1] for row in v.replacements(sites)], [15, 24])

    def test_distinct_nulls_required(self):
        g = {"A": {1: self.ref, 2: self.double}}
        rows = v.select(g, set())
        scores = v.null_scores(g, {}, set(), rows, v.replacements(rows), "local", 1)
        self.assertLess(len(scores), 99)

    def test_unweighted_families(self):
        groups = {"a": {1: self.block*2}, "b": {2: self.block}}
        rows = {"a": [(0, 0, 1, 0, 18, self.block)]*10,
                "b": [(0, 0, 2, 0, 9, self.block)]}
        self.assertEqual(v.score(groups, rows)["macro"], .5)

    def test_input_separation(self):
        b, d, r = v.inputs()
        self.assertEqual(sum(len(g)>1 for g in r.values()), 4)
        pools = v.positions(d, v.veto(b))
        for pool in pools.values():
            loc = [(s[2], s[3]) for s in pool]
            self.assertFalse(set(loc[::2]).intersection(loc[1::2]))


class MatchTests(unittest.TestCase):
    def test_maximal_matches_against_brute_force(self):
        texts = {1:"77777121", 2:"77771121", 3:"7112177777"}
        expected = set()
        for i, j in combinations(texts, 2):
            s, t = texts[i], texts[j]
            for x in range(len(s)):
                for y in range(len(t)):
                    if x and y and s[x-1] == t[y-1]:
                        continue
                    k = 0
                    while x+k < len(s) and y+k < len(t) and s[x+k] == t[y+k]:
                        k += 1
                    if k >= 3:
                        expected.add((i, x, j, y, k))
        self.assertCountEqual(v.matches(texts, 3), expected)

    def test_terminal_conflict_and_end(self):
        s = "765432109876543"
        hits = v.witnesses(s, {1: s, 2: s + "123456"})
        self.assertTrue(v.flag(hits))
        self.assertEqual(hits[1], [2, 3, len(s), "123456"])
        self.assertFalse(v.flag(hits + [[3, 2, 12, "2"]]))
        self.assertFalse(v.flag(hits[:1]))

    def test_join(self):
        table = v.catalogue({0: "000000123456", 1:"876543111111", 2:"123456876543"})
        self.assertEqual(table["joins"], [[0, 1, 2, 6, 6, 6]])
