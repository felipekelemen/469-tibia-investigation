# Session continuity memory

## Current work — 2026-12-06

The user requested an English repository after supplying a draft for R50.
The English presentation migration preserves the corpus, scientific algorithms,
source quotations, actual search queries and encoding-test fixtures. Its own
record distinguishes presentation hashes from the original historical hashes;
the pre-migration commit remains the authoritative byte-for-byte original.
See [English migration](english_migration.md) for scope and validation.

R50 remains a draft, with [methodological review](round50_protocol_review.md).
No R50 corpus experiment, qualification result or translation has been produced.
The token-shuffle invariants and inconsistent acceptance rules must be resolved
before an executable protocol is frozen. The translation request did not supply
a new 469-to-English equivalence. Maintain English for new project prose.

## Previous scientific state — preserved below


Updated on 5 December 2026 after completing the bounded plan v5 cycle.
Read the [mission](mission_memory.md), [plan](mission_plan_v5.md) and
[decision by target](cycle_v5_decision.md). **The translation mission remains unresolved.**

## Current state and next decision

No validated translation and no demonstrated nontextual origin. Stages 1–3
were delivered; stage 4 was not activated; stage 5 closed the cycle as
inconclusive. Do not automatically open R50, another prefix variant or an
unlimited document search. Resume with a new external restriction, an executable
and untested structural prediction, or new capability demonstrated on controls.
Our own hypotheses remain authorized; an official gloss is not a prerequisite.

[Specific authorship questions](authorship_questions_v5.md) are ready; no
contact has been sent. Sending requires an explicit instruction. Completion
of this cycle does not prove that 469 has no meaning.

## Last scientific delivery: provenance and concordance

- Published base: `8011aa5` (information audit). Consult Git for the current HEAD.
- [Report](provenance_v5.md), `data/provenance_v5/progress.json` and source cards/logs.
- Three bounded gaps: the English interview from 2014; NPC inputs/responses;
  authorship context for Chayenne's 2009 response. Four queries, eight page
  openings, two clicks and five direct GETs; these are not independent sources.
- The R31 capture of Chayenne was reread and its hash verified: a question
  about the language followed by two fragments. No gloss or production method.
- Three current NPC pages returned 403; indexed/earlier material was labeled
  partial or community-sourced. No in-game test was performed.
- The 2014 announcement gives only the TibiaEvents homepage. CDX returned
  four monthly captures from 2014; the 22 December capture was recovered,
  without a mention of or link to the interview in the examined HTML. The
  English original was not recovered; its nonexistence was not established.
- Concordance: `python3 scripts/concordance_469.py 3478 --context 12`.
  Occurrences are within books/groups, without crossing boundaries. 3478
  occurs in 24 books; 4378 occurs in no book and is preserved in Avar;
  Chayenne's fragments occur in 11/9 books. Avar/Stonehome is an index
  attribution; book locations remain null.
- Utility checks are in `results/provenance_v5_checks.json`. This stage adds
  no cipher model and does not increase the scientific test-suite count.

## Delivered information audit

[Frozen report](information_audit_v5.md); `data/information_v5/progress.json`.

- Four original XLSX files were recovered from the fixed kimlage commit,
  with SHA and size verified. All 70 rows agree on the five examined fields;
  three DigitCodeMap_Auto sheets agree on 99 codes, labels and counts. The
  fourth workbook has no such sheet. A separate XML reader checked 3,148 cells.
- Originals are ignored under `data/private/information_v5/workbooks`;
  relevant sources and extractions are public. Consistency within the same
  community lineage does not authenticate segmentation or semantics.
- Raw-digit coverage by another book at k = 8/12/16/24:
  98.0%/95.9%/93.9%/91.1%. Different internal contexts on both sides:
  40/23/5/4 overlapping strings, not independent samples.
- Historical 56/14 split and k = 12 mask: 85 uncovered digits, including
  58 in three fragments of at least 12 digits. These are not all the distinct
  information in the corpus.
- Manual map of the main dependencies in R1–49; R44–49 use raw numbers.
  Descriptive measures and a prospective design were published; no new origin
  classifier was implemented or applied.
- 422 tests passed. The minimal offline public reproduction passed.
  Independent checks covered 280 coverage cases, 136 masks and 3,148 cells
  on the same infrastructure; this is not external review.

Replay: `make information-audit`. To check the original XLSX files, run
`python3 scripts/information_v5_workbooks.py --fetch` and
`python3 scripts/check_information_v5.py --workbooks`; the first may use the
network. Preserve frozen manifests and reports.

## R49 and earlier preserved decisions

[R49](round49.md): optional trailing space and a joint Chayenne/Knightmare fit,
with 45 prefix pairs × 28 space roles. The same limits and fixed CMU lexicon
were used. Each positive-control design yielded 7/10 exact joint recoveries,
but only 1/10 and 0/10 unique complete solutions. Individual fits to the real
data remain ambiguous. All 1,260 joint structures were excluded within the
family and lexicon; the negative result was checked. Avar was not tested in
this extension. 416 tests passed. The report preserves search limits, null
controls and costs; do not repeat this as a new result.

Incorporated reviews: stop variations with diminishing returns; do not confuse
the 58 digits from one mask with total information; distinguish determinant
−18 from singularity over the reals; preserve literal 4378 and treat 3478 as
a contextual name, without assuming an English equivalence or key.
[Assessment](external_review_assessment.md).

## Technical and publication details

Checkout: `/workspace/tibia-469-research`; public remote:
`https://github.com/felipekelemen/469-tibia-investigation.git`; branch: main.
`make round49` runs the audit; `make round49-full` repeats the searches;
`python3 scripts/check_round49_publication.py` checks the historical publication.

HTML captures and complete tool responses are ignored under `data/private/`.
Publish only relevant metadata, excerpts and analysis artifacts. Keep the
README short; history is preserved in README_history_through_R48.md and reports.
