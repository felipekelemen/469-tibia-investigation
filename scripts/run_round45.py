#!/usr/bin/env python3
"""Audit saved keys, segmentation, source provenance and matched null selection."""
from collections import Counter
import argparse
import hashlib
import json
import random

from round35_fixtures import body,words
from round44_experiment import ROOT,load,verify,source_inputs,null_sample
from round44_radix_substitution import CONFIGS,decode_number,encode_word
from round45_solver import Model,score_key


def audit():
    verify('data/round45_execution_manifest.json');verify('data/round45_result_manifest.json')
    audit_fix=load('data/round45_audit_correction.json')
    for path,sha in load('data/round45_reference/initial_result_manifest.json')['sha256'].items():
        original=audit_fix['original_snapshots'].get(path,path)
        assert hashlib.sha256((ROOT/original).read_bytes()).hexdigest()==sha,original
    correction=load('data/round45_correction.json')
    for path,sha in load('data/round45_reference/initial_execution_manifest.json')['sha256'].items():
        original=correction['original_snapshots'].get(path,path)
        assert hashlib.sha256((ROOT/original).read_bytes()).hexdigest()==sha,original
    for path,sha in correction['preexisting_results_sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==sha
    assert all(load('results/round45_correction_check.json')['qualification_and_target_bytes_identical'].values())
    initial=(ROOT/'results/round45_execution.log').read_text()
    assert initial.count('\nnull ')==114 and 'TypeError: Object of type int64 is not JSON serializable' in initial
    p=load('data/round45_protocol.json');m=Model(p['model_sources']);metadata=load('data/round45_model_manifest.json')
    for name,raw in [('quad_table_sha256',m.table),('trie_children_sha256',m.children),('terminal_scores_sha256',m.terminal)]:
        assert hashlib.sha256(raw.tobytes()).hexdigest()==metadata[name]
    assert len(m.word_scores)==metadata['lexicon_words']==122368
    fixtures=load('data/round45_fixtures.json');assert len(fixtures)==30
    source_words={path:[w.upper() for w in words(body(path))] for path in p['qualification_sources']}
    occupied={path:set() for path in source_words}
    for f in fixtures:
        path,start=f['source'],f['word_offset'];plain=f['words'];positions=set(range(start,start+len(plain)))
        assert not positions&occupied[path];occupied[path].update(positions)
        assert source_words[path][start:start+len(plain)]==plain
        assert not any(' '+' '.join(plain)+' ' in text for text in m.source_streams)
        assert [w for frame in f['word_frames'] for w in frame]==plain
        assert [''.join(frame) for frame in f['word_frames']]==f['letter_frames']
        assert any(len(frame)>1 for frame in f['word_frames'])
        for enc in f['encodings']:
            assert [encode_word(frame,enc['true_key'],enc['codec'],enc['reverse']) for frame in f['letter_frames']]==enc['groups']

    def verify_fit(f,groups,source):
        frames=[decode_number(g,f['codec'],f['reverse']) for g in groups]
        if any(frame is None for frame in frames):
            assert f['status']=='invalid_encoding' and not f['candidates'];return
        assert f['status']=='heuristic_search_finished_not_exhaustive'
        assert len(f['bank_winners'])==2 and 1<=len(f['candidates'])<=16
        assert f['distinct_found_readings']==len({tuple(c['letter_frames']) for c in f['candidates']})
        assert f['banks_agree_on_letters']==(f['bank_winners'][0]['letter_frames']==f['bank_winners'][1]['letter_frames'])
        assert f['letter_count']==sum(map(len,frames))
        for c in f['candidates']+f['bank_winners']:
            checked=score_key(frames,[ord(x)-65 for x in c['key']],m,source not in ('chayenne','chayenne_2009'),p['search']['unknown'],p['search']['weight'])
            for key,value in checked.items():
                if isinstance(value,float):assert abs(c[key]-value)<1e-9,(key,c[key],value)
                else:assert c[key]==value,key
            assert c['bank_seed'] in p['bank_seeds'] and 0<=c['refinement_passes']<=p['search']['passes']
        assert f['candidates']==sorted(f['candidates'],key=lambda r:(-r['objective'],r['letter_frames']))

    q=load('results/round45_qualification.json');assert len(q['rows'])==120
    for row in q['rows']:
        f=fixtures[row['fixture']];enc=next(e for e in f['encodings'] if (e['codec'],e['reverse'])==(row['codec'],row['reverse']))
        verify_fit(row,enc['groups'],f['profile'])
        best=row['candidates'][0];a=''.join(f['letter_frames']);b=''.join(best['letter_frames'])
        assert row['character_accuracy']==sum(x==y for x,y in zip(a,b))/len(a)
        assert row['exact_letters']==(best['letter_frames']==f['letter_frames'])
        assert row['exact_internal_segmentation']==(best['word_frames']==f['word_frames'] and best['unknown_letters']==0)
        assert row['true_letters_found']==any(c['letter_frames']==f['letter_frames'] for c in row['candidates'])
        truth=score_key([decode_number(g,enc['codec'],enc['reverse']) for g in enc['groups']],
            [ord(x)-65 for x in enc['true_key']],m,f['profile']!='chayenne',p['search']['unknown'],p['search']['weight'])
        assert abs(row['true_key_objective']-truth['objective'])<1e-9
        assert row['segmentation_correct_under_true_key']==(truth['word_frames']==f['word_frames'])
        assert abs(row['best_found_minus_true_objective']-(best['objective']-truth['objective']))<1e-9
    for summary in q['summaries']:
        selected=[r for r in q['rows'] if all(r[k]==summary[k] for k in ['profile','codec','reverse'])]
        assert len(selected)==summary['samples']==10
        assert summary['mean_character_accuracy']==sum(r['character_accuracy'] for r in selected)/len(selected)
        for key in ['exact_letters','exact_internal_segmentation','true_letters_found','segmentation_correct_under_true_key','banks_agree_on_letters']:
            assert summary[key]==sum(r[key] for r in selected)
        assert summary['at_least_95pct_letters']==sum(r['character_accuracy']>=.95 for r in selected)

    def verify_scan(row):
        assert [(f['codec'],f['reverse']) for f in row['configurations']]==list(CONFIGS)
        for f in row['configurations']:verify_fit(f,row['groups'],row['source'])
        choices=[dict(codec=f['codec'],reverse=f['reverse'],**c) for f in row['configurations'] for c in f['candidates']]
        assert row['selected']==max(choices,key=lambda c:c['objective'])
        assert row['statistic']==row['selected']['objective']

    targets=load('results/round45_targets.json');sources=source_inputs()
    for row in targets['rows']:
        assert row['groups']==sources[row['source']]['groups'];verify_scan(row)
        c=row['selected'];observed={x for g in row['groups'] for x in decode_number(g,c['codec'],c['reverse'])}
        for other,frames in row['transfer_without_refitting'].items():
            symbols=[decode_number(g,c['codec'],c['reverse']) for g in sources[other]['groups']]
            assert frames==[None if f is None else ''.join(c['key'][x] if x in observed else '?' for x in f) for f in symbols]
    rng=random.Random(p['nulls']['seed']);nulls=load('results/round45_nulls.json');expected=[]
    for source in p['sources']:
        for family in p['nulls']['families']:
            for index in range(p['nulls']['per_family']):expected.append((source,family,index,null_sample(sources[source]['groups'],family,rng)))
    assert len(expected)==len(nulls['rows'])==114
    for row,(source,family,index,groups) in zip(nulls['rows'],expected):
        assert (row['source'],row['family'],row['index'],row['groups'])==(source,family,index,groups)
        verify_scan(row)
    real_stats={r['source']:r['statistic'] for r in targets['rows']}
    for s in nulls['summaries']:
        selected=[r for r in nulls['rows'] if (r['source'],r['family'])==(s['source'],s['family'])]
        assert len(selected)==s['samples']==19 and s['selected_real_score']==real_stats[s['source']]
        hits=sum(r['statistic']>=s['selected_real_score'] for r in selected)
        assert s['null_at_least_real']==hits and s['plus_one_upper_tail']==(hits+1)/20
        assert abs(s['null_mean']-sum(r['statistic'] for r in selected)/len(selected))<1e-12
    return dict(round=45,natural_windows=30,synthetic_encodings=120,qualification_banks=240,
        real_message_configurations=12,valid_real_banks=20,null_messages=114,null_configurations=456,
        valid_null_banks=760,qualification=q['summaries'],nulls=nulls['summaries'],
        translation_validated=False,complete_cipher_family_exclusion=False,documented_serialization_correction=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');args=parser.parse_args()
    result=audit()
    if args.full:
        from round45_experiment import calculate
        for name,value in calculate().items():assert json.loads(json.dumps(value))==load('results/round45_'+name+'.json'),name
        result['all_searches_repeated']=True
    print(json.dumps(result,indent=2))
