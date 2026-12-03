import itertools
import json
import random
import string
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from round47_checkerboard import cells,PREFIXES,raw_frames
from round48_spaceboard import parse_cells,split_words,encode,render,transfer
from round44_radix_substitution import PatternBank,solve


class SpaceboardTests(unittest.TestCase):
    def test_prefix_and_spaces_are_not_discarded(self):
        parsed=parse_cells(['0010203'],('0','1'))
        self.assertEqual(parsed,[['00','10','2','03']])
        s=split_words(parsed,'2')
        self.assertEqual(s['symbol_frames'],[[[0,2],[1]]])
        self.assertEqual(render(parsed,{'00':'A','10':'B','03':'C'},'2'),['AB C'])

    def test_edge_repeated_and_dangling_rejected(self):
        self.assertEqual(split_words([['1','2']],'1')['status'],'edge_space')
        self.assertEqual(split_words([['1','2']],'2')['status'],'edge_space')
        self.assertEqual(split_words([['1','2','2','1']],'2')['status'],'repeated_space')
        self.assertEqual(split_words(parse_cells(['20'],('0','1')),'2')['status'],'dangling_prefix')

    def test_twenty_seven_observed_cells_include_space(self):
        board=cells(('1','2'));parsed=[board[:13]+board[14:27]+[board[13]]]
        s=split_words(parsed,board[12])
        self.assertEqual(s['status'],'valid');self.assertEqual(len(s['observed_cells']),26)
        self.assertEqual(split_words(parsed,board[-1])['status'],'more_than_26_letter_cells')

    def test_all_boards_roundtrip(self):
        rng=random.Random(48)
        for p in PREFIXES:
            key=dict(zip(string.ascii_uppercase+' ',rng.sample(cells(p),27)))
            words=[['THE','QUICK','BROWN','FOX'],['JUMPS','OVER','THE','LAZY','DOG']]
            raw=encode(words,key,p);parsed=parse_cells(raw,p)
            self.assertEqual(render(parsed,{v:k for k,v in key.items()},key[' ']),[' '.join(f) for f in words])
            self.assertEqual([''.join(f) for f in parsed],raw)
            self.assertEqual(split_words(parsed,key[' '])['status'],'valid')

    def test_frame_state_and_unknown_transfer(self):
        self.assertIsNone(parse_cells(raw_frames('chayenne_2009',['20','34']),('0','1')))
        self.assertEqual(parse_cells(raw_frames('knightmare_2012',['20','34']),('0','1')),[['2','03','4']])
        self.assertEqual(transfer('knightmare_2012',['345'],('1','2'),'4',{'3':'A'},True)['text_frames'],['A ?'])
        self.assertIsNone(transfer('knightmare_2012',['345'],('1','2'),'4',{'3':'A'},False)['text_frames'])

    def test_missing_space_and_injective_lexical_search(self):
        parsed=[['3','4','5','3']];s=split_words(parsed,'0')
        self.assertFalse(s['space_observed']);self.assertEqual(s['symbol_frames'],[[[0,1,2,0]]])
        result=solve(s['symbol_frames'][0],PatternBank(['ABCA','ABBA','ABCD']))
        self.assertEqual([x['words'] for x in result['solutions']],[['ABCA']])
        self.assertTrue(result['complete'])

    def test_tiny_cell_alphabet_oracle(self):
        rng=random.Random(4801)
        universe=[''.join(w) for n in range(1,4) for w in itertools.product('ABC',repeat=n)]
        for _ in range(100):
            lex=set(rng.sample(universe,10));frames=[[rng.choices(['3','4','5'],k=rng.randint(1,3)) for _ in range(rng.randint(1,4))]]
            coded=[]
            for word in frames[0]:
                if coded:coded.append('0')
                coded.extend(word)
            structure=split_words([coded],'0');sw=structure['symbol_frames'][0]
            expected=set();observed=structure['observed_cells']
            for letters in itertools.permutations('ABC',len(observed)):
                key=dict(zip(observed,letters));texts=tuple(''.join(key[c] for c in w) for w in frames[0])
                if all(w in lex for w in texts):expected.add(texts)
            got=solve(sw,PatternBank(lex))
            self.assertTrue(got['complete']);self.assertEqual({tuple(x['words']) for x in got['solutions']},expected)
            json.dumps(got)

    def test_invalid_input(self):
        for frame in [[],[''],['1!'],['１２']]:
            with self.assertRaises(ValueError):parse_cells(frame,('0','1'))
        with self.assertRaises(ValueError):encode([['A']],dict.fromkeys(string.ascii_uppercase+' ','0'),('1','2'))

    def test_full_search_covers_absent_space_without_duplicate_readings(self):
        from round48_experiment import scan
        p={'search_limits':{'max_nodes':100000,'max_solutions':1000}}
        lex=['A','I','AT','IT','TA','TI']
        row,found=scan('knightmare_2012',['23'],PatternBank(lex),lambda words:-1.,p)
        self.assertEqual(found,{(w,) for w in lex})
        self.assertEqual(row['structural_choices'],1260)
        self.assertTrue(row['complete']);self.assertEqual(row['status'],'sat_complete')
        self.assertEqual(row['distinct_found_texts'],6)
        self.assertEqual(row['selected']['text_frames'],['A'])
        json.dumps(row)

    def test_independent_state_parser(self):
        from round48_certificates import state_parse
        rng=random.Random(4802)
        for _ in range(400):
            frames=[''.join(rng.choices(string.digits,k=rng.randint(1,20))) for _ in range(rng.randint(1,3))]
            prefixes=rng.choice(PREFIXES)
            self.assertEqual(parse_cells(frames,prefixes),state_parse(frames,prefixes))


if __name__=='__main__':unittest.main()
