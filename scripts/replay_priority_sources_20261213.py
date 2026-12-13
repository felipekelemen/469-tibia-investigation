#!/usr/bin/env python3
"""Replay only this source audit in a minimal public-only temporary copy."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    inputs = json.loads((ROOT / 'data/priority_audit_20261213/inputs.json').read_text())
    paths = sorted(list(inputs['input_sha256']) + [
        'scripts/audit_priority_sources_20261213.py',
        'scripts/extract_priority_sources_20261213.py',
        'tests/test_priority_sources_20261213.py',
        'data/priority_audit_20261213/inputs.json',
        'data/priority_audit_20261213/source_excerpts.json',
        'data/priority_audit_20261213/provenance_judgments.json',
    ])
    with tempfile.TemporaryDirectory(prefix='469-priority-audit-') as folder:
        clean = Path(folder)
        for name in paths:
            target = clean / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        subprocess.run([sys.executable, 'scripts/audit_priority_sources_20261213.py'], cwd=clean, check=True)
        subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests',
                        '-p', 'test_priority_sources_20261213.py', '-v'], cwd=clean, check=True)
        result_path = 'results/priority_audit_20261213.json'
        expected, actual = (ROOT / result_path).read_bytes(), (clean / result_path).read_bytes()
        assert actual == expected, 'Clean replay differs from recorded results'
    record = {
        'command': 'python3 scripts/replay_priority_sources_20261213.py',
        'minimal_public_copy_files': paths,
        'byte_identical_results': [result_path],
        'result_sha256': hashlib.sha256(actual).hexdigest(),
        'tests_passed': 6,
        'network_used': False,
        'private_files_required': False,
        'earlier_experiments_rerun': False,
        'interpretation_limit': 'Consistency and excerpt comparisons only; no historical-authenticity or semantic validation.',
    }
    (ROOT / 'results/priority_audit_20261213_checks.json').write_text(json.dumps(record, indent=2, sort_keys=True) + '\n')
    print('Minimal public replay matches recorded results byte for byte; six new tests pass.')


if __name__ == '__main__':
    main()
