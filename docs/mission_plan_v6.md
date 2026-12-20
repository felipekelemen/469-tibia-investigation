# Plan v6 — deciding what can be read in 469

**Objective.** Establish one reproducible, high-confidence reading of a priority
passage, preferably in English, or establish that a particular passage was
created without an underlying text. If neither claim can be demonstrated,
close the cycle with the exact exclusions and the smallest missing evidence.

Active from 20 December 2026. This is a prospective plan based on `1f11b37`.
[Plan v5](mission_plan_v5.md) and its [decision](cycle_v5_decision.md) remain
historical records. No v6 experiment has run.

## What would decide the question?

| Finding | Evidence required | Scope of the conclusion |
| --- | --- | --- |
| Supported reading | Reproducible literal reading of a complete, preselected passage, viable alternatives accounted for and an independent confirmation that distinguishes them | That passage and version. A universal translator is unnecessary. |
| Documented nontextual origin | Authenticated production material covering the exact passage, including how pieces were selected and ordered, establishing that the author used no underlying text | Only the material and versions the evidence covers |
| Specific rule excluded | A counterexample to a necessary prediction or an exhaustive incompatibility proof with explicit assumptions | That rule under those assumptions |
| Unresolved | Competing readings survive, evidence is missing, or a test lacks power | No reliable reading established with the available evidence. Stop pending a named new observation. |

The [calculator audit](calculator_source_20261212.md) accounts for 7,311 of
11,263 digits in exact pieces of at least four digits. The choice and arrangement
of pieces could still convey information. Even reproducing every digit by one
possible procedure would leave historical use and intent to establish.

## 0. Check novelty and independence before scoring

Start with the [70 distinct texts](../data/hellgate_assembly_v1/books.json),
[four rounded outputs](../data/hellgate_assembly_v1/sources.json) and
[family split](../data/hellgate_assembly_v1/split.json) from [assembly v1](hellgate_assembly_v1.md).
Keep the 145-digit duplicate for inventory checks only. Use the 20 development
families for design and the eight reserved families for a single retrospective
evaluation. All books have been seen.

**Feasibility limit.** Only four reserved families have two or more books
in the existing split. F21 and F22 have two each, F24 has 13 and F25 has six.
This is an upper bound of four family observations for step 1 before exclusions.
If adequate power requires more, skip the real-data test. Do not reassign
singletons or count pairs within F24 as independent replications.

Compare the first prediction below with [R2](round2.md), [R11](round11.md),
[R12](round12.md), [R29](round29.md), [R50](round50.md) and the
[order review](hellgate_fragment_order_20261214.md). Seven earlier order tests
lack full specifications. Record remaining uncertainty. The proposed change
in copy count is distinct from ranking a fixed inventory by calculator offset.
Stop that experiment if no substantive difference can be established.

Keep near-copies together. All books connect through some shared 12-digit
passages. Record dependencies at the **tested span** level, exclude cases
whose answer is exposed by development or discovery copies, and count each
copied event once. List excluded IDs, spans and reasons. Never count an NPC
quotation or a wiki mirror as a fresh witness to the same digits.

## 1. Test local duplication in other Hellgate families

The [Serpentine audit](serpentine_20261220.md) found `X YY ZZ X` in ID 55,
`X Y Z W` in ID 16 and four occurrences of `W` in ID 49. These examples and
their copied passages are for discovery only. Their outer blocks differ.
The question is whether **an adjacent second copy of a block recurs more
often than ordinary copying and editing predict**. This is a hypothesis
prompted by the examples. Neither example supplies a confirmed expansion
between identical flanks.

1. Within a family, take a reference occurrence `L B R`. Use unique left and
   right anchors `L` and `R` to locate a counterpart in another book. Predict
   `L B B R`. Select the reference, block and anchors without consulting the
   counterpart's interior or its length. Freeze widths, pairing, tie handling
   and overlap exclusions on development data. Direction is a scoring convention.
2. Score exact double copies over all eligible pairs, averaging rates equally
   across families. Publish unchanged singles, other counts and mismatches.
   No credit for a partial copy. Ambiguous anchors are ineligible under the
   frozen rule. This tests multiplicity, without filling masked digits.
3. Compare against ordinary copy-and-splice and matched insertions of unrelated
   blocks. Match lengths, reuse, edit rates, anchor opportunities and family
   structure. Include naturally occurring repeats. Plant adjacent duplications
   in separate synthetic families to measure detection power.

