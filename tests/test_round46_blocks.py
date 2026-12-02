import json
import random
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round44_radix_substitution import decode_number,encode_word
from round45_experiment import fit as prior_fit
from round45_solver import Model,score_key
from round46_experiment import decode_blocks,split_at,inside_word_cuts,fit


class Round46Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model=Model(word_scores={'A':-2.,'AB':-1.5,'CD':-1.5,'ABCD':-1.,'B':-3.},table=np.full(26**4,-5.))

    def test_convert_separately_and_reverse_per_block(self):
        self.assertEqual(decode_blocks(['27','28'],'canonical26',False,'avar'),[(1,1,1,2)])
        self.assertEqual(decode_blocks(['27','28'],'canonical26',True,'avar'),[(1,1,2,1)])
        self.assertNotEqual(decode_blocks(['27','28'],'canonical26',False,'avar')[0],decode_number('2728','canonical26'))

    def test_zero_and_chayenne_separation(self):
        self.assertEqual(decode_blocks(['0','27'],'canonical26',False,'knightmare'),[(0,1,1)])
        self.assertIsNone(decode_blocks(['0','27'],'bijective26',False,'knightmare'))
        self.assertEqual(decode_blocks(['27','28'],'canonical26',False,'chayenne_2009'),[(1,1),(1,2)])

    def test_crossing_word_and_lexical_monotonicity(self):
        key=list(range(26));frames=[(0,1),(2,3)]
        old=score_key(frames,key,self.model,True)
        new=score_key([tuple(sum((list(f) for f in frames),[]))],key,self.model,True)
        self.assertEqual(new['word_frames'],[['ABCD']])
        self.assertEqual(new['quad_score'],old['quad_score'])
        self.assertGreater(new['lexical_score'],old['lexical_score'])
        rng=random.Random(46)
        for _ in range(100):
            frames=[tuple(rng.choices(range(4),k=rng.randrange(1,7))) for _ in range(3)]
            if sum(map(len,frames))<4:continue
            old=score_key(frames,key,self.model,True)
            new=score_key([tuple(x for f in frames for x in f)],key,self.model,True)
            self.assertGreaterEqual(new['objective']+1e-12,old['objective'])

    def test_cut_accounting(self):
        self.assertEqual(split_at('ABCDEFG',[2,3,2]),['AB','CDE','FG'])
        self.assertEqual(inside_word_cuts(['ABC','DEFG'],[2,3,2]),[2,5])
        with self.assertRaises(ValueError):split_at('ABC',[1,1])

    def test_combined_pool_is_reproducible_and_serializable(self):
        p={'bank_seeds':[1,2],'search':{'restarts':2,'steps':50,'elites':2,'passes':1,'max_temp':12.,'weight':1.,'unknown':-16.}}
        groups=[encode_word(w,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','bijective26') for w in ['AB','CD']]
        old=prior_fit(groups,'bijective26',False,'avar',self.model,p)
        result=fit(groups,'bijective26',False,'avar',self.model,p,old)
        again=fit(groups,'bijective26',False,'avar',self.model,p,old)
        self.assertEqual(result,again);json.dumps(result)
        self.assertGreaterEqual(result['candidates'][0]['objective']+1e-12,result['best_prior_rescored'])
        self.assertTrue(any('rescored_R45_candidate' in c['origins'] for c in result['candidates']))


if __name__=='__main__':unittest.main()
