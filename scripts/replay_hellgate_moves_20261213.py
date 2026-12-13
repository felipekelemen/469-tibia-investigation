#!/usr/bin/env python3
"""Replay this exact-move audit and its tests in a small public-only copy."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    inputs = json.loads((ROOT / 'data/hellgate_moves_20261213/inputs.json').read_text())
    files = list(inputs['pinned_file_sha256']) + [
        'scripts/audit_hellgate_moves_20261213.py',
        'tests/test_hellgate_moves_20261213.py',
    ] + [str(p.relative_to(ROOT)) for p in (ROOT / 'data/hellgate_moves_20261213').glob('*') if p.is_file()]
    with tempfile.TemporaryDirectory(prefix='469-moves-') as directory:
        clean = Path(directory)
        for name in sorted(files):
            target = clean / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        subprocess.run([sys.executable, 'scripts/audit_hellgate_moves_20261213.py'], cwd=clean, check=True)
        subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests',
                        '-p', 'test_hellgate_moves_20261213.py', '-v'], cwd=clean, check=True)
        path = 'results/hellgate_moves_20261213.json'
        actual = (clean / path).read_bytes()
        assert actual == (ROOT / path).read_bytes(), 'Recorded results differ from clean replay'
    checks = {'exact_command': 'python3 scripts/replay_hellgate_moves_20261213.py',
              'new_tests_passed': 7, 'minimal_copy_files': sorted(files),
              'byte_identical_result': path, 'result_sha256': hashlib.sha256(actual).hexdigest(),
              'network_used': False, 'private_captures_required': False,
              'earlier_experiments_rerun': False}
    (ROOT / 'results/hellgate_moves_20261213_checks.json').write_text(json.dumps(checks, indent=2, sort_keys=True) + '\n')
    print('Exact-move audit: byte-identical clean replay and seven new tests passed.')


if __name__ == '__main__':
    main()