**Before evaluation**, fix a minimum effect and usable family count using
development simulations. Require at least 99 distinct matched null replicates
per comparison and repeat the entire selection in each. A positive needs a
family-level excess meeting the minimum effect against both baselines and
one-sided randomization `p ≤ 0.05` against each. Qualify that decision on fresh
controls first, detecting at least 24/30 planted sets and flagging at most
3/30 negatives per baseline. Report uncertainty and sensitivity to removing
one family. If sample size, matching or qualification fails, stop unscored.
A qualified miss means no demonstrated advantage at the tested sensitivity.
Even success identifies a copying pattern only. For a proposed fixed glossary,
ask whether doubling the block also predicts the repeated wording in an
independently attested passage. Without such a check, assign no words.

## 2. Trace copies and test alleged boundaries

Proceed independently of step 1. Build a table of exact shared intervals,
including offsets, possible joins and all equally good source passages.
For each proposed terminal unit, test whether **the same surrounding passage
continues beyond its apparent end** in another witness. Require a shared
context fixed before inspecting continuations. Compare full continuations
with conflicting ones and preserve unresolved cases.

Use `43485` inside `434856` as a known example only. On synthetic copies,
test whether the procedure identifies which endings were cut from a longer
passage. Include intact endings with coincidental matches, match reuse and
length, and apply the 24/30 detection and 3/30 false-positive limits above.
If qualification fails, publish the interval table alone. A longer witness
weakens an argument based solely on a book ending. It cannot assign a word
boundary. Record
alternative sources and require dated evidence for any historical direction.
Use the table to identify which later claims have independent support.

## 3. Check the Serpentine Tower separately

Omitting `88-04 F` gives 469. Removing all stopped projects gives 412.
Both outcomes and the eight papers are [already documented](serpentine_20261220.md).
Check the identities and shelf positions against a dated independent record
before using the layout as a clue. Do not search more subsets. Seek a
versioned source that specifies one numeric input, a game state and an
observable response. Record the prediction and a matched alternative before
checking independent footage or records under the same conditions. Without
a discriminating observation, close this lead after checking at most three
new public sources. A confirmed quest trigger establishes a game action.
It supplies a reading only if the interaction also identifies a meaning.

## 4. Decide meaning and origin by source

Keep two routes open throughout steps 1–3. Neither depends on a positive
copying result. Prioritize a decisive new primary record as soon as it appears.
Keep all three priority utterances outside the Hellgate design and fitting.
Transfer a rule only if it has a specific prediction for that source.

| Target | What would justify a test |
| --- | --- |
| [Avar Tar](avar_evidence_20261214.md) | An authenticated gloss or a controlled change in the 20-group poem. Preserve `4378`. Exclude the later “by herrera” variant. |
| Knightmare | An independent restriction that selects between readings of the 24 digits, with validation at that length |
| Chayenne | Evidence independent of the two passages shared with the books |
| Hellgate | A rule with a new falsifiable prediction. For the Reddit claims, obtain indexed digits and explicit cuts resolving the overlap in Books 7 and 11. |

**Reading.** Freeze one candidate rule, the entire target, one independent
prediction and a failure condition. Apply it unchanged. Report literal output,
alternatives and exact observed versus predicted results. For a method that
selects among readings, require at least 24/30 exact whole-passage recoveries
for each matched profile and at most 3/30 false readings on negatives. Repeat
selection on at least 99 matched randomizations. Treat these thresholds as minimum
checks of the method. They do not give the probability that a reading is true.
A confirmed individual gloss establishes only that local meaning. Another
language needs independent justification.

**Origin.** Check up to three previously unexamined public source paths in
this cycle for dated authoring records, versioned drafts or original generation
instructions. Compare their precise scope, omissions and outputs with the frozen
texts. Distinguish an authenticated account of production from a modern
reconstruction. Record inaccessible sources as missing. No external contact.

## 5. Close once

After each step save the inputs, exclusions, script and replay command if
applicable, results, competing interpretations and next decision. At the end,
issue a verdict for each target using the table above. Where possible, show
two incompatible readings that obey the same declared constraints and specify
the observation that would separate them. This demonstrates why those
constraints cannot determine a unique reading. If unresolved, name the
smallest artifact that would change the decision. Reopen only the affected
branch when that evidence or a genuinely new test becomes available.

Keep R1–R50, masked gaps, fixed-inventory ordering, `3478` and the matrices
closed under current evidence. The use of `3478` as a name does not establish
either BEHOLDER or BONELORD as a translation.
[Book #5 and Kharos](hellgate_moves_20261213.md)
await the published inputs and moves. No automatic R51 or additional coverage
search. **Next deliverable** is the novelty comparison and a frozen feasibility
protocol for step 1, before any reserved-family scoring.
