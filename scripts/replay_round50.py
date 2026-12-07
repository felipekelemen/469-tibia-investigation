#!/usr/bin/env python3
"""Recompute R50 in a minimal public snapshot without cached jobs or network."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay():
    manifest = json.loads((ROOT/"data/round50_input_manifest.json").read_text())
    names = sorted(set(manifest["sha256"]) | {
        "data/round50_input_manifest.json", "results/round50.json",
        "results/round50_qualification.json"})
    original = {n: sha(ROOT/n) for n in names}
    logs = ROOT/"results/round50_replay"; logs.mkdir(exist_ok=True)
    jobs = [("tests", ["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_round50_tokenization.py", "-v"]),
            ("full", ["python3", "scripts/round50_tokenization.py", "replay", "--workers", "4"])]
    records = []
    with tempfile.TemporaryDirectory(prefix="469-r50-public-") as temp:
        dest = Path(temp)
        for name in names:
            (dest/name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/name, dest/name)
        assert not (dest/"results/round50_jobs").exists()
        assert not (dest/"data/private").exists()
        for name, command in jobs:
            start = time.monotonic(); log = logs/(name+".log")
            with log.open("x") as stream:
                result = subprocess.run(command, cwd=dest, stdout=stream, stderr=subprocess.STDOUT,
                                        env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), timeout=14400)
            record = {"name": name, "command": command, "exit_code": result.returncode,
                      "seconds": time.monotonic()-start, "log": str(log.relative_to(ROOT)), "sha256": sha(log)}
            records.append(record); print(json.dumps(record), flush=True)
            assert result.returncode == 0, record
        changed = [n for n, h in original.items() if sha(dest/n) != h]
        assert not changed, changed
    result = {"round": 50, "snapshot_files": len(names), "snapshot_sha256": original,
              "jobs": records, "all_commands_passed": True, "changed_snapshot_files": [],
              "cached_jobs_copied": False, "network_used": False, "external_reviewer": False,
              "scope": "Complete deterministic recomputation on the same runtime in a minimal public copy."}
    with (ROOT/"results/round50_checks.json").open("x") as f:
        json.dump(result, f, indent=2); f.write("\n")


if __name__ == "__main__":
    replay()
