#!/usr/bin/env python3
"""Verify the final R42 report, experiment outputs and clean public replay."""
import hashlib
import json
import re

from round41_experiment import ROOT, load, verify
from run_round42 import audit


def check():
    verify('data/round42_publication_manifest.json')
    result = audit()
    clean = load('results/round42_clean_replay.json')
    protocol = load('data/round42_replay_protocol.json')
    assert clean['round'] == 42 and clean['all_commands_passed']
    assert clean['snapshot_files'] == len(clean['snapshot_sha256'])
    assert not clean['changed_or_removed_snapshot_files']
    assert not clean['network_used'] and not clean['external_reviewer']
    assert [(r['id'],r['command']) for r in clean['jobs']] == [(r['id'],r['command']) for r in protocol['jobs']]
    for job in clean['jobs']:
        assert job['exit_code'] == 0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest() == job['log_sha256']
    tests = (ROOT/'results/round42_replay/tests.log').read_text()
    count = int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count == 365 and tests.rstrip().endswith('OK')
    repeated = load('results/round42_replay/round42_full.log')
    assert repeated.pop('replay') == dict(development_repeated=True, qualification_repeated=True,
                                        real_and_controls_repeated=True, independent_certificates_repeated=True)
    assert repeated == result
    return dict(result, public_artifacts_verified=True, tests_passed=count,
                snapshot_files=clean['snapshot_files'])


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
