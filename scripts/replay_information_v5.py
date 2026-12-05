#!/usr/bin/env python3
"""Replay the minimal public audit inputs without private workbook cache or network."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
ROOT=Path(__file__).resolve().parents[1]


def run():
    manifest=json.loads((ROOT/'data/information_v5/input_manifest.json').read_text())
    names=sorted(set(manifest['sha256'])|{'data/information_v5/input_manifest.json','results/information_v5_audit.json'})
    inputs={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in names}
    jobs=[('audit',['python3','scripts/check_information_v5.py']),('tests',['python3','-m','unittest','discover','-s','tests','-p','test_information_v5.py','-v'])]
    logs=ROOT/'results/information_v5_replay';logs.mkdir(exist_ok=True);records=[]
    with tempfile.TemporaryDirectory(prefix='469-info-v5-',dir='/workspace') as temp:
        dst=Path(temp)
        for p in names:
            (dst/p).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/p,dst/p)
        assert not (dst/'data/private').exists()
        for name,command in jobs:
            log=logs/(name+'.log');start=time.monotonic()
            with log.open('w') as stream:
                r=subprocess.run(command,cwd=dst,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=stream,stderr=subprocess.STDOUT,timeout=60)
            records.append(dict(name=name,command=command,exit_code=r.returncode,seconds=time.monotonic()-start,log=str(log.relative_to(ROOT)),sha256=hashlib.sha256(log.read_bytes()).hexdigest()))
            assert r.returncode==0,records[-1]
        assert all(hashlib.sha256((dst/p).read_bytes()).hexdigest()==digest for p,digest in inputs.items())
    result=dict(inputs_sha256=inputs,jobs=records,all_passed=True,private_cache_present=False,network_used=False,scope='Minimal sufficient public-file snapshot on same runtime; not all historical experiments and not external review.')
    target=ROOT/'results/information_v5_clean_replay.json';assert not target.exists();target.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':run()
