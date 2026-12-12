#!/usr/bin/env python3
"""One frozen Hellgate copy/splice experiment; no semantic search or network."""
from collections import Counter, defaultdict
from functools import reduce
from itertools import product
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import math
import random
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'data/hellgate_assembly_v1'
OUT = ROOT/'results/hellgate_assembly_v1'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    data = (json.dumps(value, sort_keys=True, separators=(',', ':'))+'\n').encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(data, mtime=0) if path.suffix == '.gz' else data)


def load(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == '.gz' else data)


def spans(bits):
    result = []; start = None
    for i, present in enumerate(list(bits)+[True]):
        if not present and start is None:
            start = i
        if present and start is not None:
            result.append([start, i]); start = None
    return result


def fragment_map(text, sources):
    matches = []; by_start = defaultdict(list); by_interval = defaultdict(list)
    for start in range(len(text)):
        for source, value in sources.items():
            for offset in range(len(value)):
                length = 0
                while (start+length < len(text) and offset+length < len(value)
                       and text[start+length] == value[offset+length]):
                    length += 1
                    row = [start, source, offset, length]
                    matches.append(row); by_start[start].append(row)
                    by_interval[(start, length)].append([source, offset])
    n = len(text); forward = [n+1]*(n+1); ways = [0]*(n+1)
    forward[0] = 0; ways[0] = 1
    for i in range(n):
        for _, _, _, length in by_start[i]:
            j = i+length; cost = forward[i]+1
            if cost < forward[j]:
                forward[j], ways[j] = cost, ways[i]
            elif cost == forward[j]:
                ways[j] += ways[i]
    backward = [n+1]*(n+1); backways = [0]*(n+1)
    backward[n] = 0; backways[n] = 1
    for i in range(n-1, -1, -1):
        for _, _, _, length in by_start[i]:
            j = i+length; cost = backward[j]+1
            if cost < backward[i]:
                backward[i], backways[i] = cost, backways[j]
            elif cost == backward[i]:
                backways[i] += backways[j]
    possible = [i for i in range(1,n) if forward[i]+backward[i] == forward[n]]
    mandatory = [i for i in possible if ways[i]*backways[i] == ways[n]]
    coverage = {}
    for threshold in (1,4,6,8):
        marks = [False]*n
        for start, _, _, length in matches:
            if length >= threshold:
                marks[start:start+length] = [True]*length
        coverage[str(threshold)] = {'covered': sum(marks), 'uncovered': spans(marks)}
    return {'columns': ['book_start','source','source_start','length'],
            'coordinates': 'zero-based; end = start + length', 'matches': matches,
            'coverage': coverage, 'ambiguous_intervals_4plus': [
                {'start': a, 'length': l, 'alternatives': v}
                for (a,l),v in sorted(by_interval.items()) if l >= 4 and len(v)>1],
            'minimum_piece_count': forward[n], 'minimum_piece_parses': str(ways[n]),
            'possible_optimal_boundaries': possible, 'mandatory_optimal_boundaries': mandatory}


def word_bits(text, n=12):
    result = defaultdict(int)
    for i in range(len(text)-n+1):
        result[text[i:i+n]] |= ((1<<n)-1)<<i
    return result


def near_edit(a, b, limit):
    if abs(len(a)-len(b)) > limit:
        return False
    old = list(range(len(b)+1)); large = len(a)+len(b)+1
    for i, x in enumerate(a,1):
        new = [large]*(len(b)+1); new[0] = i
        for j in range(max(1,i-limit), min(len(b),i+limit)+1):
            new[j] = min(old[j]+1, new[j-1]+1, old[j-1]+(x != b[j-1]))
        old = new
    return old[-1] <= limit


