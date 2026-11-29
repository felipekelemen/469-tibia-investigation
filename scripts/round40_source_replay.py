#!/usr/bin/env python3
"""Optional execution of reviewed, ignored source blocks; never fetches code."""
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
WRAPPER='''import contextlib,io,json,runpy,sys
stream=io.StringIO()
try:
 with contextlib.redirect_stdout(stream):runpy.run_path(sys.argv[1],run_name="__main__")
 result={"ok":True,"stdout":stream.getvalue(),"codepoints":[ord(c) for c in stream.getvalue()]}
except Exception as exc:
 result={"ok":False,"exception":type(exc).__name__,"message":str(exc),"stdout":stream.getvalue()}
print(json.dumps(result))
'''


def run():
    protocol=json.loads((ROOT/'data/round40_experiment_protocol.json').read_text())
    def cap():
        limit=protocol['limits']['address_space_bytes'];resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
    rows=[]
    for source in json.loads((ROOT/'data/round40_code_sources.json').read_text()):
        path=ROOT/source['ignored_code_path']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
        result=subprocess.run([sys.executable,'-c',WRAPPER,str(path)],cwd=ROOT,
                              env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1'),
                              capture_output=True,text=True,timeout=protocol['limits']['process_timeout_seconds'],preexec_fn=cap)
        assert result.returncode==0,result.stderr
        rows.append({'variant':source['variant'],'source_sha256':source['sha256'],
                     'exact_script_unchanged':True,'observed':json.loads(result.stdout)})
    return {'round':40,'source_scripts':rows,'network_used':False,'scope':'Reviewed fenced source blocks, whitespace-normalized only; stdout and exceptions recorded without algorithm repair.'}


if __name__=='__main__':
    result=run()
    with (ROOT/'results/round40_exact_source_runs.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
