#!/usr/bin/env python3
"""Literal mechanical audit of issue18; no learned key or English inference."""
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import random
import re

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
B = [[-1,1,1,0],[1,-2,-1,2],[0,1,0,-1],[-1,2,0,1]]
GRID = ['46912','35780','ABCDE','FGHIK','LMNOP']
VARIANTS = ['original','comment']


def load(path):
    return json.loads((ROOT/path).read_text())


def verify(path):
    aliases = load('data/round40_input_resolution.json')['aliases'] if path.endswith('input_manifest.json') else {}
    for name, expected in load(path)['sha256'].items():
        assert hashlib.sha256((ROOT/aliases.get(name,name)).read_bytes()).hexdigest()==expected,name


def numpy_group(token, variant):
    if variant=='original':
        values = list(map(int, token))
    elif variant=='comment':
        values = []
        for item in token.split():
            try: values.append(int(item))
            except ValueError: pass
    else:
        raise ValueError('Unknown variant')
    vector = np.array(values)
    vector.resize(4,refcheck=False)
    numbers = (vector @ np.array(B)).astype(int).tolist()
    if variant=='comment': numbers = [n % 128 for n in numbers]
    return ''.join(chr(n+65) for n in numbers)


def scalar_group(token, variant):
    # Independent closed form, no NumPy or matrix multiplication.
    if variant=='original':
        digits = [int(c) for c in token]
        a,b,c,d = (digits + [0,0,0,0])[:4]
        numbers = [-a+b-d, a-2*b+c+2*d, a-b, 2*b-c+d]
    elif variant=='comment':
        # This reference accepts one whitespace token, as every caller does.
        assert len(token.split())<=1
        try: n = int(token)
        except ValueError: n = 0
        numbers = [-n,n,n,0]
        if any(x < -(1<<63) or x >= (1<<63) for x in numbers):
            raise OverflowError('Product outside signed64 native-int range')
        numbers = [x % 128 for x in numbers]
    else:
        raise ValueError('Unknown variant')
    return ''.join(map(chr,(n+65 for n in numbers)))


def outcome(function, *args):
    try:
        value = function(*args)
        return {'ok':True,'output':value,'codepoints':[ord(c) for c in value]}
    except (ValueError,OverflowError) as exc:
        return {'ok':False,'exception':type(exc).__name__}


def phrase(groups, variant):
    return ' '.join(numpy_group(token,variant) for token in groups)


def summarize(groups, variant):
    result = outcome(phrase,groups,variant)
    if result['ok']:
        codes = [c for c in result['output'] if c!=' ']
        result.update(output_characters=len(codes),uppercase_characters=sum('A'<=c<='Z' for c in codes),
                      uppercase_fraction=sum('A'<=c<='Z' for c in codes)/len(codes) if codes else 0)
    return result


def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def certificate(a,b):
    results = []
    for left,right in [(a,b),(b,a)]:
        product = multiply(left,right)
        residual = [[v-int(i==j) for j,v in enumerate(row)] for i,row in enumerate(product)]
        g = 0
        for row in residual:
            for value in row: g = gcd(g,value)
        assert product==np.matmul(left,right).tolist()
        results.append({'product':product,'residual_gcd':g,'integer_inverse':g==0,
                        'no_modulus_ge2_can_make_this_identity':g==1})
    return {'AB':results[0],'BA':results[1]}


def coordinate(pair, base, swap=False):
    if len(pair)!=2 or not pair.isdecimal(): raise ValueError('Two decimal coordinates required')
    i,j = [int(x)-base for x in pair]
    if swap: i,j = j,i
    if not (0<=i<5 and 0<=j<5): raise ValueError('Coordinate outside the5x5grid')
    return GRID[i][j]


def coordinate_audit():
    rows=[]
    for base in [0,1]:
        for swap in [False,True]:
            positives=0
            for i in range(5):
                for j in range(5):
                    coords=[i+base,j+base]
                    if swap:coords.reverse()
                    assert coordinate(''.join(map(str,coords)),base,swap)==GRID[i][j]
                    positives+=1
            rows.append({'base':base,'swap':swap,'all25cells_verified':positives==25,
                         'pair34':outcome(coordinate,'34',base,swap),
                         'pair78':outcome(coordinate,'78',base,swap)})
    return rows


