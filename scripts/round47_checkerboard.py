#!/usr/bin/env python3
"""Two-prefix decimal checkerboard, with 26 distinct letters and two unused cells.

Only observed cells enter the permutation solver. An injection on <=26 observed
cells extends to a 26-letter assignment on the 28-cell board. No cell is erased,
no cell emits a word separator, and leading zeroes remain significant.
"""
from itertools import combinations
import string

PREFIXES = list(combinations(string.digits, 2))


def cells(prefixes):
    if len(prefixes) != 2 or len(set(prefixes)) != 2 or any(p not in string.digits or len(p) != 1 for p in prefixes):
        raise ValueError('Two distinct decimal prefix digits required')
    return sorted([d for d in string.digits if d not in prefixes] +
                  [p+d for p in prefixes for d in string.digits])


def parse(raw_frames, prefixes):
    cells(prefixes)
    if not raw_frames or any(not f or any(c not in string.digits for c in f) for f in raw_frames):
        raise ValueError('Nonempty decimal strings required')
    frames = []
    for frame in raw_frames:
        result, i = [], 0
        while i < len(frame):
            width = 2 if frame[i] in prefixes else 1
            if i + width > len(frame):
                return dict(status='dangling_prefix', codes=None, frames=None, observed_cells=None)
            result.append(frame[i:i+width]); i += width
        frames.append(result)
    observed = sorted({c for frame in frames for c in frame})
    if len(observed) > 26:
        return dict(status='more_than_26_observed_cells', codes=frames, frames=None, observed_cells=observed)
    indexes = {c: i for i, c in enumerate(observed)}
    return dict(status='valid', codes=frames,
                frames=[[indexes[c] for c in frame] for frame in frames], observed_cells=observed)


def raw_frames(source, groups):
    return list(groups) if source == 'chayenne_2009' else [''.join(groups)]


def encode(letter_frames, key, prefixes):
    if set(key) != set(string.ascii_uppercase) or len(set(key.values())) != 26 or not set(key.values()) <= set(cells(prefixes)):
        raise ValueError('A bijection between 26 letters and 26 allowed cells is required')
    return [''.join(key[c] for c in frame) for frame in letter_frames]


def observed_key(parsed, key):
    return {code: key[i] for i, code in enumerate(parsed['observed_cells'])}


def transfer(groups, source, prefixes, mapping):
    parsed = parse(raw_frames(source, groups), prefixes)
    if parsed['status'] != 'valid':
        return dict(status=parsed['status'], letter_frames=None)
    return dict(status='partial_observed_key', letter_frames=[
        ''.join(mapping.get(c, '?') for c in frame) for frame in parsed['codes']])
