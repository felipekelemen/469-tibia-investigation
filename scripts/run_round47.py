#!/usr/bin/env python3
"""Audit parser legality, model identity, all retained winners and controls."""
import argparse
from collections import Counter
import hashlib
import json
import string

from round35_fixtures import body,words
from round44_experiment import ROOT,load,verify,source_inputs
from round45_solver import Model,score_key
from round47_checkerboard import PREFIXES,parse,raw_frames,encode,observed_key,transfer
from round47_experiment import (prepare_fixtures,prepare_nulls,rank,qualification_metrics,
                                summarize_qualification,summarize_nulls,split_digits)


def audit():
    verify('data/round47_execution_manifest.json');verify('data/round47_result_manifest.json')
    p=load('data/round47_protocol.json');model=Model(load(p['inherited_model'])['model_sources'])
    metadata=load(p['model_manifest'])
    for name,array in [('quad_table_sha256',model.table),('trie_children_sha256',model.children),('terminal_scores_sha256',model.terminal)]:
        assert hashlib.sha256(array.tobytes()).hexdigest()==metadata[name]
    fixtures=load('data/round47_fixtures.json');null_inputs=load('data/round47_null_inputs.json')
    assert fixtures==prepare_fixtures(p,model)
    assert null_inputs==prepare_nulls(p)
    assert len(fixtures)==30 and len(null_inputs)==114
    sources=source_inputs();streams={s:[w.upper() for w in words(body(s))] for s in p['qualification']['sources']}
    occupied={s:set() for s in streams}
    for f in load('data/round46_fixtures.json'):
        occupied[f['source']].update(range(f['word_offset'],f['word_offset']+len(f['words'])))
    for f in fixtures:
        path,start=f['source'],f['word_offset'];span=set(range(start,start+len(f['words'])))
        assert not occupied[path]&span;occupied[path].update(span)
        assert streams[path][start:start+len(f['words'])]==f['words']
        assert all(w in model.word_scores for w in f['words'])
        assert not any(' '+' '.join(f['words'])+' ' in stream for stream in model.source_streams)
        assert [w for frame in f['word_frames'] for w in frame]==f['words']
        assert [''.join(frame) for frame in f['word_frames']]==f['letter_frames']
        assert encode(f['letter_frames'],f['encoding_key'],f['prefixes'])==raw_frames(f['profile'],f['groups'])
        assert list(map(len,f['groups']))==list(map(len,sources[f['profile']]['groups']))
        if f['profile']=='knightmare_2012':assert f['groups'][5]=='0'

    def check_scan(row):
        assert [f['prefixes'] for f in row['configurations']]==[list(p) for p in PREFIXES]
        candidates=[];calls=0
        for fit in row['configurations']:
            parsed=parse(raw_frames(row['source'],row['groups']),fit['prefixes'])
            assert fit['status']==parsed['status'] and fit['observed_cells']==parsed['observed_cells']
            if parsed['status']!='valid':
                assert fit['bank_winners']==[];continue
            assert [''.join(f) for f in parsed['codes']]==raw_frames(row['source'],row['groups'])
            assert len(fit['bank_winners'])==2
            for c,seed in zip(fit['bank_winners'],p['bank_seeds']):
                assert c['prefixes']==fit['prefixes'] and c['bank_seed']==seed
                assert sorted(c['key'])==list(string.ascii_uppercase)
                checked=score_key(parsed['frames'],[ord(x)-65 for x in c['key']],model,False,p['search']['unknown'],p['search']['weight'])
                for name,value in checked.items():
                    if isinstance(value,float):assert abs(c[name]-value)<1e-9,name
                    else:assert c[name]==value,name
                assert 0<=c['refinement_passes']<=p['search']['passes']
                candidates.append(c);calls+=1
            assert fit['banks_agree_on_letters']==(fit['bank_winners'][0]['letter_frames']==fit['bank_winners'][1]['letter_frames'])
        assert row['solver_calls']==calls
        assert row['selected']==(min(candidates,key=rank) if candidates else None)
        assert row['statistic']==(row['selected']['objective'] if candidates else None)

    qualification=load('results/round47_qualification.json');assert len(qualification['rows'])==30
    for row,f in zip(qualification['rows'],fixtures):
        assert row['fixture']==f['id'] and row['groups']==f['groups'] and row['source']==f['profile']
        check_scan(row);assert row['metrics']==qualification_metrics(f,row,model,p)
    assert qualification['summaries']==summarize_qualification(qualification['rows'],p)
    targets=load('results/round47_targets.json');assert [r['source'] for r in targets['rows']]==p['sources']
    assert not targets['translation_validated'] and not targets['complete_family_exclusion']
    for row in targets['rows']:
        assert row['groups']==sources[row['source']]['groups'];check_scan(row)
        c=row['selected'];parsed=parse(raw_frames(row['source'],row['groups']),c['prefixes'])
        mapping=observed_key(parsed,c['key']);assert row['observed_cell_mapping']==mapping
        expected={name:transfer(value['groups'],name,c['prefixes'],mapping) for name,value in sources.items() if name!=row['source']}
        assert row['transfer_without_refitting']==expected
    nulls=load('results/round47_nulls.json');assert len(nulls['rows'])==114
    for row,item in zip(nulls['rows'],null_inputs):
        assert all(row[k]==item[k] for k in item);check_scan(row)
        original=sources[row['source']]['groups']
        assert list(map(len,row['groups']))==list(map(len,original))
        for a,b in zip(original,row['groups']):
            if a=='0':assert b=='0'
            if row['family']=='within_group_digit_shuffle':assert Counter(a)==Counter(b)
        for i in range(len(original)):
            for j in range(i):
                if original[i]==original[j]:assert row['groups'][i]==row['groups'][j]
    assert nulls['summaries']==summarize_nulls(nulls['rows'],targets['rows'],p)
    return dict(round=47,qualification=qualification['summaries'],nulls=nulls['summaries'],
                natural_windows=30,null_messages=114,primary_messages=3,
                solver_calls={kind:sum(r['solver_calls'] for r in value['rows']) for kind,value in
                              [('qualification',qualification),('targets',targets),('nulls',nulls)]},
                translation_validated=False,complete_family_exclusion=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');args=parser.parse_args()
    result=audit()
    if args.full:
        from round47_experiment import calculate
        for name,value in calculate().items():assert json.loads(json.dumps(value))==load('results/round47_'+name+'.json'),name
        result['all_searches_repeated']=True
    print(json.dumps(result,indent=2))
