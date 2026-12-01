#!/usr/bin/env python3
"""Reinspect optional source captures; hashes are not semantic authentication."""
import hashlib
import json
import re

from round32_archive import decode_body, visible_text, unwrap_archive, verify_capture_identity
from round37_sources import collect_queries
from round43_experiment import ROOT, load


BOUNDS = {
    'rookie_2016_archive': ('Hello, Knightmare!', 'Gram w Worms Armageddon'),
    'tibianews_2004_archive': ('GM Knightmare is not only', 'The Future of Tibia Over a year later'),
    'tibianews_unscripted_archive': ('Some weeks ago we did open', 'Summer Update: Teaser III Summer Update: Teaser II')}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inspect_cached():
    records = []
    metadata = {r['id']:r for r in load('data/round32_http.json')}
    for name, (start, end) in BOUNDS.items():
        row = metadata[name]
        raw = (ROOT/row['body_local_ignored']).read_bytes()
        assert sha(raw) == row['sha256']
        html, encoding = decode_body(raw, row['content_type'])
        text = visible_text(html)
        assert text.count(start) == text.count(end) == 1
        left, right = text.index(start), text.index(end)
        assert left < right
        span = text[left:right].strip()
        archive = unwrap_archive(row['final_url_without_query'])
        verify_capture_identity(row, archive['original_url'], archive['capture_chain'][0])
        records.append(dict(id=name, source_metadata='data/round32_http.json',
                            body_local_ignored=row['body_local_ignored'], body_sha256=row['sha256'],
                            archive_url=row['final_url_without_query'], **archive,
                            encoding=encoding, memento_matches=True,
                            visible_characters=len(text), visible_sha256=sha(text.encode()),
                            extraction_start=start, extraction_end=end,
                            interview_characters=len(span), interview_sha256=sha(span.encode()),
                            literal_469_matches=len(re.findall(r'\b469\b',span)),
                            long_digit_runs=re.findall(r'[0-9]{5,}',span),
                            review_status='Complete extracted interview body read for context in R43; manual findings in source catalogue, not inferred from a keyword scan.'))
    return records


def discovery():
    calls = []
    queries = []
    page_count = 0
    for name in ['search01','open01','search02_open02']:
        path = ROOT/f'data/private/round43/{name}.json'
        value = json.loads(path.read_text())
        params = value['params']
        queries.extend(row['q'] for row in params.get('system2_search_query',[]))
        page_count += sum(len(params.get(k,[])) for k in ['open','find','click','screenshot'])
        calls.append(dict(path_local_ignored=str(path.relative_to(ROOT)),sha256=sha(path.read_bytes()),params=params))
    prior = set()
    for path in load('data/round43_protocol.json')['prior_query_inventory']['paths']:
        prior.update(collect_queries(load(path)))
    return dict(round=43,calls=calls,queries=queries,
                counts=dict(text_queries=len(queries),page_operations=page_count,direct_http_attempts=0),
                prior_query_count=len(prior),literal_repeats=sorted(prior&set(queries)),
                reused_archived_bodies=3,original_decoder_recovered=False,
                stop='Six queries and four page operations sufficed to locate the specific claim and criticism. No new authenticated pair; no requirement to exhaust the upper query budget.',
                preparation_note='An initial extraction attempt required unavailable bs4 and produced no extracted result. Reused the existing standard-library R32 HTML parser; no dependency installation.')


def check_private():
    count = 0
    missing = []
    for row in load('data/round43_discovery_log.json')['calls']:
        path = ROOT/row['path_local_ignored']
        if path.exists():
            assert sha(path.read_bytes()) == row['sha256']
            count += 1
        else:
            missing.append(str(path.relative_to(ROOT)))
    cached = load('data/round43_cached_review.json')
    if all((ROOT/r['body_local_ignored']).exists() for r in cached):
        assert cached == inspect_cached()
        count += len(cached)
    else:
        missing.extend(r['body_local_ignored'] for r in cached if not (ROOT/r['body_local_ignored']).exists())
    return dict(captures_verified=count,optional_captures_absent=missing,
                scope='Capture consistency and archive metadata; not proof of meaning or authorship.')


if __name__ == '__main__':
    for path, obj in [('data/round43_cached_review.json',inspect_cached()),
                      ('data/round43_discovery_log.json',discovery())]:
        with (ROOT/path).open('x') as stream:
            json.dump(obj,stream,indent=2)
            stream.write('\n')
