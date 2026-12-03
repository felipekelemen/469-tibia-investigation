#!/usr/bin/env python3
"""Check the complete R47 publication and recorded public-only replay."""
import hashlib
import json
import re
from round44_experiment import ROOT,load,verify
from run_round47 import audit
from round47_structure import calculate as structural_diagnostics


def check():
    verify('data/round47_publication_manifest.json');result=audit()
    assert load('results/round47_structure.json')==structural_diagnostics()
    correction=load('data/round47_correction.json')
    for name,expected in correction['preserved_sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected
    archived={'scripts/round47_experiment.py':correction['original_experiment'],
              'tests/test_round47_checkerboard.py':correction['original_tests']}
    for name,expected in load(correction['original_manifest'])['sha256'].items():
        assert hashlib.sha256((ROOT/archived.get(name,name)).read_bytes()).hexdigest()==expected
    initial=(ROOT/correction['original_experiment']).read_text()
    old="hits=sum(r['statistic'] is not None and r['statistic']>=actual[source] for r in subset)"
    new="hits=int(sum(r['statistic'] is not None and r['statistic']>=actual[source] for r in subset))"
    assert initial.count(old)==1 and initial.replace(old,new)==(ROOT/'scripts/round47_experiment.py').read_text()
    replay=load('results/round47_clean_replay.json');protocol=load('data/round47_replay_protocol.json')
    assert replay['round']==47 and replay['all_commands_passed']
    assert replay['snapshot_files']==len(replay['snapshot_sha256'])
    assert not replay['changed_or_removed_snapshot_files']
    assert not replay['network_used'] and not replay['external_reviewer']
    assert [(j['id'],j['command']) for j in replay['jobs']]==[(j['id'],j['command']) for j in protocol['jobs']]
    for job in replay['jobs']:
        assert job['exit_code']==0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest()==job['log_sha256']
    tests=(ROOT/'results/round47_replay/tests.log').read_text()
    count=int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count==398 and tests.rstrip().endswith('OK')
    text=(ROOT/'results/round47_replay/round47_full.log').read_text()
    full=json.loads(text[text.index('{\n'):]);assert full.pop('all_searches_repeated') is True
    assert full==result
    assert not load('data/plan_progress_round47.json')['translation_validated']
    return dict(result,public_replay_verified=True,tests_passed=count,snapshot_files=replay['snapshot_files'])


if __name__=='__main__':print(json.dumps(check(),indent=2))
