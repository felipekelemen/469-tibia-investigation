#!/usr/bin/env python3
"""Verify fixtures, retained witnesses, selection, controls and exact replay."""
import argparse
from collections import Counter
import hashlib
import json
from math import factorial
from round44_experiment import ROOT,load,verify,source_inputs
from round48_spaceboard import PREFIXES,cells,raw_frames,parse_cells,split_words,encode,transfer
from round48_experiment import (model,short_characters,prepare_fixtures,prepare_nulls,
    candidate_rank,language_score,summarize_qualification,summarize_nulls)
from round48_certificates import calculate as certificates,state_parse


def audit():
    verify('data/round48_execution_manifest.json');verify('data/round48_result_manifest.json')
    p=load('data/round48_protocol.json');lex,bank,scorer,streams=model()
    metadata=load('data/round48_model_manifest.json')
    assert metadata['lexicon_size']==len(lex)==122368
    assert metadata['lexicon_sha256']==hashlib.sha256('\n'.join(sorted(lex)).encode()).hexdigest()
    assert metadata['frequent_short_characters']==short_characters(streams)
    fixtures=load('data/round48_fixtures.json');null_inputs=load('data/round48_null_inputs.json')
    assert fixtures==prepare_fixtures(p,lex,streams) and len(fixtures)==60
    assert null_inputs==prepare_nulls(p) and len(null_inputs)==114
    sources=source_inputs()
    for f in fixtures:
        assert encode(f['word_frames'],f['encoding_key'],f['prefixes'])==raw_frames(f['profile'],f['groups'])
        assert list(map(len,f['groups']))==list(map(len,sources[f['profile']]['groups']))
        if f['profile']=='knightmare_2012':assert f['groups'][5]=='0'
        if f['design']=='frequent_short':
            assert {c for c,code in f['encoding_key'].items() if len(code)==1}==set(metadata['frequent_short_characters'])

    def check_scan(row):
        covered=set();best=[];all_complete=True;total=0;calls=0
        for fit in row['configurations']:
            prefixes=fit['prefixes'];parsed=parse_cells(raw_frames(row['source'],row['groups']),prefixes)
            assert parsed==state_parse(raw_frames(row['source'],row['groups']),prefixes)
            assert fit['space_choices']==sorted(fit['space_choices']) and fit['space_choices']
            structures=[]
            for space in fit['space_choices']:
                pair=(tuple(prefixes),space);assert pair not in covered;covered.add(pair)
                structures.append(split_words(parsed,space))
            assert all(s==structures[0] for s in structures)
            s=structures[0];assert fit['structure_status']==s['status']
            if s['status']!='valid':
                assert fit['status']==s['status'] and fit['complete'] and fit['solutions_found']==0 and not fit['best_found'];continue
            calls+=1;all_complete&=fit['complete'];total+=fit['solutions_found']
            assert fit['observed_cells']==s['observed_cells'] and fit['space_observed']==s['space_observed']
            assert fit['word_lengths']==[[len(w) for w in f] for f in s['symbol_frames']]
            assert fit['unused_board_completions_per_observed_key_and_space']==factorial(27-len(s['observed_cells']))
            symbol_words=[tuple(w) for f in s['symbol_frames'] for w in f]
            from round44_radix_substitution import pattern
            expected=[len(bank.domain(pattern(w))[0]) for w in dict.fromkeys(symbol_words)]
            assert fit['initial_domain_sizes']==expected
            assert fit['complete']==(fit['status'] in ('sat','unsat'))
            assert fit['best_found']==sorted(fit['best_found'],key=candidate_rank)
            assert len(fit['best_found'])==min(5,fit['solutions_found'])
            if fit['status']=='unsat':assert fit['solutions_found']==0
            for c in fit['best_found']:
                mapping=c['observed_cell_mapping'];assert set(mapping)==set(s['observed_cells'])
                assert len(set(mapping.values()))==len(mapping) and set(mapping.values())<=set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                assert c['prefixes']==prefixes and c['space_choices']==fit['space_choices'] and c['space_cell']==fit['space_choices'][0]
                assert c['space_observed']==s['space_observed']
                rendered=[''.join(' ' if x==c['space_cell'] else mapping[x] for x in f) for f in parsed]
                assert rendered==c['text_frames'] and [t.split(' ') for t in rendered]==c['word_frames']
                assert all(w in lex for f in c['word_frames'] for w in f)
                assert abs(c['score']-language_score(c['word_frames'],scorer))<1e-12
                best.append(c)
        assert covered=={(tuple(prefix),space) for prefix in PREFIXES for space in cells(prefix)}
        assert row['structural_choices']==1260 and row['solver_calls']==calls
        assert row['complete']==all_complete and row['found_texts_are_exhaustive']==all_complete
        assert row['capped_fits']==sum(not f['complete'] for f in row['configurations'])
        chosen=min(best,key=candidate_rank) if best else None;assert row['selected']==chosen
        assert row['best_found_score']==(chosen['score'] if chosen else None)
        assert row['status']==('sat_complete' if all_complete and chosen else 'unsat' if all_complete else 'incomplete')
        assert len({tuple(c['text_frames']) for c in best})<=row['distinct_found_texts']<=total

    q=load('results/round48_qualification.json');targets=load('results/round48_targets.json');nulls=load('results/round48_nulls.json')
    assert len(q['rows'])==60 and len(targets['rows'])==3 and len(nulls['rows'])==114
    for row,f in zip(q['rows'],fixtures):
        assert row['fixture']==f['id'] and row['source']==f['profile'] and row['design']==f['design'] and row['groups']==f['groups'];check_scan(row)
        assert row['metrics']['best_found_exact']==(row['selected'] is not None and row['selected']['text_frames']==f['text_frames'])
        assert row['metrics']['complete_unique_recovery']==(row['complete'] and row['distinct_found_texts']==1 and row['metrics']['truth_found'])
        if row['metrics']['best_found_exact']:assert row['metrics']['truth_found']
    assert q['summaries']==summarize_qualification(q['rows'],p)
    for row in targets['rows']:
        assert row['groups']==sources[row['source']]['groups'];check_scan(row);c=row['selected']
        expected=None if c is None else {s:transfer(s,v['groups'],c['prefixes'],c['space_cell'],c['observed_cell_mapping'],c['space_observed']) for s,v in sources.items() if s!=row['source']}
        assert row['transfer_without_refitting']==expected
    for row,item in zip(nulls['rows'],null_inputs):
        assert all(row[k]==item[k] for k in item);check_scan(row)
    assert nulls['summaries']==summarize_nulls(nulls['rows'],targets['rows'],p)
    cert=certificates();assert cert==load('results/round48_certificates.json')
    return dict(round=48,natural_windows=60,null_messages=114,structural_choices_per_message=1260,
        qualification=q['summaries'],nulls=nulls['summaries'],
        targets=[dict(source=r['source'],status=r['status'],distinct_found_texts=r['distinct_found_texts'],capped_fits=r['capped_fits'],best_found_score=r['best_found_score']) for r in targets['rows']],
        solver_calls={k:sum(r['solver_calls'] for r in v['rows']) for k,v in [('qualification',q),('targets',targets),('nulls',nulls)]},
        independently_excluded_sources=[r['source'] for r in cert['rows'] if r['independently_confirmed_family_unsat']],
        translation_validated=False,universal_impossibility_proved=False)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--full',action='store_true');args=ap.parse_args()
    result=audit()
    if args.full:
        from round48_experiment import calculate
        for name,value in calculate().items():assert value==load('results/round48_'+name+'.json'),name
        result['all_searches_repeated']=True
    print(json.dumps(result,indent=2))
