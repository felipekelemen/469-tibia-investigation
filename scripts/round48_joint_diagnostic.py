#!/usr/bin/env python3
"""Post-hoc consequence of all tested structures, not a new statistical search."""
from round44_experiment import load
from round48_spaceboard import raw_frames,parse_cells,split_words


def calculate():
    targets={r['source']:r for r in load('results/round48_targets.json')['rows']}
    cert=load('results/round48_certificates.json')
    assert all(r['all_target_negatives_verified'] for r in cert['rows'])
    possible={}
    for source,row in targets.items():
        possible[source]={(tuple(f['prefixes']),s) for f in row['configurations']
                          if f['solutions_found'] or not f['complete'] for s in f['space_choices']}
    a=possible['chayenne_2009'];b=possible['knightmare_2012'];rows=[]
    for prefixes,space in sorted(a):
        parsed=parse_cells(raw_frames('knightmare_2012',targets['knightmare_2012']['groups']),prefixes)
        rows.append(dict(prefixes=list(prefixes),space_cell=space,
            knightmare_structure_status=split_words(parsed,space)['status'],
            knightmare_ends_with_space=parsed is not None and parsed[-1][-1]==space))
    return dict(round=48,role='post_hoc_structural_consequence_of_R48_not_new_evidence_or_new_p_value',
        possible_structures={s:[dict(prefixes=list(p),space_cell=c) for p,c in sorted(v)] for s,v in possible.items()},
        joint_chayenne_knightmare_possible_structures=[dict(prefixes=list(p),space_cell=c) for p,c in sorted(a&b)],
        joint_key_excluded_within_strict_R48_model=not bool(a&b),
        chayenne_structures_applied_to_knightmare=rows,
        scope='Conditional on R48 parser, fresh frame states, no edge spaces, injective letters and frozen lexicon. Does not authenticate digit5 as a space in Tibia.')


if __name__=='__main__':
    import json
    print(json.dumps(calculate(),indent=2))
