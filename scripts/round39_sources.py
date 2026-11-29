#!/usr/bin/env python3
"""Reconstruct retrieval accounting; optionally check ignored local captures."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

from round37_sources import collect_queries

ROOT = Path(__file__).resolve().parents[1]
CALL_ORDER = [
    'search01', 'search02_open01', 'search03_screenshot01', 'open02',
    'open03_images01', 'open04', 'images02_click01', 'open05',
]
PRIOR_PATHS = [f'data/round{n}_discovery_log.json' for n in [24,26,31,32,34,37]]


def load(path):
    return json.loads((ROOT/path).read_text())


def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def account(calls, http):
    counts = Counter(); queries = []; image_queries = []
    for call in calls:
        params = call['params']
        for key in ['system2_search_query','image_query','open','find','click','screenshot']:
            counts[key] += len(params.get(key,[]))
        queries.extend(row['q'] for row in params.get('system2_search_query',[]))
        image_queries.extend(row['q'] for row in params.get('image_query',[]))
    counts['direct_http_attempts'] = len(http)
    counts['web_operations_including_failed_screenshot'] = sum(counts[k] for k in ['open','find','click','screenshot'])
    prior = set()
    for path in PRIOR_PATHS:
        prior.update(collect_queries(load(path)))
    return {'counts':dict(counts), 'queries':queries, 'image_queries':image_queries,
            'distinct_text_queries':len(set(queries)),
            'prior_query_inventory':{'paths':PRIOR_PATHS,'count':len(prior),
                                     'literal_repeats':sorted(set(queries)&prior)}}


def from_private():
    calls = []
    for name in CALL_ORDER:
        path = f'data/private/round39/{name}.json'
        calls.append({'path_local_ignored':path,'sha256':sha(path),'params':load(path)['params']})
    http = []
    for batch in range(1,4):
        path = f'data/round39_http{batch}.json'
        http.extend(dict(row,capture_manifest=path) for row in load(path))
    return {'round':39,'retrieval_date_utc':'2026-11-29',**account(calls,http),
            'calls':calls,'http':http,
            'counting':'Every requested operation, including failed/repeated reads and failed screenshot, counts. Image queries are separate. Counts are not independent sources.',
            'adaptive_passes':1,'new_author_authenticated_anchor':False,
            'closure':'Text/image query budgets exhausted; remaining reads stopped when blocked forum-image identity could not be resolved with retrieved public leads. Not an exhaustive search of the internet.'}


def private_check(discovery):
    checked = 0; absent = 0
    for row in discovery['calls'] + discovery['http']:
        path = row.get('path_local_ignored',row.get('body_local_ignored'))
        if (ROOT/path).exists():
            assert sha(path)==row['sha256'],path
            checked += 1
        else:
            absent += 1
    visual = load('data/round39_visual_record.json')
    if (ROOT/visual['asset']).exists():
        assert sha(visual['asset'])==visual['sha256']
        checked += 1
    else:
        absent += 1
    table = ROOT/'data/private/round39/open04.json'
    if table.exists():
        text = '\n'.join(c.get('text','') for c in load(str(table))['result']['content'])
        # An exact delimited entry; not a fuzzy or OCR-repaired reading.
        assert re.search(r'\|\s*345\s*\|\s*know\s*\|',text)
    return {'present_captures_hash_checked':checked,'absent_optional_captures':absent,
            'note':'Hashes bind local capture bytes; they do not independently authenticate source claims.'}


if __name__=='__main__':
    target = ROOT/'data/round39_discovery_log.json'
    with target.open('x') as stream:
        json.dump(from_private(),stream,indent=2,ensure_ascii=False);stream.write('\n')
