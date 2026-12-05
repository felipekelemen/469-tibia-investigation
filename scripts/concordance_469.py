#!/usr/bin/env python3
"""Exact numeric concordance with source/frame boundaries and no inferred meaning."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def concordance(query, context=12):
    if not query or any(c not in '0123456789' for c in query):
        raise ValueError('Use a nonempty ASCII digit sequence.')
    if not 0 <= context <= 200:
        raise ValueError('Context must be 0..200.')
    raw = json.loads((ROOT / 'data/round30_reference/s2ward_books.json').read_text())
    books = raw if isinstance(raw, list) else [raw[str(i)] for i in range(len(raw))]
    frames = [dict(kind='book', source_id=str(i), frame=0, digits=s, location=None)
              for i, s in enumerate(books)]
    cards = json.loads((ROOT / 'data/provenance_v5/source_cards.json').read_text())
    avar = next(card for card in cards if card['id'] == 'avar_tar')
    avar_location = dict(
        area_claim=avar['location_claim'],
        coordinates_claim=avar['location_coordinates_claim'],
        source=avar['source_url'],
        verification='Indexed community transcript; not an in-game observation.',
    )
    inventory = json.loads((ROOT / 'data/source_validation_inventory.json').read_text())
    for record in inventory:
        if not record['canonical_candidate']:
            continue
        for i, digits in enumerate(re.findall(r'[0-9]+', record['text'])):
            frames.append(dict(
                kind='external_sample', source_id=record['id'], frame=i,
                digits=digits,
                location=avar_location if record['id'] == 'avar_tar_poem' else None,
            ))
    hits = []
    for frame in frames:
        digits = frame['digits']
        pos = digits.find(query)
        while pos >= 0:
            hit = {key: value for key, value in frame.items() if key != 'digits'}
            hit.update(offset=pos, left=digits[max(0, pos-context):pos], match=query,
                       right=digits[pos+len(query):pos+len(query)+context])
            hits.append(hit)
            pos = digits.find(query, pos+1)
    return dict(query=query, context=context, hits=hits, scope=(
        'Overlapping literal matches inside each raw book or displayed numeric group. '
        'No cross-frame matching; unknown map locations remain null. Repeated '
        'sources/copies are not independent evidence or English glosses.'
    ))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('digits')
    parser.add_argument('--context', type=int, default=12)
    args = parser.parse_args()
    try:
        result = concordance(args.digits, args.context)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))
