# Hellgate assembly v1: grouped masked-gap experiment

**The frozen rule did not pass its predictive-support gate, and the message
qualification failed. Stop this approach without tuning the reserved set.**
The model recovered many missing digits, but a second-order digit baseline did
better on the prespecified family-macro metric. It also failed to distinguish
matched source assemblies with a planted signal from those without the ordered
signal. This is inconclusive about a message in Hellgate, not evidence that none
exists.

This is **held-out evaluation of the new assembly rule**, not blind rediscovery
of the calculator source. The source strings and corpus had already been studied.
Only this new bounded experiment and its verification were run; R1–R50 were not
rerun. Avar Tar, Knightmare and Chayenne records were not loaded or used for
fitting, scoring or selecting the model.

## Freeze and data

Base: `fc76070`. Local pre-score freeze: **`29adab9`**, on branch
`assembly-heldout-20261212`. No push or external contact was made.
The [English protocol](hellgate_assembly_v1_protocol.md),
[machine-readable protocol](../data/hellgate_assembly_v1/protocol.json),
[hash seal](../data/hellgate_assembly_v1/frozen.json) and
[group split](../data/hellgate_assembly_v1/split.json) fix the rule, split, masks,
metrics, controls and gates before training/scoring. This was a local freeze,
not public preregistration.

The analysis uses exactly **70 distinct texts and 11,263 digits**. The audited
four rounded strings remain unchanged: A has its fractional leading zero plus
33 significant digits; B–D have 33 significant digits each. The duplicate
145-digit book is excluded from all training and evaluation.

## Complete source-fragment map

The [compressed map](../results/hellgate_assembly_v1/fragment_map.json.gz) records
**189,387 exact matches**, including lengths 1–3, every compatible source/offset,
and overlapping matches. Each row is `[book_start, source, source_start, length]`,
with zero-based, half-open coordinates. The [summary](../results/hellgate_assembly_v1/fragment_summary.json)
gives uncovered spans and ambiguous assignments for each book.

| Minimum matching length | Covered digits | Coverage |
| --- | ---: | ---: |
| 1 | 11,263 | 100% |
| 4 | 7,311 | 64.91% |
| 6 | 4,025 | 35.74% |
| 8 | 1,958 | 17.38% |

Every book has both multiple minimum-piece source representations and ambiguous
cut positions under that descriptive objective. No such representation was
chosen for predicting digits or obtaining words. For example, the 63-digit book
beginning `0174648349` (local ID 20) has eight minimum-piece parses, each with
11 pieces. Its possible boundaries are
`3,4,15,20,22,25,40,42,46,48,49,54`; only
`15,20,22,25,40,42,46,54` occur in every optimal parse. This illustrates ambiguity,
not a recovered historical cutting instruction.

The unique 145-digit text (ID 61) contributes 108 covered digits at threshold 4.
Adding it once more gives **7,419 / 11,408**, reproducing the requested shelf-count
check. [Separate check](../results/hellgate_assembly_v1/duplicate_check.json).
It changes neither the fitting population nor the scores. **The 84% claim remains
unverified.** Coverage at short lengths is not evidence of language.

## Families, masks and leakage controls

Exact containment, <=20% normalized edit distance, and substantial pairwise
12-digit copy coverage define a near-copy graph; its connected components remain
together. The frozen hash split yields:

| Partition | Families | Books | Digits |
| --- | ---: | ---: | ---: |
| Development | 20 | 43 | 6,811 |
| Reserved | 8 | 27 | 4,452 |

This is an operational near-copy definition, not proof that remote ancestry or
all dependence has been eliminated. Shared smaller motifs remain possible.

The hash schedule selected 324 one- or two-digit masks using only IDs, lengths
and positions. The target was redacted **before** deriving the local window,
visible-flank category or development-copy veto. The full unmasked fragment map
is never read by the model. Prediction receives only an eight-digit visible
flank on either side, separated by the mask; other cases do not update it.

The veto removed **164 cases** whose two visible six-digit flanks already frame
some same-length gap in development data, irrespective of the actual hidden
digits. This includes a family with no eligible primary case. Remaining:

