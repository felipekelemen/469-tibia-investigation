#!/usr/bin/env python3
"""Audit R44 evidence; --full deterministically repeats all searches and controls."""
import argparse
from collections import Counter
import json
import random

from round35_fixtures import body, words
from round44_experiment import calculate, load, null_sample, setup, source_inputs, verify
from round44_radix_substitution import CONFIGS, decode_number, encode_word, transfer


def audit():
    verify("data/round44_execution_manifest.json")
    verify("data/round44_result_manifest.json")
    p = load("data/round44_protocol.json")
    lexicon, _, score, streams = setup(p)
    sources = source_inputs()
    fixtures = load("data/round44_fixtures.json")
    source_words = {path: [w.upper() for w in words(body(path))] for path in p["qualification_sources"]}
    occupied = {path:set() for path in source_words}
    for fixture in fixtures:
        path, start, plain = fixture["source"], fixture["offset"], fixture["words"]
        indices = set(range(start,start+len(plain)))
        assert not indices & occupied[path]; occupied[path].update(indices)
        assert source_words[path][start:start+len(plain)] == plain
        assert all(w in lexicon for w in plain)
        assert not any(" "+" ".join(plain)+" " in stream for stream in streams)
        for enc in fixture["encodings"]:
            assert [encode_word(w, enc["true_key"], enc["codec"], enc["reverse"]) for w in plain] == enc["groups"]
            assert ["".join(enc["true_key"][x] for x in decode_number(g, enc["codec"], enc["reverse"])) for g in enc["groups"]] == plain

    def witness(row, groups):
        assert row["symbol_words"] == [list(v) if (v:=decode_number(g,row["codec"],row["reverse"])) is not None else None for g in groups]
        assert row["complete"] == (row["status"] not in {"solution_limit","node_limit"})
        assert row["solutions_found"] <= p["search_limits"]["max_solutions"]
        assert row["nodes"] <= p["search_limits"]["max_nodes"]
        if row["status"] in {"unsat","invalid_encoding"}:
            assert row["complete"] and row["solutions_found"] == 0
        for candidate in row["best_found"]:
            key = candidate["key"]
            assert len(key) == len(set(key.values()))
            assert transfer(groups, row["codec"], row["reverse"], key) == candidate["words"]
            assert all(w in lexicon for w in candidate["words"])
            assert abs(score(candidate["words"])-candidate["language_score"]) < 1e-12

    q = load("results/round44_qualification.json")
    assert len(q["rows"]) == 160 and len(fixtures) == 40
    for row in q["rows"]:
        fixture = fixtures[row["fixture"]]
        enc = next(e for e in fixture["encodings"] if (e["codec"],e["reverse"]) == (row["codec"],row["reverse"]))
        witness(row, enc["groups"])
        assert row["best_found_correct"] == (row["best_found"][0]["words"] == fixture["words"])
        assert row["status"] != "unsat"  # Valid true encoding is a direct SAT certificate.
    for summary in q["summaries"]:
        selected = [r for r in q["rows"] if all(r[k] == summary[k] for k in ("profile","codec","reverse"))]
        assert summary["samples"] == len(selected) == 20
        assert summary["statuses"] == dict(Counter(r["status"] for r in selected))
        for name in ("true_text_found","uniquely_recovered","best_found_correct"):
            assert summary[name] == sum(r[name] for r in selected)

    real = load("results/round44_targets.json")
    assert len(real["primary"]) == 8 and len(real["avar_prefix"]) == 4
    for row in real["primary"]:
        assert row["groups"] == sources[row["source"]]["groups"]
        witness(row,row["groups"])
    for row in real["avar_prefix"]:
        assert row["training_groups"] == sources["avar_tar_poem"]["groups"][:10]
        witness(row,row["training_groups"])
        assert row["status"] == "unsat" and not row["transferred"]

    rng = random.Random(p["nulls"]["seed"])
    n = load("results/round44_nulls.json")
    expected = []
    for source in p["primary_sources"]:
        for family in p["nulls"]["families"]:
            for index in range(p["nulls"]["replicates_per_family"]):
                expected.append((source,family,index,null_sample(sources[source]["groups"],family,rng)))
    assert len(expected) == len(n["rows"]) == 396
    for row, (source,family,index,groups) in zip(n["rows"],expected):
        assert (row["source"],row["family"],row["index"],row["groups"]) == (source,family,index,groups)
        assert [(r["codec"],r["reverse"]) for r in row["scans"]] == list(CONFIGS)
        for scan in row["scans"]:
            witness(scan,groups)
        assert row["any_lexical_witness"] == any(s["solutions_found"] for s in row["scans"])
        assert row["undecided"] == (not row["any_lexical_witness"] and any(not s["complete"] for s in row["scans"]))
    for summary in n["summaries"]:
        selected = [r for r in n["rows"] if (r["source"],r["family"]) == (summary["source"],summary["family"])]
        assert len(selected) == summary["samples"] == 99
        for name in ("any_lexical_witness","undecided"):
            assert summary[name] == sum(r[name] for r in selected)
        assert summary["individual_statuses"] == dict(Counter(s["status"] for r in selected for s in r["scans"]))

    from round44_certificates import independent
    certificates = load("results/round44_certificates.json")
    for row in certificates["rows"]:
        assert independent(row["symbol_words"], lexicon) == row["independent_check"]
    return dict(round=44, natural_windows=40, synthetic_encodings=160, null_messages=396,
                null_configuration_runs=1584, avar_complete_unsat=4, avar_prefix_complete_unsat=4,
                knightmare_witnesses_lower_bound_per_canonical_orientation=1000,
                long_best_found_correct_per_configuration=17, long_cases_per_configuration=20,
                short_best_found_correct_per_configuration=0, short_cases_per_configuration=20,
                qualification=q["summaries"], nulls=n["summaries"],
                independent_avar_checks=[r["independent_check"]["status"] for r in certificates["rows"]],
                translation_validated=False, universal_impossibility_proved=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--full",action="store_true"); args=parser.parse_args()
    result = audit()
    if args.full:
        from round44_certificates import calculate as certificates
        for name,value in calculate().items():
            # Normalize tuples before comparing serialized artifacts.
            assert json.loads(json.dumps(value)) == load("results/round44_"+name+".json"), name
        assert json.loads(json.dumps(certificates())) == load("results/round44_certificates.json")
        result["all_searches_repeated"] = True
    print(json.dumps(result, indent=2))
