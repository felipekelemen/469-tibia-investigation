#!/usr/bin/env python3
"""Recovery and controlled attacks for radix blocks with hidden word breaks."""
from collections import Counter
import json
from pathlib import Path
import random
import time

from round35_fixtures import body,words
from round44_experiment import ROOT,load,save,verify,source_inputs,null_sample
from round44_radix_substitution import CONFIGS,decode_number,encode_word
from round45_solver import Model,solve,score_key


def prepare():
    p=load('data/round45_protocol.json');model=Model(p['model_sources'])
    rng=random.Random(p['qualification']['seed']);fixtures=[]
    for path in p['qualification_sources']:
        stream=[w.upper() for w in words(body(path))];occupied=set()
        for name,profile in p['qualification']['profiles'].items():
            offsets=list(range(len(stream)-profile['max_words']));rng.shuffle(offsets);count=0
            for start in offsets:
                selected=None
                for size in range(profile['min_words'],profile['max_words']+1):
                    window=stream[start:start+size];letters=sum(map(len,window))
                    if letters>profile['max_letters']:break
                    if letters>=profile['min_letters'] and all(w in model.word_scores for w in window):
                        selected=window;break
                if selected is None:continue
                window=selected;indices=set(range(start,start+len(window)))
                if occupied&indices:continue
                if any(' '+' '.join(window)+' ' in text for text in model.source_streams):continue
                nframes=profile['frames']
                if name=='chayenne':
                    cut=min(range(1,len(window)),key=lambda i:abs(sum(map(len,window[:i]))/sum(map(len,window))-25/35))
                    cuts=[0,cut,len(window)]
                else:cuts=[0]+sorted(rng.sample(range(1,len(window)),nframes-1))+[len(window)]
                word_frames=[window[a:b] for a,b in zip(cuts,cuts[1:])]
                frames=[''.join(f) for f in word_frames]
                assert any(len(f)>1 for f in word_frames)
                encodings=[]
                for codec,reverse in CONFIGS:
                    key=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ');rng.shuffle(key)
                    forbidden={f[-1 if reverse else 0] for f in frames if len(f)>1}
                    if codec=='canonical26' and key[0] in forbidden:
                        j=rng.choice([i for i in range(1,26) if key[i] not in forbidden]);key[0],key[j]=key[j],key[0]
                    groups=[encode_word(f,key,codec,reverse) for f in frames]
                    encodings.append(dict(codec=codec,reverse=reverse,groups=groups,true_key=''.join(key)))
                occupied.update(indices)
                fixtures.append(dict(id=len(fixtures),source=path,word_offset=start,profile=name,words=window,
                                     letter_frames=frames,word_frames=word_frames,encodings=encodings))
                count+=1
                if count==p['qualification']['per_author_profile']:break
            assert count==p['qualification']['per_author_profile'],(path,name,count)
    save('data/round45_fixtures.json',fixtures)
    print(json.dumps(dict(windows=len(fixtures),encodings=4*len(fixtures),lexicon=len(model.word_scores))))


def fit(groups,codec,reverse,source,model,p):
    frames=[decode_number(g,codec,reverse) for g in groups]
    if any(f is None for f in frames):
        return dict(codec=codec,reverse=reverse,status='invalid_encoding',candidates=[],bank_winners=[])
    rows=[];winners=[]
    for seed in p['bank_seeds']:
        bank=solve(frames,model,seed,join_frames=source not in ('chayenne','chayenne_2009'),**p['search'])
        winners.append(bank[0]);rows.extend(bank)
    unique={}
    for row in rows:
        key=tuple(row['letter_frames'])
        if key not in unique:unique[key]=row
    candidates=sorted(unique.values(),key=lambda r:(-r['objective'],r['letter_frames']))
    return dict(codec=codec,reverse=reverse,status='heuristic_search_finished_not_exhaustive',
        candidates=candidates,bank_winners=winners,banks_agree_on_letters=winners[0]['letter_frames']==winners[1]['letter_frames'],
        distinct_found_readings=len(candidates),letter_count=sum(map(len,frames)))


