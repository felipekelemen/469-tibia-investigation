# Round 50 draft review — tokenization before translation

Status: protocol review only, 5 December 2026. No R50 corpus experiment,
qualification benchmark or translation has been run. The repository language
migration is separate from the scientific round.

The user proposed comparing fixed widths 2–6, the imported segmentation,
greedy dictionary parsing, frequency-guided dynamic programming and boundaries
inferred from repeated motifs. The proposed measurements are rank–frequency
fit, cross-book reuse, positional entropy, copy-adjusted distinct counts and
leave-one-book-out bigram surprise. The proposed controls are shuffled digits,
shuffled tokens and length-matched IID digits.

This is a useful candidate comparison, but the submitted acceptance rule must
be revised before execution. The issues below are mathematical or methodological;
they are not negative empirical results about 469.

## Corrections required before freezing a protocol

1. **Token-shuffle invariants.** Shuffling tokens within each book preserves
   every token count and the set of books containing each type. Therefore
   rank–frequency curves, their fitted slopes/R² and counts of types appearing
   in at least 2, 5 or 10 books are exactly unchanged. No segmentation can beat
   this control by 2× in R² or 3× in cross-book reuse. These comparisons should
   be invariance checks, not acceptance requirements. Pooling tokens across
   books would be a different control and must be named separately.
2. **Conflicting pass rules.** “At least two of five metrics” and the later
   conjunction of three specified thresholds are different decision rules.
   Choose one before observing outcomes. A twofold R² requirement is also
   impossible whenever the control's R² exceeds 0.5; ranking empirical counts
   can itself give shuffled data a strong fitted decay.
3. **Historical premise.** Tokenization has been tested before: R7 evaluated
   exact boundary/zero parsers, R16 tested parsing with a supplied dictionary,
   R17 evaluated fixed-width, BPE and unigram segmentation with hidden
   vocabularies, and R18 examined ambiguity. R44–49 also do not depend on the
   imported 5,729-code representation. The novelty must be the specific new
   comparison and prediction, not the claim that segmentation was never tested.
4. **Define each algorithm fully.** Specify offsets, tails, the leading-zero
   rule, unknown tokens, allowed lengths, DP objective/penalty/tie-breaking and
   the meaning of “same offset.” Distinguish the 99 numerical codes from their
   14 imported labels. Merging leading zeros is not the same operation as
   recovering omitted zeros. Keep an exact span/roundtrip record.
5. **Refit on controls.** Data-dependent dictionaries and boundaries must be
   learned anew on each control. A leave-one-book-out score must not learn a
   target-specific boundary dictionary using that held-out book. Reusing
   motifs from related books remains a source of dependence.
6. **Copying is a confounder.** IID/shuffle controls erase the main structure
   in these books. Include numerical material assembled from copied modules,
   with an explicitly matched assembly scheme for textual controls. Compute
   copy-adjusted predictive scores and report how many transitions remain.
7. **Distributional structure is not semantic identification.** Positional
   entropy need not be lower at the edges of natural text, and rank–frequency
   fit is not evidence of words. Different token counts, alphabets and smoothing
   change bigram surprise; compare like with like and account for candidate
   selection. A statistically favorable segmentation need not recover the
   true units or support a unique plaintext.
8. **Test the diagnostic on known data first.** Apply the frozen rule to known
   text at comparable sizes, including favorable encodings with known
   boundaries, and to copied numerical controls. If it rejects those textual
   positives, failure on 469 does not locate the bottleneck in tokenization
   or establish nontextual origin. Randomized encryption provides a further
   general limit on any distribution-only origin test.

## Bounded next action

Preserve the submitted proposal as the motivation, then freeze one executable
revision with explicit algorithms, applicable controls, sample sizes, margins,
selection accounting and qualification criteria. Run a necessary-condition
check on known text before investing in the full corpus comparison. Preserve
failed qualification rather than lowering thresholds after seeing the results.

If the diagnostic qualifies, the corpus comparison can identify a segmentation
worth further testing. Do not automatically open R51 merely because one of many
segmentations produces a favorable distributional score. A translation round
still needs a fixed candidate, adequate positive controls and a discriminating
prediction. Failure of this finite battery would exclude only its declared
segmentations and diagnostic, not all possible tokenizations or all plaintexts.

References: [R7](round7.md), [R16](round16.md), [R17](round17.md),
[R18](round18.md), [information audit](information_audit_v5.md),
[plan v5](mission_plan_v5.md). The mission remains a local, reproducible,
high-confidence translation; this review does not assign English to 469 tokens.
