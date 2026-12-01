#!/usr/bin/env python3
"""Unknown alphabet after whole-word radix26: exact finite lexical CSP.

Dictionary membership is not semantic evidence. Resource exhaustion is never UNSAT.
Only observed mappings are counted; unused alphabet completions are not readings.
"""
from collections import defaultdict
from functools import lru_cache
from math import factorial


CONFIGS = (("canonical26", False), ("canonical26", True),
           ("bijective26", False), ("bijective26", True))


def pattern(values):
    ids = {}
    return tuple(ids.setdefault(x, len(ids)) for x in values)


def decode_number(raw, codec, reverse=False):
    if codec not in {"canonical26", "bijective26"} or not raw or any(c not in "0123456789" for c in raw):
        raise ValueError("Undeclared codec or nondecimal input")
    n = int(raw)
    if n == 0:
        return None if codec == "bijective26" else (0,)
    result = []
    while n:
        n, digit = divmod(n - (codec == "bijective26"), 26)
        result.append(digit)
    if not reverse:
        result.reverse()
    return tuple(result)


def encode_word(word, key, codec, reverse=False):
    """key maps integer symbol to letter. Reject an untransmitted leading zero."""
    if len(key) != 26 or set(key) != set("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        raise ValueError("Permutation required")
    inverse = {letter: i for i, letter in enumerate(key)}
    if not word or any(c not in inverse for c in word) or codec not in {"canonical26", "bijective26"}:
        raise ValueError("Uppercase word and declared codec required")
    symbols = [inverse[c] for c in word]
    if reverse:
        symbols.reverse()
    if codec == "canonical26" and len(symbols) > 1 and symbols[0] == 0:
        raise ValueError("Lossy leading zero")
    n = 0
    for x in symbols:
        n = 26*n + x + (codec == "bijective26")
    return str(n)


class PatternBank:
    def __init__(self, words, frequencies=None):
        frequencies = frequencies or {}
        self.words = frozenset(words)
        groups = defaultdict(list)
        for word in sorted(self.words, key=lambda w: (-frequencies.get(w, 0), w)):
            if not word or any(c < "A" or c > "Z" for c in word):
                raise ValueError("Lexicon must contain uppercase words")
            groups[pattern(word)].append(word)
        self.groups = dict(groups)

    @lru_cache(maxsize=4096)
    def domain(self, signature):
        words = tuple(self.groups.get(signature, ()))
        count = max(signature, default=-1) + 1
        support = [[0]*26 for _ in range(count)]
        contains = [0]*26
        first = [signature.index(i) for i in range(count)]
        for index, word in enumerate(words):
            bit = 1 << index
            for i, position in enumerate(first):
                a = ord(word[position])-65
                support[i][a] |= bit
                contains[a] |= bit
        return words, support, contains


def solve(symbol_words, bank, max_nodes=100000, max_solutions=1000):
    """Enumerate compatible distinct plaintexts with a shared bijective alphabet.

    Repeated words share a domain. At a node, branching is exhaustive on the
    unassigned word with the smallest remaining domain, except when an explicit
    cap is reached. Bitsets propagate both images and inverse-image exclusions.
    """
    if max_nodes < 1 or max_solutions < 1:
        raise ValueError("Positive resource limits required")
    if not symbol_words or any(w is None or not w for w in symbol_words):
        return dict(status="invalid_encoding", complete=True, nodes=0,
                    solutions=[], solutions_found=0, initial_domain_sizes=[])
    if any(x < 0 or x > 25 for w in symbol_words for x in w):
        raise ValueError("Symbols must be in 0..25")
    unique = list(dict.fromkeys(tuple(w) for w in symbol_words))
    structures, local_ids = [], []
    for word in unique:
        signature = pattern(word)
        structures.append(bank.domain(signature))
        actual = list(dict.fromkeys(word))
        local_ids.append({symbol: i for i, symbol in enumerate(actual)})
    initial = [(1 << len(s[0]))-1 for s in structures]
    solutions, nodes, limited = [], 0, None
    seen_symbols = sorted({x for w in unique for x in w})

    def visit(domains, remaining, mapping):
        nonlocal nodes, limited
        if limited:
            return
        if nodes >= max_nodes:
            limited = "node_limit"
            return
        nodes += 1
        if any(d == 0 for d in domains):
            return
        if not remaining:
            rendered = ["".join(chr(65+mapping[x]) for x in word) for word in symbol_words]
            solutions.append(dict(words=rendered, key={str(x): chr(65+mapping[x]) for x in seen_symbols}))
            if len(solutions) >= max_solutions:
                # Conservative: even if this happened to be the last leaf,
                # exact enumeration is not claimed without visiting all siblings.
                limited = "solution_limit"
            return
        slot = min(remaining, key=lambda i: (domains[i].bit_count(), i))
        other = tuple(i for i in remaining if i != slot)
        choices = domains[slot]
        while choices and not limited:
            bit = choices & -choices
            choices ^= bit
            word = structures[slot][0][bit.bit_length()-1]
            updated = list(mapping)
            assignments = []
            for symbol, letter in zip(unique[slot], word):
                value = ord(letter)-65
                if updated[symbol] == -1:
                    updated[symbol] = value
                    assignments.append((symbol, value))
                elif updated[symbol] != value:
                    raise AssertionError("Domain propagation missed an equality")
            used = [v for v in updated if v >= 0]
            if len(used) != len(set(used)):
                raise AssertionError("Domain propagation missed bijectivity")
            reduced = list(domains)
            reduced[slot] = bit
            for j in other:
                _, supports, contains = structures[j]
                for symbol, value in assignments:
                    local = local_ids[j].get(symbol)
                    reduced[j] &= ~contains[value] if local is None else supports[local][value]
                if not reduced[j]:
                    break
            if all(reduced[j] for j in other):
                visit(reduced, other, updated)

    visit(initial, tuple(range(len(unique))), [-1]*26)
    return dict(status=limited or ("sat" if solutions else "unsat"), complete=limited is None,
                nodes=nodes, solutions=solutions, solutions_found=len(solutions),
                initial_domain_sizes=[len(s[0]) for s in structures],
                observed_symbols=len(seen_symbols),
                unused_alphabet_completions_per_solution=factorial(26-len(seen_symbols)))


def attack(groups, codec, reverse, bank, **limits):
    symbols = [decode_number(g, codec, reverse) for g in groups]
    return dict(codec=codec, reverse=reverse, symbol_words=symbols,
                **solve(symbols, bank, **limits))


def transfer(groups, codec, reverse, key):
    out = []
    for group in groups:
        symbols = decode_number(group, codec, reverse)
        out.append(None if symbols is None else "".join(key.get(str(x), "?") for x in symbols))
    return out
