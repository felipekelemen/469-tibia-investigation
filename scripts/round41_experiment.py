#!/usr/bin/env python3
"""Exact compatibility of a claimed plaintext with a non-erasing morphism.

This checks supplied text; it never discovers or authenticates an English meaning.
"""
from collections import Counter
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path
import random
import re

ROOT=Path(__file__).resolve().parents[1]


def load(path):return json.loads((ROOT/path).read_text())


def verify(path):
    for name,expected in load(path)['sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,name


def normalize(record):
    raw=record['numeric_raw']
    if not raw or any(c not in '0123456789 \t\r\n' for c in raw):
        raise ValueError('Unexpected numeric character; no silent repair')
    digits=''.join(raw.split())
    letters=re.sub('[^A-Z]','',record['alleged_english'].upper())
    if not digits or not letters:raise ValueError('Empty claim')
    return digits,letters


def encode(plain,key):return ''.join(key[c] for c in plain)


def compatible(plain,cipher,max_nodes=2000000):
    """DFS covers all nonempty images, bounded only by remaining ciphertext.

    Equal plaintext symbols reuse their entire images. Different symbols may
    collide and their images need not form a prefix code. No nulls are allowed.
    """
    suffix=[Counter() for _ in range(len(plain)+1)]
    for i in range(len(plain)-1,-1,-1):
        suffix[i]=suffix[i+1].copy();suffix[i][plain[i]]+=1
    mapping={};nodes=0;limited=False;witness=None
    def visit(i,pos):
        nonlocal nodes,limited,witness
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
            mapping[letter]=cipher[pos:pos+width]
            if visit(i+1,pos+width):return True
            if limited:break
        mapping.pop(letter,None)
        return False
    found=visit(0,0)
    if found:assert witness and all(witness.values()) or plain==''
    if found:assert encode(plain,witness)==cipher
    return {'status':'SAT' if found else 'UNKNOWN' if limited else 'UNSAT',
            'nodes':nodes,'search_exhausted':not found and not limited,'witness':witness}


def independent_boundaries(plain,cipher):
    """Enumerate all partitions of ciphertext into len(plain) nonempty pieces."""
    if not plain:return not cipher
    if len(plain)>len(cipher):return False
    for cuts in itertools.combinations(range(1,len(cipher)),len(plain)-1):
        ends=(0,)+cuts+(len(cipher),);parts=[cipher[a:b] for a,b in zip(ends,ends[1:])]
        assignments={}
        consistent=True
        for char,part in zip(plain,parts):
            if char in assignments and assignments[char]!=part:consistent=False;break
            assignments[char]=part
        if consistent:return True
    return False


def prepare_fixtures():
    protocol=load('data/round41_experiment_protocol.json');rng=random.Random(protocol['solver']['seed'])
    small=[]
    for index in range(protocol['qualification']['small_cases']):
        plain=''.join(rng.choice('ABC') for _ in range(rng.randint(1,6)))
        if index%2:
            key={c:''.join(rng.choice('012') for _ in range(rng.randint(1,2))) for c in sorted(set(plain))}
            cipher=encode(plain,key)
        else:cipher=''.join(rng.choice('012') for _ in range(rng.randint(1,12)))
        small.append({'plain':plain,'cipher':cipher})
    positive=[]
    for index in range(protocol['qualification']['positive_english_cases']):
        text=protocol['qualification']['positive_texts'][index%len(protocol['qualification']['positive_texts'])]
        plain=text.replace(' ','')
        key={c:''.join(rng.choice('0123456789') for _ in range(rng.choice(protocol['qualification']['positive_code_lengths']))) for c in sorted(set(plain))}
        positive.append({'plain':plain,'cipher':encode(plain,key),'generating_key':key})
    return {'small':small,'positive':positive}


def corpus_matches(digits,books):
    rows=[]
    for book in books:
        start=0;offsets=[]
        while True:
            where=book['digits'].find(digits,start)
            if where<0:break
            offsets.append(where);start=where+1
        if offsets:rows.append({'book_id':book['id'],'offsets':offsets,'entire_book_equal':book['digits']==digits})
    return rows


def calculate():
    for path in ['data/round41_input_manifest.json','data/round41_execution_manifest.json']:verify(path)
    protocol=load('data/round41_experiment_protocol.json');fixtures=load('data/round41_fixtures.json')
    assert fixtures==prepare_fixtures()
    budget=protocol['solver']['max_nodes_per_case'];qualification=[]
    for fixture in fixtures['small']:
        result=compatible(fixture['plain'],fixture['cipher'],budget)
        expected=independent_boundaries(fixture['plain'],fixture['cipher'])
        assert result['status']!='UNKNOWN' and (result['status']=='SAT')==expected
        qualification.append(dict(fixture,result=result,boundary_enumeration_agrees=True))
    positives=[]
    for fixture in fixtures['positive']:
        assert encode(fixture['plain'],fixture['generating_key'])==fixture['cipher']
        result=compatible(fixture['plain'],fixture['cipher'],budget)
        assert result['status']=='SAT',result
        positives.append(dict(fixture,result=result,reencoded_witness_matches=True))
    books=load('data/normalized_books.json');assert len(books)==70
    claims=[];unique={}
    for record in load('data/round41_claims.json')['records']:
        digits,plain=normalize(record);key=(digits,plain)
        if key not in unique:unique[key]=record['id']
        claims.append({'id':record['id'],'digits':digits,'letters':plain,'numeric_length':len(digits),
                       'letter_length':len(plain),'canonical_pair_id':unique[key],
                       'corpus_matches':corpus_matches(digits,books)})
    real=[]
    for (cipher,plain),name in unique.items():
        result=compatible(plain,cipher,budget)
        real.append({'id':name,'result':result,'English_status':'unverified supplied claim, not recovered plaintext'})
    rng=random.Random(protocol['controls']['seed']);controls=[]
    for (cipher,plain),name in unique.items():
        for family in protocol['controls']['families']:
            for index in range(protocol['controls']['per_unique_pair_per_family']):
                if family=='cipher_digit_shuffle':
                    chars=list(cipher);rng.shuffle(chars);sample=''.join(chars)
                    assert Counter(sample)==Counter(cipher)
                else:sample=''.join(rng.choice('0123456789') for _ in cipher)
                assert len(sample)==len(cipher)
                controls.append({'source_id':name,'family':family,'index':index,'cipher':sample,
                                 'result':compatible(plain,sample,budget)})
    summaries=[]
    for name in unique.values():
        for family in protocol['controls']['families']:
            rows=[c['result'] for c in controls if c['source_id']==name and c['family']==family]
            summaries.append({'source_id':name,'family':family,'cases':len(rows),
                              'statuses':dict(Counter(r['status'] for r in rows)),'maximum_nodes':max(r['nodes'] for r in rows)})
    return {'round':41,'qualification':qualification,'known_encoding_positives':positives,'source_observations':claims,
            'unique_numeric_plaintext_pairs':len(unique),'real':real,'controls':controls,'control_summary':summaries,
            'new_validated_translation':None,'mission_outcome':'I_inconclusive',
            'scope':'Compatibility of supplied community English with one non-erasing fixed letter encoder only; corpus equality does not authenticate a meaning.'}


if __name__=='__main__':
    result=calculate()
    with (ROOT/'results/round41_claim_compatibility.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps({k:result[k] for k in ['source_observations','unique_numeric_plaintext_pairs','real','control_summary']},indent=2))