def families(books, lineage=None):
    parent = list(range(len(books))); edges = []
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    def union(i,j):
        parent[root(j)] = root(i)
    if lineage:
        seen = {}
        for i,b in enumerate(books):
            family = lineage[b['id']]
            if family in seen:
                union(i, seen[family])
            seen[family] = i
    indexes = [word_bits(b['digits']) for b in books]
    for i,a in enumerate(books):
        for j in range(i):
            b = books[j]; x,y = a['digits'],b['digits']; reason = None
            if x in y or y in x:
                reason = 'containment'
            else:
                common = indexes[i].keys() & indexes[j].keys()
                ci = reduce(int.__or__, (indexes[i][k] for k in common), 0).bit_count()
                cj = reduce(int.__or__, (indexes[j][k] for k in common), 0).bit_count()
                shorter,longer = ((ci/len(x),cj/len(y)) if len(x)<=len(y) else (cj/len(y),ci/len(x)))
                if shorter >= .8 and longer >= .5:
                    reason = 'shared_12_coverage'
                elif near_edit(x,y,math.floor(.20*max(len(x),len(y)))):
                    reason = 'edit_distance'
            if reason:
                union(i,j); edges.append([a['id'],b['id'],reason])
    groups = defaultdict(list)
    for i,b in enumerate(books):
        groups[root(i)].append(b['id'])
    ordered = [sorted(v,key=int) for v in groups.values()]
    ordered.sort(key=lambda ids: digest(('469-assembly-v1|'+','.join(ids)).encode()))
    cut = math.ceil(.7*len(ordered))
    return {'groups': [{'id':f'F{i:02d}','books':ids,'role':'development' if i<cut else 'reserved'}
                       for i,ids in enumerate(ordered)], 'edges':edges,
            'rule':load(DATA/'protocol.json')['families']}


def prepare():
    books = load(DATA/'books.json'); sources = load(DATA/'sources.json')
    assert len(books)==len({b['digits'] for b in books})==70
    assert sum(len(b['digits']) for b in books)==11263
    maps = {b['id']:fragment_map(b['digits'],sources) for b in books}
    dump(OUT/'fragment_map.json.gz',maps)
    summary = {'books':70,'digits':11263, 'coverage':{
        str(k):sum(m['coverage'][str(k)]['covered'] for m in maps.values()) for k in (1,4,6,8)},
        'match_records':sum(len(m['matches']) for m in maps.values()),
        'ambiguous_minimum_piece_books':sum(int(m['minimum_piece_parses'])>1 for m in maps.values()),
        'per_book':{k:{x:v for x,v in m.items() if x not in ['matches','columns','coordinates']}
                    for k,m in maps.items()}}
    dump(OUT/'fragment_summary.json',summary)
    duplicate = next(b for b in books if len(b['digits'])==145)
    duplicate_covered = maps[duplicate['id']]['coverage']['4']['covered']
    check = {'distinct_covered':summary['coverage']['4'],'distinct_digits':11263,
             'duplicate_id':duplicate['id'],'duplicate_digits':145,'duplicate_covered':duplicate_covered,
             'shelf_covered':summary['coverage']['4']+duplicate_covered,'shelf_digits':11408,
             'used_for_fitting':False,'claim_84_percent_verified':False}
    assert (check['shelf_covered'],check['shelf_digits'])==(7419,11408)
    dump(OUT/'duplicate_check.json',check)
    split = families(books); dump(DATA/'split.json',split)
    print(json.dumps({'coverage':summary['coverage'],'match_records':summary['match_records'],
                      'families':[(g['id'],g['role'],len(g['books'])) for g in split['groups']],
                      'duplicate_check':check}))


