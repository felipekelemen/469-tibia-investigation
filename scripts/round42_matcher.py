#!/usr/bin/env python3
"""Exact non-erasing pattern matching using two ends and a regular relaxation.

This tests supplied plaintext. It does not discover or authenticate a translation.
"""
from collections import Counter
from math import gcd


def relaxed_possible(pattern, cipher, mapping):
    """Unknown occurrences independently emit one or more arbitrary characters.

    Bit k records a reachable end offset. An unknown occurrence can extend from
    the earliest reachable offset to any later offset; all other extensions are
    already included. A known image advances only from exact matching starts.
    """
    reachable = 1
    mask = (1 << (len(cipher) + 1)) - 1
    starts = {}
    for symbol in pattern:
        if not reachable:
            return False
        if symbol not in mapping:
            first = (reachable & -reachable).bit_length() - 1
            reachable = mask & ~((1 << (first + 1)) - 1)
        else:
            image = mapping[symbol]
            if image not in starts:
                positions = 0
                pos = cipher.find(image)
                while pos >= 0:
                    positions |= 1 << pos
                    pos = cipher.find(image, pos + 1)
                starts[image] = positions
            reachable = ((reachable & starts[image]) << len(image)) & mask
    return bool(reachable & (1 << len(cipher)))


def compatible(plain, cipher, max_nodes=2000000):
    mapping = {}
    witness = None
    nodes = 0
    limited = False
    counters = dict(trim_rejections=0, length_rejections=0,
                    relaxation_rejections=0, capacity_rejections=0,
                    left_branches=0, right_branches=0)

    def visit(lo, hi, left, right):
        nonlocal witness, nodes, limited
        if nodes >= max_nodes:
            limited = True
            return False
        nodes += 1
        while lo < hi and plain[lo] in mapping:
            image = mapping[plain[lo]]
            if not cipher.startswith(image, left, right):
                counters['trim_rejections'] += 1
                return False
            left += len(image)
            lo += 1
        while lo < hi and plain[hi - 1] in mapping:
            image = mapping[plain[hi - 1]]
            if not cipher.endswith(image, left, right):
                counters['trim_rejections'] += 1
                return False
            right -= len(image)
            hi -= 1
        if lo == hi:
            if left == right:
                witness = dict(mapping)
                return True
            counters['length_rejections'] += 1
            return False
        pattern = plain[lo:hi]
        fragment = cipher[left:right]
        counts = Counter(pattern)
        minimum = sum(n * len(mapping[c]) if c in mapping else n
                      for c, n in counts.items())
        slack = len(fragment) - minimum
        common = 0
        for c, n in counts.items():
            if c not in mapping:
                common = gcd(common, n)
        # Both residual endpoints are unassigned, hence common > 0.
        if slack < 0 or slack % common:
            counters['length_rejections'] += 1
            return False
        if not relaxed_possible(pattern, fragment, mapping):
            counters['relaxation_rejections'] += 1
            return False

        def candidates(symbol, side):
            images = []
            for width in range(1, 2 + slack // counts[symbol]):
                image = fragment[:width] if side == 'left' else fragment[-width:]
                if fragment.count(image) < counts[symbol]:
                    counters['capacity_rejections'] += 1
                else:
                    images.append(image)
            return images

        left_symbol, right_symbol = pattern[0], pattern[-1]
        left_images = candidates(left_symbol, 'left')
        right_images = candidates(right_symbol, 'right')
        if len(right_images) < len(left_images):
            symbol, images, side = right_symbol, right_images, 'right'
        else:
            symbol, images, side = left_symbol, left_images, 'left'
        counters[side + '_branches'] += 1
        for image in images:
            mapping[symbol] = image
            if visit(lo, hi, left, right):
                return True
            if limited:
                break
        mapping.pop(symbol, None)
        return False

    found = visit(0, len(plain), 0, len(cipher))
    if found:
        assert all(witness.values())
        assert ''.join(witness[c] for c in plain) == cipher
    return dict(status='SAT' if found else 'UNKNOWN' if limited else 'UNSAT',
                nodes=nodes, search_exhausted=not found and not limited,
                witness=witness, **counters)
