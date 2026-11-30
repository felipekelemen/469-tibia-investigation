#!/usr/bin/env python3
"""Non-erasing morphism matching with a necessary disjoint-repeat bound."""
from collections import Counter
from math import gcd

from round41_experiment import encode


def compatible(plain,cipher,max_nodes=2000000):
    suffix=[Counter() for _ in range(len(plain)+1)]
    for i in range(len(plain)-1,-1,-1):
        suffix[i]=suffix[i+1].copy();suffix[i][plain[i]]+=1
    mapping={};nodes=0;limited=False;witness=None;capacity_rejections=0
    def visit(i,pos):
        nonlocal nodes,limited,witness,capacity_rejections
        if nodes>=max_nodes:limited=True;return False
        nodes+=1
        if i==len(plain):
            if pos==len(cipher):witness=dict(mapping);return True
            return False
        letter=plain[i]
        if letter in mapping:
            image=mapping[letter]
            return cipher.startswith(image,pos) and visit(i+1,pos+len(image))
        counts=suffix[i]
        minimum=sum(n*len(mapping[c]) if c in mapping else n for c,n in counts.items())
        slack=len(cipher)-pos-minimum
        if slack<0:return False
        common=0
        for c,n in counts.items():
            if c not in mapping:common=gcd(common,n)
        if slack%common:return False
        maximum=1+slack//counts[letter]
        for width in range(1,maximum+1):
            image=cipher[pos:pos+width]
            if cipher.count(image,pos)<counts[letter]:
                capacity_rejections+=1;continue
            mapping[letter]=image
            if visit(i+1,pos+width):return True
            if limited:break
        mapping.pop(letter,None)
        return False
    found=visit(0,0)
    if found:
        assert all(witness.values()) and encode(plain,witness)==cipher
    return {'status':'SAT' if found else 'UNKNOWN' if limited else 'UNSAT','nodes':nodes,
            'search_exhausted':not found and not limited,'witness':witness,'capacity_rejections':capacity_rejections}
