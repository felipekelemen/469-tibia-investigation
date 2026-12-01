#!/usr/bin/env python3
"""Actual unknown-text attack, synthetic recovery, and matched null controls."""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import random
import re

from round28_experiment import source_inputs
from round35_fixtures import body, words
from round44_radix_substitution import CONFIGS, PatternBank, attack, encode_word, transfer
from unit_morphism_lexicon import banks

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT/path).read_text())


def save(path, obj):
    (ROOT/path).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n")


def verify(path):
    for name, expected in load(path)["sha256"].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, name


def setup(protocol):
    lexicon = frozenset(banks()[0]["grapheme1_3"].reverse)
    counts, pairs = Counter(), Counter()
    streams = []
    for path in protocol["model_sources"]:
        tokens = [w.upper() for w in words(body(path))]
        streams.append(" "+" ".join(tokens)+" ")
        for sentence in re.split(r"[.!?]+", body(path)):
            tokens = [w.upper() for w in words(sentence)]
            counts.update(tokens)
            counts["<s>"] += bool(tokens)
            pairs.update(zip(["<s>"]+tokens, tokens))
    total = sum(v for k, v in counts.items() if k != "<s>")+0.1*len(lexicon)

    def score(tokens):
        value, previous = 0., "<s>"
        for word in tokens:
            unigram = (counts[word]+0.1)/total
            probability = 0.8*(pairs[previous, word]+unigram)/(counts[previous]+1)+0.2*unigram
            value += math.log(probability)
            previous = word
        return value/max(1, len(tokens))

    return lexicon, PatternBank(lexicon, counts), score, streams


def prepare():
    p = load("data/round44_protocol.json")
    lexicon, _, _, model_streams = setup(p)
    rng = random.Random(p["qualification"]["seed"])
    fixtures = []
    occupied = {}
    for path in p["qualification_sources"]:
        tokens = [w.upper() for w in words(body(path))]
        occupied[path] = set()
        for profile, config in p["qualification"]["profiles"].items():
            size = config["words"]
            offsets = list(range(len(tokens)-size+1)); rng.shuffle(offsets)
            selected = 0
            for start in offsets:
                window = tokens[start:start+size]
                if any(i in occupied[path] for i in range(start, start+size)):
                    continue
                if not all(w in lexicon and len(w) <= config["max_word_length"] for w in window):
                    continue
                if not config["min_letters"] <= sum(map(len, window)) <= config["max_letters"]:
                    continue
                query = " "+" ".join(window)+" "
                if any(query in stream for stream in model_streams):
                    continue
                occupied[path].update(range(start, start+size))
                encodings = []
                for codec, reverse in CONFIGS:
                    key = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"); rng.shuffle(key)
                    forbidden = {w[-1 if reverse else 0] for w in window if len(w)>1}
                    if codec == "canonical26" and key[0] in forbidden:
                        eligible = [i for i in range(1,26) if key[i] not in forbidden]
                        j = rng.choice(eligible); key[0], key[j] = key[j], key[0]
                    raw = [encode_word(w, key, codec, reverse) for w in window]
                    encodings.append(dict(codec=codec, reverse=reverse, groups=raw, true_key="".join(key)))
                fixtures.append(dict(id=len(fixtures), source=path, offset=start, profile=profile,
                                     words=window, overlaps_model_as_full_window=False, encodings=encodings))
                selected += 1
                if selected == p["qualification"]["cases_per_author_profile"]:
                    break
            assert selected == p["qualification"]["cases_per_author_profile"], (path, profile, selected)
    save("data/round44_fixtures.json", fixtures)
    print(json.dumps(dict(natural_windows=len(fixtures), encodings=sum(len(f["encodings"]) for f in fixtures))))


def summarize(result, score, keep=5):
    full = result.pop("solutions")
    ranked = sorted(full, key=lambda s: (-score(s["words"]), s["words"]))
    result["best_found"] = [dict(s, language_score=score(s["words"])) for s in ranked[:keep]]
    result["all_found_plaintexts_sha256"] = hashlib.sha256(
        json.dumps(sorted(" ".join(s["words"]) for s in full), separators=(",", ":")).encode()).hexdigest()
    return result, full


