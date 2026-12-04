#!/usr/bin/env python3
"""Paired recovery and individual/shared-key attacks with optional terminal spaces."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import random
from round35_fixtures import body,words
from round44_experiment import ROOT,load,save,verify,source_inputs,null_sample
from round47_experiment import split_digits
from round48_experiment import model,short_characters,draw_key
from round49_terminal import PREFIXES,encode,scan,transfer

CHAY='chayenne_2009';KNIGHT='knightmare_2012';MODES=[CHAY,KNIGHT,'joint']


def compact_save(path,value):
    destination=ROOT/path
    if destination.exists():raise ValueError('Refusing to overwrite '+str(destination))
    destination.write_text(json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n')


def views(item):
    c=item['chayenne_groups'];k=[''.join(item['knightmare_groups'])]
    return {CHAY:c,KNIGHT:k,'joint':c+k}


def find_window(stream,key,budgets,terminal,occupied,lex,training,rng,knight_lengths=None):
    targets=[n-(len(key[' ']) if end else 0) for n,end in zip(budgets,terminal)]
    costs={w:sum(len(key[c]) for c in w) for w in set(stream)}
    starts=list(range(len(stream)-60));rng.shuffle(starts)
    for start in starts:
        wf=[[]];frame=0;size=0
        for w in stream[start:start+60]:
            size+=costs[w]+(len(key[' ']) if wf[-1] else 0);wf[-1].append(w)
            if size>targets[frame]:break
            if size==targets[frame]:
                if frame==len(targets)-1:break
                frame+=1;size=0;wf.append([])
        if frame!=len(targets)-1 or size!=targets[-1]:continue
        window=[w for f in wf for w in f];span=set(range(start,start+len(window)))
        if span&occupied or not all(w in lex for w in window):continue
        if any(' '+' '.join(window)+' ' in text for text in training):continue
        if knight_lengths:
            raw=''.join(key[c] for c in ' '.join(wf[0]))+(key[' '] if terminal[0] else '')
            if split_digits(raw,knight_lengths)[5]!='0':continue
        return dict(word_offset=start,words=window,word_frames=wf),span
    return None,None


def prepare_fixtures(p,lex,training):
    rng=random.Random(p['qualification']['seed']);sources=source_inputs();out=[]
    occupied={path:set() for path in p['qualification']['sources']}
    for name in ['data/round46_fixtures.json','data/round47_fixtures.json','data/round48_fixtures.json']:
        for f in load(name):occupied[f['source']].update(range(f['word_offset'],f['word_offset']+len(f['words'])))
    short=short_characters(training);cl=list(map(len,sources[CHAY]['groups']));kl=list(map(len,sources[KNIGHT]['groups']))
    for path in p['qualification']['sources']:
        stream=[w.upper() for w in words(body(path))]
        for design in p['qualification']['designs']:
            for _ in range(p['qualification']['per_author_design']):
                flags=p['qualification']['terminal_patterns'][len(out)%8]
                chosen=None
                for attempt in range(100):
                    prefixes=rng.choice(PREFIXES);key=draw_key(prefixes,design,short,rng)
                    c,cs=find_window(stream,key,cl,flags[:2],occupied[path],lex,training,rng)
                    if c is None:continue
                    k,ks=find_window(stream,key,[sum(kl)],flags[2:],occupied[path]|cs,lex,training,rng,kl)
                    if k is None:continue
                    wf=c['word_frames']+k['word_frames'];raw=encode(wf,key,prefixes,flags)
                    chosen=dict(id=len(out),source=path,design=design,windows={CHAY:c,KNIGHT:k},word_frames=wf,
                        wire_text_frames=[' '.join(f)+(' ' if end else '') for f,end in zip(wf,flags)],
                        prefixes=list(prefixes),space_cell=key[' '],encoding_key=key,terminal_spaces=flags,
                        chayenne_groups=raw[:2],knightmare_groups=split_digits(raw[2],kl),key_draws=attempt+1)
                    occupied[path].update(cs|ks);break
                assert chosen is not None,(path,design,len(out));out.append(chosen)
    return out


def fixed_last_shuffle(groups,ending_indices,rng):
    protected={groups[i] for i in ending_indices};mapping={}
    for group in dict.fromkeys(groups):
        if group=='0':mapping[group]=group;continue
        chars=list(group[:-1] if group in protected else group)
        while True:
            rng.shuffle(chars);new=''.join(chars)+(group[-1] if group in protected else '')
            if len(new)==1 or new[0]!='0':break
        mapping[group]=new
    return [mapping[g] for g in groups]


def prepare_nulls(p):
    rng=random.Random(p['nulls']['seed']);sources=source_inputs();rows=[]
    for family in p['nulls']['families']:
        for index in range(p['nulls']['per_family']):
            c=sources[CHAY]['groups'];k=sources[KNIGHT]['groups']
            if family=='shuffle_preserve_frame_last_digit':
                cg=fixed_last_shuffle(c,[0,1],rng);kg=fixed_last_shuffle(k,[len(k)-1],rng)
            else:cg=null_sample(c,family,rng);kg=null_sample(k,family,rng)
            rows.append(dict(family=family,index=index,chayenne_groups=cg,knightmare_groups=kg))
    return rows


def recovery(f,fits,found):
    truth=f['wire_text_frames'];c=fits[CHAY]['selected'];k=fits[KNIGHT]['selected'];j=fits['joint']['selected']
    ce=c is not None and c['wire_text_frames']==truth[:2];ke=k is not None and k['wire_text_frames']==truth[2:]
    je=j is not None and j['wire_text_frames']==truth
    return dict(individual_chayenne_exact=ce,individual_knightmare_exact=ke,individual_both_exact=ce and ke,
        joint_both_exact=je,joint_chayenne_exact=j is not None and j['wire_text_frames'][:2]==truth[:2],
        joint_knightmare_exact=j is not None and j['wire_text_frames'][2:]==truth[2:],
        joint_truth_found=tuple(truth) in found['joint'],
        joint_unique_recovery=fits['joint']['complete'] and fits['joint']['distinct_found_texts']==1 and je,
        joint_limited=not fits['joint']['complete'],individual_any_limited=not(fits[CHAY]['complete'] and fits[KNIGHT]['complete']),
        individual_chayenne_truth_found=tuple(truth[:2]) in found[CHAY],individual_knightmare_truth_found=tuple(truth[2:]) in found[KNIGHT])


def summarize_qualification(rows,p):
    summaries=[]
    for design in p['qualification']['designs']:
        chosen=[r for r in rows if r['design']==design]
        summaries.append(dict(design=design,pairs=len(chosen),**{k:sum(bool(r['metrics'][k]) for r in chosen) for k in chosen[0]['metrics']}))
    return summaries


def summarize_nulls(rows,actual,p):
    summaries=[]
    for mode in MODES:
        score=actual['fits'][mode]['best_found_score']
        for family in p['nulls']['families']:
            chosen=[r['fits'][mode] for r in rows if r['family']==family]
            hits=None if score is None else int(sum(r['best_found_score'] is not None and r['best_found_score']>=score for r in chosen))
            summaries.append(dict(mode=mode,family=family,pairs=len(chosen),with_witness=sum(r['selected'] is not None for r in chosen),
                incomplete=sum(not r['complete'] for r in chosen),unresolved_without_witness=sum(not r['complete'] and r['selected'] is None for r in chosen),
                real_score=score,score_hits=hits,plus_one_upper_tail=None if hits is None else (hits+1)/(len(chosen)+1)))
    return summaries


def initialize_worker():
    global BANK,SCORER,PROTOCOL
    _,BANK,SCORER,_=model();PROTOCOL=load('data/round49_protocol.json')


def worker(task):
    kind,item=task;frames=views(item);fits={};found={}
    for mode in MODES:fits[mode],found[mode]=scan(mode,frames[mode],BANK,SCORER,PROTOCOL)
    result=dict(chayenne_groups=item['chayenne_groups'],knightmare_groups=item['knightmare_groups'],fits=fits)
    result['individual_transfers']={source:None if fits[source]['selected'] is None else transfer(frames[other],fits[source]['selected'])
        for source,other in [(CHAY,KNIGHT),(KNIGHT,CHAY)]}
    if kind=='qualification':result.update(fixture=item['id'],design=item['design'],metrics=recovery(item,fits,found))
    elif kind=='nulls':result.update(family=item['family'],index=item['index'])
    return result


def calculate(output=False):
    verify('data/round49_execution_manifest.json');p=load('data/round49_protocol.json');s=source_inputs();result={}
    tasks={'qualification':load('data/round49_fixtures.json'),'targets':[dict(chayenne_groups=s[CHAY]['groups'],knightmare_groups=s[KNIGHT]['groups'])],
        'nulls':load('data/round49_null_inputs.json')}
    with ProcessPoolExecutor(max_workers=4,initializer=initialize_worker) as pool:
        for kind,inputs in tasks.items():
            rows=[]
            for i,row in enumerate(pool.map(worker,[(kind,x) for x in inputs],chunksize=1)):
                rows.append(row);print(kind,i+1,'/',len(inputs),[(m,row['fits'][m]['status'],row['fits'][m]['distinct_found_texts']) for m in MODES],flush=True)
            value=dict(rows=rows)
            if kind=='qualification':value['summaries']=summarize_qualification(rows,p)
            elif kind=='nulls':value['summaries']=summarize_nulls(rows,result['targets']['rows'][0],p)
            else:value['translation_validated']=False
            result[kind]=value
            if output:compact_save('results/round49_'+kind+'.json',value)
            print(json.dumps(value.get('summaries',[])),flush=True)
    return result


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--prepare',action='store_true');args=ap.parse_args()
    if args.prepare:
        p=load('data/round49_protocol.json');lex,_,_,streams=model()
        save('data/round49_fixtures.json',prepare_fixtures(p,lex,streams));save('data/round49_null_inputs.json',prepare_nulls(p))
        print('20 known-key pairs and 57 null pairs prepared without solver feedback.')
    else:calculate(output=True)
