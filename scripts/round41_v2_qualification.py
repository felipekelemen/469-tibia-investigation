#!/usr/bin/env python3
"""Complete the second frozen benchmark without turning UNKNOWN into rejection."""
import json
import sys

from round41_experiment import ROOT, encode, independent_boundaries, load, verify
from round41_capacity import compatible


def calculate(progress=False):
    for path in ['data/round41_input_manifest.json','data/round41_execution_manifest.json','data/round41_v2_execution_manifest.json']:verify(path)
    fixtures=load('data/round41_v2_fixtures.json')
    budget=load('data/round41_v2_protocol.json')['budgets']['max_nodes_per_case']
    small=[];positive=[];development=[]
    for row in fixtures['small']:
        answer=compatible(row['plain'],row['cipher'],budget)
        expected=independent_boundaries(row['plain'],row['cipher'])
        assert answer['status']!='UNKNOWN' and (answer['status']=='SAT')==expected
        small.append(dict(row,result=answer,boundary_enumeration_agrees=True))
    for label,rows,out in [('fresh',fixtures['positive'],positive),('development',load('data/round41_fixtures.json')['positive'],development)]:
        for index,row in enumerate(rows):
            assert encode(row['plain'],row['generating_key'])==row['cipher']
            answer=compatible(row['plain'],row['cipher'],budget)
            assert answer['status']!='UNSAT'
            if answer['status']=='SAT':assert encode(row['plain'],answer['witness'])==row['cipher']
            out.append(dict(row,result=answer))
            if progress:print(json.dumps({'group':label,'case':index,'status':answer['status'],'nodes':answer['nodes']}),file=sys.stderr,flush=True)
    return {'round':41,'method':'DFS_v2_disjoint_capacity','fresh_small':small,'fresh_positive':positive,'previously_seen_development':development,
            'fresh_gate_passed':all(row['result']['status']=='SAT' for row in positive),
            'all_known_positive_cases_recovered':all(row['result']['status']=='SAT' for row in positive+development),
            'unchanged_node_budget':budget,'scope':'Compatibility benchmark only; record all limits; no real-claim or null-control solver application.'}


if __name__=='__main__':
    result=calculate(progress=True)
    with (ROOT/'results/round41_capacity_qualification.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
