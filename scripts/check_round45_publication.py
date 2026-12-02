#!/usr/bin/env python3
"""Check the complete R45 publication and recorded public-only replay."""
import hashlib
import json
import re
from round44_experiment import ROOT,load,verify
from run_round45 import audit


def check():
    verify('data/round45_publication_manifest.json');result=audit()
    replay=load('results/round45_clean_replay.json');protocol=load('data/round45_replay_protocol.json')
    assert replay['round']==45 and replay['all_commands_passed']
    assert replay['snapshot_files']==len(replay['snapshot_sha256'])
    assert not replay['changed_or_removed_snapshot_files']
    assert not replay['network_used'] and not replay['external_reviewer']
    assert [(j['id'],j['command']) for j in replay['jobs']]==[(j['id'],j['command']) for j in protocol['jobs']]
    for job in replay['jobs']:
        assert job['exit_code']==0 and not job['timed_out']
        assert hashlib.sha256((ROOT/job['log_path']).read_bytes()).hexdigest()==job['log_sha256']
    tests=(ROOT/'results/round45_replay/tests.log').read_text()
    count=int(re.search(r'Ran (\d+) tests in ',tests).group(1))
    assert count==386 and tests.rstrip().endswith('OK')
    text=(ROOT/'results/round45_replay/round45_full.log').read_text()
    full=json.loads(text[text.index('{\n'):]);assert full.pop('all_searches_repeated') is True
    assert full==result
    assert not load('data/plan_progress_round45.json')['translation_validated']
    return dict(result,public_replay_verified=True,tests_passed=count,snapshot_files=replay['snapshot_files'])


if __name__=='__main__':print(json.dumps(check(),indent=2))
