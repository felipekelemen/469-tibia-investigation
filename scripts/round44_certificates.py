#!/usr/bin/env python3
"""Post-hoc full-message checks with independent dictionary-list filtering.

This does not select a new decipherment family or supply statistical evidence.
Its purpose is to locate and independently recheck exact lexical contradictions.
"""
from round44_experiment import load, save, setup, source_inputs
from round44_radix_substitution import CONFIGS, decode_number


def independent(symbol_words, words, limit=20000000):
    """No bitset supports or production pattern()/solver. Direct dict consistency."""
    by_length = {}
    for word in sorted(words):
        by_length.setdefault(len(word), []).append(word)
    domains = []
    for symbols in symbol_words:
        domain = []
        for word in by_length.get(len(symbols), []):
            forward, backward = {}, {}
            good = True
            for symbol, letter in zip(symbols, word):
                if (symbol in forward and forward[symbol] != letter) or (letter in backward and backward[letter] != symbol):
                    good = False; break
                forward[symbol] = letter; backward[letter] = symbol
            if good:
                domain.append((word, forward))
        domains.append(domain)
    attempts, capped, witness = 0, False, None

    def dfs(remaining, forward, backward, chosen):
        nonlocal attempts, capped, witness
        if witness is not None or capped:
            return
        if not remaining:
            witness = [chosen[i] for i in range(len(domains))]
            return
        reduced = {}
        for slot in sorted(remaining, key=lambda i: len(remaining[i])):
            compatible = []
            for word, additions in remaining[slot]:
                attempts += 1
                if attempts > limit:
                    capped = True; return
                if not any((s in forward and forward[s] != c) or (c in backward and backward[c] != s)
                           for s,c in additions.items()):
                    compatible.append((word,additions))
            if not compatible:
                return
            reduced[slot] = compatible
        slot = min(reduced, key=lambda i: (len(reduced[i]),i))
        choices = reduced.pop(slot)
        for word, additions in choices:
            dfs(reduced, forward | additions,
                backward | {c:s for s,c in additions.items()}, chosen | {slot:word})
            if capped or witness is not None:
                return
    dfs(dict(enumerate(domains)), {}, {}, {})
    return dict(status="limited" if capped else "sat" if witness is not None else "unsat",
                candidate_attempts=attempts, word_domain_sizes=[len(d) for d in domains], witness=witness)


def calculate():
    _, bank, _, _ = setup(load("data/round44_protocol.json"))
    groups = source_inputs()["avar_tar_poem"]["groups"]
    rows = []
    for codec, reverse in CONFIGS:
        symbols = [decode_number(g, codec, reverse) for g in groups]
        check = independent(symbols, bank.words)
        assert check["status"] == "unsat", check
        rows.append(dict(codec=codec, reverse=reverse, groups=groups, symbol_words=symbols,
                         minimal_core_claimed=False, independent_check=check))
    return dict(role="post_hoc_diagnostic_not_new_hypothesis_test", rows=rows)


if __name__ == "__main__":
    save("results/round44_certificates.json", calculate())