def calculate():
    verify('data/round40_input_manifest.json');verify('data/round40_execution_manifest.json')
    protocol = load('data/round40_experiment_protocol.json')
    assert B==protocol['matrix_B'] and np.iinfo(np.int_).bits==64
    rng = random.Random(protocol['qualification']['seed'])
    tokens = [''.join(rng.choice('0123456789') for _ in range(rng.randint(1,12))) for _ in range(200)]
    tokens += protocol['qualification']['fixed_tokens'] + ['1000','0100','0010','0001']
    qualification=[]
    for token in tokens:
        for variant in VARIANTS:
            actual = outcome(numpy_group,token,variant)
            expected = outcome(scalar_group,token,variant)
            assert actual==expected,(token,variant,actual,expected)
            qualification.append({'token':token,'variant':variant,'outcome':actual,'scalar_agrees':True})
    positive_pairs = [
        ([[int(i==j) for j in range(4)] for i in range(4)],[[int(i==j) for j in range(4)] for i in range(4)]),
        ([[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]],[[1,-1,1,-1],[0,1,-1,1],[0,0,1,-1],[0,0,0,1]])]
    algebra_positive=[]
    for a,b in positive_pairs:
        c=certificate(a,b)
        assert c['AB']['integer_inverse'] and c['BA']['integer_inverse']
        algebra_positive.append({'A':a,'B':b,'certificate':c})
    algebra={name:certificate(matrix,B) for name,matrix in protocol['hellgate_matrices'].items()}
    all_records={r['id']:r for r in load('data/source_validation_inventory.json')}
    numeric={};real=[]
    for name in protocol['real_selection']['ids']:
        row=all_records[name];raw=row['text'].split()
        groups=[''.join(c for c in token if c in '0123456789') for token in raw]
        assert all(groups)
        numeric[name]=groups
        for representation,parts in [('literal',raw),('decimal_only_diagnostic',groups)]:
            for variant in VARIANTS:
                real.append({'source_id':name,'source_group':row['source_group'],'representation':representation,
                             'variant':variant,'input_groups':parts,'result':summarize(parts,variant)})
    rng=random.Random(protocol['controls']['seed']);controls=[]
    for name,original in numeric.items():
        for family in protocol['controls']['families']:
            for index in range(protocol['controls']['per_family_per_priority_record']):
                if family=='within_group_shuffle':
                    shuffled={}
                    for token in dict.fromkeys(original):
                        digits=list(token);rng.shuffle(digits);shuffled[token]=''.join(digits)
                    groups=[shuffled[token] for token in original]
                    assert all(Counter(a)==Counter(b) for a,b in zip(groups,original))
                else:
                    groups=[''.join(rng.choice('0123456789') for _ in token) for token in original]
                assert list(map(len,groups))==list(map(len,original))
                outcomes={variant:summarize(groups,variant) for variant in VARIANTS}
                controls.append({'source_id':name,'family':family,'index':index,'groups':groups,'outcomes':outcomes})
    control_summary=[]
    for name in numeric:
        for family in protocol['controls']['families']:
            for variant in VARIANTS:
                rows=[c['outcomes'][variant] for c in controls if c['source_id']==name and c['family']==family]
                ok=[r for r in rows if r['ok']];real_out=summarize(numeric[name],variant)
                control_summary.append({'source_id':name,'family':family,'variant':variant,'cases':len(rows),
                                        'completed':len(ok),'exceptions':dict(Counter(r['exception'] for r in rows if not r['ok'])),
                                        'all_characters_AZ':sum(r['uppercase_fraction']==1 for r in ok),
                                        'same_output_as_real':sum(real_out['ok'] and r['output']==real_out['output'] for r in ok),
                                        'mean_uppercase_fraction':sum(r['uppercase_fraction'] for r in ok)/len(ok) if ok else None})
    collisions=[]
    for variant,left,right in [('original','46781','46789'),('comment','3478','3606')]:
        a=numpy_group(left,variant);b=numpy_group(right,variant);assert a==b and left!=right
        collisions.append({'variant':variant,'left':left,'right':right,'output':a,'same_output':True})
    later=protocol['hellgate_matrices']['later'];v=[2,9,6,3]
    screenshot={'displayed_result':[2,6,8,1],'A_times_column':[row[0] for row in multiply(later,[[x] for x in v])],
                'row_times_A':multiply([v],later)[0],'displayed_4x1_times_4x4_is_defined':False}
    claim='EYE OF THE BEHOLDER!'
    comparisons=[{'representation':r['representation'],'variant':r['variant'],
                  'matches_claim':r['result']['ok'] and r['result']['output']==claim}
                 for r in real if r['source_id']=='knightmare_2012']
    return {'round':40,'environment':{'numpy_version':np.__version__,'native_int_bits':64},
            'qualification':qualification,'algebra_positive_controls':algebra_positive,'inverse_certificates':algebra,
            'real':real,'controls':controls,'control_summary':control_summary,'collisions':collisions,
            'screenshot_multiplication':screenshot,'coordinate_checks':coordinate_audit(),
            'knightmare_claim_comparisons':comparisons,
            'forced_crib_checks':{v:{'actual':numpy_group('46781',v),'matches_BEHOLDER':numpy_group('46781',v)=='BEHOLDER'} for v in VARIANTS},
            'new_validated_translation':None,'mission_outcome':'I_inconclusive',
            'scope':'Source-code and necessary-arithmetic consistency only. Excludes these published mechanisms, not all matrix ciphers or textual origins.'}


if __name__=='__main__':
    result=calculate()
    with (ROOT/'results/round40_mechanical_audit.json').open('x') as stream:
        json.dump(result,stream,indent=2,ensure_ascii=True);stream.write('\n')
    print(json.dumps({k:result[k] for k in ['inverse_certificates','screenshot_multiplication','knightmare_claim_comparisons','forced_crib_checks']},indent=2))
