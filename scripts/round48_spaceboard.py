#!/usr/bin/env python3
"""Prefix checkerboard with 26 letters, one encoded space and one unused cell."""
import string
from round47_checkerboard import PREFIXES,cells,raw_frames


def parse_cells(frames,prefixes):
    cells(prefixes)
    if not frames or any(not f or any(c not in string.digits for c in f) for f in frames):
        raise ValueError('Nonempty ASCII decimal frames required')
    parsed=[]
    for text in frames:
        out=[];i=0
        while i<len(text):
            width=2 if text[i] in prefixes else 1
            if i+width>len(text):return None
            out.append(text[i:i+width]);i+=width
        parsed.append(out)
    return parsed


def split_words(parsed,space):
    if parsed is None:return dict(status='dangling_prefix')
    if any(f[0]==space or f[-1]==space for f in parsed):return dict(status='edge_space')
    if any(a==b==space for f in parsed for a,b in zip(f,f[1:])):return dict(status='repeated_space')
    seen=sorted({c for f in parsed for c in f if c!=space})
    if len(seen)>26:return dict(status='more_than_26_letter_cells')
    index={c:i for i,c in enumerate(seen)};frames=[]
    for frame in parsed:
        out=[[]]
        for c in frame:
            if c==space:out.append([])
            else:out[-1].append(index[c])
        frames.append(out)
    return dict(status='valid',observed_cells=seen,symbol_frames=frames,
                space_observed=any(space in f for f in parsed))


def encode(word_frames,key,prefixes):
    if set(key)!=set(string.ascii_uppercase+' ') or len(set(key.values()))!=27 or not set(key.values())<=set(cells(prefixes)):
        raise ValueError('27 distinct cells required for uppercase letters and space')
    if not word_frames or any(not f or any(not w or any(c not in string.ascii_uppercase for c in w) for w in f) for f in word_frames):
        raise ValueError('Nonempty uppercase words and frames required')
    return [''.join(key[c] for c in ' '.join(f)) for f in word_frames]


def render(parsed,mapping,space):
    return [''.join(' ' if c==space else mapping.get(c,'?') for c in frame) for frame in parsed]


def transfer(source,groups,prefixes,space,mapping,space_identified):
    if not space_identified:return dict(status='unobserved_space_role_not_identified',text_frames=None)
    parsed=parse_cells(raw_frames(source,groups),prefixes)
    structure=split_words(parsed,space)
    if structure['status']!='valid':return dict(status=structure['status'],text_frames=None)
    return dict(status='partial_observed_key',text_frames=render(parsed,mapping,space))
