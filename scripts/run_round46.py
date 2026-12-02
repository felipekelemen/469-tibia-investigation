#!/usr/bin/env python3
"""Verify the boundary change, all saved readings, paired fixtures and nulls."""
import argparse
import hashlib
import json
from round35_fixtures import body,words
from round44_experiment import ROOT,load,verify,source_inputs
from round44_radix_substitution import CONFIGS,decode_number,encode_word
from round45_solver import Model,score_key
from round46_experiment import decode_blocks,inside_word_cuts


def audit():
    verify('data/round46_execution_manifest.json');verify('data/round46_result_manifest.json')
    p=load('data/round46_protocol.json');old=load(p['inherited_protocol']);m=Model(old['model_sources'])
    metadata=load('data/round45_model_manifest.json')
    for key,array in [('quad_table_sha256',m.table),('trie_children_sha256',m.children),('terminal_scores_sha256',m.terminal)]:
        assert hashlib.sha256(array.tobytes()).hexdigest()==metadata[key]
    sources=source_inputs();fixtures=load('data/round46_fixtures.json');assert len(fixtures)==40
    streams={path:[w.upper() for w in words(body(path))] for path in p['qualification']['sources']}
    occupied={path:set() for path in streams}
    for f in fixtures:
        path,start=f['source'],f['word_offset'];window=f['words'];span=set(range(start,start+len(window)))
        assert not occupied[path]&span;occupied[path].update(span)
        assert streams[path][start:start+len(window)]==window and all(w in m.word_scores for w in window)
        assert not any(' '+' '.join(window)+' ' in stream for stream in m.source_streams)
        expected_lengths=[len(decode_number(g,'canonical26')) for g in sources[p['qualification']['profiles'][f['profile']]['source_profile']]['groups']]
        assert f['block_lengths']==expected_lengths
        assert ''.join(f['letter_blocks'])==''.join(window)
        assert [len(b) for b in f['letter_blocks']]==expected_lengths
        assert f['inside_word_numeric_cuts']==inside_word_cuts(window,expected_lengths)
        assert f['inside_word_numeric_cuts']
        for e in f['encodings']:
            assert e['groups']==[encode_word(b,e['true_key'],e['codec'],e['reverse']) for b in f['letter_blocks']]
            if f['profile']=='knightmare':assert e['groups'][5]=='0'

    def check_candidate(c,frames,source):
        checked=score_key(frames,[ord(x)-65 for x in c['key']],m,source not in ('chayenne','chayenne_2009'),old['search']['unknown'],old['search']['weight'])
        for name,value in checked.items():
            if isinstance(value,float):assert abs(c[name]-value)<1e-9,name
            else:assert c[name]==value,name

    def check_fit(f,groups,source,prior):
        frames=decode_blocks(groups,f['codec'],f['reverse'],source)
        if frames is None:
            assert f['status']=='invalid_encoding' and not f['candidates'];return
        assert f['status']=='heuristic_not_exhaustive'
        assert f['prior_candidates_rescored']==len(prior['candidates'])
        assert f['banks_agree_on_letters']==(f['bank_winners'][0]['letter_frames']==f['bank_winners'][1]['letter_frames'])
        assert len(f['bank_winners'])==2
        pool={tuple(c['letter_frames']):c for c in f['candidates']}
        assert len(pool)==f['distinct_found_readings']==len(f['candidates'])
        for c in f['candidates']+f['bank_winners']:check_candidate(c,frames,source)
        assert f['candidates']==sorted(f['candidates'],key=lambda c:(-c['objective'],c['letter_frames']))
        allowed={'rescored_R45_candidate'}|{'new_bank_'+str(s) for s in old['bank_seeds']}
        for c in f['candidates']:assert c['origins'] and set(c['origins'])<=allowed
        rescored=[]
        for c in prior['candidates']:
            restricted=[decode_number(g,f['codec'],f['reverse']) for g in groups]
            check_candidate(c,restricted,source)
            new=score_key(frames,[ord(x)-65 for x in c['key']],m,True,old['search']['unknown'],old['search']['weight'])
            assert new['objective']>=c['objective']-1e-12
            assert 'rescored_R45_candidate' in pool[tuple(new['letter_frames'])]['origins']
            rescored.append(float(new['objective']))
        assert abs(f['best_prior_rescored']-max(rescored))<1e-12
        assert f['best_new_only']==max(c['objective'] for c in f['bank_winners'])
        assert f['candidates'][0]['objective']>=max(f['best_prior_rescored'],f['best_new_only'])-1e-12

    q=load('results/round46_qualification.json');assert len(q['rows'])==120
    for row in q['rows']:
        f=fixtures[row['fixture']];e=next(e for e in f['encodings'] if (e['codec'],e['reverse'])==(row['codec'],row['reverse']))
        check_fit(row['current_fit'],e['groups'],f['profile'],row['prior_fit'])
        before=row['prior_fit']['candidates'][0];after=row['current_fit']['candidates'][0];truth=''.join(f['words'])
        assert row['prior_exact_letters']==(''.join(before['letter_frames'])==truth)
        assert row['exact_letters']==(after['letter_frames']==[truth])
        assert row['exact_words']==(after['word_frames']==[f['words']] and after['unknown_letters']==0)
        assert row['character_accuracy']==sum(a==b for a,b in zip(after['letter_frames'][0],truth))/len(truth)
        true=score_key(decode_blocks(e['groups'],e['codec'],e['reverse'],f['profile']),[ord(x)-65 for x in e['true_key']],m,True,old['search']['unknown'],old['search']['weight'])
        assert abs(row['true_key_objective']-true['objective'])<1e-12
        assert row['true_key_words_correct']==(true['word_frames']==[f['words']])
        assert row['wrong_beats_truth']==bool(not row['exact_letters'] and after['objective']>true['objective']+1e-10)
    for summary in q['summaries']:
        selected=[r for r in q['rows'] if all(r[k]==summary[k] for k in ['profile','codec','reverse'])]
        assert len(selected)==summary['samples']==20
        assert abs(summary['mean_character_accuracy']-sum(r['character_accuracy'] for r in selected)/len(selected))<1e-12
        for key in ['prior_exact_letters','exact_letters','exact_words','true_key_words_correct','wrong_beats_truth']:
            assert summary[key]==sum(r[key] for r in selected)
        assert summary['new_banks_agree']==sum(r['current_fit']['banks_agree_on_letters'] for r in selected)

    def check_scan(row,prior):
        assert row['source']==prior['source'] and row['groups']==prior['groups']
        assert [(f['codec'],f['reverse']) for f in row['configurations']]==list(CONFIGS)
        for f,pf in zip(row['configurations'],prior['configurations']):check_fit(f,row['groups'],row['source'],pf)
        choices=[dict(codec=f['codec'],reverse=f['reverse'],**c) for f in row['configurations'] for c in f['candidates']]
        assert row['selected']==max(choices,key=lambda c:c['objective'])
        assert row['statistic']==row['selected']['objective'] and row['prior_selected_score']==prior['statistic']
        assert abs(row['score_gain']-(row['statistic']-prior['statistic']))<1e-12 and row['score_gain']>=-1e-12

    targets=load('results/round46_targets.json');old_targets=load('results/round45_targets.json')
    for row in targets['rows']:
        prior=next(r for r in old_targets['rows'] if r['source']==row['source']);check_scan(row,prior)
        c=row['selected'];observed={x for g in row['groups'] for x in decode_number(g,c['codec'],c['reverse'])}
        for name,prediction in row['transfer_without_refitting'].items():
            decoded=decode_blocks(sources[name]['groups'],c['codec'],c['reverse'],name)
            expected=None if decoded is None else [''.join(c['key'][x] if x in observed else '?' for x in f) for f in decoded]
            assert prediction==expected
    assert targets['chayenne_unchanged_reused_from_R45']
    for c,r in CONFIGS:
        groups=sources['chayenne_2009']['groups']
        assert decode_blocks(groups,c,r,'chayenne_2009')==[decode_number(g,c,r) for g in groups]
    nulls=load('results/round46_nulls.json')
    previous=[r for r in load('results/round45_nulls.json')['rows'] if r['source'] in p['primary_sources']]
    assert len(nulls['rows'])==len(previous)==76
    for row,prior in zip(nulls['rows'],previous):
        assert (row['family'],row['index'])==(prior['family'],prior['index']);check_scan(row,prior)
    real={r['source']:r for r in targets['rows']}
    for summary in nulls['summaries']:
        selected=[r for r in nulls['rows'] if (r['source'],r['family'])==(summary['source'],summary['family'])]
        assert len(selected)==summary['samples']==19
        for name,metric in summary['metrics'].items():
            assert metric['real']==real[summary['source']][name]
            hits=sum(r[name]>=metric['real'] for r in selected)
            assert metric['hits']==hits and metric['plus_one_upper_tail']==(hits+1)/20
            assert abs(metric['null_mean']-sum(r[name] for r in selected)/len(selected))<1e-12
    return dict(round=46,natural_windows=40,encodings=120,qualification_banks=480,new_target_banks=12,
        paired_null_messages=76,new_null_banks=456,all_new_solver_calls=948,qualification=q['summaries'],
        nulls=nulls['summaries'],chayenne_unchanged=True,translation_validated=False,complete_family_exclusion=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');args=parser.parse_args()
    result=audit()
    if args.full:
        from round46_experiment import calculate
        for name,value in calculate().items():assert json.loads(json.dumps(value))==load('results/round46_'+name+'.json'),name
        result['all_searches_repeated']=True
    print(json.dumps(result,indent=2))
