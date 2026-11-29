from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round40_experiment import B, certificate, coordinate, numpy_group, outcome, scalar_group


class PublishedMechanismTests(unittest.TestCase):
    def test_punctuation_is_not_silently_repaired(self):
        self.assertEqual(outcome(numpy_group,'345!','original'),{'ok':False,'exception':'ValueError'})
        self.assertEqual(numpy_group('345!','comment'),'AAAA')

    def test_digit_unit_vectors_identify_matrix_orientation(self):
        for i,token in enumerate(['1000','0100','0010','0001']):
            expected=''.join(chr(n+65) for n in B[i])
            self.assertEqual(numpy_group(token,'original'),expected)
            self.assertEqual(scalar_group(token,'original'),expected)

    def test_truncation_and_modulo_collisions_are_preserved(self):
        self.assertEqual(numpy_group('46781','original'),numpy_group('46789','original'))
        self.assertEqual(numpy_group('3478','comment'),numpy_group('3606','comment'))
        self.assertEqual(len(numpy_group('46781','original')),4)

    def test_large_word_reports_native_integer_overflow(self):
        for impl in [numpy_group,scalar_group]:
            self.assertEqual(outcome(impl,'114514519485611451908304576512282177','comment'),
                             {'ok':False,'exception':'OverflowError'})

    def test_inverse_certificate_distinguishes_integer_and_modular(self):
        self.assertTrue(certificate([[1,1],[0,1]],[[1,-1],[0,1]])['AB']['integer_inverse'])
        modular=certificate([[1,0],[0,1]],[[4,0],[0,4]])['AB']
        self.assertEqual(modular['residual_gcd'],3)
        self.assertFalse(modular['no_modulus_ge2_can_make_this_identity'])
        impossible=certificate([[1,0],[0,1]],[[2,0],[0,1]])['AB']
        self.assertEqual(impossible['residual_gcd'],1)

    def test_coordinate_boundaries_do_not_wrap(self):
        self.assertEqual(coordinate('34',1),'D')
        self.assertEqual(coordinate('34',1,True),'H')
        for base in [0,1]:
            for swap in [False,True]:
                with self.assertRaises(ValueError):coordinate('78',base,swap)


if __name__=='__main__':unittest.main()
