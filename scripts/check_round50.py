#!/usr/bin/env python3
"""Audit R50 artifacts, or repeat the frozen public replay in a fresh copy."""
from collections import Counter
import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT/name).read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stream_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def wilson(k, n):
    z = 1.959963984540054; p = k/n; den = 1+z*z/n
    center = (p+z*z/(2*n))/den
    delta = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return [center-delta, center+delta]


def independent_mask(strings, k=12):
    # Deliberately simple substring-membership implementation, no shared index.
    masks = []
    for b, text in enumerate(strings):
        mask = [False]*len(text)
        for i in range(len(text)-k+1):
            piece = text[i:i+k]
            if any(piece in other for j, other in enumerate(strings) if j != b):
                for q in range(i, i+k):
                    mask[q] = True
        masks.append(mask)
    return masks


def check(require_replay=True):
    manifest = load("data/round50_input_manifest.json")
    for path, expected in manifest["sha256"].items():
        assert sha(ROOT/path) == expected, path
    q = load("results/round50_qualification.json"); r = load("results/round50.json")
    assert len(q["cases"]) == 30
    recomputed = {name: 0 for name in q["passes"]}
    for case in q["cases"]:
        for name, p in case["profiles"].items():
            score = p["prediction"]["copy_adjusted"]
            passed = score["transitions"] >= 100 and score["order_gain_nats_per_token"] >= .1
            assert passed == p["necessary_condition_passed"]
            recomputed[name] += passed
    assert recomputed == q["passes"]
    qualified = all(recomputed[n] >= 24 for n in ("text_pairs", "copied_text_pairs")) and all(recomputed[n] <= 3 for n in ("copied_numeric_pairs", "iid_pairs"))
    assert qualified == q["necessary_condition_qualified"]
    books = load("data/normalized_books.json"); strings = [b["digits"] for b in books]
    masks = independent_mask(strings)
    uncovered = sum(len(m)-sum(m) for m in masks)
    assert r["real"]["digits_sha256"] == stream_hash(strings)
    assert len(r["families"]) == 15 and len(set(r["families"])) == 15
    assert set(r["families"]) == set(r["real"]["families"])
    assert all(len(rows) == 99 for rows in r["controls"].values())
    assert set(r["controls"]) == {"shuffle_digits", "iid_digits", "copied_numeric"}
    verified = 0
    for family, metrics in r["real"]["families"].items():
        assert metrics["books"] == 70 and metrics["digits"] == 11263
        assert metrics["copy_adjusted"]["unmasked_digits"] == uncovered
        if family.startswith("fixed"):
            w = int(family[5]); integer = family.endswith("integer")
            labels = []
            for text in strings:
                row = []
                for a in range(0, len(text), w):
                    part = text[a:a+w]; label = str(int(part)) if integer else part
                    row.append(("T:" if len(part) < w else "C:")+label)
                labels.append(row)
        elif family == "imported_codes":
            labels = [b["codes"] for b in books]
        elif family == "imported_labels":
            labels = [list(b["symbols"]) for b in books]
        else:
            labels = None
        if labels is not None:
            assert metrics["token_stream_sha256"] == stream_hash(labels), family
            assert metrics["tokens"] == sum(map(len, labels))
            assert metrics["types"] == len(set(t for row in labels for t in row))
            owners = Counter(t for row in labels for t in set(row))
            assert metrics["types_in_at_least_books"] == {str(n): sum(c >= n for c in owners.values()) for n in (2, 5, 10)}
            verified += 1
        token_nulls = r["token_shuffle_controls"][family]
        assert [x["replicate"] for x in token_nulls] == list(range(99))
        for t in token_nulls:
            assert t["rank_frequency"] == metrics["rank_frequency"]
            assert t["types_in_at_least_books"] == metrics["types_in_at_least_books"]
        assert r["summary"][family]["token_shuffle_invariants_hold"]
    assert not r["translation_validated"] and not r["origin_classification_performed"]
    assert not r["round51_authorized_by_result"]
    if require_replay:
        checks = load("results/round50_checks.json")
        assert checks["all_commands_passed"] and not checks["cached_jobs_copied"]
        assert not checks["network_used"] and not checks["external_reviewer"]
        assert not checks["changed_snapshot_files"]
        for name, expected in checks["snapshot_sha256"].items():
            assert sha(ROOT/name) == expected, name
        for job in checks["jobs"]:
            assert job["exit_code"] == 0 and sha(ROOT/job["log"]) == job["sha256"]
    return {"round": 50, "qualification_passes": recomputed,
            "qualification_wilson95": {n: wilson(k, 30) for n, k in recomputed.items()},
            "necessary_condition_qualified": qualified, "independently_verified_tokenizations": verified,
            "independently_verified_unmasked_digits": uncovered, "token_shuffle_invariance_checks": 15*99,
            "full_public_replay_verified": require_replay, "translation_validated": False,
            "origin_classification_performed": False, "round51_opened": False}


def full():
    names = set(load("data/round50_input_manifest.json")["sha256"]) | {
        "data/round50_input_manifest.json", "results/round50.json", "results/round50_qualification.json"}
    with tempfile.TemporaryDirectory(prefix="469-r50-repeat-") as temp:
        dest = Path(temp)
        for name in names:
            (dest/name).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(ROOT/name, dest/name)
        subprocess.run(["python3", "scripts/replay_round50.py"], cwd=dest, check=True)
        result = json.loads((dest/"results/round50_checks.json").read_text())
        assert result["all_commands_passed"]
        print("Fresh public replay passed; the original recorded artifacts were not overwritten.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--full", action="store_true"); args = ap.parse_args()
    if args.full:
        full()
    else:
        print(json.dumps(check(), indent=2))
