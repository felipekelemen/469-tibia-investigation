#!/usr/bin/env python3
"""Bind the final R40 report, audit results and clean public replay."""
import hashlib
import json
import re

from round40_experiment import ROOT, load, verify
from run_round40 import audit


def check():
    verify('data/round40_publication_manifest.json')
    result=audit();clean=load('results/round40_clean_replay.json')
    protocol=load('data/round40_replay_protocol.json')
    assert clean['round']==40 and clean['all_commands_passed']
    assert clean['snapshot_files']==len(clean['snapshot_sha256'])
    assert not clean['changed_or_removed_snapshot_files']
    assert not clean['network_used'] and not clean['external_reviewer']
    assert [(r['id'],r['command']) for r in clean['jobs']]==[(r['id'],r['command']) for r in protocol['jobs']]
    for job in clean['jobs']:
        assert job['exit_code']==0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest()==job['log_sha256']
    tests=(ROOT/'results/round40_replay/tests.log').read_text()
    count=int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count==350 and tests.rstrip().endswith('OK')
    assert load('results/round40_replay/round40_full_audit.log')==result
    return dict(result,public_artifacts_verified=True,tests_passed=count,snapshot_files=clean['snapshot_files'])


if __name__=='__main__':print(json.dumps(check(),indent=2))
