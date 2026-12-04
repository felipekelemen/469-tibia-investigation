import itertools
import json
import random
import string
import sys
import unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round44_radix_substitution import PatternBank
from round48_spaceboard import cells,PREFIXES,parse_cells,split_words
from round49_terminal import split_terminal,encode,scan,transfer


class TerminalTests(unittest.TestCase):
    def test_exactly_one_terminal_space_is_preserved(self):
        s=split_terminal([['3','4','0']],'0')
        self.assertEqual(s['symbol_frames'],[[[0,1]]]);self.assertEqual(s['terminal_spaces'],[True])
        c={'prefixes':['1','2'],'space_cell':'0','space_observed':True,'observed_cell_mapping':{'3':'A','4':'B'}}
        self.assertEqual(transfer(['340'],c)['wire_text_frames'],['AB '])
        for frame in [['0'],['0','3'],['3','0','0'],['3','0','0','4']]:
            self.assertNotEqual(split_terminal([frame],'0')['status'],'valid')

    def test_strict_family_is_contained(self):
        rng=random.Random(4901)
        for _ in range(400):
            p=rng.choice(PREFIXES);space=rng.choice(cells(p))
            parsed=parse_cells([''.join(rng.choices(string.digits,k=rng.randint(1,40)))],p)
            strict=split_words(parsed,space);new=split_terminal(parsed,space)
            if strict['status']=='valid':
                self.assertEqual(new['status'],'valid')
                self.assertEqual(new['symbol_frames'],strict['symbol_frames'])
                self.assertEqual(new['terminal_spaces'],[False])

    def test_all_terminal_layouts_roundtrip(self):
        rng=random.Random(4902);wf=[['THE','KING'],['IS','HERE'],['COME','IN']]
        for p in PREFIXES:
            key=dict(zip(string.ascii_uppercase+' ',rng.sample(cells(p),27)))
            inv={v:k for k,v in key.items()}
            for flags in itertools.product([False,True],repeat=3):
                raw=encode(wf,key,p,flags);parsed=parse_cells(raw,p);s=split_terminal(parsed,key[' '])
                self.assertEqual(s['status'],'valid');self.assertEqual(s['terminal_spaces'],list(flags))
                self.assertEqual([''.join(inv[c] for c in f) for f in parsed],
                    [' '.join(f)+(' ' if end else '') for f,end in zip(wf,flags)])

    def test_shared_alphabet_can_contradict_individually_valid_words(self):
        p={'search_limits':{'max_nodes':100000,'max_solutions':1000}}
        bank=PatternBank(['A'])
        single,_=scan('single',['30'],bank,lambda w:-1.,p)
        self.assertIsNotNone(single['selected'])
        # At fixed prefixes1,2 and space0, both one-letter words would need A,
        # violating injectivity for distinct cells3,4.
        joint,_=scan('joint',['30','40'],bank,lambda w:-1.,p)
        fit=next(f for f in joint['configurations'] if f['prefixes']==['1','2'] and '0' in f['space_choices'])
        self.assertEqual(fit['status'],'unsat');self.assertTrue(fit['complete'])
        self.assertEqual(joint['structural_choices'],1260);json.dumps(joint)

    def test_unknown_roles_are_masked(self):
        c={'prefixes':['1','2'],'space_cell':'0','space_observed':True,'observed_cell_mapping':{'3':'A'}}
        self.assertEqual(transfer(['340'],c)['wire_text_frames'],['A? '])
        c['space_observed']=False;self.assertIsNone(transfer(['340'],c)['wire_text_frames'])

    def test_terminal_contract(self):
        key=dict(zip(string.ascii_uppercase+' ',cells(('1','2'))[:27]))
        with self.assertRaises(ValueError):encode([['A']],key,('1','2'),[])
        with self.assertRaises(ValueError):encode([['A']],key,('1','2'),[1])
        self.assertEqual(split_terminal(None,'0')['status'],'dangling_prefix')

    def test_terminal_preserving_null_preserves_repeated_groups(self):
        from round49_experiment import fixed_last_shuffle
        rng=random.Random(4903);groups=['1230','2345','1230','0']
        for _ in range(100):
            got=fixed_last_shuffle(groups,[2],rng)
            self.assertEqual(got[0],got[2]);self.assertEqual(got[0][-1],'0');self.assertEqual(got[3],'0')
            for before,after in zip(groups,got):
                self.assertEqual(Counter(before),Counter(after))
                if len(after)>1:self.assertNotEqual(after[0],'0')

    def test_independent_terminal_rules(self):
        from round49_certificates import independent_words
        rng=random.Random(4904)
        for _ in range(400):
            p=rng.choice(PREFIXES);space=rng.choice(cells(p))
            parsed=parse_cells([''.join(rng.choices(string.digits,k=rng.randint(1,30))) for _ in range(3)],p)
            production=split_terminal(parsed,space);status,words=independent_words(parsed,space)
            self.assertEqual(production['status'],status)
            if status=='valid':
                rendered=[tuple(production['observed_cells'][x] for x in w) for f in production['symbol_frames'] for w in f]
                self.assertEqual(rendered,words)


if __name__=='__main__':unittest.main()