- **148 primary cases in seven reserved families:** 19 join-like, 129 gap-like.
- **12 interior cases**, reported separately rather than used to rescue the gate.

These categories come from visible flanks, not authenticated historical joins.
Truths are separate in [gold.json](../results/hellgate_assembly_v1/gold.json);
[masked inputs](../results/hellgate_assembly_v1/masked_inputs.json) contain no
target digits. The mechanical checker substituted every possible hidden digit
combination in each case: **17,820 checks** left inputs, categories and vetoes
unchanged. Splitting/grouping used complete texts to prevent copy leakage;
model fitting did not use reserved texts.

## The one fitted rule

The model has 133 fixed source-position states. It continues along a source,
splices to a uniformly chosen offset of another source through a learned 4×4
source-transition matrix, or emits through a uniform substitution channel.
Six fixed EM iterations fit only development books, each weighted by the inverse
of its family size. There was no hyperparameter or vocabulary search.

Fitted splice probability q is **0.3380021** and substitution-channel probability
epsilon is **0.0066542**. Parameters and all six training iterations are in
[heldout_scores.json](../results/hellgate_assembly_v1/heldout_scores.json).
Predictions marginalize source paths and retain probabilities for all 10 or 100
possible gap strings, including ambiguous and incorrect outputs.

## Reserved-family scores

All figures below are **family-macro averages**, as frozen. Higher log probability
is better. "Confident exact" requires a unique MAP with posterior at least .80;
confidence is conditional on the model, not an authenticated meaning.

| Model | Exact gap recovery | Log probability, nats/hidden digit | Confident exact recovery |
| --- | ---: | ---: | ---: |
| Fitted copy-and-splice | **66.18%** | −0.9099 | 37.21% |
| Development IID digits | 7.69% | −2.2612 | 0.00% |
| Development second-order Markov bridge | **69.33%** | **−0.8703** | **42.47%** |
| Copy/splice with uniform source-transition matrix | 61.73% | −0.9553 | 34.74% |

The minimum sample and 50% recovery requirements pass. The required .10 accuracy
and .10 nat/hidden-digit improvements over **both** IID and Markov do not.
Therefore the structural-support gate **fails**.

Pooled primary counts are 95/148 correct for copy/splice and 91/148 for Markov;
this reverses their ranking because it weights larger families more heavily.
Those counts do not replace the frozen family-macro metric. Repeated masks are
not 148 independent semantic observations.

## Concrete successes, failures and ambiguity

Examples are the first IDs in fixed sorted order for each category; no word
interpretation or favourable-example search was used. Positions are zero-based.

| Case | Masked local window | Prediction | Actual gap | Result |
| --- | --- | --- | --- | --- |
| `12:24:2` | `85764364??24353452` | `67`, p=.9679 | `67` | Confident success |
| `12:16:1` | `78572611?57643646` | `4`, p=.8148 | `8` | Confident failure |
| `12:104:1` | `64856114?19199118` | `5`, p=.6696 | `5` | Correct MAP, explicitly ambiguous |
| `12:97:2` | `67051216??56114519` | `59`, p=.1999 | `48` | Ambiguous failure |
| `12:106:2` | `85611451??99118003` | None | See separate truth record | Excluded by development-copy veto |

Across all 160 eligible primary/interior cases there are 103 ambiguous outputs
and three confidently wrong outputs. These are digit reconstructions, not
translations. [Full predictions](../results/hellgate_assembly_v1/heldout_predictions.json.gz)
and [example-selection summary](../results/hellgate_assembly_v1/report_summary.json).

## Matched controls and planted signal

Thirty paired control corpora use the same book lengths and family blueprint,
development-fitted q/epsilon, and paired root fragments with exactly the same
identities, lengths and edit events. The positive orders source choices according
to two-bit ASCII symbols of a prespecified English message. The paired null
shuffles those same edited fragments. Descendants take the same crop coordinates.

Every planted root passes the oracle check against the intended bitstream. That
check verifies construction only: the model receives no generator boundaries,
source labels or text. Actual signal recovery scores its source-state posterior
at masked root fragment starts, using generator truth only in the scorer.
Overlapping source pieces, unknown cuts, truncation and edits can make the latent
bitstream non-identifiable from digits alone. The oracle does not establish a
lossless message channel. Qualification failure therefore cannot isolate an
algorithm limitation from insufficient information in this planted encoding.

