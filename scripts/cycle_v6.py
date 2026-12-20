"""Cycle v6. Python 3.10+, standard library, offline replay from the repo."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
from random import Random
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/hellgate_assembly_v1"
DATA = ROOT / "data/cycle_v6"
OUT = ROOT / "results/cycle_v6"
PILOT = DATA / "pilot.json"
SEAL = DATA / "freeze.json"
MODES = ("double", "local", "distant")
DISCOVERY = {16, 49, 55}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inputs():
    hashes = json.loads((BASE / "frozen.json").read_text())["sha256"]

    def checked(name):
        f = BASE / name
        assert digest(f) == hashes[str(f.relative_to(ROOT))]
        return json.loads(f.read_bytes())

    books = {int(row["id"]): row["digits"] for row in checked("books.json")}
    assert len(set(books.values())) == len(books) == 70
    assert sum(map(len, books.values())) == 11263
    sources = checked("sources.json")
    assert [len(s.lstrip('0')) for s in sources.values()] == [33] * 4
    dev, reserve = {}, {}
    for g in checked("split.json")["groups"]:
        group = dev if g["role"] == "development" else reserve
        group[g["id"]] = {i: books[i] for i in sorted(map(int, g["books"]))}
    assert sorted(i for g in (dev | reserve).values() for i in g) == sorted(books)
    assert (len(dev), len(reserve)) == (20, 8)
    return books, dev, reserve


def windows(s, n):
    return (s[i:i+n] for i in range(len(s)-n+1))


def veto(books, dev=None):
    ids = DISCOVERY.union(i for fam in (dev or {}).values() for i in fam)
    bases = {canonical(k) for i in ids for k in windows(books[i], 9)}
    return frozenset(k[i:] + k[:i] for k in bases for i in range(9))


def canonical(b):
    return min(b[i:] + b[:i] for i in range(len(b)))


@lru_cache(8000)
def anchors(s):
    idx = {}
    for p, a in enumerate(windows(s, 6)):
        idx[a] = p if a not in idx else -1
    return idx


@lru_cache(15000)
def locate(s, t):
    # The target contributes only its unique anchor positions here.
    a, b = anchors(s), anchors(t)
    hits = []
    for i, segment in enumerate(windows(s, 21)):
        left, right = segment[:6], segment[-6:]
        if a[left] < 0 or a[right] < 0:
            continue
        x, y = b.get(left, -1), b.get(right, -1)
        if x >= 0 and y >= x + 6:
            block = segment[6:15]
            hits.append((i, x + 6, y, block, canonical(block)))
    return hits


def select(groups, banned, log=None):
    # No comparisons against the target interiors until selection is complete.
    first, owners = {}, defaultdict(set)
    for f, family in sorted(groups.items()):
        keep = {}
        for i, j in permutations(sorted(family), 2):
            for a, x, y, block, key in locate(family[i], family[j]):
                record = (i, a, j, x, y, block)
                reason = "exposed" if key in banned else "rotation" if key in keep else ""
                if reason:
                    if log is not None:
                        log.append([f, *record, reason])
                    continue
                keep[key] = record
                owners[key].add(f)
        first[f] = keep
    selected = {}
    for f, rows in first.items():
        eligible = []
        for key, row in rows.items():
            if len(owners[key]) == 1:
                eligible.append(row)
            elif log is not None:
                log.append([f, *row, "cross_family"])
        if eligible:
            selected[f] = eligible
    return selected


def classify(b, gap):
    if gap == b + b:
        return "double"
    if gap == b:
        return "single"
    if gap == "":
        return "deletion"
    if gap == b * (len(gap) // len(b)):
        return "higher"
    return "other"


def score(groups, rows):
    counts, rates = {}, {}
    for f, sites in rows.items():
        tally = Counter(classify(b, groups[f][j][x:y]) for i, a, j, x, y, b in sites)
        counts[f] = dict(tally)
        rates[f] = tally["double"] / len(sites)
    return {"macro": mean(rates.values()) if rates else 0.0, "rates": rates,
            "counts": counts, "n": {f: len(s) for f, s in rows.items()}}


def positions(dev, banned):
    # Pilot and qualification sites are disjoint physical insertion points.
    result = {}
    for f, texts in dev.items():
        pool = {}
        for i, j in permutations(sorted(texts), 2):
            for a, x, y, b, key in locate(texts[i], texts[j]):
                if b not in banned and texts[j][x:y] == b:
                    pool.setdefault((j, y), (i, a, j, y, b))
        if len(pool) > 1:
            result[f] = [pool[k] for k in sorted(pool)]
    return result


def slice9(rng, text):
    p = rng.randrange(len(text)-8)
    return text[p:p+9]


def foreign(rng, dev, f):
    donor = rng.choice([k for k in dev if k != f and not DISCOVERY.intersection(dev[k])])
    return slice9(rng, rng.choice(list(dev[donor].values())))


def triple(dev, pool, size, phase, seed):
    rng = Random(seed)
    large = [f for f in pool if len(dev[f]) > 2]
    small = [f for f in pool if len(dev[f]) == 2]
    take = rng.sample(large, min(len(large), 2 if size == 4 else 1))
    take += rng.sample(small, min(size-len(take), len(small)))
    take += rng.sample([f for f in pool if f not in take], size-len(take))
    sets = {mode: {} for mode in MODES}
    truth = {}
    for f in sorted(take):
        i, a, j, y, b = rng.choice(pool[f][phase::2])
        texts = dev[f]
        edits = (b, slice9(rng, texts[i]), foreign(rng, dev, f))
        for mode, edit in zip(MODES, edits):
            sets[mode][f] = dict(texts)
            sets[mode][f][j] = texts[j][:y] + edit + texts[j][y:]
        truth[f] = [i, a, j, y, *edits]
    return sets, truth


def pilot(books, dev):
    banned = veto(books)
    pool = positions(dev, banned)
    rows = {}
    for size in range(2, min(len(pool), 4)+1):
        metrics, sample = [], []
        for n in range(30):
            sets, _ = triple(dev, pool, size, 0, 606000+size*100+n)
            trial = {k: score(g, select(g, banned)) for k, g in sets.items()}
            p = trial["double"]
            sample.extend(p["n"].values())
            metrics.append([sum(r > 0 for r in p["rates"].values()),
                            *(trial[k]["macro"] for k in MODES)])
        effect = .5 / median(sample) if sample else 1.0
        success = sum(h >= 2 and pos - max(a, b) >= effect
                      for h, pos, a, b in metrics)
        rows[str(size)] = {"minimum_excess": effect, "pilot_passes": success,
                           "median_sites": median(sample) if sample else 0,
                           "trials_families_positive_local_distant": metrics}
    passing = [int(k) for k, row in rows.items() if row["pilot_passes"] >= 24]
    chosen = min(passing) if passing else min(4, len(pool))
    assert chosen >= 2
    return {"by_size": rows, "qualified": bool(passing), "size": chosen,
            "minimum_excess": rows[str(chosen)]["minimum_excess"],
            "template_books_and_sites": {f: [len(dev[f]), len(p)] for f, p in pool.items()},
            "seed": "606000+100*size+trial, zero based"}


def replacements(rows):
    mods = []
    for f, sites in rows.items():
        limit = defaultdict(int)
        for i, a, j, x, y, b in sorted(sites, key=lambda s: (s[2], s[3], s[0], s[1])):
            if y-x == 18 and y-9 >= limit[j]:
                mods.append((f, i, j, y-9))
                limit[j] = y
    return mods


def null_scores(groups, dev, banned, rows, mods, baseline, seed):
    rng = Random(seed)
    seen, scores = set(), []
    original = tuple(groups[f][j][p:p+9] for f, i, j, p in mods)
    if not mods:
        return scores
    for _ in range(2000):
        edits = tuple(slice9(rng, groups[f][i]) if baseline == "local"
                      else foreign(rng, dev, f) for f, i, j, p in mods)
        if edits == original or edits in seen:
            continue
        seen.add(edits)
        variant = {f: dict(texts) for f, texts in groups.items()}
        for (f, i, j, p), word in zip(mods, edits):
            target = variant[f][j]
            variant[f][j] = target[:p] + word + target[p+9:]
        eligible = select(variant, banned)
        if eligible.keys() == rows.keys():
            scores.append(score(variant, eligible)["macro"])
        if len(scores) == 99:
            break
    return scores


def decide(groups, dev, banned, design, seed, audit=False):
    log = [] if audit else None
    rows = select(groups, banned, log)
    if audit and len(rows) < design["size"]:
        return {"status": "insufficient families", "scored": False,
                "eligible": rows, "excluded": log}
    observed = score(groups, rows)
    mods = replacements(rows)
    result = {"observed": observed, "replacement_count": len(mods), "nulls": {}}
    if audit:
        result.update({"eligible": rows, "excluded": log,
                       "empty": sorted(groups.keys()-rows.keys()),
                       "omit_family": {f: mean(r for k, r in observed["rates"].items() if k != f)
                                       for f in rows}})
    hits = sum(r > 0 for r in observed["rates"].values())
    passed = hits >= 2
    valid = len(rows) >= design["size"]
    for t, baseline in enumerate(MODES[1:]):
        scores = null_scores(groups, dev, banned, rows, mods, baseline, seed+t)
        comp = {"n": len(scores)}
        if len(scores) == 99:
            p = (1 + sum(v >= observed["macro"] for v in scores)) / 100
            diff = observed["macro"] - mean(scores)
            comp.update({"mean": mean(scores), "p": p, "excess": diff,
                         "distribution": sorted(Counter(scores).items())})
            passed &= p <= .05 and diff >= design["minimum_excess"]
        else:
            valid = False
        result["nulls"][baseline] = comp
    result["status"] = ("detected" if passed else "miss") if valid else "unassessable"
    return result


def wilson(x, n):
    if not n:
        return None
    z = 1.95996398454
    center = (x + z*z/2)/(n+z*z)
    width = z*((x*(n-x)/n+z*z/4)**.5)/(n+z*z)
    return [round(max(0, center-width), 5), round(min(1, center+width), 5)]


def qualification(books, dev, design):
    pool, banned = positions(dev, veto(books)), veto(books)
    records = []
    for n in range(30):
        sets, truth = triple(dev, pool, design["size"], 1, 612000+n)
        result = {"trial": n, "truth": truth}
        for k, mode in enumerate(MODES):
            result[mode] = decide(sets[mode], dev, banned, design, 614000+10*n+2*k)
        records.append(result)
    summary = {}
    for mode in MODES:
        counts = Counter(r[mode]["status"] for r in records)
        x, valid = counts["detected"], 30-counts["unassessable"]
        summary[mode] = {"detected": x, "assessable": valid,
                         "detection_per_30_wilson95": wilson(x, 30),
                         "detection_per_assessable_wilson95": wilson(x, valid),
                         "gate": x >= 24 if mode == "double" else valid >= 24 and x <= 3}
    return {"qualified": all(g["gate"] for g in summary.values()), "summary": summary,
            "trials": records}


def matches(books, n=12):
    """All maximal matches, any offsets, no self pairs or crossed book edges."""
    index = defaultdict(list)
    for i, s in sorted(books.items()):
        for a, k in enumerate(windows(s, n)):
            for j, b in index[k]:
                if i == j:
                    continue
                t = books[j]
                if a and b and s[a-1] == t[b-1]:
                    continue
                length = n
                while (a+length < len(s) and b+length < len(t)
                       and s[a+length] == t[b+length]):
                    length += 1
                yield (j, b, i, a, length)
            index[k].append((i, a))


def witnesses(text, others):
    suffix = text[-12:]
    if len(suffix) != 12:
        raise ValueError("terminal context is too short")
    hits = []
    for i, s in sorted(others.items()):
        start = s.find(suffix)
        while start >= 0:
            count = 12
            while start+12 > count and len(text) > count and s[start+11-count] == text[-1-count]:
                count += 1
            hits.append([i, start, count, s[start+12:start+18]])
            start = s.find(suffix, start+1)
    return hits


def flag(hits):
    endings = [h[-1] for h in hits]
    return any(len(x) == 6 and all(x.startswith(y) for y in endings) for x in endings)


def boundaries(dev):
    rng = Random(629469)
    pool = [s for g in dev.values() for i, s in g.items() if i not in DISCOVERY]
    trials = []
    for n in range(30):
        # Keep observed length profiles and borrow real repeated digits.
        short, long = rng.sample(pool, 2)
        p = rng.randrange(0, len(long)-29)
        shared = long[p:p+24]
        end = short[:-24] + shared
        if n < 10:
            label, witness = "incidental_six", long[:p] + short[-24:-6] + shared[-6:] + long[p+24:]
        elif n < 20:
            label, witness = "intact_coending", long[:-24] + shared
        else:
            label, witness = "intact_then_appended", long
        pos, neg = witnesses(end, {1: long}), witnesses(end, {1: witness})
        trials.append({"trial": n, "stratum": label, "suffix": end[-12:],
                       "lengths": [len(end), len(long)], "borrowed_at": p,
                       "positive": pos, "negative": neg, "detected": flag(pos),
                       "false_alarm": flag(neg)})
    tp = sum(x["detected"] for x in trials)
    fp = sum(x["false_alarm"] for x in trials)
    return {"seed": 629469, "detected": tp, "false_alarms": fp,
            "qualified": tp >= 24 and fp <= 3,
            "by_negative_history": dict(Counter(x["stratum"] for x in trials if x["false_alarm"])),
            "trials": trials}


def catalogue(books):
    shared = list(matches(books))
    ends = {str(i): witnesses(s, {j: t for j, t in books.items() if j != i})
            for i, s in sorted(books.items())}
    pref = defaultdict(list)
    for j, text in sorted(books.items()):
        pref[text[:6]].append(j)
    joins = []
    for k, text in sorted(books.items()):
        for p in range(6, len(text)-5):
            rights = pref.get(text[p:p+6])
            if not rights:
                continue
            for i, s in sorted(books.items()):
                if k == i or text[p-6:p] != s[-6:]:
                    continue
                for j in rights:
                    if j == k or j == i:
                        continue
                    left = right = 6
                    while left < min(len(s), p) and text[p-left-1] == s[-left-1]:
                        left += 1
                    while (p+right < len(text) and right < len(books[j])
                           and text[p+right] == books[j][right]):
                        right += 1
                    joins.append([i, j, k, p, left, right])
    return {"coordinates": "zero-based, ends excluded, all distinct book IDs",
            "match_columns": ["id1", "start1", "id2", "start2", "length"],
            "matches": shared, "join_columns": ["left_id", "right_id", "witness_id",
                                                "join_offset", "left_run", "right_run"],
            "joins": joins, "terminal_columns": ["witness_id", "offset_of_final_12",
                                                "length_backwards_including_12", "next_up_to_6"],
            "terminal_witnesses": ends}


def freeze():
    files = [BASE / n for n in ("books.json", "split.json", "sources.json", "frozen.json")]
    files += [PILOT, Path(__file__).resolve(), ROOT / "docs/cycle_v6_protocol.md",
              ROOT / "docs/mission_plan_v6.md", ROOT / "tests/test_cycle_v6.py"]
    return {"sha256": {str(f.relative_to(ROOT)): digest(f) for f in files}}


def emit(path, obj, write):
    data = (json.dumps(obj, sort_keys=True, indent=None if path.suffix == ".gz" else 2)
            + "\n").encode()
    if write:
        path.parent.mkdir(exist_ok=True, parents=True)
        payload = gzip.compress(data, mtime=0) if path.suffix == ".gz" else data
        if not path.exists():
            path.write_bytes(payload)
    stored = path.read_bytes()
    if path.suffix == ".gz":
        stored = gzip.decompress(stored)
    if data != stored:
        raise ValueError("replay mismatch: " + path.name)
    print(path.relative_to(ROOT), sha256(data).hexdigest(), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", action="store_true", help="Write only development pilot and seal")
    parser.add_argument("--write", action="store_true", help="Generate missing outputs after freeze")
    args = parser.parse_args()
    books, dev, reserve = inputs()
    design = pilot(books, dev)
    emit(PILOT, design, args.prepare)
    print("pilot", {k: row["pilot_passes"] for k, row in design["by_size"].items()},
          "size", design["size"], "excess", design["minimum_excess"], flush=True)
    emit(SEAL, freeze(), args.prepare)
    if args.prepare:
        return
    results = qualification(books, dev, design)
    print(results["summary"], flush=True)
    if design["qualified"] and results["qualified"]:
        results["reserved"] = decide(reserve, dev, veto(books, dev), design, 627000, audit=True)
    else:
        results["reserved"] = {"status": "stopped before selection and scoring", "scored": False}
    print("reserved:", results["reserved"]["status"])
    emit(OUT / "duplication.json", results, args.write)
    controls = boundaries(dev)
    print("continuation controls", controls["detected"], controls["false_alarms"])
    emit(OUT / "continuation_controls.json", controls, args.write)
    table = catalogue(books)
    print("intervals", len(table["matches"]), "possible joins", len(table["joins"]))
    emit(OUT / "intervals.json.gz", table, args.write)


if __name__ == "__main__":
    main()
