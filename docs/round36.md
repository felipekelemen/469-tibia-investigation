# Round 36 — How much is a certified partial translation worth?

28/11/2026. Base: `e53567dabd990e8a8fef919b130867b632620a0a`. **No new translation.** This is a finite extension after the end of the cycle v3, to answer a distinct question: would a single English word attested identify the rest of Knightmare's speech in the R33 model? We did not repeat the search M1 nor did we retrospectively change the R35 criteria.

## Hypothesis and execution

Preserved input: `3478 67 90871 97664 3466 0 345!`. Conditional model: each digit observed emits a fixed sequence from one to three letters; each numerical group corresponds to a word of the frozen lexicon CMU from R23, with the hypothetical addition BONELORD already declared. Homophony is allowed. The digit 2 does not appear and remains unknown. There is no English score, adjustment by the lore or inference of authorial intent.

[protocol](../data/round36_protocol.json) was fixed before calculations. R33 counted keys; this round partitioned **all 153.174.074 keys** according to the word issued in each position. On each partition we counted the keys and checked separately whether the entire message was unique. Two different keys can produce the same seven words; we did not confuse the criteria.

The algorithm contracts lexical relationships and combines the branches of the 5 digits and (0,1) by counting products. For each hypothetical meaning, it preserves a literal key and, when there is variation of the message, another key that proves this variation. You do not need to list the 153 million complete keys.

## What a known word would solve

| Group revealed | Possible words in the model | Lower number of keys left | Larger number | Meanings that leave a single message |
| --- | ---: | ---: | ---: | ---: |
| `3478` | 5.507 | 3 | 1.333.521 | 0 |
| `67` | 132 | 22 | 27.311.502 | 0 |
| `90871` | 39.337 | 6 | 41.047 | 0 |
| `97664` | 1.432 | 3 | 2.325.482 | 0 |
| `3466` | 893 | 3 | 3.362.502 | 0 |
| `0` | 1.084 | 12 | 18.588.412 | 0 |
| `345` | 23.766 | 1 | 31.838 | 131 |

The extremes consider only words with at least one compatible key. A translation authenticated outside the corresponding set **would contradict this model, lexicon and frame**; it would not be allowed to change the key by hand.

**Exact conclusion:** reveal only one of the first six groups never determines all speech in this space. There are witnesses to two different messages for each of these possibilities. The last group, `345`, identifies the key and speech in 131 of its 23.766 lexical possibilities. In the others there is ambiguity. Therefore, a authentic word can help a lot, but there is no guarantee that any single word can solve the message — nor that this is the real model.

There are two different criteria for prioritizing a question to the author:

- **Less uncertainty in the worst case:** `345` first (until 31.838 keys), `90871` later (until 41.047). This is conditional on the response being in the model.
- **Under artificial uniform weights on keys:** `90871` has higher average information, 14,543 bits and 8.541,54 keys remaining on average; `345` has 13,725 bits and 13.972,53. Weights are not probabilities about the desired message. Different keys can represent the same text and receive repeated weight.

None of these criteria allows you to choose the most convenient word as if it were the answer. The practical priority remains to obtain the full text and the mechanism, if any, from authenticated source.

## 131 conditional solutions are not translations discovered

The 131 words of `345` that leave single key are grouped into 12 distinct six-word prefixes. All were inspected literally, without repairing spelling, changing names or filling gaps. We did not find a complete coherent English phrase that could be promoted to the game's candidate. This evaluation is human/internal, not a classifier or automatic proof of absence of English across the space.

Strictly conditional example: If `345` were `ACHE`, the model would return `ACHMED OM STEEDMAN SMOOCH ACHOO TE ACHE`. We have no evidence that `345` means `ACHE`, and the output is not a plausible translation. Uniqueness obtained after introducing a hypothesis of meaning does not authenticate this hypothesis.

12 prefixes and all conditional words are in [unique_frames.json](../results/round36/unique_frames.json). No new semantic candidate has been registered. The two `3478→BEHOLDER/BONELORD` cribs continue to count zero in the frozen family, checked by the independent counter. This does not refute contextual name, entire word code or other cipher.

## Controls and arithmetic validation

The code was compared with direct enumeration of **913.050 whole keys** in 60 small cases: unary and binary alphabets, variable emissions, lexicon with planted solution and lexicon sampled. Word counts and message uniqueness coincided in all. This verifies the exact algorithm; it is not qualified to recover natural English or 469. translation

The first five shuffles within groups already fixed in R33 were also recalculated. They preserve the lengths and digits per group. The six totals, including Knightmare, agree with R33. **All five controls also feature conditional words that produce a single message**: respectively 1.519, 868, 93, 95 and 507 cells group/word, against 131 in Knightmare. These cells are not independent samples, and there is no significance test. The controls were previously exposed; the uniform controls of R33 were not re-executed by the specific engine of this topology.

The result shows why a unique lexical key, under a chosen word, is not intentional text proof: it also occurs in scrambled controls. It does not say that the controls do not admit any possible interpretation.

267.017 key witnesses were checked in the six censuses, including 144.171 in Knightmare. Each one literally reconstructs all the words in the lexicon and maintains the anchor; the pairs differ in the complete message. Finally, 22 conditional counts were remade with the original R33 counter, without changes, including extremes/first word per group and the two names. All finished and agreed. The choice of these checks was pre-declared.

Artifacts: [abstract](../results/round36/summary.json), [independent checks](../results/round36/independent_checks.json), [audit](../results/round36_audit.json). Complete histograms and witnesses are in JSON compressed in `results/round36/*.json.gz`; gzip is only storage and does not participate in the experiment.

## Reproduction and decision

```sh
make round36       # integrity, fixtures, counts and witnesses
make round36-full  # repeats the 60 cases, six censuses and 22 independent counts
make test
```

The original execution took 133,27 seconds of wall, including qualification and verifications. The six censuses consumed 14,946 CPU seconds; the 22 checks, 102,694. Compilation and Python evaluation are not included in these two subtotals. The clean public copy reproduction and the full suite have separate registration in [round36_clean_replay.json](../results/round36_clean_replay.json).  There was no third-party review or contact with authors.

In the clean copy, the three procedures passed, including **333 tests**; all the 60 cases, six censuses and 22 conditional counts were reproduced. No snapshot file was changed. The copied R35 playback shell initially issued the 35 round number in the report metadata; only this field was fixed to 36, along with the shell constant. Calculations and logs remained intact. The previous/posterior hashes and reconstruction of the previous version are in the [editorial correction](../data/round36_replay_metadata_correction.json).

H130: **the sufficiency of a single word depends on the position and its meaning**, with the exact limits of the table. H131: **Conditional lexical unitity does not validate meaning**, as the controls show. The result of the mission continues I. Avar Tar and Chayenne have not received new translations or new adjustments in this round; the semantic matching gap remains. The decisions on matrices, 3478 and chronology were not expanded without a new source.

This finite question is closed. [evidence script](evidence_request_round36.md) turns the result into specific questions for an authorized source. We do not propose another arbitrary increase in search or dictionary.
