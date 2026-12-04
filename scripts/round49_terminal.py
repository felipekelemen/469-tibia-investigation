#!/usr/bin/env python3
"""Allow one actual terminal space cell, preserving its decoded character."""
from math import factorial
from round44_radix_substitution import solve
from round48_spaceboard import PREFIXES,cells,parse_cells,encode as encode_strict
from round48_experiment import frame_words,language_score,digest_texts


def split_terminal(parsed,space):
    if parsed is None:return dict(status='dangling_prefix')
    if any(f[0]==space for f in parsed):return dict(status='leading_space')
    if any(a==b==space for f in parsed for a,b in zip(f,f[1:])):return dict(status='repeated_space')
    seen=sorted({c for f in parsed for c in f if c!=space})
    if len(seen)>26:return dict(status='more_than_26_letter_cells')
    index={c:i for i,c in enumerate(seen)};frames=[];terminal=[]
    for frame in parsed:
        end=frame[-1]==space;terminal.append(end);content=frame[:-1] if end else frame
        out=[[]]
        for c in content:
            if c==space:out.append([])
            else:out[-1].append(index[c])
        assert all(out)
        frames.append(out)
    return dict(status='valid',observed_cells=seen,symbol_frames=frames,terminal_spaces=terminal,
                space_observed=any(space in f for f in parsed))


def encode(word_frames,key,prefixes,terminal):
    if len(terminal)!=len(word_frames) or any(type(x) is not bool for x in terminal):raise ValueError('One boolean per frame required')
    return [text+(key[' '] if end else '') for text,end in zip(encode_strict(word_frames,key,prefixes),terminal)]


def rank(c):return (-c['score'],c['wire_text_frames'],c['prefixes'],c['space_cell'])


def scan(source,frames,bank,scorer,p):
    fits=[];all_texts=set();candidates=[]
    for prefixes in PREFIXES:
        parsed=parse_cells(frames,prefixes);board=cells(prefixes)
        observed={c for f in parsed for c in f} if parsed is not None else set()
        missing=[c for c in board if c not in observed]
        choices=[board] if parsed is None else [[c] for c in board if c in observed]+([missing] if missing else [])
        choices.sort()
        for aliases in choices:
            space=aliases[0];structure=split_terminal(parsed,space)
            fit=dict(prefixes=list(prefixes),space_choices=aliases,structure_status=structure['status'],
                     status=structure['status'],complete=True,nodes=0,solutions_found=0,best_found=[])
            if structure['status']=='valid':
                symbols=[w for f in structure['symbol_frames'] for w in f]
                result=solve(symbols,bank,**p['search_limits']);found=set();ranked=[]
                for solution in result['solutions']:
                    wf=frame_words(solution['words'],structure['symbol_frames']);text=[' '.join(f) for f in wf]
                    wire=[t+(' ' if end else '') for t,end in zip(text,structure['terminal_spaces'])]
                    row=dict(prefixes=list(prefixes),space_cell=space,space_choices=aliases,
                        space_observed=structure['space_observed'],terminal_spaces=structure['terminal_spaces'],
                        word_frames=wf,text_frames=text,wire_text_frames=wire,
                        observed_cell_mapping={c:solution['key'][str(i)] for i,c in enumerate(structure['observed_cells'])},
                        score=language_score(wf,scorer))
                    found.add(tuple(wire));ranked.append(row)
                ranked.sort(key=rank)
                fit.update({k:result[k] for k in ['status','complete','nodes','solutions_found','initial_domain_sizes']})
                fit.update(observed_cells=structure['observed_cells'],space_observed=structure['space_observed'],
                    terminal_spaces=structure['terminal_spaces'],word_lengths=[[len(w) for w in f] for f in structure['symbol_frames']],
                    unused_board_completions_per_observed_key_and_space=factorial(27-len(structure['observed_cells'])),
                    found_plaintexts_sha256=digest_texts(found),best_found=ranked[:5])
                all_texts.update(found);candidates.extend(ranked[:5])
            fits.append(fit)
    assert sum(len(f['space_choices']) for f in fits)==1260
    selected=min(candidates,key=rank) if candidates else None;complete=all(f['complete'] for f in fits)
    return dict(source=source,raw_frames=frames,configurations=fits,selected=selected,
        best_found_score=None if selected is None else selected['score'],complete=complete,
        status='sat_complete' if complete and selected else 'unsat' if complete else 'incomplete',
        distinct_found_texts=len(all_texts),found_texts_are_exhaustive=complete,found_plaintexts_sha256=digest_texts(all_texts),
        structural_choices=1260,solver_calls=sum(f['structure_status']=='valid' for f in fits),capped_fits=sum(not f['complete'] for f in fits)),all_texts


def transfer(frames,candidate):
    if not candidate['space_observed']:return dict(status='unobserved_space_role_not_identified',wire_text_frames=None)
    parsed=parse_cells(frames,candidate['prefixes']);space=candidate['space_cell'];s=split_terminal(parsed,space)
    if s['status']!='valid':return dict(status=s['status'],wire_text_frames=None)
    mapping=candidate['observed_cell_mapping']
    return dict(status='partial_observed_key',wire_text_frames=[
        ''.join(' ' if x==space else mapping.get(x,'?') for x in frame) for frame in parsed])
