#!/usr/bin/env python3
"""Replay all R41 positive encodings, keeping previous exposure explicit."""
import json
import sys

from round41_experiment import ROOT, encode, load, verify
from round42_matcher import compatible


def calculate(progress=False):
    verify('data/round42_input_manifest.json')
    verify('data/round42_development_manifest.json')
    rows = []
    for path in ['data/round41_fixtures.json', 'data/round41_v2_fixtures.json']:
        for index, fixture in enumerate(load(path)['positive']):
            assert encode(fixture['plain'], fixture['generating_key']) == fixture['cipher']
            result = compatible(fixture['plain'], fixture['cipher'])
            rows.append(dict(fixture, source=path, index=index, result=result))
            if progress:
                print(json.dumps(dict(source=path, index=index, status=result['status'],
                                      nodes=result['nodes'])), file=sys.stderr, flush=True)
    return dict(round=42, phase='previously_seen_development', rows=rows,
                all_recovered=all(r['result']['status'] == 'SAT' for r in rows),
                scope='Compatibility of known encodings; not new semantic validation.')


if __name__ == '__main__':
    result = calculate(progress=True)
    with (ROOT / 'results/round42_development.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
