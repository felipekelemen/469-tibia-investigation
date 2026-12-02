#!/usr/bin/env python3
"""Remove word-end constraints while preserving numerical block conversion."""
import hashlib
import json
from pathlib import Path
import random

from round35_fixtures import body,words
from round44_experiment import ROOT,load,save,verify,source_inputs
from round44_radix_substitution import CONFIGS,decode_number,encode_word
from round45_experiment import fit as fit_restricted
from round45_solver import Model,solve,score_key


def decode_blocks(groups,codec,reverse,source):
    blocks=[decode_number(g,codec,reverse) for g in groups]
    if any(block is None for block in blocks):return None
    if source in ('chayenne','chayenne_2009'):return blocks
    return [tuple(x for block in blocks for x in block)]


def split_at(text,lengths):
    if sum(lengths)!=len(text) or any(n<1 for n in lengths):raise ValueError('Exact positive block lengths required')
    result=[];offset=0
    for n in lengths:result.append(text[offset:offset+n]);offset+=n
    return result


def inside_word_cuts(word_list,lengths):
    word_ends=set();position=0
    for word in word_list:position+=len(word);word_ends.add(position)
    result=[];position=0
    for size in lengths[:-1]:
        position+=size
        if position not in word_ends:result.append(position)
    return result


def prepare():
    p=load('data/round46_protocol.json');old=load(p['inherited_protocol']);model=Model(old['model_sources'])
    rng=random.Random(p['qualification']['seed']);sources=source_inputs();fixtures=[]
    for path in p['qualification']['sources']:
        stream=[w.upper() for w in words(body(path))];occupied=set()
        for profile,config in p['qualification']['profiles'].items():
            lengths=[len(decode_number(g,'canonical26')) for g in sources[config['source_profile']]['groups']]
            target=sum(lengths);starts=list(range(len(stream)-40));rng.shuffle(starts);count=0
            for start in starts:
                window=[];size=0
                for word in stream[start:start+40]:
                    window.append(word);size+=len(word)
                    if size>=target:break
                if size!=target or not all(w in model.word_scores for w in window):continue
                positions=set(range(start,start+len(window)))
                if positions&occupied:continue
                if any(' '+' '.join(window)+' ' in source for source in model.source_streams):continue
                cuts=inside_word_cuts(window,lengths)
                if not cuts:continue
                blocks=split_at(''.join(window),lengths)
                if profile=='knightmare':
                    zero_letter=blocks[5]
                    forbidden={b[k] for b in blocks if len(b)>1 for k in (0,-1)}
                    if zero_letter in forbidden:continue
                encodings=[]
                for codec,reverse in config['configurations']:
                    key=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ');rng.shuffle(key)
                    if profile=='knightmare':
                        i=key.index(blocks[5]);key[0],key[i]=key[i],key[0]
                    else:
                        forbidden={b[-1 if reverse else 0] for b in blocks if len(b)>1}
                        if codec=='canonical26' and key[0] in forbidden:
                            i=rng.choice([i for i,c in enumerate(key) if c not in forbidden]);key[0],key[i]=key[i],key[0]
                    groups=[encode_word(b,key,codec,reverse) for b in blocks]
                    if profile=='knightmare':assert groups[5]=='0'
                    encodings.append(dict(codec=codec,reverse=reverse,groups=groups,true_key=''.join(key)))
                occupied.update(positions)
                fixtures.append(dict(id=len(fixtures),source=path,word_offset=start,profile=profile,
                    words=window,letter_blocks=blocks,block_lengths=lengths,inside_word_numeric_cuts=cuts,encodings=encodings))
                count+=1
                if count==p['qualification']['per_author_profile']:break
            assert count==p['qualification']['per_author_profile'],(path,profile,count)
    save('data/round46_fixtures.json',fixtures)
    print(json.dumps(dict(natural_windows=len(fixtures),encodings=sum(len(f['encodings']) for f in fixtures))))


def fit(groups,codec,reverse,source,model,old,prior):
    frames=decode_blocks(groups,codec,reverse,source)
    if frames is None:return dict(codec=codec,reverse=reverse,status='invalid_encoding',candidates=[],bank_winners=[])
    candidates={};winners=[]
    def add(row,origin):
        observed=tuple(row['letter_frames'])
        if observed not in candidates:
            candidates[observed]=dict(row,origins=[])
        candidates[observed]['origins'].append(origin)
    for seed in old['bank_seeds']:
        bank=solve(frames,model,seed,join_frames=source not in ('chayenne','chayenne_2009'),**old['search'])
        winners.append(bank[0])
        for c in bank:add(c,'new_bank_'+str(seed))
    rescored=[]
    for c in prior['candidates']:
        row=score_key(frames,[ord(x)-65 for x in c['key']],model,source not in ('chayenne','chayenne_2009'),old['search']['unknown'],old['search']['weight'])
        assert row['objective']>=c['objective']-1e-12
        row['prior_objective']=c['objective'];rescored.append(row);add(row,'rescored_R45_candidate')
    ranked=sorted(candidates.values(),key=lambda c:(-c['objective'],c['letter_frames']))
    return dict(codec=codec,reverse=reverse,status='heuristic_not_exhaustive',candidates=ranked,
        bank_winners=winners,banks_agree_on_letters=winners[0]['letter_frames']==winners[1]['letter_frames'],
        prior_candidates_rescored=len(rescored),best_new_only=max(w['objective'] for w in winners),
        best_prior_rescored=max(c['objective'] for c in rescored),distinct_found_readings=len(ranked))


