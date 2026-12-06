# Round 49 — optional trailing space and a shared key

4 December 2026. Published base: `5e9644aac011578ec4e2bf66702c8a995f089dc5`.
The round had already started when the external assessments arrived; we
completed its verification without opening another attack.

**No validated translation. A shared Chayenne/Knightmare table is incompatible
within the fixed family and lexicon, even when a trailing space is allowed.**
This approach is no longer a priority. [Plan v5](mission_plan_v5.md) prioritizes
an information audit and external restrictions before another decoder.

## Hypothesis and scope

R48 forbade spaces at the edges. Its five possible structures for Chayenne
made Knightmare end in a space. The predefined extension allows zero or one
encoded trailing space per fragment, preserving it in `wire_text_frames` and
in exact re-encoding. Leading or repeated spaces, empty messages and dangling
prefixes remain forbidden.

The model is unchanged: 26 letters, a space and an unused cell; 45 prefix pairs
times 28 space choices = 1,260 structures. Injective map, forward direction,
fresh initial state in each fragment, CMU lexicon of 122,368 forms, and R44's
lexical search and bigrams. All digits/zeros are preserved; no imported
intermediate map is used. Chayenne has two fragments; Knightmare's seven groups
are concatenated into one fragment. Three fits per pair: each individually,
and jointly with the same key. The joint case is solved throughout the CSP,
not by intersecting the five best saved outputs.

Limits per fit: 100,000 nodes and 1,000 solutions; hitting these limits establishes
neither UNSAT nor uniqueness. Indistinguishable choices of an unobserved space
are grouped; transfer retains `?` for unseen cells. The joint fit uses both
texts and is not semantic validation independent of them. Avar is not attacked
in this round: its R48 negative result is not extended to the trailing-space policy.

The [protocol](../data/round49_protocol.json), [20 known pairs](../data/round49_fixtures.json),
[57 null pairs](../data/round49_null_inputs.json) and
[64 frozen inputs](../data/round49_execution_manifest.json) precede the fits.
The third null family, preserving each fragment's final digit, was also fixed
before fitting. Results are in compact JSON without changes to their content.

## Recovery on known messages

Natural windows from Silas Marner/North and South, outside the scorer's training,
with no positional overlap with R46–48 or between R49 windows. Each pair contains
two distinct passages from the same work under a shared key. These are 20 pairs,
not 60 independent sources. Decimal lengths match the real targets, including
Knightmare's isolated `0` group; other repetitions and frequencies are not all
matched. Synthetic groups may start with zero. Eight trailing-space patterns
are distributed by a deterministic rule.

| Design, 10 pairs each | Chayenne individually exact | Knightmare individually exact | Both individually exact | Both jointly exact | Joint solution unique and complete |
| --- | ---: | ---: | ---: | ---: | ---: |
| Uniform table | 4 | 1 | 1 | 7 | 1 |
| Frequent characters in short cells | 3 | 1 | 0 | 7 | 0 |

Six joint fits per design hit a limit. The ground truth occurs in the found set
in 7/10 and 8/10 cases, respectively. This demonstrates the value of shared
restrictions **for these known pairs**, without qualifying a general translator
or proving impossibility for 24 digits. Joint/individual comparisons are paired
here; comparisons with R48 use different windows and rules.

## Real-data results

| Fit | Distinct texts found | Capped fits | Result |
| --- | ---: | ---: | --- |
| Chayenne | 1,323 | 1 | Ambiguous/incomplete |
| Knightmare | 11,339 | 10 | Ambiguous/incomplete |
| Shared key | 0 | 0 | Incompatible within this family/lexicon |

The individual texts and winners remain those of R48. Chayenne:
`HE I WEB SHE WYBLE US NOBORU / SSN OU UY BE`. Knightmare: `SHE DAELIM TO ASK`.
These are not translations; we do not correct names or complete sentences.
Counts from capped searches are lower bounds, not exhaustive enumerations.

All 1,260 joint choices are excluded. Grouping yields 134 structural rejection
records and **362 lexical fits**, each with at least one word having no match
in the lexicon. A state parser and independent dictionary comparison confirm
these certificates. This does not exclude another vocabulary, another language,
other framings or every possible shared-system hypothesis.

## Controls and interpretation of scores

57 null pairs, 19 per family; 114 component messages and 171 fits. Each pair
undergoes the same three search modes. Do not count modes as new samples.

| Null | Chayenne with a witness | Knightmare with a witness | Joint fit with a witness | Knightmare scores ≥ real |
| --- | ---: | ---: | ---: | ---: |
| Group shuffle | 3/19 | 19/19 | 0/19 | 16/19 |
| Uniform digits | 2/19 | 19/19 | 0/19 | 12/19 |
| Shuffle preserving the final digit | 2/19 | 19/19 | 0/19 | 17/19 |

None of the 19 controls in each family equals/exceeds Chayenne's score;
the +1-corrected tail is 0.05 in each family. Its output remains incoherent,
and the families are not independent semantic confirmations. Knightmare's tails
are 0.85/0.65/0.90. These are tails of the **best score found**, not probabilities
of correct translation; all 57 Knightmare controls and two Chayenne shuffles
are capped. No joint null fit has a witness or hits a limit: the same absence
of a solution on the real targets does not demonstrate nontextual origin.

## Verification and decision

80,414 lexical calls: 19,506 on positives, 1,142 on targets and 59,766 on nulls.
294,840 structural choices across 234 fits. All independent target certificates
were confirmed; 52 individual checks used another DFS implementation, with the
remainder checked by structure/empty domain/direct witness. These are separate
implementations on the same infrastructure, not external review.

```sh
make round49       # hashes, regeneration, keys, certificates and aggregations
make round49-full  # also repeats every search
make test
```

Full reproduction in a public-files-only copy confirmed identical results;
**416 tests passed**. The record and tests accompany this publication in
`results/round49_clean_replay.json` and `results/round49_replay/`.
The experimental files refuse overwriting. No scientific parameters changed
after freezing.

**Decision:** do not open another space/prefix variant. Retain the local
translation mission, with resumption conditional on new information or
demonstrated capability gains. The next step is plan v5's bounded audit.