class CopySplice:
    def __init__(self,sources,q=.25,epsilon=.02,P=None):
        self.sources = sources; self.names = list(sources)
        self.lengths = np.array([len(s) for s in sources.values()])
        self.group = np.repeat(np.arange(len(sources)),self.lengths)
        self.digits = np.array([int(c) for s in sources.values() for c in s])
        self.starts = np.r_[0,np.cumsum(self.lengths)[:-1]]
        self.ends = np.cumsum(self.lengths)-1
        self.free = np.ones(len(self.digits),bool); self.free[self.ends] = False
        self.left = np.flatnonzero(self.free); self.right = self.left+1
        self.initial = 1/len(sources)/self.lengths[self.group]
        self.q,self.epsilon = q,epsilon
        self.P = np.full((len(sources),len(sources)),1/len(sources)) if P is None else np.array(P)

    def jump_rates(self):
        return np.where(self.free,self.q,1.)

    def transition(self,alpha):
        mass = np.bincount(self.group,weights=alpha*self.jump_rates(),minlength=len(self.names))
        next_mass = mass @ self.P
        out = next_mass[self.group]/self.lengths[self.group]
        out[self.right] += (1-self.q)*alpha[self.left]
        return out

    def reverse(self,v):
        means = np.bincount(self.group,weights=v,minlength=len(self.names))/self.lengths
        out = self.jump_rates()*(self.P @ means)[self.group]
        out[self.left] += (1-self.q)*v[self.right]
        return out

    def emission(self,text):
        return np.array([np.ones(len(self.digits)) if c=='?' else
                         self.epsilon/10+(1-self.epsilon)*(self.digits==int(c)) for c in text])

    def fb(self,text):
        em = self.emission(text); al = np.empty_like(em); be = np.ones_like(em); scale = []
        a = self.initial.copy()
        for t,e in enumerate(em):
            if t: a = self.transition(a)
            a = a*e; z = a.sum(); a /= z; al[t] = a; scale.append(z)
        for t in range(len(text)-2,-1,-1):
            be[t] = self.reverse(em[t+1]*be[t+1])/scale[t+1]
        return em,al,be,np.array(scale)

    def fit(self,weighted_texts):
        trace = []
        for iteration in range(6):
            jumps = np.zeros_like(self.P); free_jumps = continuation = errors = total = 0.
            ll = 0.
            for text,weight in weighted_texts:
                em,al,be,sc = self.fb(text); ll += weight*np.log(sc).sum()
                gamma = al*be; gamma /= gamma.sum(axis=1)[:,None]
                obs = np.array([int(c) for c in text])
                same = obs[:,None] == self.digits[None,:]
                noise = np.where(same,(self.epsilon/10)/(1-self.epsilon+self.epsilon/10),1.)
                errors += weight*np.sum(gamma*noise); total += weight*len(text)
                for t in range(len(text)-1):
                    v = em[t+1]*be[t+1]; z = sc[t+1]
                    avg = np.bincount(self.group,weights=v,minlength=len(self.names))/self.lengths
                    mass = np.bincount(self.group,weights=al[t]*self.jump_rates(),minlength=len(self.names))
                    free_mass = np.bincount(self.group,weights=al[t]*self.free*self.q,minlength=len(self.names))
                    jumps += weight*mass[:,None]*self.P*avg[None,:]/z
                    free_jumps += weight*np.sum(free_mass[:,None]*self.P*avg[None,:])/z
                    continuation += weight*(1-self.q)*np.dot(al[t,self.left],v[self.right])/z
            self.q = float(np.clip((free_jumps+.5)/(free_jumps+continuation+1),.01,.9))
            self.epsilon = float(np.clip((errors+.5)/(total+1),.001,.2))
            self.P = jumps+.5; self.P /= self.P.sum(axis=1)[:,None]
            trace.append({'iteration':iteration+1,'weighted_log_likelihood':float(ll),**self.parameters()})
        return trace

    def parameters(self):
        return {'q':self.q,'epsilon':self.epsilon,'P':self.P.tolist()}

    def predict(self,masked):
        a = masked.index('?'); g = masked.count('?'); b = a+g
        em,alpha,beta,_ = self.fb(masked)
        completions = [''.join(p) for p in product('0123456789',repeat=g)]
        start = self.transition(alpha[a-1]) if a else self.initial
        mass = np.tile(start,(len(completions),1))
        for j in range(g):
            if j:
                mass = np.array([self.transition(row) for row in mass])
            obs = np.array([int(word[j]) for word in completions])
            mass *= self.epsilon/10+(1-self.epsilon)*(obs[:,None]==self.digits[None,:])
        probs = mass @ beta[b-1]; probs /= probs.sum()
        source_post = []
        for t in range(a,b):
            gamma = alpha[t]*beta[t]; gamma /= gamma.sum()
            source_post.append(np.bincount(self.group,weights=gamma,minlength=len(self.names)).tolist())
        return completions,probs,source_post


def fit_baselines(weighted):
    iid = np.full(10,.5); transitions = np.full((10,10,10),.5)
    for text,w in weighted:
        for c in text: iid[int(c)] += w
        for a,b,c in zip(text,text[1:],text[2:]):transitions[int(a),int(b),int(c)] += w
    return iid/iid.sum(),transitions/transitions.sum(axis=2,keepdims=True)


def baseline_probs(masked,completions,iid,markov):
    a = masked.index('?'); b = a+masked.count('?'); weights = []; independent = []
    for word in completions:
        independent.append(math.prod(iid[int(c)] for c in word))
        bridge = masked[a-2:a]+word+masked[b:b+2]
        weights.append(math.prod(markov[int(x),int(y),int(z)] for x,y,z in zip(bridge,bridge[1:],bridge[2:])))
    p = np.array(independent); m = np.array(weights)
    return p/p.sum(),m/m.sum()


def flank_class(masked,sources):
    a = masked.index('?'); g = masked.count('?'); left = masked[a-4:a]; right = masked[a+g:a+g+4]
    lm = any(left in s for s in sources.values()); rm = any(right in s for s in sources.values())
    single = any(s[i:i+4]==left and s[i+4+g:i+8+g]==right
                 for s in sources.values() for i in range(len(s)-7-g))
    return 'interior' if single else ('join-like' if lm and rm else 'gap-like')


