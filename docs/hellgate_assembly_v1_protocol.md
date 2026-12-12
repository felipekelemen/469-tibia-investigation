# Hellgate assembly v1 — frozen protocol

This is **held-out evaluation of a new assembly rule**, not blind rediscovery of
the calculator source. One bounded experiment was explicitly authorized. No
R1–R50 experiment, English cipher search, external contact or push is included.
The authoritative specification is [protocol.json](../data/hellgate_assembly_v1/protocol.json).
The code, test, input and split hashes are sealed before fitting/scoring in
`data/hellgate_assembly_v1/frozen.json` and a local branch commit.

## Data and reporting map

Use the 70 distinct texts and four audited strings from commit `fc76070`, without
the imported code map. A has 34 digits including its fractional leading zero;
B–D each have 33 significant digits. No new precision, rounding or source search.
The sole 145-digit text is counted twice only in a separate shelf-coverage check.
The 84% claim is not treated as verified.

Record **every exact match**, including lengths 1–3, all source offsets and all
overlaps. Coordinates are zero-based, half-open. Report uncovered spans for
thresholds 1/4/6/8, ambiguous source assignments, and the exact number of minimum-
piece parses with possible and mandatory boundaries. This descriptive parse
objective does not authenticate cuts. Length-one matches can cover everything;
that is not evidence of a message.

The full map is a reporting artifact. The fitting and prediction functions do
not read it. In particular, no boundary is chosen for producing plausible words.

## Family split and contamination check

Connect books if one contains the other exactly, their Levenshtein distance is
at most 20% of the longer length, or shared 12-digit windows jointly cover at
least 80% of the shorter and 50% of the longer book. Use connected components.
This operational definition handles rearranged near-copies as well as edits;
it does not claim that all remote ancestry is identifiable.

Sort components by SHA256 of the fixed salt and sorted numeric IDs; the first
ceil(70% of components) form development, the rest are reserved. All copies in
a component stay together. Synthetic descendants of one mother are also linked
by known lineage before applying the same near-copy grouping and hash split.

For each book and gap length 1/2, select six legal positions by a hash of the
fixed salt, book ID, length, gap length and position, **without reading digits**.
Mask first. Then classify each case using only four visible digits on either
side: both sides match sources but no single source bridges them => join-like;
a missing side => gap-like; a bridge exists => interior. These are visible-flank
categories, not oracle labels for historical cuts.

Exclude a case if its six visible digits on each side occur around an arbitrary
same-length gap in a development text. This veto ignores the actual hidden
digits. It removes direct training-context lookup opportunities even between
families. Record exclusions and coverage loss. Other masked cases never become
training observations. Each prediction receives only its own masked local window.

## One model, fixed fitting procedure

There are 133 latent states, one per source position. A state emits its source
digit, except for a uniform ten-way substitution channel of probability epsilon.
Continue along that string with probability 1−q. Otherwise select a destination
source through a four-by-four matrix P and a uniform offset within it. At a
source endpoint a splice is compulsory. Initial state: uniform source and offset.

Initialize q=.25, epsilon=.02 and P uniform. Fit exactly six scaled
forward-backward EM iterations, using development books only and a book weight
of 1/(number of books in its family). Use the fixed half-count priors, q bounds
[.01,.90] and epsilon bounds [.001,.20] specified in the JSON. No model selection.

Predict from eight visible digits on each side. Enumerate all 10 or 100 possible
gap strings and marginalize source paths. Keep every completion probability.
The MAP is a failure if tied within 1e−12. A unique MAP with posterior below .80
is labelled ambiguous; otherwise confident. Confidence is conditional on this
model, not a semantic certificate.

Baselines: development-weighted IID digits; a development-weighted second-order
digit Markov bridge using both flanks; and an ablation with fitted q/epsilon but
uniform P. The first two use fixed add-.5 smoothing. No vocabulary or language
model is used.

## Metrics and controls

Primary: exact unique-MAP gap recovery, first averaged within each reserved
family then across families, on eligible join-like/gap-like cases. Also report
family-macro log probability per hidden digit, confident exact recovery, and
interior results separately. Keep truths separate from prediction inputs.

Generate 30 paired control corpora using development-fitted q/epsilon and the
real family-size/book-length blueprint. One mother per family is cut into source
fragments with geometric lengths, truncated at source/book ends. Random offsets
and substitutions use a fixed seed. Successive two-bit ASCII symbols of one of
five prespecified English messages select A/B/C/D. Child books are contiguous
crops of their mother. In the paired null, randomly reorder the **same edited
fragments** before taking the same crop coordinates. This preserves root fragment
lengths, source counts and edit events; child crop composition can differ.

The null retains the message's marginal source counts but no deliberately
encoded ordered message. This makes frequency-only discrimination insufficient.
Known root provenance verifies that the positive carries the intended bitstream.
The method never receives that provenance: it predicts source-state marginals
at masked positions; the scorer then checks two-bit source symbols at true root
fragment starts. This measures recovery of a specific planted signal, not a
general English decoder. Report both the oracle planting check and actual method
recovery separately.

Fit each control only on its own development families, with the same grouping,
masking, veto, model, baselines and metrics. True Tibia fragment lengths and edit
rates are unknown: q/epsilon are proxies, not historical measurements. Report
length, reuse and copy-family mismatches instead of claiming perfect matching.

## Frozen gates and stopping rule

- Structural support: at least three eligible reserved families and 30 primary
  cases; exact recovery at least .50; gains of at least .10 in accuracy and .10
  nat/hidden digit over **both** IID and Markov baselines.
- Message qualification: in at least 24/30 paired replicates, both conditions
  have the minimum evaluable sample; the positive recovers at least .80 of at
  least ten masked root source symbols; and the positive-minus-null difference
  in the learned-P accuracy advantage over the uniform-P ablation is at least .10.
- If message qualification fails, finish only the frozen descriptive outputs
  and report semantic conclusions as **inconclusive**. Stop without tuning the
  reserved set or starting an extension. Coverage/compression is not language.

All previous results and these source strings were already exposed. This local
pre-score freeze prevents tuning of the new rule; it is not public preregistration
or a restoration of semantic blinding. Avar Tar, Knightmare and Chayenne are
outside fitting and evaluation. A later transfer would require the unchanged
rule and explicit accounting for Chayenne's copied fragments.

## Commands

```sh
python3 -m unittest discover -s tests -p 'test_hellgate_assembly_v1.py' -v
python3 scripts/hellgate_assembly_v1.py prepare
python3 scripts/hellgate_assembly_v1.py freeze
python3 scripts/hellgate_assembly_v1.py run
python3 scripts/replay_hellgate_assembly_v1.py
```

`freeze` refuses to overwrite its seal; `run` refuses to overwrite a completed
decision. Replay uses a fresh public-only copy and compares exact artifact hashes.
