#!/usr/bin/env python3
"""Audit paired fixtures, terminal-space wire text, controls and full replay."""
import argparse
from collections import Counter
import hashlib
import json
from round44_experiment import ROOT,load,verify,source_inputs
from round44_radix_substitution import pattern
from round48_spaceboard import PREFIXES,cells,parse_cells
from round48_experiment import model,short_characters,language_score
from round48_certificates import state_parse
from round49_terminal import split_terminal,encode,rank,transfer
from round49_experiment import CHAY,KNIGHT,MODES,views,prepare_fixtures,prepare_nulls,summarize_qualification,summarize_nulls
from round49_certificates import calculate as certificates


def audit():
    verify('data/round49_execution_manifest.json');verify('data/round49_result_manifest.json')
    p=load('data/round49_protocol.json');lex,bank,scorer,training=model();meta=load('data/round48_model_manifest.json')
    assert len(lex)==meta['lexicon_size']==122368
    assert hashlib.sha256('\n'.join(sorted(lex)).encode()).hexdigest()==meta['lexicon_sha256']
    assert short_characters(training)==meta['frequent_short_characters']
    fixtures=load('data/round49_fixtures.json');null_inputs=load('data/round49_null_inputs.json');sources=source_inputs()
    assert fixtures==prepare_fixtures(p,lex,training) and len(fixtures)==20
    assert null_inputs==prepare_nulls(p) and len(null_inputs)==57
    for f in fixtures:
        assert encode(f['word_frames'],f['encoding_key'],f['prefixes'],f['terminal_spaces'])==views(f)['joint']
        assert [len(s) for s in f['chayenne_groups']]==[36,13]
        assert list(map(len,f['knightmare_groups']))==list(map(len,sources[KNIGHT]['groups'])) and f['knightmare_groups'][5]=='0'
        assert f['wire_text_frames']==[' '.join(w)+(' ' if end else '') for w,end in zip(f['word_frames'],f['terminal_spaces'])]
        assert f['terminal_spaces']==p['qualification']['terminal_patterns'][f['id']%8]

    def check_scan(row):
        covered=set();best=[];total=0;calls=0
        for fit in row['configurations']:
            prefixes=fit['prefixes'];parsed=parse_cells(row['raw_frames'],prefixes)
            assert parsed==state_parse(row['raw_frames'],prefixes)
            structures=[]
            for space in fit['space_choices']:
                pair=(tuple(prefixes),space);assert pair not in covered;covered.add(pair)
                structures.append(split_terminal(parsed,space))
            assert all(s==structures[0] for s in structures);s=structures[0]
            assert fit['structure_status']==s['status']
            if s['status']!='valid':
                assert fit['status']==s['status'] and fit['complete'] and not fit['best_found'] and fit['solutions_found']==0;continue
            calls+=1;total+=fit['solutions_found']
            assert fit['observed_cells']==s['observed_cells'] and fit['terminal_spaces']==s['terminal_spaces']
            assert fit['space_observed']==s['space_observed']
            sw=[tuple(w) for f in s['symbol_frames'] for w in f]
            assert fit['initial_domain_sizes']==[len(bank.domain(pattern(w))[0]) for w in dict.fromkeys(sw)]
            assert fit['complete']==(fit['status'] in ('sat','unsat'))
            assert fit['best_found']==sorted(fit['best_found'],key=rank)
            assert len(fit['best_found'])==min(5,fit['solutions_found'])
            for c in fit['best_found']:
                mapping=c['observed_cell_mapping'];assert set(mapping)==set(s['observed_cells'])
                assert len(set(mapping.values()))==len(mapping) and set(mapping.values())<=set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                assert c['prefixes']==prefixes and c['space_choices']==fit['space_choices'] and c['space_cell']==fit['space_choices'][0]
                assert c['terminal_spaces']==s['terminal_spaces'] and c['space_observed']==s['space_observed']
                wire=[''.join(' ' if x==c['space_cell'] else mapping[x] for x in f) for f in parsed]
                assert wire==c['wire_text_frames']
                assert wire==[t+(' ' if end else '') for t,end in zip(c['text_frames'],c['terminal_spaces'])]
                assert [t.split(' ') for t in c['text_frames']]==c['word_frames'] and all(w in lex for f in c['word_frames'] for w in f)
                inv={letter:cell for cell,letter in mapping.items()};inv[' ']=c['space_cell']
                assert [''.join(inv[x] for x in text) for text in wire]==row['raw_frames']
                assert abs(c['score']-language_score(c['word_frames'],scorer))<1e-12;best.append(c)
        assert covered=={(tuple(prefix),space) for prefix in PREFIXES for space in cells(prefix)}
        assert row['structural_choices']==1260 and row['solver_calls']==calls
        complete=all(f['complete'] for f in row['configurations']);assert row['complete']==complete==row['found_texts_are_exhaustive']
        assert row['capped_fits']==sum(not f['complete'] for f in row['configurations'])
        selected=min(best,key=rank) if best else None;assert row['selected']==selected
        assert row['best_found_score']==(selected['score'] if selected else None)
        assert row['status']==('sat_complete' if complete and selected else 'unsat' if complete else 'incomplete')
        assert len({tuple(c['wire_text_frames']) for c in best})<=row['distinct_found_texts']<=total

    def check_pair(row,item):
        assert row['chayenne_groups']==item['chayenne_groups'] and row['knightmare_groups']==item['knightmare_groups']
        assert list(row['fits'])==MODES
        for mode,frames in views(item).items():
            assert row['fits'][mode]['raw_frames']==frames and row['fits'][mode]['source']==mode;check_scan(row['fits'][mode])
        for source,other in [(CHAY,KNIGHT),(KNIGHT,CHAY)]:
            c=row['fits'][source]['selected'];expected=None if c is None else transfer(views(item)[other],c)
            assert row['individual_transfers'][source]==expected

    q=load('results/round49_qualification.json');t=load('results/round49_targets.json');n=load('results/round49_nulls.json')
    assert len(q['rows'])==20 and len(t['rows'])==1 and len(n['rows'])==57
    for row,f in zip(q['rows'],fixtures):
        check_pair(row,f);assert row['fixture']==f['id'] and row['design']==f['design']
        truth=f['wire_text_frames'];fits=row['fits'];metrics=row['metrics']
        for mode,key,expected in [(CHAY,'individual_chayenne_exact',truth[:2]),(KNIGHT,'individual_knightmare_exact',truth[2:]),('joint','joint_both_exact',truth)]:
            c=fits[mode]['selected'];assert metrics[key]==(c is not None and c['wire_text_frames']==expected)
        assert metrics['individual_both_exact']==(metrics['individual_chayenne_exact'] and metrics['individual_knightmare_exact'])
        assert metrics['joint_unique_recovery']==(fits['joint']['complete'] and fits['joint']['distinct_found_texts']==1 and metrics['joint_both_exact'])
    assert q['summaries']==summarize_qualification(q['rows'],p)
    actual=dict(chayenne_groups=sources[CHAY]['groups'],knightmare_groups=sources[KNIGHT]['groups']);check_pair(t['rows'][0],actual)
    for row,item in zip(n['rows'],null_inputs):
        assert row['family']==item['family'] and row['index']==item['index'];check_pair(row,item)
        for key,original in [('chayenne_groups',actual['chayenne_groups']),('knightmare_groups',actual['knightmare_groups'])]:
            got=item[key];assert list(map(len,got))==list(map(len,original))
            if item['family']!='uniform_digits':
                assert all(Counter(a)==Counter(b) for a,b in zip(original,got))
            if item['family']=='shuffle_preserve_frame_last_digit':
                ends=[0,1] if key=='chayenne_groups' else [len(got)-1]
                assert all(got[i][-1]==original[i][-1] for i in ends)
        assert item['knightmare_groups'][5]=='0'
    assert n['summaries']==summarize_nulls(n['rows'],t['rows'][0],p)
    cert=certificates();assert cert==load('results/round49_certificates.json')
    return dict(round=49,known_pairs=20,null_pairs=57,models_per_pair=3,
        qualification=q['summaries'],nulls=n['summaries'],
        targets=[dict(mode=m,status=r['status'],distinct_found_texts=r['distinct_found_texts'],capped_fits=r['capped_fits'],best_found_score=r['best_found_score']) for m,r in t['rows'][0]['fits'].items()],
        solver_calls={name:sum(fit['solver_calls'] for row in value['rows'] for fit in row['fits'].values()) for name,value in [('qualification',q),('targets',t),('nulls',n)]},
        independently_excluded_modes=[r['mode'] for r in cert['rows'] if r['independently_confirmed_family_unsat']],
        translation_validated=False,universal_impossibility_proved=False)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--full',action='store_true');args=ap.parse_args();result=audit()
    if args.full:
        from round49_experiment import calculate
        for name,value in calculate().items():assert value==load('results/round49_'+name+'.json'),name
        result['all_searches_repeated']=True
    print(json.dumps(result,indent=2))
