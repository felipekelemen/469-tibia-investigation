#!/usr/bin/env python3
"""Check the final R44 report, frozen evidence and completed public replay."""
import hashlib
import json
import re

from round44_experiment import ROOT, load, verify
from run_round44 import audit


def check():
    verify("data/round44_publication_manifest.json")
    result = audit()
    replay = load("results/round44_clean_replay.json")
    protocol = load("data/round44_replay_protocol.json")
    assert replay["round"] == 44 and replay["all_commands_passed"]
    assert replay["snapshot_files"] == len(replay["snapshot_sha256"])
    assert not replay["changed_or_removed_snapshot_files"]
    assert not replay["network_used"] and not replay["external_reviewer"]
    assert [(j["id"],j["command"]) for j in replay["jobs"]] == [(j["id"],j["command"]) for j in protocol["jobs"]]
    for job in replay["jobs"]:
        assert job["exit_code"] == 0 and not job["timed_out"]
        assert hashlib.sha256((ROOT/job["log_path"]).read_bytes()).hexdigest() == job["log_sha256"]
    tests = (ROOT/"results/round44_replay/tests.log").read_text()
    count = int(re.search(r"Ran (\d+) tests in ",tests).group(1))
    assert count == 380 and tests.rstrip().endswith("OK")
    full = (ROOT/"results/round44_replay/round44_full.log").read_text()
    # Progress lines precede the single final JSON object.
    final = json.loads(full[full.index("{\n"):])
    assert final.pop("all_searches_repeated") is True
    assert final == result
    progress = load("data/plan_progress_round44.json")
    assert progress["current_plan"] == "docs/mission_plan_v4.md"
    assert not progress["translation_validated"] and not progress["universal_impossibility_proved"]
    return dict(result, public_replay_verified=True, tests_passed=count,
                snapshot_files=replay["snapshot_files"])


if __name__ == "__main__": print(json.dumps(check(),indent=2))
