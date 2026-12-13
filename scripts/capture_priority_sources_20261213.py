#!/usr/bin/env python3
"""Capture explicitly selected public sources; never execute retrieved code."""
import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/private/priority_sources_20261213'


def capture(item):
    name, url = item
    record = {'id': name, 'url': url, 'retrieved_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(url, timeout=25) as response:
            body = response.read()
            record.update(status=response.status, final_url=response.url)
    except urllib.error.HTTPError as exc:
        body = exc.read()
        record.update(status=exc.code, error=str(exc), final_url=exc.url)
    except Exception as exc:
        body = b''
        record.update(status=None, error=str(exc))
    record.update(bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / (name + '.body')).write_bytes(body)
    (OUT / (name + '.json')).write_text(json.dumps(record, indent=2) + '\n')
    return record


if __name__ == '__main__':
    import sys
    inputs = json.loads(pathlib.Path(sys.argv[1]).read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for record in pool.map(capture, inputs.items()):
            print(json.dumps(record))
