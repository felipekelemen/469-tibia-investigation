#!/usr/bin/env python3
"""Create minimal public excerpts from the captured sources, without network."""
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / 'data/private/priority_sources_20261213'
PUBLIC = ROOT / 'data/priority_audit_20261213'
POEM = re.compile(r'29639[\d\s!,]*2953639!?(?!\d)')


class EvidenceText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.comments = []
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.ignored += 1
        elif not self.ignored:
            self.parts.append(' ')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.ignored = max(0, self.ignored - 1)
        elif not self.ignored:
            self.parts.append(' ')

    def handle_data(self, data):
        if not self.ignored:
            self.parts.append(data)

    def handle_comment(self, data):
        self.comments.append(data)


def extract(body):
    raw = body.decode('utf-8', errors='replace')
    is_html = bool(re.search(r'<(?:!DOCTYPE|html)\b', raw, re.I))
    if is_html:
        parser = EvidenceText()
        parser.feed(raw)
        contexts = [('rendered_text', ''.join(parser.parts))]
        contexts += [('html_comment', c) for c in parser.comments]
    else:
        contexts = [('source_text', raw)]
    poems = []
    for location, text in contexts:
        for match in POEM.finditer(text):
            poems.append({
                'location': location,
                'raw_poem': match.group(),
                'literal': re.sub(r'\s+', ' ', match.group()).strip(),
            })
    revision = re.search(r'wgRevisionId["\s:=]+(\d+)', raw)
    if not revision:
        revision = re.search(r'oldid=(\d+)', raw)
    return {'poems': poems, 'revision_id': revision.group(1) if revision else None}


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + '\n')


def main():
    records = []
    for path in sorted(PRIVATE.glob('*.json')):
        record = json.loads(path.read_text())
        body = path.with_suffix('.body').read_bytes()
        digest = hashlib.sha256(body).hexdigest()
        if 'sha256' in record:
            assert digest == record['sha256'], path
        record.update(sha256=digest, bytes=len(body))
        final = record.get('final_url', record.get('url', ''))
        capture = re.search(r'/web/(\d{14})', final)
        record['actual_capture_timestamp'] = capture.group(1) if capture else None
        # Only transcript pages and selected data files are poem witnesses.
        if record['id'].startswith('avar_') and 'index' not in record['id'] or record['id'] in {
            'tibia_org_wayback', 'tibia_org_2008', 's2ward_avar_current',
            's2ward_avar_initial', 'kimlage_resegmented', 's2ward_469_timeline',
        }:
            record.update(extract(body))
        records.append(record)
        if 'index' in record['id'] or record['id'].startswith('article_archive'):
            try:
                value = json.loads(body)
            except (ValueError, UnicodeDecodeError):
                continue
            dump(PUBLIC / 'archive_indexes' / (record['id'] + '.json'), value)
    dump(PUBLIC / 'source_excerpts.json', records)
    print(f'{len(records)} source records; {sum(len(r.get("poems", [])) for r in records)} poem occurrences')


if __name__ == '__main__':
    main()
