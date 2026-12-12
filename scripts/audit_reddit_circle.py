#!/usr/bin/env python3
"""Finite audit of the user-supplied tentative circle/digit-sum proposal."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
import hashlib
import json
import math
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]
INPUT = "data/reddit_circle_20261209/claim.json"
RESULT = "results/reddit_circle_20261209.json"


def digit_sum(text):
    return sum(map(int, text))


def digital_root(text):
    n = digit_sum(text)
    return 1+(n-1) % 9 if n else 0


def letter_roots(pairs):
    return {c: int(n) for n, letters in pairs.items() for c in letters if int(n) <= 9}


def compatible(roots, word, pairs):
    return len(roots) == len(word) and all(c in pairs.get(str(n), []) for n, c in zip(roots, word))


def global_choice_possible(word, inverse):
    used = {}
    for c in word:
        if c not in inverse:
            return False
        n = inverse[c]
        if n in used and used[n] != c:
            return False
        used[n] = c
    return True


def word_index(pairs, lengths):
    inverse = letter_roots(pairs); ordered = defaultdict(list); bags = defaultdict(list)
    words = set()
    for line in (ROOT/"data/cmudict_reference/cmudict.dict").read_text().splitlines():
        word = re.sub(r"\(\d+\)$", "", line.split()[0]).upper()
        if len(word) in lengths and re.fullmatch("[A-Z]+", word) and all(c in inverse for c in word):
            words.add(word)
    for word in sorted(words):
        seq = tuple(inverse[c] for c in word)
        ordered[seq].append(word); bags[tuple(sorted(seq))].append(word)
    return ordered, bags, words


def all_cuts(raw, group_count, remove_one_zero=False):
    """All cuts, every digit exactly once; optional single zero-only group."""
    prefix = [0]
    for c in raw:
        prefix.append(prefix[-1]+int(c))
    ordered = {}; bags = {}; count = 0; eligible = 0
    for inner in combinations(range(1, len(raw)), group_count-1):
        edges = (0,)+inner+(len(raw),); seq = []
        for a, b in zip(edges, edges[1:]):
            s = prefix[b]-prefix[a]; seq.append(1+(s-1) % 9 if s else 0)
        count += 1
        if remove_one_zero:
            if seq.count(0) != 1:
                continue
            seq.remove(0)
        elif 0 in seq:
            continue
        eligible += 1; seq = tuple(seq)
        ordered.setdefault(seq, inner); bags.setdefault(tuple(sorted(seq)), inner)
    return ordered, bags, count, eligible


def matched_words(signatures, index):
    return sorted({word for signature in signatures for word in index.get(signature, [])})


def census(raw, item, ordered_index, bag_index):
    seq, bags, count, eligible = all_cuts(raw, item["group_count"], item["remove_one_zero"])
    ordered = matched_words(seq, ordered_index); unordered = matched_words(bags, bag_index)
    return {"partitions_examined": count, "eligible_partitions": eligible,
            "ordered_root_sequences": len(seq), "root_multisets": len(bags),
            "ordered_lexicon_matches": len(ordered), "permuted_lexicon_matches": len(unordered)}, ordered, unordered, seq, bags


def occurrence_scan(raw, books):
    hits = []
    for b in books:
        start = b["digits"].find(raw)
        while start >= 0:
            hits.append({"book_id": b["id"], "offset": start})
            start = b["digits"].find(raw, start+1)
    return hits


def calculate():
    claim = json.loads((ROOT/INPUT).read_text()); pairs = claim["pairs"]
    inverse = letter_roots(pairs)
    ordered_index, bag_index, words = word_index(pairs, {4, 5, 7})
    books = json.loads((ROOT/"data/normalized_books.json").read_text())
    inventory = json.loads((ROOT/"data/source_validation_inventory.json").read_text())
    records = []
    for item in claim["examples"]:
        raw = item["digits"]; fixed = item["diagnostic_blocks"]
        assert "".join(item["posted_blocks"]) == raw
        assert "".join(fixed) == raw
        posted_roots = [digital_root(x) for x in item["posted_blocks"]]
        roots = [digital_root(x) for x in fixed]
        if item["remove_one_zero"]:
            assert roots.count(0) == 1
            roots.remove(0)
        fixed_ordered = ordered_index.get(tuple(roots), [])
        fixed_bag = bag_index.get(tuple(sorted(roots)), [])
        metrics, ordered, unordered, seq, bags = census(raw, item, ordered_index, bag_index)
        targets = []
        for word in item["claimed_words"]:
            required = tuple(inverse[c] for c in word)
            witnesses = [list(p) for p in permutations(range(len(roots)))
                         if compatible([roots[i] for i in p], word, pairs)]
            targets.append({"word": word, "required_roots": required,
                            "ordered_at_posted_or_diagnostic_cuts": compatible(roots, word, pairs),
                            "permutation_witnesses_zero_based": witnesses,
                            "global_root_to_letter_choice_possible": global_choice_possible(word, inverse),
                            "raw_residue_mod9": digit_sum(raw) % 9,
                            "word_root_residue_mod9": sum(required) % 9,
                            "any_ordered_partition": required in seq,
                            "any_permuted_partition": tuple(sorted(required)) in bags,
                            "ordered_partition_witness": seq.get(required),
                            "permuted_partition_witness": bags.get(tuple(sorted(required)))})
        controls = {}
        for family in ("digit_shuffle", "iid_empirical"):
            rows = []
            for i in range(claim["controls_per_family"]):
                seed = int(hashlib.sha256(f"{claim['seed']}:{item['id']}:{family}:{i}".encode()).hexdigest()[:16], 16)
                rng = random.Random(seed)
                if family == "digit_shuffle":
                    digits = list(raw); rng.shuffle(digits); other = "".join(digits)
                else:
                    other = "".join(rng.choices(raw, k=len(raw)))
                m, _, _, _, _ = census(other, item, ordered_index, bag_index)
                rows.append({"replicate": i, "digits": other, **m})
            controls[family] = {"cases": rows,
                "with_any_ordered_word": sum(r["ordered_lexicon_matches"] > 0 for r in rows),
                "with_any_permuted_word": sum(r["permuted_lexicon_matches"] > 0 for r in rows),
                "ordered_matches_at_least_real": sum(r["ordered_lexicon_matches"] >= metrics["ordered_lexicon_matches"] for r in rows),
                "permuted_matches_at_least_real": sum(r["permuted_lexicon_matches"] >= metrics["permuted_lexicon_matches"] for r in rows)}
        groups = Counter(roots)
        possible_strings = math.factorial(len(roots))*2**len(roots)
        for n in groups.values():
            possible_strings //= math.factorial(n)
        records.append({"id": item["id"], "digits": raw,
                        "source_inventory_matches": [r["id"] for r in inventory if re.sub(r"[^0-9]", "", r["text"]) == raw],
                        "book_occurrences": occurrence_scan(raw, books),
                        "posted_one_step_digit_sums": [digit_sum(x) for x in item["posted_blocks"]],
                        "posted_digital_roots": posted_roots, "diagnostic_roots": roots,
                        "diagnostic_pair_pattern": [pairs[str(n)] for n in roots],
                        "ordered_letter_choices": 2**len(roots), "distinct_strings_allowing_arbitrary_permutation": possible_strings,
                        "fixed_cut_ordered_lexicon_matches": fixed_ordered,
                        "fixed_cut_permuted_lexicon_matches": fixed_bag,
                        "all_cut_metrics": metrics, "all_cut_ordered_words": ordered,
                        "all_cut_permuted_words": unordered, "targets": targets, "controls": controls})
    by_id = {r["id"]: r for r in records}
    ching = {tuple(p) for p in by_id["wrinkled_first"]["targets"][0]["permutation_witnesses_zero_based"]}
    common = {}
    for target in by_id["elder"]["targets"]:
        other = {tuple(p) for p in target["permutation_witnesses_zero_based"]}
        common[target["word"]] = sorted(ching & other)
    return {"audit": "User-supplied tentative circle/digit-sum proposal, 2026-12-09",
            "protocol": claim["protocol"], "eligible_cmu_forms": len(words),
            "examples": records, "shared_five_position_permutations_with_ching": common,
            "translation_validated": False, "round51_opened": False,
            "scope": "Exact audit of displayed choices and a declared permissive census. No inferred magic-square key, no origin classification, no external contact."}


def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--write", action="store_true"); args = ap.parse_args()
    manifest = json.loads((ROOT/"data/reddit_circle_20261209/input_manifest.json").read_text())
    for path, h in manifest["sha256"].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == h, path
    result = calculate()
    if args.write:
        with (ROOT/RESULT).open("x") as f:
            json.dump(result, f, indent=2); f.write("\n")
    else:
        assert json.loads(json.dumps(result)) == json.loads((ROOT/RESULT).read_text())
    for r in result["examples"]:
        print(r["id"], r["diagnostic_roots"], r["all_cut_metrics"])
        for t in r["targets"]:
            print(t["word"], "ordered", t["ordered_at_posted_or_diagnostic_cuts"], "anagram", bool(t["permutation_witnesses_zero_based"]), "any_cut_ordered", t["any_ordered_partition"], "any_cut_anagram", t["any_permuted_partition"])
        for family, c in r["controls"].items():
            print(family, "any ordered word", c["with_any_ordered_word"], "any anagram", c["with_any_permuted_word"])


if __name__ == "__main__":
    main()
