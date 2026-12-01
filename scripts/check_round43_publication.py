#!/usr/bin/env python3
"""Verify the R43 final report and complete public replay."""
import hashlib
import json
import re

from round43_experiment import ROOT, load, verify
from run_round43 import audit


def check():
    verify('data/round43_publication_manifest.json')
    result=audit();clean=load('results/round43_clean_replay.json')
    protocol=load('data/round43_replay_protocol.json')
    assert clean['round']==43 and clean['all_commands_passed']
    assert clean['snapshot_files']==len(clean['snapshot_sha256'])
    assert not clean['changed_or_removed_snapshot_files']
    assert not clean['network_used'] and not clean['external_reviewer']
    assert [(r['id'],r['command']) for r in clean['jobs']]==[(r['id'],r['command']) for r in protocol['jobs']]
    for job in clean['jobs']:
        assert job['exit_code']==0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest()==job['log_sha256']
    tests=(ROOT/'results/round43_replay/tests.log').read_text()
    count=int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count==370 and tests.rstrip().endswith('OK')
    full=load('results/round43_replay/round43_full.log')
    assert full.pop('all_2997_controls_and_qualification_repeated') is True
    assert full==result
    return dict(result,public_artifacts_verified=True,tests_passed=count,snapshot_files=clean['snapshot_files'])


if __name__=='__main__':print(json.dumps(check(),indent=2))
