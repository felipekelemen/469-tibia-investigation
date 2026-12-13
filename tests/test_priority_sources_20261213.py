import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from audit_priority_sources_20261213 import audit, compare, representation
from extract_priority_sources_20261213 import extract


class PrioritySourceAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.literal = json.loads((ROOT / 'data/priority_audit_20261213/inputs.json').read_text())['canonical_avar']

    def test_canonical_punctuation_and_4378_are_not_normalized_away(self):
        rep = representation(self.literal)
        self.assertEqual(rep['group_count'], 20)
        self.assertEqual(rep['groups'][14], '4378')
        self.assertEqual(rep['punctuation'], ['!', ',', '!', '!'])
        self.assertFalse(compare(self.literal, self.literal.replace('4378', '3478'))['digits_equal'])

    def test_editorial_split_cannot_pass_as_same_grouping(self):
        other = self.literal.replace('46781!', '467 81').replace('!', '').replace(',', '')
        result = compare(self.literal, other)
        self.assertTrue(result['digits_equal'])
        self.assertFalse(result['groups_equal'])
        self.assertFalse(result['punctuation_equal'])
        self.assertEqual(result['added_boundaries_if_same_digits'], [8])
        self.assertEqual(result['group_count'], 21)

    def test_website_variant_is_one_replacement_not_a_gloss(self):
        variant = self.literal.replace('63378129', '62792068657272657261')
        result = compare(self.literal, variant)
        self.assertFalse(result['digits_equal'])
        self.assertEqual(result['changed_groups_1based'], [
            {'position': 11, 'canonical': '63378129', 'variant': '62792068657272657261'}])
        self.assertTrue(result['literal_4378_preserved'])

    def test_extraction_keeps_comment_separate_from_rendered_transcript(self):
        body = ('<!DOCTYPE html><html><script>' + self.literal + '</script><body><!-- '
                + self.literal + ' --><p>' + self.literal + '</p></body></html>').encode()
        poems = extract(body)['poems']
        self.assertEqual(len(poems), 2)
        self.assertEqual({p['location'] for p in poems}, {'rendered_text', 'html_comment'})
        self.assertTrue(all(p['literal'] == self.literal for p in poems))

    def test_redirects_do_not_create_false_earlier_attestations(self):
        records = {r['id']: r for r in json.loads((ROOT / 'data/priority_audit_20261213/source_excerpts.json').read_text())}
        self.assertEqual(records['avar_2008']['actual_capture_timestamp'], '20071231100249')
        self.assertEqual(records['avar_2009']['actual_capture_timestamp'], '20090310231715')
        self.assertEqual(records['avar_transcript_2013']['poems'], [])

    def test_unavailable_article_is_not_a_failed_construction(self):
        result = audit()
        self.assertEqual(result['avar']['earliest_recovered_exact_poem_capture'], '20190822022229')
        self.assertFalse(result['avar']['rule_test_opened'])
        hg = result['hellgate']
        self.assertEqual(hg['rearrangements_refuted_this_audit'], 0)
        self.assertEqual(hg['verified_rearrangements_this_audit'], 0)
        self.assertEqual(hg['kharos_complete_string_matches_in_frozen_70'], [])
        self.assertTrue(all(c['missing_fields'] for c in hg['article_cases']))


if __name__ == '__main__':
    unittest.main()
