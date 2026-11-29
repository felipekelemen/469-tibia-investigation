#!/usr/bin/env python3
"""Verify the final R39 public deliverable and its clean replay logs."""
import hashlib
import json
import re

from round39_experiment import ROOT, load, verify
from run_round39 import audit


def check():
    verify('data/round39_publication_manifest.json')
    result = audit()
    clean = load('results/round39_clean_replay.json')
    protocol = load('data/round39_replay_protocol.json')
    assert clean['round']==39 and clean['all_commands_passed']
    assert clean['snapshot_files']==len(clean['snapshot_sha256'])
    assert not clean['changed_or_removed_snapshot_files']
    assert clean['network_used'] is False and clean['external_reviewer'] is False
    assert [(j['id'],j['command']) for j in clean['jobs']]==[(j['id'],j['command']) for j in protocol['jobs']]
    for job in clean['jobs']:
        assert job['exit_code']==0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest()==job['log_sha256']
    tests = (ROOT/'results/round39_replay/tests.log').read_text()
    count = int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count==344 and tests.rstrip().endswith('OK')
    public = json.loads((ROOT/'results/round39_replay/round39_numeric_and_source_audit.log').read_text())
    assert public==result
    return dict(result,public_artifacts_verified=True,tests_passed=count,
                snapshot_files=clean['snapshot_files'])


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
