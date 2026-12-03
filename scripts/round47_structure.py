#!/usr/bin/env python3
"""Exact parser diagnostics; separate from heuristic plaintext recovery."""
from collections import Counter
import json
from round44_experiment import load,source_inputs
from round47_checkerboard import PREFIXES,parse,raw_frames


def calculate():
    rows=[]
    for prefixes in PREFIXES:
        parsed=parse(['3478'],prefixes)
        rows.append(dict(prefixes=list(prefixes),status=parsed['status'],
                         cells=parsed['codes'],letter_count=None if parsed['frames'] is None else len(parsed['frames'][0])))
    counts=Counter(str(r['letter_count']) if r['letter_count'] is not None else r['status'] for r in rows)
    assert counts=={'2':1,'3':21,'4':15,'dangling_prefix':8}
    distributions=[];fixtures=load('data/round47_fixtures.json')
    for source,value in source_inputs().items():
        parsings=[parse(raw_frames(source,value['groups']),p) for p in PREFIXES]
        lengths=[sum(map(len,r['frames'])) for r in parsings if r['status']=='valid']
        positive_lengths=[sum(map(len,f['letter_frames'])) for f in fixtures if f['profile']==source]
        distributions.append(dict(source=source,real_digits=sum(map(len,value['groups'])),
            real_valid_parsers=len(lengths),real_decoded_length_range=[min(lengths),max(lengths)],
            positive_true_length_range=[min(positive_lengths),max(positive_lengths)],
            positive_conditioning='Exact digit length, not exact decoded-letter count, repetitions or digit frequencies'))
    return dict(round=47,identifier_3478=dict(rows=rows,counts=dict(counts),
                direct_eight_letter_names_impossible=True,
                scope='Only this one-cell-one-letter prefix model, with 3478 parsed as a complete initial-state frame; no claim about whole-word codes or identifiers.'),
                qualification_length_diagnostics=distributions)


if __name__=='__main__':print(json.dumps(calculate(),indent=2))