def qualify(p, bank, score):
    rows = []
    for fixture in load("data/round44_fixtures.json"):
        for encoding in fixture["encodings"]:
            result = attack(encoding["groups"], encoding["codec"], encoding["reverse"], bank, **p["search_limits"])
            result, solutions = summarize(result, score, keep=1)
            found = any(s["words"] == fixture["words"] for s in solutions)
            rows.append(dict(fixture=fixture["id"], profile=fixture["profile"], **result,
                             true_text_found=found,
                             uniquely_recovered=result["complete"] and len(solutions)==1 and found,
                             best_found_correct=bool(result["best_found"]) and result["best_found"][0]["words"] == fixture["words"]))
        print("qualification", fixture["id"]+1, flush=True)
    summaries = []
    for profile in p["qualification"]["profiles"]:
        for codec, reverse in CONFIGS:
            selected = [r for r in rows if (r["profile"],r["codec"],r["reverse"]) == (profile,codec,reverse)]
            summaries.append(dict(profile=profile, codec=codec, reverse=reverse, samples=len(selected),
                statuses=dict(Counter(r["status"] for r in selected)),
                **{key: sum(r[key] for r in selected) for key in ("true_text_found","uniquely_recovered","best_found_correct")}))
    return dict(rows=rows, summaries=summaries)


def real(p, bank, score):
    sources = source_inputs()
    rows, discovery = [], []
    for source in p["primary_sources"]:
        for codec, reverse in CONFIGS:
            result = attack(sources[source]["groups"], codec, reverse, bank, **p["search_limits"])
            result, _ = summarize(result, score)
            rows.append(dict(source=source, groups=sources[source]["groups"], **result))
            print("target", source, codec, reverse, result["status"], result["solutions_found"], flush=True)
    for codec, reverse in CONFIGS:
        groups = sources["avar_tar_poem"]["groups"]
        result = attack(groups[:10], codec, reverse, bank, **p["search_limits"])
        result, solutions = summarize(result, score)
        outputs = []
        for solution in solutions:
            held = transfer(groups[10:], codec, reverse, solution["key"])
            outputs.append(dict(discovery=solution, avar_reserved=held,
                                complete_lexical_transfer=all(word in bank.words for word in held),
                                other_sources={k: transfer(v["groups"], codec, reverse, solution["key"])
                                               for k,v in sources.items() if k != "avar_tar_poem"}))
        discovery.append(dict(training_groups=groups[:10], **result, transferred=outputs))
    return dict(primary=rows, avar_prefix=discovery, translation_validated=False)


def null_sample(groups, family, rng):
    mapping = {}
    for group in dict.fromkeys(groups):
        if group == "0":
            mapping[group] = group
            continue
        if family == "within_group_digit_shuffle":
            chars = list(group)
            while True:
                rng.shuffle(chars)
                if len(chars) == 1 or chars[0] != "0":
                    break
            mapping[group] = "".join(chars)
        elif family == "uniform_digits":
            mapping[group] = rng.choice("123456789")+"".join(rng.choices("0123456789", k=len(group)-1))
        else:
            raise ValueError("Undeclared null")
    return [mapping[g] for g in groups]


def nulls(p, bank, score):
    rng = random.Random(p["nulls"]["seed"])
    sources = source_inputs()
    rows, summaries = [], []
    for source in p["primary_sources"]:
        for family in p["nulls"]["families"]:
            selected = []
            for index in range(p["nulls"]["replicates_per_family"]):
                groups = null_sample(sources[source]["groups"], family, rng)
                scans = []
                for codec, reverse in CONFIGS:
                    result = attack(groups, codec, reverse, bank, **p["search_limits"])
                    result, _ = summarize(result, score, keep=1)
                    scans.append(result)
                positive = any(r["solutions_found"] for r in scans)
                undecided = not positive and any(not r["complete"] for r in scans)
                row = dict(source=source, family=family, index=index, groups=groups, scans=scans,
                           any_lexical_witness=positive, undecided=undecided)
                rows.append(row); selected.append(row)
                if (index+1)%10 == 0:
                    print("null", source, family, index+1, flush=True)
            summaries.append(dict(source=source, family=family, samples=len(selected),
                any_lexical_witness=sum(r["any_lexical_witness"] for r in selected),
                undecided=sum(r["undecided"] for r in selected),
                individual_statuses=dict(Counter(s["status"] for r in selected for s in r["scans"]))))
    return dict(rows=rows, summaries=summaries)


def calculate(output_dir=None):
    verify("data/round44_execution_manifest.json")
    p = load("data/round44_protocol.json")
    _, bank, score, _ = setup(p)
    result = {}
    for name, function in (("qualification", qualify), ("targets", real), ("nulls", nulls)):
        value = function(p, bank, score)
        result[name] = value
        if output_dir:
            path = Path(output_dir)/("round44_"+name+".json")
            if path.exists():
                raise ValueError("Refusing to replace existing result: "+str(path))
            path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+"\n")
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(); parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        prepare()
    else:
        calculate(ROOT/"results")
