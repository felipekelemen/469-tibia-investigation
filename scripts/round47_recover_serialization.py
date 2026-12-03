#!/usr/bin/env python3
"""Replay only unsaved controls after the documented JSON count-type failure."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
from round44_experiment import ROOT,load,save,verify
from round47_experiment import initialize_worker,worker,summarize_nulls


def check_preserved():
    for name,expected in load('data/round47_correction.json')['preserved_sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected


if __name__=='__main__':
    verify('data/round47_execution_manifest.json');check_preserved()
    assert not (ROOT/'results/round47_nulls.json').exists()
    p=load('data/round47_protocol.json');inputs=load('data/round47_null_inputs.json');rows=[]
    with ProcessPoolExecutor(max_workers=4,initializer=initialize_worker) as pool:
        for i,row in enumerate(pool.map(worker,[('nulls',m) for m in inputs],chunksize=1)):
            rows.append(row);print('recovered null',i+1,'/',len(inputs),row['source'],flush=True)
    value=dict(rows=rows,summaries=summarize_nulls(rows,load('results/round47_targets.json')['rows'],p))
    save('results/round47_nulls.json',value);check_preserved()
    print('All nulls saved; qualification and target bytes unchanged.',flush=True)
