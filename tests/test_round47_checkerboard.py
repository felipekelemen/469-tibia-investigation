import random
import json
import string
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round47_checkerboard import PREFIXES, cells, parse, encode, raw_frames, transfer


class CheckerboardTests(unittest.TestCase):
    def test_numpy_score_control_counts_are_json_serializable(self):
        import numpy as np
        from round47_experiment import summarize_nulls
        p={'sources':['x'],'nulls':{'families':['shuffle']}}
        rows=[{'source':'x','family':'shuffle','statistic':np.float64(v)} for v in [1.,2.]]
        result=summarize_nulls(rows,[{'source':'x','statistic':np.float64(2.)}],p)
        self.assertEqual(json.loads(json.dumps(result))[0]['hits'],1)
        self.assertEqual(result[0]['plus_one_upper_tail'],2/3)

    def test_prefix_state_consumes_second_digit_literally(self):
        self.assertEqual(parse(['0010203'],('0','1'))['codes'],[['00','10','2','03']])
        self.assertEqual(parse(['20'],('0','1'))['status'],'dangling_prefix')
        self.assertEqual(parse(['0'],('1','2'))['codes'],[['0']])

    def test_frame_boundary_is_not_silently_joined(self):
        groups=['20','34']
        self.assertEqual(parse(raw_frames('chayenne_2009',groups),('0','1'))['status'],'dangling_prefix')
        self.assertEqual(parse(raw_frames('knightmare_2012',groups),('0','1'))['codes'],[['2','03','4']])

    def test_all_boards_roundtrip_without_losing_zero(self):
        rng=random.Random(47)
        for prefixes in PREFIXES:
            board=cells(prefixes)
            self.assertEqual(len(board),28)
            key=dict(zip(string.ascii_uppercase,rng.sample(board,26)))
            letters=['ABCDEFGHIJKLMNOPQRSTUVWXYZ','THEQUICKBROWNFOX']
            raw=encode(letters,key,prefixes);parsed=parse(raw,prefixes)
            inverse={v:k for k,v in key.items()}
            self.assertEqual([''.join(inverse[c] for c in f) for f in parsed['codes']],letters)
            self.assertEqual([''.join(f) for f in parsed['codes']],raw)

    def test_too_many_cells_cannot_be_26_distinct_letters(self):
        board=cells(('1','2'))
        self.assertEqual(parse([''.join(board)],('1','2'))['status'],'more_than_26_observed_cells')
        self.assertEqual(parse([''.join(board[:26])],('1','2'))['status'],'valid')

    def test_transfer_masks_unobserved_and_rejects_invalid(self):
        self.assertEqual(transfer(['034'],'knightmare_2012',('1','2'),{'0':'A'})['letter_frames'],['A??'])
        self.assertEqual(transfer(['1'],'knightmare_2012',('1','2'),{})['status'],'dangling_prefix')

    def test_bad_inputs_and_noninjective_key(self):
        for frames in [[],[''],['12!'],['１２']]:
            with self.assertRaises(ValueError):parse(frames,('0','1'))
        with self.assertRaises(ValueError):cells(('1','1'))
        with self.assertRaises(ValueError):encode(['A'],dict.fromkeys(string.ascii_uppercase,'0'),('1','2'))


if __name__=='__main__':unittest.main()
