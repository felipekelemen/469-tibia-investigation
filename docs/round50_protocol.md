# R50 executable protocol — tokenization diagnostics

Frozen before execution on 7 December 2026. The user explicitly requested R50.
This implements the five proposed families, with the mathematical corrections
in the [draft review](round50_protocol_review.md). It does not search for English
words or assign meanings to codes. All real data were previously exposed.

## Question and bounded decisions

Does any declared segmentation exhibit sequential structure beyond the declared
controls, and does the diagnostic distinguish known text from numerical copying
at this sample size? These are different questions. A favorable distribution
does not authenticate tokenization or textual origin.

The draft's 2× rank-fit and 3× cross-book-reuse requirements against token
shuffling are impossible: both quantities are invariant. They are checked as
invariants, not used as a gate. Reuse counts also need not increase for known
text: a small alphabet can have fewer shared types than random digits. There
is no universal expectation of low positional entropy at text edges.

First run an **oracle-boundary necessary-condition benchmark**. Each of 30
constructions has ordinary English encoded into distinct decimal pairs, copied
English, numerical modules with the same assembly schedule, IID symbols, and
English encrypted with an independently randomized decimal one-time pad.
The pair key is unknown to the statistic but width 2 is supplied. The diagnostic
passes a construction when at least 100 copy-uncovered transitions remain and
the LOBO bigram model improves on its unigram baseline by at least 0.1 nat/token.
Require at least 24/30 passes in **each** of the two textual pair profiles and
at most 3/30 passes in **each** numerical profile. Report uncertainty and counts
by profile; the OTP counterexample limits scope, not an additional tuning target.
Even passing this necessary condition would not qualify unknown-boundary recovery.

Then run the complete, fixed **descriptive** corpus comparison regardless of
benchmark outcome. If qualification fails, do not classify the books or select
a segmentation for translation. If it passes, favorable candidates remain leads
requiring a separate end-to-end benchmark and independent restriction; R51 does
not open automatically. There is no post-result revision in this round. Failure
does not prove nontextual origin or exclude all segmentations.

## Inputs and families

Use the 70 normalized books, 11,263 digits, 5,729 imported codes and 99-code
label map. No digit is dropped. Each token records its raw span and surface.

1. **Fixed widths 2–6**, offset zero, independently reset per book. Keep partial
   tails under a distinct `T:` label. Test literal labels and decimal-integer
   labels separately. Integer labeling removes leading zeros only from the
   label, never the raw surface; this is not omitted-zero reconstruction.
2. **Imported segmentation**, separately as 99 numerical codes and 14 mapped
   labels. Preserve the supplied pattern of 1/2-digit spans and reinsert a zero
   in each 1-digit code label. Apply the same span template to digit controls;
   unseen `39` receives an explicit unknown label. This template is external
   supplied information, not discovered boundaries. Labels are not English.
3. **Greedy longest match**, the fixed 99-code list, 2 digits if present,
   otherwise a separately tagged literal digit. No invented zero omission.
4. **Frequency DP**, candidates of length 2–6 present in at least two training
   books, plus literal digits. Maximize the sum of `(length−1) log(book_count)
   − log(10)` for reused tokens; a literal costs `−log(10)`. Shorter first on
   score ties within 1e-12. No fitted hyperparameter grid or English dictionary.
5. **Repetition boundaries**, 6-digit motifs found in at least two training
   books at the same absolute offset. Cut at their starts/ends, plus book
   endpoints. Keep all gaps, of any length. This is one explicit operational
   interpretation of the otherwise unspecified draft family.

There are 15 declared representations. Their membership does not change during
the round. Fit learned dictionaries on the entire corpus only for descriptive
counts. For every predictive held-out book, refit on the other 69 and resegment
both training and target books with that dictionary. Previously seen data do
not become semantically blind through LOBO.

## Measurements

- Rank-frequency log–log slope/intercept/R², geometric-rank comparison and
  uniform log-count error. Constant counts have undefined R², not a perfect fit.
- Token types appearing in at least 2, 5 and 10 books.
- Token entropy in ten relative-position bins, divided by log(global types).
  Bin sample sizes are reported. No directional edge-effect assumption.
- Mask **every** digit covered by a 12-digit run in another book, including
  overlapping runs. Report actual uncovered digits, token occurrences/types
  and eligible consecutive transitions. Do not substitute the old 56/14 mask's
  58 digits for this different count. Shorter/transformed copies can remain.
- LOBO bigram and unigram surprise and their difference, in nats/token, both
  overall and outside the copy mask. A transition is eligible only if both
  token spans are entirely unmasked. No cross-book transitions. Unigram
  add-0.5 smoothing includes an unknown bucket; bigrams use unigram backoff
  with strength 10. Zero eligible transitions means unavailable, not zero loss.

Alphabet changes and unknown buckets make absolute surprise across different
segmentations incomparable as compression lengths. Compare each representation
with its own controls. Report token counts and missing coverage. These models
contain no English vocabulary, trained language model or semantic scoring.

## Controls and qualification construction

For each representation, compute all measurements on **99** replicates of each:
per-book digit shuffling, IID digits from the global empirical digit distribution,
within-book token shuffling, and copied numerical modules. Refit learned
dictionaries on digit-level controls, including every LOBO fold. Token shuffling
is explicitly a conditional order intervention **after** segmentation: shuffle
each fold's token surfaces/labels, keeping its dictionary fixed. Recompute raw
copy masks after shuffling. Descriptive and fold-specific tokenizations need
not coincide for learned segmenters. Check the invariant metrics exactly.

Copied numerical controls use 32 independently sampled 48-digit modules. At
each module draw, use a pool module with probability .95, otherwise fresh IID
digits; truncate only at the book's exact length. This is a specified null,
not an authenticated human-typing or Tibia-generation model, nor an exact match
to every copying statistic. Report its resulting coverage.

The qualification benchmark uses the existing attributed *Silas Marner* and
*North and South* references, alternating authors. Strip Gutenberg framing and
retain A–Z. Window starts are `20000 + floor(replicate/2) × needed_letters`;
windows within each source in this benchmark do not overlap. They are not
claimed disjoint from every historical experiment. Draw 26 distinct 2-digit
codes; preserve each real book's digit length, allowing one final partial pair.
Copied profiles share the same draws from 32 modules of 24 letters, with .95
copy probability. Numerical modules/fresh material use IID letters drawn from
the window's empirical distribution and the same numeric key; no ordered base
message is selected for them. Natural fresh material is a 24-letter contiguous
window. The .95 copying rate is a declared stress test motivated by the prior
reuse audit, not a fitted reconstruction of the original books. Thirty keys/
windows do not mean thirty independent authors.

Seed: 5046906, with SHA-256-derived substreams. Report all control values,
medians, exceedance counts and plus-one empirical tails. These are **descriptive
diagnostics**, not familywise p-values after searching 15 representations or
the project's prior rounds. No candidate passes solely on a small tail or an
English-looking rank curve. Qualification never uses the real outcomes.

## Execution and preservation

Freeze source, protocol, implementation and test hashes before qualification.
Unit tests may use toy data before freezing. Run qualification before corpus
jobs; resume only verified frozen jobs after interruption. Use at most four
worker processes. Preserve errors and corrections explicitly; no silent
post-outcome retuning. Reproduce qualification and the full corpus comparison
from a minimal public copy with no cached jobs, original clones or network.

Deliver `results/round50_qualification.json`, `results/round50.json`,
`results/round50_checks.json`, tests, hashes, the round report and updated
continuity. Source texts remain attributed and unchanged. No author contact.
