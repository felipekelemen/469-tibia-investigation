#!/usr/bin/env python3
"""Verify the explicitly recorded English presentation migration, offline."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def check():
    manifest = json.loads((ROOT / 'data/english_migration.json').read_text())
    for row in manifest['files']:
        assert digest(row['path']) == row['after_sha256'], row['path']
    for path, expected in manifest['unchanged_source_sha256'].items():
        assert digest(path) == expected, path
    for path, expected in manifest.get('new_document_sha256', {}).items():
        assert digest(path) == expected, path
    missing = []
    local_links = 0
    for path in sorted((ROOT / 'docs').glob('*.md')) + [ROOT / 'README.md', ROOT / 'AGENTS.md']:
        for target in re.findall(r'\]\(([^\n]+?)\)', path.read_text()):
            if '://' in target or target.startswith(('mailto:', '#')):
                continue
            location = target.split('#')[0]
            if not location:
                continue
            local_links += 1
            if not (path.parent / location).exists():
                missing.append((str(path.relative_to(ROOT)), target))
    assert not missing, missing
    assert manifest['checks']['new_hash_reference_failures'] == 0
    return {
        'translated_files_verified': sum(r['kind'] == 'translated_presentation' for r in manifest['files']),
        'hash_reference_files_verified': sum(r['kind'] == 'presentation_hash_reference' for r in manifest['files']),
        'unchanged_source_files_verified': len(manifest['unchanged_source_sha256']),
        'local_document_links_checked': local_links,
        'missing_local_document_links': missing,
        'scientific_experiment_run_by_this_check': False,
        'round50_executed': False,
    }


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