def make_case(book_id,text,start,gap,sources,dev_windows):
    # All metadata and eligibility are derived AFTER redacting the target.
    masked = text[:start]+'?'*gap+text[start+gap:]
    window = masked[start-8:start+gap+8]
    flank = (masked[start-6:start],masked[start+gap:start+gap+6])
    return {'id':f'{book_id}:{start}:{gap}','book_id':book_id,'start':start,'length':gap,
            'masked_window':window,'class':flank_class(window,sources),
            'veto_development_copy':flank in dev_windows[gap]}


def cases(books,split,sources):
    dev_ids = {i for f in split['groups'] if f['role']=='development' for i in f['books']}
    byid = {b['id']:b['digits'] for b in books}; dev_windows = {g:set() for g in (1,2)}
    for bid in dev_ids:
        text = byid[bid]
        for g,windows in dev_windows.items():
            for i in range(6,len(text)-g-5):windows.add((text[i-6:i],text[i+g:i+g+6]))
    inputs = []; gold = {}
    for family in split['groups']:
        if family['role'] != 'reserved':continue
        for bid in family['books']:
            text = byid[bid]
            for gap in (1,2):
                positions = list(range(8,len(text)-gap-7))
                positions.sort(key=lambda i:digest(f'469-mask-v1|{bid}|{len(text)}|{gap}|{i}'.encode()))
                for i in positions[:6]:
                    case = make_case(bid,text,i,gap,sources,dev_windows); case['family']=family['id']
                    inputs.append(case); gold[case['id']] = text[i:i+gap]
    return inputs,gold


def metrics(rows,kind='primary'):
    selected = [r for r in rows if not r['veto_development_copy'] and
                ((r['class']!='interior') if kind=='primary' else (r['class']=='interior'))]
    grouped = defaultdict(list)
    for r in selected:grouped[r['family']].append(r)
    result = {'cases':len(selected),'families':len(grouped),'vetoed':sum(r['veto_development_copy'] for r in rows)}
    result['models'] = {}
    for model in ['copy_splice','iid','markov2','uniform_source']:
        family_scores = []
        for family,rr in sorted(grouped.items()):
            family_scores.append({'family':family,'cases':len(rr),
                'exact':sum(r[model]['exact'] for r in rr)/len(rr),
                'logp_per_digit':sum(r[model]['logp_per_digit'] for r in rr)/len(rr),
                'confident_exact':sum(r[model]['exact'] and r[model]['status']=='confident' for r in rr)/len(rr)})
        result['models'][model] = {'by_family':family_scores,**{
            key:float(np.mean([f[key] for f in family_scores])) if family_scores else None
            for key in ['exact','logp_per_digit','confident_exact']}}
    return result


def score_vector(words,p,truth):
    best = float(p.max()); tied = np.flatnonzero(np.abs(p-best)<=1e-12)
    unique = len(tied)==1; top = words[int(tied[0])]; correct = unique and top==truth
    return {'top':top,'max_p':best,'exact':bool(correct),'map_ties':len(tied),
            'status':'confident' if unique and best>=.8 else 'ambiguous',
            'logp_per_digit':math.log(float(p[words.index(truth)]))/len(truth),
            'probabilities':p.tolist()}


