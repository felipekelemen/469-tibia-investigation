#!/usr/bin/env python3
"""Independent target certificates for the optional-terminal-space family."""
from collections import defaultdict
from functools import lru_cache
from round44_certificates import independent
from round44_experiment import load
from round48_experiment import model
from round48_certificates import state_parse,consistent


def independent_words(parsed,space):
    if parsed is None:return 'dangling_prefix',None
    if any(frame[0]==space for frame in parsed):return 'leading_space',None
    if any(a==b==space for frame in parsed for a,b in zip(frame,frame[1:])):return 'repeated_space',None
    if len({c for frame in parsed for c in frame if c!=space})>26:return 'more_than_26_letter_cells',None
    words=[]
    for frame in parsed:
        current=[]
        for c in frame:
            if c==space:
                assert current;words.append(tuple(current));current=[]
            else:current.append(c)
        if current:words.append(tuple(current))
    return 'valid',words


def calculate():
    lex,_,_,_=model();by_length=defaultdict(list)
    for word in sorted(lex):by_length[len(word)].append(word)
    @lru_cache(maxsize=None)
    def domain(symbols):return [w for w in by_length[len(symbols)] if consistent(symbols,w)]
    results=[]
    for mode,row in load('results/round49_targets.json')['rows'][0]['fits'].items():
        checks=[]
        for i,fit in enumerate(row['configurations']):
            parsed=state_parse(row['raw_frames'],fit['prefixes']);statuses=[]
            for space in fit['space_choices']:
                status,sw=independent_words(parsed,space);statuses.append(status)
            assert len(set(statuses))==1 and status==fit['structure_status']
            check=dict(fit_index=i,structural_choices=len(fit['space_choices']),structure_status=status)
            if status!='valid':check.update(verified=True,method='independent_state_and_terminal_rules')
            elif fit['status']=='unsat':
                empty=next((j for j,w in enumerate(sw) if not domain(w)),None)
                if empty is not None:check.update(verified=True,method='empty_dictionary_domain',word_index=empty,cells=list(sw[empty]),dictionary_words_of_length=len(by_length[len(sw[empty])]))
                else:
                    proof=independent(sw,lex,limit=20000000);assert proof['status'] in ('unsat','limited')
                    check.update(verified=proof['status']=='unsat',method='independent_list_filter_DFS',proof=proof)
            else:
                for c in fit['best_found']:
                    mapping=c['observed_cell_mapping'];space=c['space_cell']
                    assert len(set(mapping.values()))==len(mapping) and set(mapping.values())<=set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                    wire=[''.join(' ' if x==space else mapping[x] for x in f) for f in parsed]
                    assert wire==c['wire_text_frames'] and [t.endswith(' ') for t in wire]==c['terminal_spaces']
                    text=[t[:-1] if t.endswith(' ') else t for t in wire]
                    assert text==c['text_frames'] and [t.split(' ') for t in text]==c['word_frames']
                    assert all(w in lex for f in c['word_frames'] for w in f)
                check.update(verified=True,method='direct_witness_check' if fit['best_found'] else 'limit_not_exclusion',limited=not fit['complete'])
            checks.append(check)
        results.append(dict(mode=mode,checks=checks,all_target_negatives_verified=all(c['verified'] for c in checks),
            independently_confirmed_family_unsat=row['status']=='unsat' and all(c['verified'] for c in checks)))
    return dict(round=49,scope='Independent implementations on the same machine and fixed lexicon, not external review.',rows=results)


if __name__=='__main__':
    import json
    print(json.dumps(calculate(),separators=(',',':')))
