#!/usr/bin/env python3
"""Record all frozen checker outcomes, retaining limits instead of asserting SAT."""
import json
import sys

from round41_experiment import ROOT, compatible, encode, independent_boundaries, load, prepare_fixtures, verify


def calculate(progress=False):
    verify('data/round41_input_manifest.json');verify('data/round41_execution_manifest.json')
    fixtures=load('data/round41_fixtures.json');assert fixtures==prepare_fixtures()
    budget=load('data/round41_experiment_protocol.json')['solver']['max_nodes_per_case']
    small=[];positive=[]
    for row in fixtures['small']:
        result=compatible(row['plain'],row['cipher'],budget)
        expected=independent_boundaries(row['plain'],row['cipher'])
        assert result['status']!='UNKNOWN' and (result['status']=='SAT')==expected
        small.append(dict(row,result=result,boundary_enumeration_agrees=True))
    for index,row in enumerate(fixtures['positive']):
        assert encode(row['plain'],row['generating_key'])==row['cipher']
        result=compatible(row['plain'],row['cipher'],budget)
        assert result['status']!='UNSAT','Known encoding contradicted'
        if result['status']=='SAT':assert encode(row['plain'],result['witness'])==row['cipher']
        positive.append(dict(row,result=result))
        if progress:print(json.dumps({'case':index,'status':result['status'],'nodes':result['nodes']}),file=sys.stderr,flush=True)
    return {'round':41,'method':'DFS_v1','small':small,'positive':positive,
            'qualified':all(row['result']['status']=='SAT' for row in positive),
            'unchanged_node_budget':budget,'scope':'Known encodings only; UNKNOWN is not a negative.'}


if __name__=='__main__':
    result=calculate(progress=True)
    with (ROOT/'results/round41_dfs_qualification.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
