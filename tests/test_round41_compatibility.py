from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round41_experiment import compatible, corpus_matches, encode, independent_boundaries, normalize


class ClaimCompatibilityTests(unittest.TestCase):
    def test_repeated_letters_require_equal_images(self):
        self.assertEqual(compatible('AA','12')['status'],'UNSAT')
        answer=compatible('ABAB','012012')
        self.assertEqual(answer['status'],'SAT')
        self.assertEqual(encode('ABAB',answer['witness']),'012012')

    def test_nonprefix_images_and_collisions_are_allowed(self):
        self.assertEqual(compatible('AB','00')['status'],'SAT')
        self.assertEqual(compatible('ABBA','001010')['status'],'SAT')
        # A=0,B=01: no arbitrary width cap or prefix-code restriction.
        self.assertEqual(compatible('AA','1234512345')['status'],'SAT')

    def test_limit_is_unknown_not_unsatisfiable(self):
        result=compatible('AB','0123',max_nodes=1)
        self.assertEqual(result['status'],'UNKNOWN')
        self.assertFalse(result['search_exhausted'])

    def test_independent_all_cuts_and_empty_boundaries(self):
        for plain in ['', 'A','AA','ABA','ABC','ABBA']:
            for cipher in ['', '0','00','01','010','001010','001011']:
                self.assertEqual(compatible(plain,cipher)['status']=='SAT',independent_boundaries(plain,cipher))

    def test_normalization_and_matching_do_not_repair_digits(self):
        self.assertEqual(normalize({'numeric_raw':'01 2\n0','alleged_english':'A, B!'}),('0120','AB'))
        with self.assertRaises(ValueError):normalize({'numeric_raw':'012x','alleged_english':'AB'})
        self.assertEqual(corpus_matches('010',[{'id':'a','digits':'01010'}]),[{'book_id':'a','offsets':[0,2],'entire_book_equal':False}])


if __name__=='__main__':unittest.main()
