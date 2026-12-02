import itertools
import json
import random
import sys
import unittest
from unittest.mock import patch
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round45_solver import Model,prepare_inputs,score_key,solve
from round45_experiment import controls


class Round45Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vocab={'A':-1.,'AB':-1.2,'BC':-1.2,'CA':-1.5,'ABC':-.4,'B':-1.4}
        cls.model=Model(word_scores=cls.vocab,table=np.linspace(-10,-3,26**4))

    def test_segmentation_exhaustive_cut_oracle(self):
        for n in range(1,7):
            for chars in itertools.product('ABC',repeat=n):
                text=''.join(chars);best=-float('inf')
                for mask in range(1<<(n-1)):
                    cuts=[0]+[i+1 for i in range(n-1) if mask>>i&1]+[n]
                    parts=[text[a:b] for a,b in zip(cuts,cuts[1:])]
                    if all(p in self.vocab or len(p)==1 for p in parts):
                        value=sum(max(self.vocab.get(p,-float('inf')),-5. if len(p)==1 else -float('inf')) for p in parts)
                        best=max(best,value)
                result=self.model.segment(text,unknown=-5.)
                self.assertAlmostEqual(result['score'],best)
                self.assertEqual(''.join(t['text'] for t in result['tokens']),text)

    def test_unknown_is_not_silently_dropped(self):
        result=self.model.segment('ABZ',unknown=-5.)
        self.assertEqual(result['unknown_letters'],1)
        self.assertEqual(result['tokens'][-1],{'text':'Z','in_lexicon':False})

    def test_real_sequence_boundaries(self):
        frames=[[0,1,2,3],[4,5,6,7]]
        self.assertEqual(prepare_inputs(frames,False)[2].tolist(),[0,4])
        self.assertEqual(prepare_inputs(frames,True)[2].tolist(),[0,1,2,3,4])

    def test_permutation_and_native_score_crosscheck(self):
        frames=[[0,1,2,0,1],[2,0,1,2]]
        a=solve(frames,self.model,47,False,restarts=2,steps=100,elites=2,passes=2,unknown=-5.)
        b=solve(frames,self.model,47,False,restarts=2,steps=100,elites=2,passes=2,unknown=-5.)
        self.assertEqual(a,b)
        for row in a:
            self.assertEqual(set(row['key']),set('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
            key=[ord(c)-65 for c in row['key']]
            checked=score_key(frames,key,self.model,False,unknown=-5.)
            self.assertAlmostEqual(row['objective'],checked['objective'])

    def test_inputs_reject_nonpermutations_and_invalid_symbols(self):
        with self.assertRaises(ValueError):prepare_inputs([[26,0,1,2]],True)
        with self.assertRaises(ValueError):prepare_inputs([[0,1,2]],True)
        with self.assertRaises(ValueError):score_key([[0,1,2,3]],[0]*26,self.model,True)

    def test_control_counts_serialize_numpy_statistics(self):
        p={'sources':['avar_tar_poem'],'nulls':{'seed':45,'per_family':1,'families':['uniform_digits']}}
        targets={'rows':[{'source':'avar_tar_poem','statistic':np.float64(-6.)}]}
        with patch('round45_experiment.scan',return_value={'statistic':np.float64(-5.)}), patch('builtins.print'):
            result=controls(p,None,targets)
        self.assertEqual(json.loads(json.dumps(result))['summaries'][0]['null_at_least_real'],1)


if __name__=='__main__':unittest.main()