def evaluate(books,sources,split,trace_out=False,latent=None):
    byid = {b['id']:b['digits'] for b in books}; weighted = []
    for f in split['groups']:
        if f['role']=='development':weighted.extend((byid[i],1/len(f['books'])) for i in f['books'])
    if not weighted:raise ValueError('No development family: frozen split cannot fit.')
    model = CopySplice(sources); trace = model.fit(weighted)
    iid,markov = fit_baselines(weighted)
    ablation = CopySplice(sources,q=model.q,epsilon=model.epsilon)
    inputs,gold = cases(books,split,sources); rows = []; payload = []
    for case in inputs:
        if case['veto_development_copy']:
            rows.append(case);continue
        words,p,post = model.predict(case['masked_window'])
        _,uniform,_ = ablation.predict(case['masked_window'])
        pi,pm = baseline_probs(case['masked_window'],words,iid,markov)
        truth = gold[case['id']]
        row = {**case,'truth':truth,'source_posterior':post}
        for key,prob in [('copy_splice',p),('iid',pi),('markov2',pm),('uniform_source',uniform)]:
            row[key] = score_vector(words,prob,truth)
        rows.append(row)
        if latent and case['book_id'] in latent:
            for delta,prob in enumerate(post):
                position = case['start']+delta
                if position in latent[case['book_id']]:
                    actual = latent[case['book_id']][position]
                    top = int(np.argmax(prob)); maximum = max(prob)
                    exact = sum(abs(x-maximum)<=1e-12 for x in prob)==1 and top==actual
                    payload.append({'case':case['id'],'position':position,'expected_symbol':actual,
                                    'predicted_symbol':top,'exact':exact,'posterior':prob})
    primary = metrics(rows); interior = metrics(rows,'interior')
    valid = primary['families']>=3 and primary['cases']>=30
    m = primary['models']; structural = valid and m['copy_splice']['exact']>=.5 and all(
        m['copy_splice']['exact']-m[b]['exact']>=.10 and
        m['copy_splice']['logp_per_digit']-m[b]['logp_per_digit']>=.10 for b in ['iid','markov2'])
    result = {'model':model.parameters(),'training_trace':trace,'split':split,'primary':primary,
              'interior':interior,'structural_gate':bool(structural),'valid_sample_gate':valid,
              'payload':{'count':len(payload),'correct':sum(x['exact'] for x in payload),
                         'accuracy':sum(x['exact'] for x in payload)/len(payload) if payload else None,
                         'cases':payload}}
    if trace_out:result.update(inputs=inputs,gold=gold,rows=rows)
    return result,rows


def synthetic_pair(books,split,sources,parameters,replicate):
    protocol = load(DATA/'protocol.json'); rng = random.Random(protocol['controls']['seed']+replicate)
    names = list(sources); byid = {b['id']:b for b in books}; positive=[]; null=[]; latent={}; lineage={}; diagnostics=[]
    for family in split['groups']:
        members = sorted(family['books'],key=lambda i:(-len(byid[i]['digits']),int(i)))
        root = members[0]; target = len(byid[root]['digits'])
        message = protocol['controls']['messages'][rng.randrange(len(protocol['controls']['messages']))]
        symbols = [int(bits[i:i+2],2) for bits in [''.join(f'{ord(c):08b}' for c in message)] for i in range(0,len(bits),2)]
        fragments=[]; position=0; at=0; roots={}; edited=0
        while position<target:
            source_id = symbols[at%len(symbols)]; value=sources[names[source_id]]; offset=rng.randrange(len(value)); length=1
            while rng.random()>parameters['q'] and length<len(value)-offset and position+length<target:length+=1
            length=min(length,len(value)-offset,target-position); fragment=value[offset:offset+length]; out=[]
            for digit in fragment:
                c = str(rng.randrange(10)) if rng.random()<parameters['epsilon'] else digit
                edited += c!=digit;out.append(c)
            fragments.append(''.join(out)); roots[position]=source_id;position+=length;at+=1
        assembled=''.join(fragments); perm=list(range(len(fragments)));rng.shuffle(perm)
        shuffled=''.join(fragments[i] for i in perm)
        assert list(roots.values())==[symbols[i%len(symbols)] for i in range(len(roots))]
        latent[root]=roots
        for bid in members:
            length=len(byid[bid]['digits']); start=0 if bid==root else rng.randrange(target-length+1)
            positive.append({'id':bid,'digits':assembled[start:start+length]})
            null.append({'id':bid,'digits':shuffled[start:start+length]});lineage[bid]=family['id']
        diagnostics.append({'family':family['id'],'root':root,'message':message,'source_symbols':list(roots.values()),
                            'fragment_lengths':list(map(len,fragments)),'root_edits':edited,'root_length':target,
                            'null_fragment_order':perm,'plant_oracle_verified':True})
    return positive,null,latent,lineage,diagnostics


def reuse_description(books):
    owners=defaultdict(set)
    for b in books:
        for word in word_bits(b['digits']):owners[word].add(b['id'])
    covered=total=0
    for b in books:
        index=word_bits(b['digits']);bits=reduce(int.__or__,(v for k,v in index.items() if len(owners[k])>1),0)
        covered+=bits.bit_count();total+=len(b['digits'])
    return {'digits':total,'shared_12_covered':covered,'fraction':covered/total,
            'duplicate_text_count':len(books)-len({b['digits'] for b in books})}


