#!/usr/bin/env python3
"""Frozen-model permutation search plus exact per-key unigram segmentation."""
from collections import Counter
import ctypes
from functools import lru_cache
import hashlib
import math
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from round35_fixtures import body, words
from unit_morphism_lexicon import banks

ROOT=Path(__file__).resolve().parents[1]
INT=np.ctypeslib.ndpointer(dtype=np.int32,ndim=1,flags='C_CONTIGUOUS')
DOUBLE=np.ctypeslib.ndpointer(dtype=np.float64,ndim=1,flags='C_CONTIGUOUS')


@lru_cache(maxsize=1)
def library():
    source=ROOT/'src/round45_solver.cpp'
    compiler=subprocess.check_output(['g++','--version'],text=True).splitlines()[0]
    flags=['-std=c++17','-O3','-shared','-fPIC']
    digest=hashlib.sha256(source.read_bytes()+compiler.encode()+repr(flags).encode()).hexdigest()[:20]
    dest=Path(tempfile.gettempdir())/f'469-r45-{digest}.so'
    if not dest.exists():
        temporary=dest.with_suffix(f'.{os.getpid()}.tmp.so')
        subprocess.run(['g++',*flags,str(source),'-o',str(temporary)],check=True,capture_output=True)
        temporary.replace(dest)
    lib=ctypes.CDLL(str(dest))
    lib.r45_solve.argtypes=[INT,INT,ctypes.c_int,INT,ctypes.c_int,DOUBLE,INT,DOUBLE,
        ctypes.c_double,ctypes.c_uint64,ctypes.c_int,ctypes.c_int,ctypes.c_int,
        ctypes.c_int,ctypes.c_double,ctypes.c_double,INT,DOUBLE]
    lib.r45_solve.restype=ctypes.c_int
    return lib


class Model:
    def __init__(self, paths=None, word_scores=None, table=None):
        self.source_streams=[]
        if word_scores is None:
            lexicon=frozenset(banks()[0]['grapheme1_3'].reverse)
            counts,quads=Counter(),Counter()
            for path in paths:
                tokens=[w.upper() for w in words(body(path))]
                self.source_streams.append(' '+' '.join(tokens)+' ')
                counts.update(tokens); text=''.join(tokens)
                quads.update(text[i:i+4] for i in range(len(text)-3))
            denominator=sum(counts.values())+0.1*len(lexicon)
            word_scores={w:math.log((counts[w]+0.1)/denominator) for w in sorted(lexicon)}
            denominator=sum(quads.values())+0.01*26**4
            table=np.full(26**4,math.log(0.01/denominator))
            for q,count in quads.items():
                i=0
                for c in q:i=i*26+ord(c)-65
                table[i]=math.log((count+0.01)/denominator)
        self.word_scores=word_scores
        self.table=np.ascontiguousarray(table,dtype=np.float64)
        self.trie=[{}]; terminals=[float('-inf')]
        for word,value in sorted(word_scores.items()):
            node=0
            for c in word:
                if c not in self.trie[node]:
                    self.trie[node][c]=len(self.trie);self.trie.append({});terminals.append(float('-inf'))
                node=self.trie[node][c]
            terminals[node]=value
        children=np.full((len(self.trie),26),-1,dtype=np.int32)
        for i,node in enumerate(self.trie):
            for c,j in node.items():children[i,ord(c)-65]=j
        self.children=children.reshape(-1)
        self.terminal=np.ascontiguousarray(terminals,dtype=np.float64)

    def segment(self,text,unknown=-16.):
        n=len(text);best=[-float('inf')]*(n+1);prev=[None]*(n+1);best[0]=0.
        for i in range(n):
            if best[i]+unknown>best[i+1]:
                best[i+1]=best[i]+unknown;prev[i+1]=(i,text[i],False)
            node=0
            for j in range(i,n):
                node=self.trie[node].get(text[j],-1)
                if node<0:break
                value=self.terminal[node]
                if math.isfinite(value) and best[i]+value>best[j+1]:
                    best[j+1]=best[i]+value;prev[j+1]=(i,text[i:j+1],True)
        tokens=[];i=n
        while i:
            start,word,known=prev[i];tokens.append(dict(text=word,in_lexicon=known));i=start
        tokens.reverse()
        return dict(score=best[n],tokens=tokens,unknown_letters=sum(len(t['text']) for t in tokens if not t['in_lexicon']))


def prepare_inputs(frames, join_frames):
    if not frames or any(not f or any(not isinstance(x,(int,np.integer)) or not 0<=x<26 for x in f) for f in frames):
        raise ValueError('Nonempty integer symbol frames in0..25required')
    data=np.ascontiguousarray([x for f in frames for x in f],dtype=np.int32)
    lengths=np.ascontiguousarray([len(f) for f in frames],dtype=np.int32)
    if join_frames:starts=list(range(len(data)-3))
    else:
        starts=[];offset=0
        for length in lengths:
            starts.extend(range(offset,offset+max(0,int(length)-3)));offset+=int(length)
    if not starts:raise ValueError('At least one quadgram required')
    return data,lengths,np.ascontiguousarray(starts,dtype=np.int32)


def score_key(frames,key,model,join_frames,unknown=-16.,weight=1.):
    data,_,starts=prepare_inputs(frames,join_frames)
    if sorted(key)!=list(range(26)):raise ValueError('Permutation required')
    plain=[''.join(chr(65+key[x]) for x in frame) for frame in frames]
    decoded=np.asarray(key)[data]
    quad=sum(float(model.table[((decoded[i]*26+decoded[i+1])*26+decoded[i+2])*26+decoded[i+3]]) for i in starts)
    parsed=[model.segment(s,unknown) for s in plain];lex=sum(p['score'] for p in parsed)
    return dict(key=''.join(chr(65+x) for x in key),letter_frames=plain,
        segmented_frames=[' '.join(t['text'] if t['in_lexicon'] else '['+t['text']+']' for t in p['tokens']) for p in parsed],
        word_frames=[[t['text'] for t in p['tokens']] for p in parsed],
        unknown_letters=sum(p['unknown_letters'] for p in parsed),quad_score=quad,lexical_score=lex,
        objective=(quad+weight*lex)/len(data),symbols_observed=len(set(data.tolist())),
        key_unobserved_symbols_arbitrary=True)


def solve(frames,model,seed,join_frames=True,*,restarts=32,steps=20000,elites=8,
          passes=12,max_temp=12.,weight=1.,unknown=-16.):
    data,lengths,starts=prepare_inputs(frames,join_frames)
    if not 1<=elites<=restarts or steps<1 or passes<0 or max_temp<=0 or weight<0 or not math.isfinite(unknown):
        raise ValueError('Invalid search configuration')
    output=np.empty(elites*26,dtype=np.int32);stats=np.empty(elites*4,dtype=np.float64)
    count=library().r45_solve(data,lengths,len(lengths),starts,len(starts),model.table,model.children,model.terminal,
        unknown,seed,restarts,steps,elites,passes,max_temp,weight,output,stats)
    if count<1:raise RuntimeError('Native search returned '+str(count))
    candidates=[]
    for i in range(count):
        row=score_key(frames,output[i*26:(i+1)*26].tolist(),model,join_frames,unknown,weight)
        assert abs(row['quad_score']-stats[i*4])<1e-8
        assert abs(row['lexical_score']-stats[i*4+1])<1e-8
        assert abs(row['objective']*len(data)-stats[i*4+3])<1e-8
        row['refinement_passes']=int(stats[i*4+2]);row['bank_seed']=seed
        candidates.append(row)
    return sorted(candidates,key=lambda r:(-r['objective'],r['letter_frames']))
