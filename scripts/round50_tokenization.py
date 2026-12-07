#!/usr/bin/env python3
"""R50: frozen tokenization diagnostics, with no plaintext search or glosses."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]
SEED = 5046906
FAMILIES = [f"fixed{w}_{mode}" for w in range(2, 7)
            for mode in ("literal", "integer")]
FAMILIES += ["imported_codes", "imported_labels", "greedy", "frequency_dp", "repetition"]


def load(name):
    return json.loads((ROOT / name).read_text())


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def rng_for(*parts):
    return random.Random(int(digest([SEED, *parts])[:16], 16))


def write_new(name, value):
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as f:
        json.dump(value, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")


@dataclass(frozen=True)
class Token:
    label: str
    surface: str
    start: int
    end: int


def token(label, text, a, b):
    return Token(label, text[a:b], a, b)


def dictionary(strings, family):
    counts = Counter()
    if family == "frequency_dp":
        for s in strings:
            counts.update({s[i:i+k] for k in range(2, 7)
                           for i in range(len(s)-k+1)})
    elif family == "repetition":
        for s in strings:
            counts.update({(i, s[i:i+6]) for i in range(len(s)-5)})
    return counts


def segment(s, family, fitted, widths, cmap):
    out = []
    if family.startswith("fixed"):
        w = int(family[5]); integer = family.endswith("integer")
        for a in range(0, len(s), w):
            b = min(a+w, len(s)); value = s[a:b]
            label = str(int(value)) if integer else value
            prefix = "T:" if b-a < w else "C:"
            out.append(token(prefix+label, s, a, b))
    elif family.startswith("imported"):
        a = 0
        for w in widths:
            b = a+w; code = s[a:b].zfill(2)
            label = code if family == "imported_codes" else cmap.get(code, "UNKNOWN:"+code)
            out.append(token(label, s, a, b)); a = b
        assert a == len(s)
    elif family == "greedy":
        a = 0
        while a < len(s):
            w = 2 if s[a:a+2] in cmap else 1
            label = ("C:" if w == 2 else "L:")+s[a:a+w]
            out.append(token(label, s, a, a+w)); a += w
    elif family == "frequency_dp":
        # Reward literal length saved by cross-book reuse; fixed token penalty.
        n = len(s); best = [0.]*(n+1); choice = [1]*n
        for a in range(n-1, -1, -1):
            best[a] = -math.log(10)+best[a+1]
            for w in range(2, min(6, n-a)+1):
                df = fitted.get(s[a:a+w], 0)
                if df < 2:
                    continue
                score = (w-1)*math.log(df)-math.log(10)+best[a+w]
                if score > best[a]+1e-12:  # Shorter first on exact ties.
                    best[a] = score; choice[a] = w
        a = 0
        while a < n:
            b = a+choice[a]; out.append(token(s[a:b], s, a, b)); a = b
    elif family == "repetition":
        cuts = {0, len(s)}
        for a in range(len(s)-5):
            if fitted.get((a, s[a:a+6]), 0) >= 2:
                cuts.update((a, a+6))
        ordered = sorted(cuts)
        out = [token(s[a:b], s, a, b) for a, b in zip(ordered, ordered[1:])]
    else:
        raise ValueError(family)
    assert "".join(t.surface for t in out) == s
    assert all(t.end-t.start == len(t.surface) for t in out)
    return out


def copy_masks(strings, k=12):
    owners = defaultdict(set)
    for b, s in enumerate(strings):
        for a in range(len(s)-k+1):
            owners[s[a:a+k]].add(b)
    masks = []
    for s in strings:
        delta = [0]*(len(s)+1)
        for a in range(len(s)-k+1):
            if len(owners[s[a:a+k]]) > 1:
                delta[a] += 1; delta[a+k] -= 1
        active = 0; mask = []
        for d in delta[:-1]:
            active += d; mask.append(active > 0)
        masks.append(mask)
    return masks


def shuffle_tokens(frames, seed):
    out = []
    for b, ts in enumerate(frames):
        order = list(ts); rng_for("tokens", seed, b).shuffle(order)
        a = 0; row = []
        for t in order:
            row.append(Token(t.label, t.surface, a, a+len(t.surface)))
            a += len(t.surface)
        out.append(row)
    return out


def entropy(counts):
    n = sum(counts)
    return -sum(c/n*math.log(c/n) for c in counts if c) if n else None


def regression(x, y):
    if len(x) < 2 or len(set(x)) < 2:
        return {"slope": None, "intercept": None, "r_squared": None}
    mx = sum(x)/len(x); my = sum(y)/len(y)
    slope = sum((a-mx)*(b-my) for a, b in zip(x, y))/sum((a-mx)**2 for a in x)
    intercept = my-slope*mx
    total = sum((b-my)**2 for b in y)
    residual = sum((b-(intercept+slope*a))**2 for a, b in zip(x, y))
    return {"slope": slope, "intercept": intercept,
            "r_squared": 1-residual/total if total else None}


def descriptive(frames, masks=None):
    strings = ["".join(t.surface for t in row) for row in frames]
    masks = copy_masks(strings) if masks is None else masks
    counts = Counter(t.label for row in frames for t in row)
    owners = Counter(t for row in frames for t in set(x.label for x in row))
    ranks = list(range(1, len(counts)+1)); values = sorted(counts.values(), reverse=True)
    mean_log_count = sum(map(math.log, values))/len(values) if values else 0
    bins = [Counter() for _ in range(10)]
    clean = []; eligible_transitions = 0
    for row, mask in zip(frames, masks):
        flags = []
        for i, t in enumerate(row):
            bins[min(9, 10*i//max(1, len(row)))][t.label] += 1
            eligible = not any(mask[t.start:t.end]); flags.append(eligible)
            if eligible:
                clean.append(t.label)
        eligible_transitions += sum(a and b for a, b in zip(flags, flags[1:]))
    logv = math.log(len(counts)) if len(counts) > 1 else 0
    positional = [{"tokens": sum(c.values()), "entropy_nats": entropy(c.values()),
                   "normalized": entropy(c.values())/logv if c and logv else None} for c in bins]
    return {
        "books": len(frames), "digits": sum(map(len, strings)), "tokens": sum(counts.values()),
        "types": len(counts), "token_stream_sha256": digest([[t.label for t in row] for row in frames]),
        "rank_frequency": {"zipf_log_rank": regression([math.log(r) for r in ranks], [math.log(c) for c in values]),
                           "geometric_rank": regression(ranks, [math.log(c) for c in values]),
                           "uniform_log_count_sse": sum((math.log(c)-mean_log_count)**2 for c in values) if values else None},
        "types_in_at_least_books": {str(n): sum(c >= n for c in owners.values()) for n in (2, 5, 10)},
        "positional_entropy_deciles": positional,
        "copy_adjusted": {"shared_run_length": 12, "unmasked_digits": sum(len(m)-sum(m) for m in masks),
                          "unmasked_token_occurrences": len(clean), "unmasked_token_types": len(set(clean)),
                          "eligible_transitions": eligible_transitions},
    }


def counts_for(row):
    labels = [t.label for t in row]
    return Counter(labels), Counter(zip(labels, labels[1:])), Counter(labels[:-1])


def predictive_score(frames, masks, fold_frames=None, token_seed=None):
    """True LOBO; learned segmenters resegment all training books in each fold."""
    totals = [0., 0., 0., 0., 0, 0]
    if fold_frames is None:
        if token_seed is not None:
            frames = shuffle_tokens(frames, token_seed)
            masks = copy_masks(["".join(t.surface for t in row) for row in frames])
        parts = [counts_for(row) for row in frames]
        all_u = Counter(); all_b = Counter(); all_a = Counter()
        for u, b, a in parts:
            all_u.update(u); all_b.update(b); all_a.update(a)
    for b in range(len(frames)):
        if fold_frames is None:
            row = frames[b]; mask = masks[b]
            u, pairs, contexts = all_u-parts[b][0], all_b-parts[b][1], all_a-parts[b][2]
        else:
            current = fold_frames[b]
            if token_seed is not None:
                current = shuffle_tokens(current, token_seed)
                mask = copy_masks(["".join(t.surface for t in r) for r in current])[b]
            else:
                mask = masks[b]
            row = current[b]
            u = Counter(); pairs = Counter(); contexts = Counter()
            for j, train in enumerate(current):
                if j != b:
                    c, p, a = counts_for(train); u.update(c); pairs.update(p); contexts.update(a)
        den = sum(u.values())+.5*(len(u)+1)
        clean = [not any(mask[t.start:t.end]) for t in row]
        for j, (a, c) in enumerate(zip(row, row[1:])):
            pu = (u.get(c.label, 0)+.5)/den
            pb = (pairs.get((a.label, c.label), 0)+10*pu)/(contexts.get(a.label, 0)+10)
            lb = -math.log(pb); lu = -math.log(pu)
            totals[0] += lb; totals[1] += lu; totals[4] += 1
            if clean[j] and clean[j+1]:
                totals[2] += lb; totals[3] += lu; totals[5] += 1
    return {"all": score_row(totals[0], totals[1], totals[4]),
            "copy_adjusted": score_row(totals[2], totals[3], totals[5]),
            "folds": len(frames), "learned_boundaries_refit_per_fold": fold_frames is not None}


def score_row(b, u, n):
    return {"transitions": n, "bigram_nats_per_token": b/n if n else None,
            "unigram_nats_per_token": u/n if n else None,
            "order_gain_nats_per_token": (u-b)/n if n else None}


def layouts(strings, family, widths, cmap, with_folds=True):
    learned = family in ("frequency_dp", "repetition")
    fitted = dictionary(strings, family) if learned else {}
    frames = [segment(s, family, fitted, w, cmap) for s, w in zip(strings, widths)]
    folds = None
    if learned and with_folds:
        folds = []
        for held in range(len(strings)):
            own = dictionary([strings[held]], family)
            trained = fitted-own
            folds.append([segment(s, family, trained, w, cmap) for s, w in zip(strings, widths)])
    return frames, folds


def evaluate(strings, family, widths, cmap, masks=None):
    masks = copy_masks(strings) if masks is None else masks
    frames, folds = layouts(strings, family, widths, cmap)
    return {**descriptive(frames, masks), "prediction": predictive_score(frames, masks, folds)}


def inputs():
    books = load("data/normalized_books.json")
    strings = [b["digits"] for b in books]
    widths = [[1 if i in b["omitted_zero_code_indices"] else 2 for i in range(len(b["codes"]))] for b in books]
    assert len(strings) == 70 and sum(map(len, strings)) == 11263
    assert sum(map(len, widths)) == 5729 and sum(w == 1 for row in widths for w in row) == 195
    return books, strings, widths, load("data/normalized_code_map.json")


def null_strings(strings, kind, rep):
    rng = rng_for(kind, rep); pool = "".join(strings); out = []
    modules = ["".join(rng.choices(pool, k=48)) for _ in range(32)]
    for s in strings:
        if kind == "shuffle_digits":
            chars = list(s); rng.shuffle(chars); out.append("".join(chars))
        elif kind == "iid_digits":
            out.append("".join(rng.choices(pool, k=len(s))))
        elif kind == "copied_numeric":
            text = ""
            while len(text) < len(s):
                text += rng.choice(modules) if rng.random() < .95 else "".join(rng.choices(pool, k=48))
            out.append(text[:len(s)])
        else:
            raise ValueError(kind)
    return out


def qualification():
    _, real, _, cmap = inputs(); lengths = [len(s) for s in real]
    refs = ["data/round29_reference/silas_marner.txt", "data/round29_reference/north_south.txt"]
    sources = []
    for path in refs:
        text = (ROOT/path).read_text(encoding="utf-8-sig")
        text = re.split(r"\*\*\* START OF.*?\*\*\*", text, maxsplit=1, flags=re.S)[-1]
        text = re.split(r"\*\*\* END OF", text, maxsplit=1)[0]
        sources.append("".join(re.findall("[A-Z]", text.upper())))
    needed = sum((n+1)//2 for n in lengths); records = []
    for rep in range(30):
        src = rep % 2; start = 20000+(rep//2)*needed
        plain = sources[src][start:start+needed]; assert len(plain) == needed
        rng = rng_for("qualification", rep)
        values = rng.sample(range(100), 26)
        key = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", [f"{v:02d}" for v in values]))
        modules = [plain[i*24:(i+1)*24] for i in range(32)]
        numeric_modules = ["".join(rng.choices(plain, k=24)) for _ in range(32)]
        corpora = {name: [] for name in ("text_pairs", "copied_text_pairs", "copied_numeric_pairs", "iid_pairs", "otp_text_challenge")}
        cursor = 0
        for n in lengths:
            chars = (n+1)//2; piece = plain[cursor:cursor+chars]; cursor += chars
            copied = ""; numeric = ""
            while len(copied) < chars:
                if rng.random() < .95:
                    j = rng.randrange(32); copied += modules[j]; numeric += numeric_modules[j]
                else:
                    offset = rng.randrange(len(plain)-24)
                    copied += plain[offset:offset+24]
                    numeric += "".join(rng.choices(plain, k=24))
            texts = {"text_pairs": piece, "copied_text_pairs": copied[:chars],
                     "copied_numeric_pairs": numeric[:chars], "iid_pairs": "".join(rng.choices(plain, k=chars))}
            for name, text in texts.items():
                corpora[name].append("".join(key[c] for c in text)[:n])
            encrypted = corpora["text_pairs"][-1]
            corpora["otp_text_challenge"].append("".join(str((int(c)+rng.randrange(10)) % 10) for c in encrypted))
        results = {}
        for name, strings in corpora.items():
            frames = [segment(s, "fixed2_literal", {}, [], cmap) for s in strings]
            d = descriptive(frames); p = predictive_score(frames, copy_masks(strings))
            scores = p["copy_adjusted"]
            passed = scores["transitions"] >= 100 and scores["order_gain_nats_per_token"] >= .1
            results[name] = {"descriptive": d, "prediction": p, "necessary_condition_passed": passed,
                             "digits_sha256": digest(strings)}
        records.append({"replicate": rep, "source": refs[src], "start_letter": start,
                        "end_letter": start+needed, "key": key, "profiles": results})
    passes = {name: sum(r["profiles"][name]["necessary_condition_passed"] for r in records) for name in corpora}
    qualified = all(passes[n] >= 24 for n in ("text_pairs", "copied_text_pairs")) and all(passes[n] <= 3 for n in ("copied_numeric_pairs", "iid_pairs"))
    return {"round": 50, "replicates_per_profile": 30, "cases": records, "passes": passes,
            "necessary_condition_qualified": qualified,
            "note": "Oracle fixed-pair boundaries only: necessary, not sufficient, for an unsupervised origin diagnostic. OTP is a known-text counterexample outside this narrow family; abstention is expected."}


def corpus_job(job):
    kind, rep = job; books, original, widths, cmap = inputs()
    if kind == "token_family":
        family = rep; frames, folds = layouts(original, family, widths, cmap)
        rows = []
        for i in range(99):
            seed = [family, i]; shuffled = shuffle_tokens(frames, seed)
            rows.append({"replicate": i, **descriptive(shuffled),
                         "prediction": predictive_score(frames, copy_masks(original), folds, seed)})
        return {"kind": kind, "family": family, "rows": rows}
    strings = original if kind == "real" else null_strings(original, kind, rep)
    masks = copy_masks(strings)
    return {"kind": kind, "replicate": rep, "digits_sha256": digest(strings),
            "families": {f: evaluate(strings, f, widths, cmap, masks) for f in FAMILIES}}


def corpus(workers):
    assert 1 <= workers <= 4
    jobs = [("real", 0)]+[(k, r) for k in ("shuffle_digits", "iid_digits", "copied_numeric") for r in range(99)]
    jobs += [("token_family", f) for f in FAMILIES]
    cache = ROOT/"results/round50_jobs"; cache.mkdir(exist_ok=True)
    pending = []
    for j in jobs:
        name = cache/(str(j[0])+"_"+str(j[1])+".json")
        if not name.exists():
            pending.append(j)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(corpus_job, job): job for job in pending}
        for future in as_completed(futures):
            job = futures[future]; result = future.result()
            name = cache/(str(job[0])+"_"+str(job[1])+".json")
            temp = name.with_suffix(".tmp")
            with temp.open("x") as f:
                json.dump(result, f, sort_keys=True, allow_nan=False)
            temp.replace(name)
            print("Completed", *job, flush=True)
    rows = [json.loads((cache/(str(j[0])+"_"+str(j[1])+".json")).read_text()) for j in jobs]
    real = next(r for r in rows if r["kind"] == "real")
    nulls = {k: [r for r in rows if r["kind"] == k] for k in ("shuffle_digits", "iid_digits", "copied_numeric")}
    tokens = {r["family"]: r["rows"] for r in rows if r["kind"] == "token_family"}
    return {"round": 50, "seed": SEED, "families": FAMILIES, "real": real, "controls": nulls,
            "token_shuffle_controls": tokens, "summary": adjudicate(real, nulls, tokens),
            "translation_validated": False, "origin_classification_performed": False,
            "round51_authorized_by_result": False}


def adjudicate(real, nulls, tokens):
    out = {}
    for family, value in real["families"].items():
        controls = {k: [r["families"][family] for r in rows] for k, rows in nulls.items()}
        controls["shuffle_tokens"] = tokens[family]
        comparisons = {}
        for name, rows in controls.items():
            # Descriptive empirical tails; no inferential familywise selection claim.
            metrics = {}
            for kind in ("all", "copy_adjusted"):
                v = value["prediction"][kind]["order_gain_nats_per_token"]
                candidates = [r["prediction"][kind]["order_gain_nats_per_token"] for r in rows]
                present = sorted(x for x in candidates if x is not None)
                metrics[kind] = {"real_gain": v, "controls_with_gain": len(present),
                                 "control_median_gain": present[len(present)//2] if present else None,
                                 "controls_at_least_real": sum(x >= v for x in present) if v is not None else None,
                                 "descriptive_plus_one_tail": (1+sum(x >= v for x in present))/(1+len(present)) if v is not None and present else None}
            comparisons[name] = metrics
        invariant = all(r["rank_frequency"] == value["rank_frequency"] and r["types_in_at_least_books"] == value["types_in_at_least_books"] for r in tokens[family])
        out[family] = {"comparisons": comparisons, "token_shuffle_invariants_hold": invariant,
                       "original_draft_gate_possible": False,
                       "interpretation": "Distributional diagnostics only; no semantic or origin adjudication from these comparisons."}
    return out


def verify_manifest():
    manifest = load("data/round50_input_manifest.json")
    for name, expected in manifest["sha256"].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, name


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=("qualification", "corpus", "replay"))
    ap.add_argument("--workers", type=int, default=4); args = ap.parse_args(); verify_manifest()
    if args.mode == "qualification":
        result = qualification(); write_new("results/round50_qualification.json", result)
        print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
    elif args.mode == "corpus":
        assert (ROOT/"results/round50_qualification.json").exists()
        result = corpus(args.workers); write_new("results/round50.json", result)
        print("All frozen corpus comparisons completed.")
    else:
        assert qualification() == load("results/round50_qualification.json")
        assert corpus(args.workers) == load("results/round50.json")
        print("R50 deterministic replay matched every recorded result.")


if __name__ == "__main__":
    main()