def scan(source,groups,prior,model,old):
    fits=[]
    for codec,reverse in CONFIGS:
        previous=next(f for f in prior['configurations'] if (f['codec'],f['reverse'])==(codec,reverse))
        fits.append(fit(groups,codec,reverse,source,model,old,previous))
    choices=[dict(codec=f['codec'],reverse=f['reverse'],**c) for f in fits for c in f['candidates']]
    chosen=max(choices,key=lambda c:c['objective'])
    return dict(source=source,groups=groups,configurations=fits,selected=chosen,statistic=chosen['objective'],
        prior_selected_score=prior['statistic'],score_gain=chosen['objective']-prior['statistic'])


def qualify(p,model,old):
    rows=[]
    for f in load('data/round46_fixtures.json'):
        truth=''.join(f['words'])
        for e in f['encodings']:
            prior=fit_restricted(e['groups'],e['codec'],e['reverse'],f['profile'],model,old)
            current=fit(e['groups'],e['codec'],e['reverse'],f['profile'],model,old,prior)
            before=prior['candidates'][0];after=current['candidates'][0]
            true_result=score_key(decode_blocks(e['groups'],e['codec'],e['reverse'],f['profile']),
                [ord(x)-65 for x in e['true_key']],model,True,old['search']['unknown'],old['search']['weight'])
            rows.append(dict(fixture=f['id'],profile=f['profile'],codec=e['codec'],reverse=e['reverse'],
                prior_fit=prior,current_fit=current,
                prior_exact_letters=''.join(before['letter_frames'])==truth,
                exact_letters=after['letter_frames']==[truth],
                exact_words=after['word_frames']==[f['words']] and after['unknown_letters']==0,
                character_accuracy=sum(a==b for a,b in zip(after['letter_frames'][0],truth))/len(truth),
                true_key_objective=true_result['objective'],true_key_words_correct=true_result['word_frames']==[f['words']],
                wrong_beats_truth=bool(after['letter_frames']!=[truth] and after['objective']>true_result['objective']+1e-10)))
        print('qualification',f['id']+1,flush=True)
    summaries=[]
    for profile,config in p['qualification']['profiles'].items():
        for codec,reverse in config['configurations']:
            selected=[r for r in rows if (r['profile'],r['codec'],r['reverse'])==(profile,codec,reverse)]
            summaries.append(dict(profile=profile,codec=codec,reverse=reverse,samples=len(selected),
                mean_character_accuracy=sum(r['character_accuracy'] for r in selected)/len(selected),
                **{k:sum(r[k] for r in selected) for k in ['prior_exact_letters','exact_letters','exact_words','true_key_words_correct','wrong_beats_truth']},
                new_banks_agree=sum(r['current_fit']['banks_agree_on_letters'] for r in selected)))
    return dict(rows=rows,summaries=summaries)


def targets(p,model,old):
    previous=load('results/round45_targets.json');sources=source_inputs();rows=[]
    for source in p['primary_sources']:
        prior=next(r for r in previous['rows'] if r['source']==source)
        row=scan(source,sources[source]['groups'],prior,model,old);c=row['selected']
        observed={x for g in row['groups'] for x in decode_number(g,c['codec'],c['reverse'])}
        predictions={}
        for other,value in sources.items():
            if other==source:continue
            decoded=decode_blocks(value['groups'],c['codec'],c['reverse'],other)
            predictions[other]=None if decoded is None else [''.join(c['key'][x] if x in observed else '?' for x in f) for f in decoded]
        row['transfer_without_refitting']=predictions;rows.append(row)
        print('target',source,c['segmented_frames'],c['objective'],flush=True)
    return dict(rows=rows,chayenne_unchanged_reused_from_R45=True,translation_validated=False,complete_family_exclusion=False)


def controls(p,model,old,actual):
    previous=load('results/round45_nulls.json');rows=[];summaries=[]
    actual={r['source']:r for r in actual['rows']}
    for prior in previous['rows']:
        if prior['source'] not in p['primary_sources']:continue
        row=scan(prior['source'],prior['groups'],prior,model,old)
        row.update(family=prior['family'],index=prior['index']);rows.append(row)
        print('null',row['source'],row['family'],row['index']+1,flush=True)
    for source in p['primary_sources']:
        for family in p['nulls']['families']:
            chosen=[r for r in rows if (r['source'],r['family'])==(source,family)]
            metrics={}
            for name in ['statistic','score_gain']:
                hits=int(sum(r[name]>=actual[source][name] for r in chosen))
                metrics[name]=dict(real=float(actual[source][name]),hits=hits,plus_one_upper_tail=(hits+1)/(len(chosen)+1),
                                   null_mean=float(sum(float(r[name]) for r in chosen)/len(chosen)))
            summaries.append(dict(source=source,family=family,samples=len(chosen),metrics=metrics))
    return dict(rows=rows,summaries=summaries)


def calculate(output=None):
    verify('data/round46_execution_manifest.json')
    p=load('data/round46_protocol.json');old=load(p['inherited_protocol']);model=Model(old['model_sources'])
    result={}
    for name in ['qualification','targets','nulls']:
        value=qualify(p,model,old) if name=='qualification' else targets(p,model,old) if name=='targets' else controls(p,model,old,result['targets'])
        result[name]=value
        if output:
            path=Path(output)/('round46_'+name+'.json')
            if path.exists():raise ValueError('Refusing to replace '+str(path))
            path.write_text(json.dumps(value,indent=2)+'\n')
    return result


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--prepare',action='store_true');args=parser.parse_args()
    if args.prepare:prepare()
    else:calculate(ROOT/'results')
