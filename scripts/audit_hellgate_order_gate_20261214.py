#!/usr/bin/env python3
"""Replay the evidence checks for a stopped duplication gate, not an order test.

No calculator, coverage, gap-prediction or historical experiment is executed.
The novelty assessment is a documented human/assistant judgment; this program
verifies its pinned evidence, archive inventories and exact paper excerpts.
"""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/hellgate_order_gate_20261214'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit(archive_dir):
    frozen = json.loads((DATA / 'frozen.json').read_text())
    for name, expected in frozen['repository_files'].items():
        require(digest((ROOT / name).read_bytes()) == expected,
                f'Pinned repository file changed: {name}')
    config = json.loads((DATA / 'config.json').read_text())
    archives = []
    for name, expected in config['archives'].items():
        path = archive_dir / name
        require(digest(path.read_bytes()) == expected['sha256'],
                f'Pinned archive changed: {name}')
        with zipfile.ZipFile(path) as z:
            members = [dict(name=x.filename, bytes=x.file_size,
                            sha256=digest(z.read(x.filename)))
                       for x in z.infolist() if not x.is_dir()]
            members.sort(key=lambda x: x['name'])
            require(members == expected['members'],
                    f'Archive inventory differs: {name}')
            functions = {}
            for member in members:
                if member['name'].endswith('.py'):
                    # Parsing never imports or executes the original script.
                    tree = ast.parse(z.read(member['name']).decode('utf-8'))
                    functions[member['name']] = [
                        n.name for n in tree.body
                        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
            archives.append(dict(name=name, sha256=expected['sha256'],
                                 members=members, top_level_functions=functions))
    paper = (ROOT / config['paper']).read_text()
    excerpts = []
    for item in config['paper_excerpts']:
        start = paper.index(item['exact_text'])
        excerpts.append(dict(label=item['label'], text=item['exact_text'],
                             first_line=paper.count('\n', 0, start) + 1))
    return dict(
        verdict='test is inconclusive because prior order-test specifications are missing',
        stopped_at='step_1_duplication_gate',
        novelty='not established; overlap with the seven reported tests is unknown',
        assessment_type='documented comparison, not an automatic proof of duplication',
        repository_hash_checks=len(frozen['repository_files']),
        archives=archives, paper_excerpts=excerpts,
        proposed_order_rule_tested=False, cuts_selected=False,
        eligibility_sample_computed=False, qualification_run=False,
        hellgate_order_scored=False, randomizations_run=0,
        rule_rejected=False, message_excluded=False,
        missing_materials=config['missing_materials'],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive-dir', type=Path, required=True,
                        help='Directory containing the two original pinned ZIPs')
    parser.add_argument('--output', type=Path,
                        default=ROOT / 'results/hellgate_order_gate_20261214.json')
    args = parser.parse_args()
    result = audit(args.archive_dir)
    body = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + '\n'
    if args.output.exists():
        require(args.output.read_text() == body,
                'Existing result differs; refusing to overwrite it')
        print('Replay matches the saved audit result exactly.')
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(body)
        print('Saved the duplication-gate audit; no order experiment ran.')
    print(result['verdict'])


if __name__ == '__main__':
    main()