| Mean family-macro exact recovery across 30 replicates | Planted message | Source-only shuffled assembly |
| --- | ---: | ---: |
| Copy-and-splice | 47.43% | 47.81% |
| IID | 8.53% | 8.14% |
| Second-order Markov | 34.71% | 35.10% |
| Uniform-source ablation | 45.80% | 46.68% |

Planted source-symbol recovery is **707/1,588** evaluated symbols; the mean
replicate accuracy is **44.69%**, ranging from 27.45% to 58.70%, below the .80
floor. The mean positive-minus-null gain in the learned-P advantage over uniform
P is **0.50 percentage points**, ranging from −5.30 to +5.67 points, below the
required ten-point improvement in every replicate. **0/30 pairs pass**, whereas
24/30 were required. The method has not demonstrated the required discrimination
or planted-signal recovery. It is not a general English decoder.

The controls are only partially matched to Hellgate. Their mean root-fragment
length is 2.7565 digits (median 2), drawn from the fitted geometric rule with
endpoint truncation. The paired root changed-digit rate is 788/133,080 = 0.5921%,
close to the fitted channel's expected changed-digit rate of 0.5989%. True Tibia
fragment lengths and edits are not known; these are model-based proxies.

**The substantial mismatch is reuse:** 95.90% of real digit positions are in
shared inter-book 12-digit runs, versus about 77.25% in positive controls and
77.24% in null controls. The simple within-family crop generator misses broader
cross-family reuse. Paired controls are closely matched to each other, but are
not validated replicas of Hellgate's full assembly process. This further limits
origin inference. We did not repair this mismatch by retuning after looking at
reserved results.

## Separate conclusions

**Digit source:** the complete map and duplicate check are consistent with the
audited four rounded values. This experiment does not revise the previous source
finding or uniquely authenticate an operating-system version.

**Assembly:** the specified rule makes useful local digit predictions, but its
incremental predictive-support claim fails against the frozen Markov baseline.
It does not establish a unique cutting rule or original editing history.

**Possible message:** inconclusive. The method failed qualification on a known
planted signal and its synthetic reuse was imperfectly matched. A negative result
on Hellgate therefore cannot be interpreted as absence of text. No English
translation, quest instruction or hidden-message exclusion is reported.

This bounded experiment is closed. There is no tuned extension or automatic
transfer to other utterances. Any later transfer would require an unchanged
rule and explicit treatment of Chayenne's copied fragments.

## Reproduction and verification

Python 3.11+ and the repository's NumPy dependency suffice. No network, private
files, external corpus or previous-round execution is required.

```sh
# New tests only; seven tests.
python3 -m unittest discover -s tests -p 'test_hellgate_assembly_v1.py' -v

# Recompute the entire experiment in a clean public-only snapshot, including map.
python3 scripts/replay_hellgate_assembly_v1.py

# Independent enumeration, probability, family-score and hidden-digit checks.
python3 scripts/check_hellgate_assembly_v1.py

# Rebuild the descriptive tables and deterministically selected examples.
python3 scripts/summarize_hellgate_assembly_v1.py
```

The initial commands were `prepare`, then `freeze`, then a local commit, then
`python3 -u scripts/hellgate_assembly_v1.py run`. The completed `run` refuses to
overwrite its decision. Use clean replay rather than deleting original results.

[Mechanical checks](../results/hellgate_assembly_v1/mechanical_checks.json)
independently enumerate all 189,387 matches, check 640 probability vectors and
recompute family metrics. New tests include exhaustive hidden-path checks of
the predictor, mask poisoning, complete-map enumeration, and near-copy grouping.
The full clean replay reproduced all **40 generated artifacts byte for byte**;
its experiment run took about 229 seconds. The checks and logs are recorded in
[replay_checks.json](../results/hellgate_assembly_v1/replay_checks.json).
The [decision](../results/hellgate_assembly_v1/decision.json) preserves both failed
gates. All artifacts remain local on the experiment branch; nothing was pushed.
