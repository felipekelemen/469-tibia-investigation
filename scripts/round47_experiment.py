#!/usr/bin/env python3
"""Frozen, unknown-prefix checkerboard attack with matched positive/null controls."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import random
import string

from round35_fixtures import body, words
from round44_experiment import ROOT, load, save, verify, source_inputs, null_sample
from round45_solver import Model, solve, score_key
from round47_checkerboard import PREFIXES, cells, parse, raw_frames, encode, observed_key, transfer


def split_digits(raw, lengths):
    assert len(raw)==sum(lengths)
    result=[];i=0
    for n in lengths:result.append(raw[i:i+n]);i+=n
    return result


def prepare_fixtures(p, model):
    rng=random.Random(p['qualification']['seed']);sources=source_inputs();fixtures=[]
    occupied={path:set() for path in p['qualification']['sources']}
    for f in load('data/round46_fixtures.json'):
        occupied[f['source']].update(range(f['word_offset'],f['word_offset']+len(f['words'])))
    for path in p['qualification']['sources']:
        stream=[w.upper() for w in words(body(path))]
        for source in p['sources']:
            lengths=list(map(len,sources[source]['groups']));goal=sum(lengths)
            for _ in range(p['qualification']['per_author_profile']):
                chosen=None
                for attempt in range(100):
                    prefixes=rng.choice(PREFIXES)
                    key=dict(zip(string.ascii_uppercase,rng.sample(cells(prefixes),26)))
                    starts=list(range(len(stream)-60));rng.shuffle(starts)
                    costs={w:sum(len(key[c]) for c in w) for w in set(stream)}
                    for start in starts:
                        window=[];total=0;split=None
                        for w in stream[start:start+60]:
                            window.append(w);total+=costs[w]
                            if source=='chayenne_2009' and total==lengths[0]:split=len(window)
                            if total>=goal:break
                        if total!=goal or (source=='chayenne_2009' and split is None):continue
                        span=set(range(start,start+len(window)))
                        if span&occupied[path] or not all(w in model.word_scores for w in window):continue
                        if any(' '+' '.join(window)+' ' in t for t in model.source_streams):continue
                        word_frames=[window[:split],window[split:]] if source=='chayenne_2009' else [window]
                        letters=[''.join(f) for f in word_frames];encoded=encode(letters,key,prefixes)
                        groups=encoded if source=='chayenne_2009' else split_digits(encoded[0],lengths)
                        if source=='knightmare_2012' and groups[5]!='0':continue
                        chosen=dict(id=len(fixtures),source=path,word_offset=start,profile=source,
                                    words=window,word_frames=word_frames,letter_frames=letters,
                                    prefixes=list(prefixes),encoding_key=key,groups=groups,
                                    key_draws=attempt+1)
                        occupied[path].update(span);break
                    if chosen:break
                assert chosen is not None,(source,path)
                fixtures.append(chosen)
    return fixtures


def prepare_nulls(p):
    rng=random.Random(p['nulls']['seed']);sources=source_inputs();result=[]
    for source in p['sources']:
        for family in p['nulls']['families']:
            for index in range(p['nulls']['per_family']):
                result.append(dict(source=source,family=family,index=index,
                                   groups=null_sample(sources[source]['groups'],family,rng)))
    return result


def rank(c):
    return (-c['objective'],c['letter_frames'],c['prefixes'],c['key'])


def scan(source, groups, model, p):
    frames=raw_frames(source,groups);fits=[];choices=[]
    for prefixes in PREFIXES:
        parsed=parse(frames,prefixes)
        result=dict(prefixes=list(prefixes),status=parsed['status'],
                    observed_cells=parsed['observed_cells'],bank_winners=[])
        if parsed['status']=='valid':
            for seed in p['bank_seeds']:
                bank=solve(parsed['frames'],model,seed,join_frames=False,**p['search'])
                winner=dict(bank[0],prefixes=list(prefixes))
                result['bank_winners'].append(winner);choices.append(winner)
            result['banks_agree_on_letters']=result['bank_winners'][0]['letter_frames']==result['bank_winners'][1]['letter_frames']
        fits.append(result)
    selected=min(choices,key=rank) if choices else None
    return dict(source=source,groups=groups,configurations=fits,selected=selected,
                statistic=None if selected is None else selected['objective'],
                solver_calls=2*sum(f['status']=='valid' for f in fits))


def qualification_metrics(f, result, model, p):
    truefit=next(c for c in result['configurations'] if c['prefixes']==f['prefixes'])
    oracle=min(truefit['bank_winners'],key=rank)
    parsed=parse(raw_frames(f['profile'],f['groups']),f['prefixes'])
    inverse={v:k for k,v in f['encoding_key'].items()}
    known=[inverse[c] for c in parsed['observed_cells']]
    key=known+sorted(set(string.ascii_uppercase)-set(known))
    truth=score_key(parsed['frames'],[ord(c)-65 for c in key],model,False,p['search']['unknown'],p['search']['weight'])
    selected=result['selected'];letters=f['letter_frames'];word_frames=f['word_frames']
    assert truth['letter_frames']==letters
    return dict(exact_letters=selected['letter_frames']==letters,
                exact_words=selected['unknown_letters']==0 and selected['word_frames']==word_frames,
                correct_prefix=selected['prefixes']==f['prefixes'],
                oracle_prefix_exact_letters=oracle['letter_frames']==letters,
                oracle_prefix_exact_words=oracle['unknown_letters']==0 and oracle['word_frames']==word_frames,
                oracle_prefix_character_accuracy=sum(a==b for a,b in zip(''.join(oracle['letter_frames']),''.join(letters)))/sum(map(len,letters)),
                true_key_objective=float(truth['objective']),
                true_key_segmentation_correct=truth['word_frames']==word_frames and truth['unknown_letters']==0,
                wrong_selected_beats_truth=bool(selected['letter_frames']!=letters and selected['objective']>truth['objective']+1e-10),
                wrong_oracle_beats_truth=bool(oracle['letter_frames']!=letters and oracle['objective']>truth['objective']+1e-10))


def summarize_qualification(rows,p):
    summaries=[]
    for source in p['sources']:
        subset=[r for r in rows if r['source']==source]
        flags=['exact_letters','exact_words','correct_prefix','oracle_prefix_exact_letters',
               'oracle_prefix_exact_words','true_key_segmentation_correct',
               'wrong_selected_beats_truth','wrong_oracle_beats_truth']
        summaries.append(dict(source=source,samples=len(subset),
            **{k:sum(r['metrics'][k] for r in subset) for k in flags},
            oracle_prefix_mean_character_accuracy=sum(r['metrics']['oracle_prefix_character_accuracy'] for r in subset)/len(subset)))
    return summaries


def summarize_nulls(rows,targets,p):
    actual={r['source']:r['statistic'] for r in targets};summaries=[]
    for source in p['sources']:
        for family in p['nulls']['families']:
            subset=[r for r in rows if (r['source'],r['family'])==(source,family)]
            assert actual[source] is not None
            hits=int(sum(r['statistic'] is not None and r['statistic']>=actual[source] for r in subset))
            summaries.append(dict(source=source,family=family,samples=len(subset),real=actual[source],
                hits=hits,plus_one_upper_tail=(hits+1)/(len(subset)+1),
                no_valid_parser=sum(r['statistic'] is None for r in subset)))
    return summaries


def initialize_worker():
    global MODEL,PROTOCOL
    PROTOCOL=load('data/round47_protocol.json')
    MODEL=Model(load(PROTOCOL['inherited_model'])['model_sources'])


def worker(task):
    kind,meta=task
    source=meta['profile'] if kind=='qualification' else meta['source']
    result=scan(source,meta['groups'],MODEL,PROTOCOL)
    if kind=='qualification':
        result.update(fixture=meta['id'],metrics=qualification_metrics(meta,result,MODEL,PROTOCOL))
    elif kind=='targets':
        c=result['selected']
        parsed=parse(raw_frames(source,meta['groups']),c['prefixes'])
        mapping=observed_key(parsed,c['key'])
        result.update(observed_cell_mapping=mapping,transfer_without_refitting={
            name:transfer(value['groups'],name,c['prefixes'],mapping)
            for name,value in source_inputs().items() if name!=source})
    else:result.update(family=meta['family'],index=meta['index'])
    return result


def calculate(output=None):
    verify('data/round47_execution_manifest.json');p=load('data/round47_protocol.json');result={}
    sources=source_inputs()
    tasks={'qualification':load('data/round47_fixtures.json'),
           'targets':[dict(source=s,groups=sources[s]['groups']) for s in p['sources']],
           'nulls':load('data/round47_null_inputs.json')}
    with ProcessPoolExecutor(max_workers=4,initializer=initialize_worker) as pool:
        for kind,inputs in tasks.items():
            rows=[]
            for index,row in enumerate(pool.map(worker,[(kind,m) for m in inputs],chunksize=1)):
                rows.append(row)
                print(kind,index+1,'/',len(inputs),row['source'],flush=True)
            value=dict(rows=rows)
            if kind=='qualification':value['summaries']=summarize_qualification(rows,p)
            elif kind=='targets':value.update(translation_validated=False,complete_family_exclusion=False)
            else:value['summaries']=summarize_nulls(rows,result['targets']['rows'],p)
            result[kind]=value
            if output:
                path=Path(output)/('round47_'+kind+'.json')
                if path.exists():raise ValueError('Refusing to overwrite '+str(path))
                path.write_text(json.dumps(value,indent=2)+'\n')
            print(json.dumps(value.get('summaries',[])),flush=True)
    return result


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--prepare',action='store_true');args=parser.parse_args()
    if args.prepare:
        p=load('data/round47_protocol.json');m=Model(load(p['inherited_model'])['model_sources'])
        save('data/round47_fixtures.json',prepare_fixtures(p,m))
        save('data/round47_null_inputs.json',prepare_nulls(p))
        print('30 positive fixtures and 114 null inputs prepared without solver output.')
    else:calculate(ROOT/'results')