def freeze():
    names=['scripts/hellgate_assembly_v1.py','scripts/replay_hellgate_assembly_v1.py',
           'tests/test_hellgate_assembly_v1.py']+[str(p.relative_to(ROOT)) for p in sorted(DATA.glob('*.json')) if p.name!='frozen.json']
    manifest={'base_commit':'fc76070','status':'Frozen before training or scoring this new assembly model.',
              'sha256':{name:digest((ROOT/name).read_bytes()) for name in names}}
    path=DATA/'frozen.json'
    if path.exists():raise FileExistsError('Freeze already exists; no silent overwrite.')
    dump(path,manifest); print('Frozen',len(names),'files; SHA256',digest(path.read_bytes()))


def verify_frozen():
    for name,expected in load(DATA/'frozen.json')['sha256'].items():
        assert digest((ROOT/name).read_bytes())==expected,name


def run():
    verify_frozen(); books=load(DATA/'books.json');sources=load(DATA/'sources.json');split=load(DATA/'split.json')
    protocol=load(DATA/'protocol.json'); OUT.mkdir(parents=True,exist_ok=True)
    if (OUT/'decision.json').exists():raise FileExistsError('Results already exist; use clean replay.')
    actual,rows=evaluate(books,sources,split,trace_out=True)
    dump(OUT/'masked_inputs.json',actual.pop('inputs'));dump(OUT/'gold.json',actual.pop('gold'));actual.pop('rows')
    dump(OUT/'heldout_predictions.json.gz',rows);dump(OUT/'heldout_scores.json',actual)
    print('Real held-out scores saved; no semantic interpretation until controls.',flush=True)
    paired=[];summary=[]
    for r in range(protocol['controls']['paired_replicates']):
        pos,neg,latent,lineage,generation=synthetic_pair(books,split,sources,actual['model'],r)
        psplit=families(pos,lineage);nsplit=families(neg,lineage)
        p,pr=evaluate(pos,sources,psplit,latent=latent);n,nr=evaluate(neg,sources,nsplit)
        def gain(x):
            m=x['primary']['models'];a=m['copy_splice']['exact'];b=m['uniform_source']['exact']
            return None if a is None or b is None else a-b
        pg,ng=gain(p),gain(n);difference=None if pg is None or ng is None else pg-ng
        passed=(p['valid_sample_gate'] and n['valid_sample_gate'] and p['payload']['count']>=10 and
                p['payload']['accuracy']>=.8 and difference is not None and difference>=.1)
        item={'replicate':r,'planted':p,'source_only':n,'difference_in_source_order_gain':difference,
              'message_gate_passed':bool(passed),'generation':generation,
              'matching':{'planted':reuse_description(pos),'source_only':reuse_description(neg)}}
        paired.append(item);summary.append({'replicate':r,'pass':bool(passed),'difference':difference,
            'payload_count':p['payload']['count'],'payload_accuracy':p['payload']['accuracy'],
            'positive_cases':p['primary']['cases'],'negative_cases':n['primary']['cases']})
        dump(OUT/'controls'/f'{r:02d}.json.gz',{'inputs':{'planted':pos,'source_only':neg},'result':item,
                                              'predictions':{'planted':pr,'source_only':nr}})
        dump(OUT/'checkpoint.json',{'completed_replicates':r+1,'next_command':'Rerun in fresh replay copy; completed jobs retained for audit.',
                                   'no_tuning':True,'summary':summary})
        print(f'Controls {r+1}/30: gate={passed}, payload={p["payload"]["accuracy"]}, order-gain delta={difference}',flush=True)
    qualified=sum(x['pass'] for x in summary)>=24
    decision={'experiment':'hellgate_assembly_v1','message_qualification_passes':sum(x['pass'] for x in summary),
              'required_passes':24,'message_gate':qualified,'structural_gate':actual['structural_gate'],
              'real_valid_sample_gate':actual['valid_sample_gate'],'real_reuse':reuse_description(books),
              'controls':summary,'translation_validated':False,'absence_of_message_proved':False,
              'decision':'Assembly prediction assessed; no semantic classification. Stop without tuning.' if not qualified else
                         'Qualified only for the planted encoding; no real-language attribution from recovery alone.',
              'scope':'Held-out evaluation of the new assembly rule, not blind rediscovery of calculator source.',
              'priority_utterances_loaded':False,'claim_84_percent_verified':False,'pushed':False}
    dump(OUT/'decision.json',decision);dump(OUT/'control_scores.json.gz',paired)
    print(json.dumps(decision),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['prepare','freeze','run']);args=parser.parse_args()
    {'prepare':prepare,'freeze':freeze,'run':run}[args.command]()
