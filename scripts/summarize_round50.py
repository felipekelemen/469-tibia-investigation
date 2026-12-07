#!/usr/bin/env python3
"""Render the R50 report from published measurements, without selecting a reading."""
import argparse
import json
from pathlib import Path
from check_round50 import wilson

ROOT = Path(__file__).resolve().parents[1]


def fmt(value, places=3):
    return "unavailable" if value is None else f"{value:.{places}f}"


def render():
    result = json.loads((ROOT/"results/round50.json").read_text())
    qualification = json.loads((ROOT/"results/round50_qualification.json").read_text())
    profiles = {"text_pairs": "English, distinct decimal pairs",
                "copied_text_pairs": "English with copied modules",
                "copied_numeric_pairs": "Numerical modules, matched assembly",
                "iid_pairs": "IID symbols, matched pair alphabet",
                "otp_text_challenge": "Known English under a decimal one-time pad"}
    text = """# Round 50 — tokenization diagnostics with copying controls

Executed on 7 December 2026 after the user's explicit instruction. **No
translation and no authenticated segmentation were obtained. The diagnostic
failed its necessary qualification on known English with copying.** The real
books contain measurable order, but these results do not identify that order
as English, prove nontextual origin or authorize R51.

## What was frozen and executed

[Protocol](round50_protocol.md), implementation, tests and source hashes were
published in commit `a050d9a` before running the qualification or corpus battery.
The [draft review](round50_protocol_review.md) explains why the original acceptance
rule needed correction: token shuffling preserves the rank curve and book
membership of every type. Requiring those measures to improve by factors of
two/three against that shuffle cannot test the proposed distinction.

The frozen revision evaluates all five proposed families: widths 2–6 with two
label conventions, imported codes and labels separately, greedy parsing,
frequency-guided DP and boundaries from repeated motifs at equal offsets.
These are **15 representations**. Every raw digit and book boundary is retained.
Imported boundaries are supplied information, not a learned or authenticated key.
Literal/integer versions of a fixed width are largely relabelings; matching
scores are not independent confirmations.

Each representation has 99 digit shuffles, 99 empirical-IID controls, 99
within-book token shuffles and 99 copied-numerical controls. The corpus battery
therefore contains **5,955 representation/corpus evaluations**, including the
15 real-data evaluations. These are not independent samples of the game.
Data-dependent segmenters are refitted on the other 69 books in every predictive
fold; token shuffling is the explicitly declared conditional order intervention.
Only the declared token-count probability models are fit. No English lexicon,
pretrained language model, lore gloss or plaintext search is used.

## Known-origin qualification comes first

Thirty constructions per profile use exact book digit lengths. Known English
comes from the attributed *Silas Marner* and *North and South* references;
source windows, pair keys and seeds are recorded. The copied text and numerical
profiles share the assembly schedule. This is a necessary-condition test with
the favorable width-two boundary rule supplied, not a qualification of unknown
boundary recovery or of all possible text encodings.

A construction passes only with at least 100 transitions outside the copy mask
and an LOBO bigram advantage of at least 0.1 nat/token over the unigram baseline.
Required: at least 24/30 in **each** textual pair profile, and no more than 3/30
in **each** numerical profile. These thresholds were not changed after outcomes.

| Known source process | Passes | Wilson 95% interval |
| --- | ---: | ---: |
"""
    for name, label in profiles.items():
        count = qualification["passes"][name]; a, b = wilson(count, 30)
        text += f"| {label} | {count}/30 | {100*a:.1f}–{100*b:.1f}% |\n"
    text += """
The intervals summarize these seeded constructions; they are not probabilities
about Tibia, independent author samples or externally validated population
error rates. Numerical negatives passing rarely does not compensate for missing
known copied English. The necessary-condition gate is **failed**. The OTP cases
retain a known plaintext yet do not trigger the test, demonstrating why the
diagnostic cannot justify a universal claim of “no text.”

In the copied-English benchmark all cases retained at least 100 eligible
transitions; the 21 failures were failures to reach the frozen gain threshold,
not missing scores. Correct boundaries alone did not make this diagnostic
reliably detect its known textual inputs.

The ordinary-English fixed-pair rank-fit R² range overlaps the ranges from IID
and copied numerical controls. The paired alphabet and symbol frequencies can
produce a similar rank curve even when sequential construction differs. No
Zipf-like appearance is accepted as a translation criterion.

## Real corpus: counts and conditional order

Mask every digit covered by an exact 12-digit run occurring in another book.
This symmetric all-books mask leaves **462 digit positions** out of 11,263.
These are not 462 independent observations, nor the historical 56/14 split's
58 eligible digits. Shorter repeats, transformed repeats and shared authorship
remain possible. The number of usable transitions depends on segmentation.

The table reports the bigram advantage over a unigram baseline, not a language
score. Larger alphabets, unknown buckets and different token lengths make
absolute scores across representations unsuitable for choosing a “best cipher.”

| Representation | Tokens | Types | LOBO gain, all | Unmasked transitions | LOBO gain, unmasked |
| --- | ---: | ---: | ---: | ---: | ---: |
"""
    for family in result["families"]:
        m = result["real"]["families"][family]; p = m["prediction"]
        text += f"| `{family}` | {m['tokens']:,} | {m['types']:,} | {fmt(p['all']['order_gain_nats_per_token'])} | {p['copy_adjusted']['transitions']} | {fmt(p['copy_adjusted']['order_gain_nats_per_token'])} |\n"
    text += """
The positive residual gains at short widths are a **structural lead**, not a
decoding rule. The boundary choices were declared before this comparison,
but all real books were already exposed. No token has been assigned an English
word or letter by this round. The imported 14 labels remain labels.

## Comparison with all controls

For each row, the cells below give `controls ≥ real / controls with an available
score` for the **copy-adjusted order gain**. These counts and the plus-one tails
in JSON are descriptive. They are not familywise p-values after the 15 choices
or the previous rounds, and they do not overcome failed qualification.
Unavailable scores are reported, not replaced with zero or discarded silently.

| Representation | Digit shuffle | Empirical IID | Token shuffle | Numerical copying |
| --- | ---: | ---: | ---: | ---: |
"""
    for family in result["families"]:
        row = []
        for name in ("shuffle_digits", "iid_digits", "shuffle_tokens", "copied_numeric"):
            m = result["summary"][family]["comparisons"][name]["copy_adjusted"]
            row.append("unavailable" if m["real_gain"] is None or not m["controls_with_gain"] else f"{m['controls_at_least_real']}/{m['controls_with_gain']}")
        text += f"| `{family}` | "+" | ".join(row)+" |\n"
    text += """
All **1,485** within-book token shuffles preserve the rank-frequency and
cross-book-type metrics exactly. This verifies the draft-rule problem directly.
The copied numerical null is a declared assembly model, not a faithful model
of every copying/statistical property of the game. Rejecting such a null would
not establish English or an authoring history.

The repetition-boundary family has no available copy-adjusted transition score
in any of its digit-shuffle or IID controls; those comparisons are unavailable,
not victories over a score of zero. Its numerical-copy comparison has only
84 available controls. The frequency-DP representation has a negative real
copy-adjusted gain, despite exceeding many of its null scores: beating a weak
control is not the same as improving on the unigram baseline.

## Decision and possible next evidence

- **Demonstrated:** the original shuffle gate contains invariant requirements;
  the declared implementation is lossless at the raw-span level; known copied
  English defeats the qualification criterion at the required reliability.
- **Observed structural lead:** short raw-digit cuts retain predictive order
  outside this particular 12-digit mask. Quantifying which shorter motifs or
  context rules supply that gain could motivate a new, bounded prediction.
- **Not established:** true token boundaries, code meanings, English content,
  nontextual origin, a key involving 3478/names/matrices, or a new quest trigger.

**No segmentation is promoted to R51.** A subsequent proposal must first
distinguish the surviving short-motif structure from copying/generation on
known controls, or introduce an independent semantic restriction. Raising a
score, lowering this gate or treating copied books as independent witnesses
would not supply that evidence. This is a failure of the tested diagnostic's
qualification, not proof that “no tested segmentation can be text.”

## Reproduction and scientific limits

```sh
make round50        # integrity, independent counts/mask and recorded replay
make round50-full   # fresh minimal public copy; recompute the complete battery
make test
```

[Measurements](../results/round50.json), [qualification](../results/round50_qualification.json),
[clean replay](../results/round50_checks.json), [independent checks](../results/round50_verification.json),
[test log](../results/round50_tests.log), and [input hashes](../data/round50_input_manifest.json).
The clean replay copies no cached job outputs, private captures or upstream
clones, and uses no network. It recomputes all controls and compares every result;
it is internal reproduction on the same runtime, not independent external review.
The full test suite passed **433 tests**, including 11 new tests of this method.

Earlier frozen reports and the English migration remain historical snapshots.
Their recorded checks apply to their corresponding commits; mutable navigation
and session memory have now advanced. No old experimental result was rewritten.
"""
    return text


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--write", action="store_true"); args = ap.parse_args()
    report = render(); path = ROOT/"docs/round50.md"
    if args.write:
        with path.open("x") as f:
            f.write(report)
    else:
        assert path.read_text() == report
        print("R50 report tables and text match the published measurements.")
