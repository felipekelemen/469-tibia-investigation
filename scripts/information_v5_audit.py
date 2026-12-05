#!/usr/bin/env python3
"""Descriptive raw-corpus audit; no plaintext fitting or origin classification."""
import argparse
from collections import Counter,defaultdict
import hashlib
import json
import math
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]


def load(path):return json.loads((ROOT/path).read_text())

def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def priority_sources():
    records={r['id']:r for r in load('data/source_validation_inventory.json')}
    result={name:{'groups':re.findall(r'[0-9]+',records[name]['text'])} for name in ('knightmare_2012','avar_tar_poem')}
    result['chayenne_2009']={'groups':[records['chayenne_2009_part'+str(i)]['text'] for i in (1,2)]}
    return result


def index(strings,k):
    out=defaultdict(list)
    for b,s in enumerate(strings):
        for pos in range(len(s)-k+1):out[s[pos:pos+k]].append((b,pos))
    return out


def runs(mask):
    start=None;out=[]
    for i,v in enumerate(list(mask)+[True]):
        if not v and start is None:start=i
        elif v and start is not None:out.append((start,i));start=None
    return out


def components(edges,n):
    adj=[set() for _ in range(n)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    unseen=set(range(n));groups=[]
    while unseen:
        stack=[min(unseen)];group=set()
        while stack:
            b=stack.pop()
            if b in group:continue
            group.add(b);stack.extend(adj[b]-group)
        unseen-=group;groups.append(sorted(group))
    return sorted(groups,key=lambda x:(-len(x),x))


def reuse(strings,k):
    idx=index(strings,k);masks=[[False]*len(s) for s in strings];edges=set();context=[]
    for gram,hits in idx.items():
        owners=sorted({b for b,_ in hits})
        if len(owners)>1:
            edges.update((owners[0],b) for b in owners[1:])
            for b,pos in hits:masks[b][pos:pos+k]=[True]*k
        left={strings[b][p-1] if p else '^' for b,p in hits}
        right={strings[b][p+k] if p+k<len(strings[b]) else '$' for b,p in hits}
        il=left-{'^'};ir=right-{'$'}
        if len(hits)>1:
            context.append(dict(digits=gram,occurrences=len(hits),book_ids=owners,left=sorted(left),right=sorted(right),
                internal_branch_product=len(il)*len(ir),internal_two_sided=len(il)>1 and len(ir)>1,
                boundary_inclusive_two_sided=len(left)>1 and len(right)>1,
                hits=[{'book_id':b,'offset':pos} for b,pos in hits]))
    branching=[r for r in context if r['internal_two_sided']]
    return dict(k=k,windows=sum(map(len,idx.values())),distinct_types=len(idx),
        once_in_corpus_types=sum(len(h)==1 for h in idx.values()),
        multi_book_types=sum(len({b for b,_ in h})>1 for h in idx.values()),
        covered_digits_in_other_books=sum(sum(m) for m in masks),total_digits=sum(map(len,strings)),
        per_book_covered=[sum(m) for m in masks],components=components(edges,len(strings)),
        repeated_types=len(context),two_sided_internal_types=len(branching),
        two_sided_including_boundary_types=sum(r['boundary_inclusive_two_sided'] for r in context),
        branching_examples=sorted(branching,key=lambda r:(-r['internal_branch_product'],-len(r['book_ids']),r['digits']))[:20])


def split_mask(strings,train_ids,test_ids,k):
    seen={g for g in index([strings[b] for b in train_ids],k)};rows=[];fragments=[]
    for b in test_ids:
        s=strings[b];mask=[False]*len(s);matches=0
        for p in range(len(s)-k+1):
            if s[p:p+k] in seen:mask[p:p+k]=[True]*k;matches+=1
        rr=runs(mask)
        for a,z in rr:
            if z-a>=k:fragments.append(dict(book_id=str(b),start=a,end=z,digits=s[a:z]))
        rows.append(dict(book_id=b,length=len(s),matched_windows=matches,covered_digits=sum(mask),unmasked_digits=len(s)-sum(mask),
            unmasked_runs=[{'start':a,'end':z} for a,z in rr]))
    return dict(k=k,train_ids=train_ids,test_ids=test_ids,rows=rows,
        total_heldout_digits=sum(r['length'] for r in rows),covered_digits=sum(r['covered_digits'] for r in rows),
        all_unmasked_digits=sum(r['unmasked_digits'] for r in rows),
        eligible_fragment_count=len(fragments),eligible_fragment_digits=sum(len(f['digits']) for f in fragments),eligible_fragments=fragments)


def entropy(strings,order):
    counts=Counter((s[i-order:i],s[i]) for s in strings for i in range(order,len(s)))
    totals=Counter()
    for (context,c),n in counts.items():totals[context]+=n
    den=sum(counts.values())
    return {'order':order,'transitions':den,'contexts':len(totals),'plugin_bits':None if not den else -sum(n/den*math.log2(n/totals[a]) for (a,c),n in counts.items())}


def descriptors(strings):
    lags=[]
    for lag in (1,2,5,10,20,50):
        pairs=[(int(s[i]),int(s[i+lag])) for s in strings for i in range(len(s)-lag)]
        n=len(pairs)
        if not n:lags.append({'lag':lag,'pairs':0,'equal_fraction':None,'pearson_numeric_labels':None});continue
        mx=sum(a for a,b in pairs)/n;my=sum(b for a,b in pairs)/n
        vx=sum((a-mx)**2 for a,b in pairs);vy=sum((b-my)**2 for a,b in pairs)
        cov=sum((a-mx)*(b-my) for a,b in pairs)
        lags.append({'lag':lag,'pairs':n,'equal_fraction':sum(a==b for a,b in pairs)/n,'pearson_numeric_labels':cov/math.sqrt(vx*vy) if vx*vy else None})
    top={c:(i,0) for i,c in enumerate('1234567890')}
    pad={str(i+1):(i%3,i//3) for i in range(9)};pad['0']=(.5,-1)
    pairs=Counter((s[i],s[i+1]) for s in strings for i in range(len(s)-1));n=sum(pairs.values())
    distances={name:sum(count*math.dist(layout[a],layout[b]) for (a,b),count in pairs.items())/n if n else None for name,layout in [('top_row',top),('keypad',pad)]}
    return dict(frames=len(strings),digits=sum(map(len,strings)),digit_counts=dict(sorted(Counter(''.join(strings)).items())),
        entropy=[entropy(strings,i) for i in range(3)],lags=lags,mean_key_distance=distances)


def workbook_comparison():
    original={b['id']:b for b in load('data/normalized_books.json')};cmap=load('data/normalized_code_map.json');out=[]
    code_counts=Counter(c for b in original.values() for c in b['codes'])
    for w in load('data/information_v5/workbook_extracts.json'):
        selected={s['name']:s for s in w['selected_sheets']};books=selected['Books']['rows'];mismatches=[];ids=[]
        for row in books:
            c={v['column_name']:v['value'] for v in row['cells'].values()};b=original[c['BookID']];ids.append(c['BookID'])
            for col,want in [('Digits',b['digits']),('DecodedBase',b['symbols']),('DigitsLen',str(len(b['digits']))),('BaseLen',str(len(b['codes']))),('InsertedZeros',str(len(b['omitted_zero_code_indices'])))]:
                if c[col]!=want:mismatches.append(dict(book_id=b['id'],column=col,got=c[col],expected=want))
        code_rows=selected.get('DigitCodeMap_Auto',{}).get('rows',[]);maps=[];counts=[];codes=[]
        for row in code_rows:
            c={v['column_name']:v['value'] for v in row['cells'].values()};codes.append(c['Code'])
            if cmap.get(c['Code'])!=c['Letter']:maps.append(c)
            if int(c['Count'])!=code_counts[c['Code']]:counts.append(c)
        out.append(dict(upstream_path=w['upstream_path'],sha256=w['sha256'],sheet_count=w['sheet_count'],books=len(books),
            all_ids_once=Counter(ids)==Counter(original.keys()),book_value_mismatches=mismatches,map_rows=len(code_rows),
            map_all_codes_once=Counter(codes)==Counter(cmap.keys()) if code_rows else None,map_label_mismatches=maps,map_count_mismatches=counts,
            selected_formula_cells=sum(v['formula'] is not None for s in selected.values() for row in s['rows'] for v in row['cells'].values()),
            digit_cell_types=dict(Counter(v['type'] for row in books for v in row['cells'].values() if v['column_name']=='Digits'))))
    return out


def calculate():
    p=load('data/information_v5/protocol.json');raw=load(p['raw_source']);strings=raw if isinstance(raw,list) else [raw[str(i)] for i in range(len(raw))]
    assert len(strings)==70 and sum(map(len,strings))==11263
    normalized=load('data/normalized_books.json');assert strings==[b['digits'] for b in normalized]
    splits=[]
    for split in p['splits']:
        for k in p['k_values']:
            splits.append(dict(name=split['name'],**split_mask(strings,list(range(split['train_end'])),list(range(split['test_start'],70)),k)))
    historic=next(r for r in splits if r['name']=='historic56_14' and r['k']==12)
    assert historic['eligible_fragments']==load('data/normalized_splits.json')['fragment_protocol']['eligible_fragments']
    containments=[[i,j] for i,s in enumerate(strings) for j,t in enumerate(strings) if i!=j and s in t]
    priority=priority_sources();stats={'books':descriptors(strings)};occurrences=[]
    for name,source in priority.items():
        # Existing displayed groups are frames here; no implicit cross-punctuation adjacency.
        stats[name]=descriptors(source['groups'])
        for g in dict.fromkeys(source['groups']):
            hits=[]
            for b,s in enumerate(strings):
                pos=s.find(g)
                while pos>=0:hits.append({'book_id':b,'offset':pos});pos=s.find(g,pos+1)
            occurrences.append(dict(source=name,digits=g,hits=hits))
    return dict(stage=p['stage'],raw_books=70,raw_digits=11263,unique_whole_books=len(set(strings)),containments=containments,
        contained_book_ids=sorted({i for i,j in containments}),reuse=[reuse(strings,k) for k in p['k_values']],splits=splits,
        descriptors=stats,priority_occurrences=occurrences,workbooks=workbook_comparison(),
        translation_validated=False,origin_classification_performed=False,effective_independent_sample_size=None,
        scope='Descriptive inventory and mechanical comparison. Reuse does not identify its authoring cause; no meaning/origin probability inferred.')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args();result=calculate();path=ROOT/'results/information_v5_audit.json'
    if args.write:
        assert not path.exists();path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    else:assert result==json.loads(path.read_text());print('Raw audit and workbook extracted-cell comparisons reproduced.')
