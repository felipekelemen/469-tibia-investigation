#!/usr/bin/env python3
"""Rebuild only assembly v1 in a clean public snapshot and compare artifacts."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import tempfile
import time

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'data/hellgate_assembly_v1'
OUT=ROOT/'results/hellgate_assembly_v1'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    frozen=json.loads((BASE/'frozen.json').read_text());jobs=[]
    with tempfile.TemporaryDirectory(prefix='469-assembly-v1-replay-') as directory:
        clean=Path(directory)
        for name,digest in frozen['sha256'].items():
            assert sha(ROOT/name)==digest,name
            dest=clean/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
        shutil.copyfile(BASE/'frozen.json',clean/'data/hellgate_assembly_v1/frozen.json')
        commands=[('unit_tests',['python3','-m','unittest','discover','-s','tests','-p','test_hellgate_assembly_v1.py','-v']),
                  ('prepare',['python3','scripts/hellgate_assembly_v1.py','prepare']),
                  ('run',['python3','scripts/hellgate_assembly_v1.py','run'])]
        for name,command in commands:
            start=time.monotonic();log=OUT/f'replay_{name}.log'
            with log.open('w') as stream:
                result=subprocess.run(command,cwd=clean,stdout=stream,stderr=subprocess.STDOUT)
            jobs.append({'name':name,'command':command,'exit_code':result.returncode,
                         'seconds':time.monotonic()-start,'log':str(log.relative_to(ROOT)),'sha256':sha(log)})
            assert result.returncode==0,name
            print('Replay completed:',name,flush=True)
        matches=[]
        for p in sorted((clean/'results/hellgate_assembly_v1').rglob('*')):
            if p.is_file():
                relative=p.relative_to(clean);same=sha(p)==sha(ROOT/relative)
                assert same,str(relative);matches.append(str(relative))
        assert sha(clean/'data/hellgate_assembly_v1/split.json')==sha(BASE/'split.json')
    record={'all_passed':True,'jobs':jobs,'identical_artifacts':matches,
            'network_used':False,'private_files_copied':False,'external_review':False,
            'scope':'Clean same-runtime replay of the new experiment only. No R1-R50 rerun.'}
    (OUT/'replay_checks.json').write_text(json.dumps(record,indent=2)+'\n')
    print('All',len(matches),'artifacts identical.')


if __name__=='__main__':main()
