#!/usr/bin/env python3
"""Unknown-text lexical attack on prefix tables with a consistently encoded space."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from math import factorial
from pathlib import Path
import random
import string
from round35_fixtures import body,words
from round44_experiment import ROOT,load,save,verify,setup,source_inputs,null_sample
from round44_radix_substitution import solve
from round47_experiment import split_digits
from round48_spaceboard import PREFIXES,cells,raw_frames,parse_cells,split_words,encode,transfer


def model():return setup(load('data/round44_protocol.json'))


def short_characters(streams):
    counts=Counter(''.join(s.strip() for s in streams))
    return sorted(string.ascii_uppercase+' ',key=lambda c:(-counts[c],c))[:8]


def draw_key(prefixes,design,short,rng):
    alphabet=string.ascii_uppercase+' ';board=cells(prefixes)
    if design=='uniform':return dict(zip(alphabet,rng.sample(board,27)))
    if design!='frequent_short':raise ValueError(design)
    small=[c for c in board if len(c)==1];large=[c for c in board if len(c)==2]
    return dict(list(zip(short,rng.sample(small,8)))+
                list(zip([c for c in alphabet if c not in short],rng.sample(large,19))))


def prepare_fixtures(p,lexicon,streams):
    rng=random.Random(p['qualification']['seed']);sources=source_inputs();fixtures=[]
    occupied={path:set() for path in p['qualification']['sources']}
    for name in ['data/round46_fixtures.json','data/round47_fixtures.json']:
        for f in load(name):occupied[f['source']].update(range(f['word_offset'],f['word_offset']+len(f['words'])))
    short=short_characters(streams)
    for path in p['qualification']['sources']:
        stream=[w.upper() for w in words(body(path))]
        for profile in p['sources']:
            lengths=list(map(len,sources[profile]['groups']))
            budgets=lengths if profile=='chayenne_2009' else [sum(lengths)]
            for design in p['qualification']['designs']:
                for _ in range(p['qualification']['per_author_profile_design']):
                    chosen=None
                    for attempt in range(100):
                        prefixes=rng.choice(PREFIXES);key=draw_key(prefixes,design,short,rng)
                        costs={w:sum(len(key[c]) for c in w) for w in set(stream)}
                        starts=list(range(len(stream)-60));rng.shuffle(starts)
                        for start in starts:
                            word_frames=[[]];size=0;frame=0
                            for word in stream[start:start+60]:
                                size+=costs[word]+(len(key[' ']) if word_frames[-1] else 0)
                                word_frames[-1].append(word)
                                if size>budgets[frame]:break
                                if size==budgets[frame]:
                                    if frame==len(budgets)-1:break
                                    frame+=1;size=0;word_frames.append([])
                            if frame!=len(budgets)-1 or size!=budgets[-1]:continue
                            window=[w for f in word_frames for w in f];span=set(range(start,start+len(window)))
                            if span&occupied[path] or not all(w in lexicon for w in window):continue
                            if any(' '+' '.join(window)+' ' in text for text in streams):continue
                            raw=encode(word_frames,key,prefixes)
                            groups=raw if profile=='chayenne_2009' else split_digits(raw[0],lengths)
                            if profile=='knightmare_2012' and groups[5]!='0':continue
                            chosen=dict(id=len(fixtures),source=path,word_offset=start,profile=profile,design=design,
                                words=window,word_frames=word_frames,text_frames=[' '.join(f) for f in word_frames],
                                prefixes=list(prefixes),space_cell=key[' '],encoding_key=key,groups=groups,key_draws=attempt+1)
                            occupied[path].update(span);break
                        if chosen:break
                    assert chosen is not None,(path,profile,design)
                    fixtures.append(chosen)
    return fixtures


def prepare_nulls(p):
    rng=random.Random(p['nulls']['seed']);sources=source_inputs();rows=[]
    for source in p['sources']:
        for family in p['nulls']['families']:
            for index in range(p['nulls']['per_family']):
                rows.append(dict(source=source,family=family,index=index,groups=null_sample(sources[source]['groups'],family,rng)))
    return rows


def frame_words(flat,symbol_frames):
    result=[];offset=0
    for frame in symbol_frames:result.append(flat[offset:offset+len(frame)]);offset+=len(frame)
    assert offset==len(flat)
    return result


def language_score(word_frames,scorer):
    return sum(scorer(frame)*len(frame) for frame in word_frames)/sum(map(len,word_frames))


def candidate_rank(c):return (-c['score'],c['text_frames'],c['prefixes'],c['space_cell'])


def digest_texts(texts):return hashlib.sha256(json.dumps(sorted(texts),separators=(',',':')).encode()).hexdigest()


def scan(source,groups,bank,scorer,p):
    frames=raw_frames(source,groups);fits=[];all_texts=set();candidates=[]
    for prefixes in PREFIXES:
        parsed=parse_cells(frames,prefixes);board=cells(prefixes)
        observed={c for f in parsed for c in f} if parsed is not None else set()
        missing=[c for c in board if c not in observed]
        choices=[board] if parsed is None else [[c] for c in board if c in observed]+([missing] if missing else [])
        choices.sort()
        for aliases in choices:
            space=aliases[0];structure=split_words(parsed,space)
            fit=dict(prefixes=list(prefixes),space_choices=aliases,structure_status=structure['status'],
                     status=structure['status'],complete=True,nodes=0,solutions_found=0,best_found=[])
            if structure['status']=='valid':
                symbols=[w for f in structure['symbol_frames'] for w in f]
                result=solve(symbols,bank,**p['search_limits']);found=set();ranked=[]
                for solution in result['solutions']:
                    wf=frame_words(solution['words'],structure['symbol_frames']);text=[' '.join(f) for f in wf]
                    row=dict(prefixes=list(prefixes),space_cell=space,space_choices=aliases,
                             space_observed=structure['space_observed'],word_frames=wf,text_frames=text,
                             observed_cell_mapping={c:solution['key'][str(i)] for i,c in enumerate(structure['observed_cells'])},
                             score=language_score(wf,scorer))
                    found.add(tuple(text));ranked.append(row)
                ranked.sort(key=candidate_rank)
                fit.update({k:result[k] for k in ['status','complete','nodes','solutions_found','initial_domain_sizes']})
                fit.update(observed_cells=structure['observed_cells'],space_observed=structure['space_observed'],
                           word_lengths=[[len(w) for w in f] for f in structure['symbol_frames']],
                           unused_board_completions_per_observed_key_and_space=factorial(27-len(structure['observed_cells'])),
                           found_plaintexts_sha256=digest_texts(found),best_found=ranked[:5])
                all_texts.update(found);candidates.extend(ranked[:5])
            fits.append(fit)
    assert sum(len(f['space_choices']) for f in fits)==1260
    selected=min(candidates,key=candidate_rank) if candidates else None
    complete=all(f['complete'] for f in fits)
    return dict(source=source,groups=groups,configurations=fits,selected=selected,
                best_found_score=None if selected is None else selected['score'],complete=complete,
                status='sat_complete' if complete and selected else 'unsat' if complete else 'incomplete',
                distinct_found_texts=len(all_texts),found_texts_are_exhaustive=complete,
                found_plaintexts_sha256=digest_texts(all_texts),
                structural_choices=1260,solver_calls=sum(f['structure_status']=='valid' for f in fits),
                capped_fits=sum(not f['complete'] for f in fits)),all_texts


def qualification_metrics(f,row,found):
    truth=tuple(f['text_frames']);c=row['selected']
    truefit=next(x for x in row['configurations'] if x['prefixes']==f['prefixes'] and f['space_cell'] in x['space_choices'])
    return dict(truth_found=truth in found,best_found_exact=c is not None and tuple(c['text_frames'])==truth,
        complete_unique_recovery=row['complete'] and len(found)==1 and truth in found,
        true_structure_best_exact=bool(truefit['best_found']) and tuple(truefit['best_found'][0]['text_frames'])==truth,
        correct_prefix=c is not None and c['prefixes']==f['prefixes'],
        correct_space_identified=c is not None and c['space_observed'] and c['space_cell']==f['space_cell'],
        true_structure_complete=truefit['complete'],any_cap=not row['complete'])


def summarize_qualification(rows,p):
    result=[]
    for source in p['sources']:
        for design in p['qualification']['designs']:
            chosen=[r for r in rows if (r['source'],r['design'])==(source,design)]
            result.append(dict(source=source,design=design,samples=len(chosen),
                **{k:sum(bool(r['metrics'][k]) for r in chosen) for k in chosen[0]['metrics']}))
    return result


def summarize_nulls(rows,targets,p):
    actual={r['source']:r for r in targets};summaries=[]
    for source in p['sources']:
        for family in p['nulls']['families']:
            chosen=[r for r in rows if (r['source'],r['family'])==(source,family)]
            score=actual[source]['best_found_score']
            hits=None if score is None else sum(r['best_found_score'] is not None and r['best_found_score']>=score for r in chosen)
            summaries.append(dict(source=source,family=family,samples=len(chosen),
                with_lexical_witness=sum(r['selected'] is not None for r in chosen),
                incomplete=sum(not r['complete'] for r in chosen),
                unresolved_without_witness=sum(not r['complete'] and r['selected'] is None for r in chosen),
                real_score=score,score_hits=hits,plus_one_upper_tail=None if hits is None else (hits+1)/(len(chosen)+1)))
    return summaries


def initialize_worker():
    global BANK,SCORER,PROTOCOL
    _,BANK,SCORER,_=model();PROTOCOL=load('data/round48_protocol.json')


def worker(task):
    kind,item=task;source=item['profile'] if kind=='qualification' else item['source']
    row,found=scan(source,item['groups'],BANK,SCORER,PROTOCOL)
    if kind=='qualification':row.update(fixture=item['id'],design=item['design'],metrics=qualification_metrics(item,row,found))
    elif kind=='nulls':row.update(family=item['family'],index=item['index'])
    else:
        c=row['selected'];row['transfer_without_refitting']=None if c is None else {
            s:transfer(s,v['groups'],c['prefixes'],c['space_cell'],c['observed_cell_mapping'],c['space_observed'])
            for s,v in source_inputs().items() if s!=source}
    return row


def calculate(output=None):
    verify('data/round48_execution_manifest.json');p=load('data/round48_protocol.json');sources=source_inputs();result={}
    tasks={'qualification':load('data/round48_fixtures.json'),
           'targets':[dict(source=s,groups=sources[s]['groups']) for s in p['sources']],
           'nulls':load('data/round48_null_inputs.json')}
    with ProcessPoolExecutor(max_workers=4,initializer=initialize_worker) as pool:
        for kind,inputs in tasks.items():
            rows=[]
            for i,row in enumerate(pool.map(worker,[(kind,item) for item in inputs],chunksize=1)):
                rows.append(row);print(kind,i+1,'/',len(inputs),row['source'],row['status'],row['distinct_found_texts'],flush=True)
            value=dict(rows=rows)
            if kind=='qualification':value['summaries']=summarize_qualification(rows,p)
            elif kind=='nulls':value['summaries']=summarize_nulls(rows,result['targets']['rows'],p)
            else:value['translation_validated']=False
            result[kind]=value
            if output:
                path=Path(output)/('round48_'+kind+'.json')
                if path.exists():raise ValueError('Refusing to overwrite '+str(path))
                path.write_text(json.dumps(value,indent=2)+'\n')
            print(json.dumps(value.get('summaries',[])),flush=True)
    return result


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--prepare',action='store_true');args=ap.parse_args()
    if args.prepare:
        p=load('data/round48_protocol.json');lex,bank,scorer,streams=model()
        save('data/round48_fixtures.json',prepare_fixtures(p,lex,streams));save('data/round48_null_inputs.json',prepare_nulls(p))
        save('data/round48_model_manifest.json',dict(lexicon_size=len(lex),lexicon_sha256=hashlib.sha256('\n'.join(sorted(lex)).encode()).hexdigest(),
            frequent_short_characters=short_characters(streams),model_protocol='data/round44_protocol.json'))
        print('60 natural fixtures and 114 null messages prepared without solver output.')
    else:calculate(ROOT/'results')