def qualify(p,model):
    rows=[]
    for fixture in load('data/round45_fixtures.json'):
        for enc in fixture['encodings']:
            result=fit(enc['groups'],enc['codec'],enc['reverse'],fixture['profile'],model,p)
            best=result['candidates'][0];plain=''.join(fixture['letter_frames']);decoded=''.join(best['letter_frames'])
            truth=score_key([decode_number(g,enc['codec'],enc['reverse']) for g in enc['groups']],
                [ord(c)-65 for c in enc['true_key']],model,fixture['profile']!='chayenne',p['search']['unknown'],p['search']['weight'])
            rows.append(dict(fixture=fixture['id'],profile=fixture['profile'],**result,
                character_accuracy=sum(a==b for a,b in zip(plain,decoded))/len(plain),
                exact_letters=best['letter_frames']==fixture['letter_frames'],
                exact_internal_segmentation=best['word_frames']==fixture['word_frames'] and best['unknown_letters']==0,
                true_letters_found=any(c['letter_frames']==fixture['letter_frames'] for c in result['candidates']),
                true_key_objective=truth['objective'],best_found_minus_true_objective=best['objective']-truth['objective'],
                segmentation_correct_under_true_key=truth['word_frames']==fixture['word_frames']))
        print('qualification',fixture['id']+1,flush=True)
    summaries=[]
    for profile in p['qualification']['profiles']:
        for codec,reverse in CONFIGS:
            selected=[r for r in rows if (r['profile'],r['codec'],r['reverse'])==(profile,codec,reverse)]
            summaries.append(dict(profile=profile,codec=codec,reverse=reverse,samples=len(selected),
                mean_character_accuracy=sum(r['character_accuracy'] for r in selected)/len(selected),
                **{k:sum(r[k] for r in selected) for k in ['exact_letters','exact_internal_segmentation','true_letters_found','segmentation_correct_under_true_key','banks_agree_on_letters']},
                at_least_95pct_letters=sum(r['character_accuracy']>=.95 for r in selected)))
    return dict(rows=rows,summaries=summaries)


def scan(source,groups,model,p):
    fits=[fit(groups,c,r,source,model,p) for c,r in CONFIGS]
    choices=[dict(codec=f['codec'],reverse=f['reverse'],**candidate) for f in fits for candidate in f['candidates']]
    selected=max(choices,key=lambda r:r['objective']) if choices else None
    return dict(source=source,groups=groups,configurations=fits,selected=selected,
                statistic=None if selected is None else selected['objective'])


def real(p,model):
    sources=source_inputs();rows=[]
    for source in p['sources']:
        result=scan(source,sources[source]['groups'],model,p)
        chosen=result['selected'];codec=chosen['codec'];reverse=chosen['reverse']
        observed={x for g in sources[source]['groups'] for x in decode_number(g,codec,reverse)}
        predictions={}
        for other,value in sources.items():
            if other==source:continue
            frames=[decode_number(g,codec,reverse) for g in value['groups']]
            predictions[other]=[None if f is None else ''.join(chosen['key'][x] if x in observed else '?' for x in f) for f in frames]
        result['transfer_without_refitting']=predictions;rows.append(result)
        print('target',source,chosen['segmented_frames'],chosen['objective'],flush=True)
    return dict(rows=rows,translation_validated=False,complete_family_exclusion=False)


def controls(p,model,targets):
    rng=random.Random(p['nulls']['seed']);sources=source_inputs();rows=[];summaries=[]
    statistics={r['source']:r['statistic'] for r in targets['rows']}
    for source in p['sources']:
        for family in p['nulls']['families']:
            selected=[]
            for i in range(p['nulls']['per_family']):
                groups=null_sample(sources[source]['groups'],family,rng)
                result=scan(source,groups,model,p)
                result.update(family=family,index=i);rows.append(result);selected.append(result)
                print('null',source,family,i+1,flush=True)
            hits=int(sum(r['statistic']>=statistics[source] for r in selected))
            summaries.append(dict(source=source,family=family,samples=len(selected),
                selected_real_score=statistics[source],null_at_least_real=hits,plus_one_upper_tail=(hits+1)/(len(selected)+1),
                null_mean=sum(r['statistic'] for r in selected)/len(selected)))
    return dict(rows=rows,summaries=summaries)


def calculate(output=None):
    verify('data/round45_execution_manifest.json')
    p=load('data/round45_protocol.json');model=Model(p['model_sources']);result={}
    for name in ['qualification','targets','nulls']:
        value=qualify(p,model) if name=='qualification' else real(p,model) if name=='targets' else controls(p,model,result['targets'])
        result[name]=value
        if output:
            path=Path(output)/('round45_'+name+'.json')
            if path.exists():raise ValueError('Refusing to overwrite '+str(path))
            path.write_text(json.dumps(value,indent=2)+'\n')
    return result


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--prepare',action='store_true');args=parser.parse_args()
    if args.prepare:prepare()
    else:calculate(ROOT/'results')
