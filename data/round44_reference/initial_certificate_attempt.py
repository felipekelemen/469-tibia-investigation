#!/usr/bin/env python3
"""Post-hoc diagnostic cores, verified with an independent simple DFS.

This does not select a new decipherment family or supply statistical evidence.
Its purpose is to locate and independently recheck exact lexical contradictions.
"""
from round44_experiment import load, save, setup, source_inputs
from round44_radix_substitution import CONFIGS, decode_number, solve


def independent(symbol_words, words, limit=5000000):
    """No bitset supports, dynamic variable ordering, or production pattern()."""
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
    order = sorted(range(len(domains)), key=lambda i: len(domains[i]))
    attempts, capped, witness = 0, False, None

    def dfs(depth, forward, backward, chosen):
        nonlocal attempts, capped, witness
        if witness is not None or capped:
            return
        if depth == len(order):
            witness = [chosen[i] for i in range(len(order))]
            return
        slot = order[depth]
        for word, additions in domains[slot]:
            attempts += 1
            if attempts > limit:
                capped = True; return
            if any((s in forward and forward[s] != c) or (c in backward and backward[c] != s)
                   for s, c in additions.items()):
                continue
            dfs(depth+1, forward | additions,
                backward | {c:s for s,c in additions.items()}, chosen | {slot:word})
            if capped or witness is not None:
                return
    dfs(0, {}, {}, {})
    return dict(status="limited" if capped else "sat" if witness is not None else "unsat",
                candidate_attempts=attempts, word_domain_sizes=[len(d) for d in domains], witness=witness)


def calculate():
    _, bank, _, _ = setup(load("data/round44_protocol.json"))
    groups = source_inputs()["avar_tar_poem"]["groups"]
    rows = []
    for codec, reverse in CONFIGS:
        symbols = [decode_number(g, codec, reverse) for g in groups]
        core = list(range(len(groups)))
        removal_tests = []
        for i in range(len(groups)):
            remaining = [j for j in core if j != i]
            result = solve([symbols[j] for j in remaining], bank, max_nodes=100000, max_solutions=1)
            removal_tests.append(dict(removed_position=i+1, status=result["status"],
                                      solutions_found=result["solutions_found"], complete=result["complete"]))
            if result["complete"] and result["status"] == "unsat":
                core = remaining
        check = independent([symbols[i] for i in core], bank.words)
        assert check["status"] == "unsat", check
        neighbors = []
        for i in core:
            left = [j for j in core if j != i]
            if not left:
                neighbors.append(dict(removed_position=i+1, empty=True, witness=[]))
                continue
            result = solve([symbols[j] for j in left], bank, max_solutions=1)
            assert result["solutions_found"] > 0, result
            neighbors.append(dict(removed_position=i+1, positions=[j+1 for j in left], witness=result["solutions"][0]))
        rows.append(dict(codec=codec, reverse=reverse, positions_one_based=[i+1 for i in core],
                         groups=[groups[i] for i in core], symbol_words=[symbols[i] for i in core],
                         deletion_order="left to right, after observing full-model UNSAT",
                         inclusion_minimal=True, minimum_cardinality_claimed=False,
                         removal_tests=removal_tests, independent_check=check, deletion_witnesses=neighbors))
    return dict(role="post_hoc_diagnostic_not_new_hypothesis_test", rows=rows)


if __name__ == "__main__":
    save("results/round44_certificates.json", calculate())
