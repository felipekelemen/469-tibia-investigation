#!/usr/bin/env python3
"""Independent character-state parsing and direct finite-lexicon contradictions."""
from collections import defaultdict
from functools import lru_cache
from round44_certificates import independent
from round44_experiment import load,source_inputs
from round48_experiment import model


def state_parse(texts,prefixes):
    result=[]
    for text in texts:
        row=[];pending=None
        for digit in text:
            if pending is not None:row.append(pending+digit);pending=None
            elif digit in prefixes:pending=digit
            else:row.append(digit)
        if pending is not None:return None
        result.append(row)
    return result


def independent_words(parsed,space):
    if parsed is None:return 'dangling_prefix',None
    if any(f[0]==space or f[-1]==space for f in parsed):return 'edge_space',None
    if any(space==a==b for f in parsed for a,b in zip(f,f[1:])):return 'repeated_space',None
    if len({c for f in parsed for c in f if c!=space})>26:return 'more_than_26_letter_cells',None
    all_words=[]
    for frame in parsed:
        word=[]
        for c in frame:
            if c==space:all_words.append(tuple(word));word=[]
            else:word.append(c)
        all_words.append(tuple(word))
    return 'valid',all_words


def consistent(symbols,word):
    forward={};backward={}
    for symbol,letter in zip(symbols,word):
        if symbol in forward and forward[symbol]!=letter:return False
        if letter in backward and backward[letter]!=symbol:return False
        forward[symbol]=letter;backward[letter]=symbol
    return len(symbols)==len(word)


def calculate():
    lex,_,_,_=model();by_length=defaultdict(list)
    for w in sorted(lex):by_length[len(w)].append(w)
    @lru_cache(maxsize=None)
    def domain(symbols):return [w for w in by_length[len(symbols)] if consistent(symbols,w)]
    results=[]
    for row in load('results/round48_targets.json')['rows']:
        texts=row['groups'] if row['source']=='chayenne_2009' else [''.join(row['groups'])]
        checks=[]
        for index,fit in enumerate(row['configurations']):
            parsed=state_parse(texts,fit['prefixes'])
            statuses=[]
            for space in fit['space_choices']:
                status,sw=independent_words(parsed,space);statuses.append(status)
            assert len(set(statuses))==1 and status==fit['structure_status']
            checked=dict(fit_index=index,structural_choices=len(fit['space_choices']),structure_status=status)
            if status!='valid':checked.update(verified=True,method='independent_character_state_and_space_rules')
            elif fit['status']=='unsat':
                empty=next((i for i,w in enumerate(sw) if not domain(w)),None)
                if empty is not None:
                    checked.update(verified=True,method='empty_dictionary_domain',word_index=empty,
                        cells=list(sw[empty]),dictionary_words_of_length=len(by_length[len(sw[empty])]))
                else:
                    proof=independent(sw,lex,limit=20000000)
                    assert proof['status'] in ('unsat','limited'),proof
                    checked.update(verified=proof['status']=='unsat',method='independent_list_filter_DFS',proof=proof)
            else:
                for candidate in fit['best_found']:
                    mapping=candidate['observed_cell_mapping'];space=candidate['space_cell']
                    assert len(mapping.values())==len(set(mapping.values())) and set(mapping.values())<=set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                    decoded=[''.join(' ' if c==space else mapping[c] for c in f) for f in parsed]
                    assert decoded==candidate['text_frames']
                    assert all(word in lex for text in decoded for word in text.split(' '))
                checked.update(verified=True,method='direct_witness_check' if fit['best_found'] else 'limit_not_exclusion',
                               limited=not fit['complete'])
            checks.append(checked)
        results.append(dict(source=row['source'],checks=checks,
            all_target_negatives_verified=all(c['verified'] for c in checks),
            independently_confirmed_family_unsat=row['status']=='unsat' and all(c['verified'] for c in checks)))
    return dict(round=48,scope='Independent implementations on same machine, same finite lexicon; not external review.',rows=results)


if __name__=='__main__':
    import json
    print(json.dumps(calculate(),indent=2))
