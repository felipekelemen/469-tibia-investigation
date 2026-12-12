import itertools
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from hellgate_assembly_v1 import (CopySplice, fragment_map, near_edit, make_case,
                                 flank_class, families, cases, score_vector)


class AssemblyTests(unittest.TestCase):
    def test_map_enumerates_every_source_and_overlap(self):
        sources={'A':'121','B':'21'};text='1212';m=fragment_map(text,sources)
        expected=set()
        for i in range(len(text)):
            for j in range(i+1,len(text)+1):
                for name,s in sources.items():
                    for k in range(len(s)):
                        if s[k:k+j-i]==text[i:j]:expected.add((i,name,k,j-i))
        self.assertEqual(set(map(tuple,m['matches'])),expected)
        self.assertEqual(m['coverage']['4']['uncovered'],[[0,4]])
        self.assertEqual(m['coverage']['1']['uncovered'],[])
        duplicate=fragment_map('12',{'A':'12','B':'12'})
        self.assertEqual(duplicate['minimum_piece_count'],1)
        self.assertEqual(duplicate['minimum_piece_parses'],'2')
        self.assertEqual(duplicate['mandatory_optimal_boundaries'],[])

    def test_fast_transition_and_gap_match_exhaustive_hidden_paths(self):
        model=CopySplice({'A':'01','B':'23'},q=.3,epsilon=.1,P=[[.8,.2],[.4,.6]])
        states=len(model.digits);T=np.zeros((states,states))
        for i in range(states):
            for j in range(states):
                source_i=model.group[i];source_j=model.group[j]
                cut=model.q if model.free[i] else 1.
                T[i,j]=cut*model.P[source_i,source_j]/model.lengths[source_j]
                if model.free[i] and j==i+1:T[i,j]+=1-model.q
        self.assertTrue(np.allclose(T.sum(axis=1),1))
        self.assertTrue(np.allclose(model.initial@T,model.transition(model.initial)))
        words,p,source=model.predict('01?3');weights=[];hidden_source=np.zeros(2)
        for word in words:
            observed='01'+word+'3';total=0.
            for path in itertools.product(range(states),repeat=4):
                prob=model.initial[path[0]]
                for t,state in enumerate(path):
                    prob*=model.epsilon/10+(1-model.epsilon)*(int(observed[t])==model.digits[state])
                    if t:prob*=T[path[t-1],state]
                total+=prob;hidden_source[model.group[path[2]]]+=prob
            weights.append(total)
        self.assertTrue(np.allclose(p,np.array(weights)/sum(weights),rtol=1e-12))
        self.assertTrue(np.allclose(source[0],hidden_source/hidden_source.sum()))

    def test_mask_inputs_and_veto_do_not_depend_on_hidden_digits(self):
        sources={'A':'012345678901234567890','B':'98765432109876543210'}
        base='12345678'+'00'+'87654321';start=8;gap=2
        dev={1:set(),2:{('345678','876543')}}
        ref=make_case('1',base,start,gap,sources,dev)
        for a,b in itertools.product('0123456789',repeat=2):
            changed=base[:start]+a+b+base[start+gap:]
            self.assertEqual(make_case('1',changed,start,gap,sources,dev),ref)
        self.assertTrue(ref['veto_development_copy'])

    def test_position_schedule_is_independent_of_content(self):
        sources={'A':'012345678901234567890','B':'98765432109876543210'}
        split={'groups':[{'id':'F0','role':'development','books':['0']},
                         {'id':'F1','role':'reserved','books':['1']}]}
        a=[{'id':'0','digits':'1234567890'*4},{'id':'1','digits':'0123456789'*4}]
        b=[a[0],{'id':'1','digits':'9876543210'*4}]
        ca,_=cases(a,split,sources);cb,_=cases(b,split,sources)
        self.assertEqual([(x['start'],x['length']) for x in ca],[(x['start'],x['length']) for x in cb])

    def test_exact_duplicates_containment_and_near_copy_cannot_split(self):
        books=[{'id':'0','digits':'12345678901234567890'},
               {'id':'1','digits':'12345678901234567890'},
               {'id':'2','digits':'12345678901234567891'},
               {'id':'3','digits':'3456789012345678'},
               {'id':'4','digits':'99999999999999999999'}]
        split=families(books)
        group=next(x['books'] for x in split['groups'] if '0' in x['books'])
        self.assertTrue({'0','1','2','3'}.issubset(group));self.assertNotIn('4',group)

    def test_near_edit_matches_full_dynamic_programming(self):
        for a,b in [('012345','012346'),('1234','124'),('123456','654321'),('0000','0000')]:
            old=list(range(len(b)+1))
            for i,c in enumerate(a,1):
                row=[i]
                for j,d in enumerate(b,1):row.append(min(row[-1]+1,old[j]+1,old[j-1]+(c!=d)))
                old=row
            for limit in range(4):self.assertEqual(near_edit(a,b,limit),old[-1]<=limit)

    def test_visible_flanks_define_join_category_and_ties_are_failures(self):
        sources={'A':'0123456789','B':'99998888'}
        self.assertEqual(flank_class('0123?5678',sources),'interior')
        self.assertEqual(flank_class('0123?8888',sources),'join-like')
        self.assertEqual(flank_class('7777?8888',sources),'gap-like')
        r=score_vector(['0','1'],np.array([.5,.5]),'0')
        self.assertFalse(r['exact']);self.assertEqual(r['status'],'ambiguous')


if __name__=='__main__':unittest.main()
