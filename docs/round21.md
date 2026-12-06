# Round 21 — periodic key and previous digit dependency

**No verifiable English translation was found.** Avar Tar and Knightmare did not admit key in the examined settings. In Chayenne, part of the search reached the default limit and remains inconclusive. The results are conditioned to the vocabulary, codes and borders described below.

## Algorithm tested

We convert letters into compact decimal numbers by three conventions: A=0, A=1 and tiny ASCII. An unknown periodic key, length 1–8, changes digits. Optionally, the previous encrypted digit also participates in the issue:

```
c[i] = (d[i] + key[i mod period] + feedback * c[i-1]) mod 10
```

`feedback` is zero or one; the initial previous state is zero. We test the restart of the key/state by word and continuity by message. Spaces and emoticons do not consume positions. The same mechanism and the same key should explain all the groups used in the adjustment. This is a specific dependence on position and state, without stating that it represents the mathematics of lore.

They are **96 nominal settings**: three codecs × eight periods × two modes of restart × two feedback options. Shorter period keys can reappear in larger period models; model/key pairs are not independent evidence. The `3478` decimal key is included in the search for period four. We do not attribute English meaning to this number or use BEHOLDER/BONELORD as plaintext.

The vocabulary remains the frozen set of **7.713 words** from Burnett/Wodehouse. We do not add words after consulting the results. The other four conventions of the 20 round have fixed width of two or three digits; the lengths of at least one group of each target prevent their use under the tested borders. The modular sum does not change that length. This is an arithmetic restriction of these codes, not an exclusion of all representations by letters.

## Validation of mechanism

We generate new 108 fixtures, distributed among the three codecs, 2/4/8, periods the two restarts and the two feedback options. Solver receives seven encrypted words and searches between **all 96 models** without receiving the generator model. The following seven words are held-out, with phase continuity and properly preserved state.

All 108 settings and their key expansions ended; the real key was kept in all. Of the 756 held-out words, 692 belonged to the vocabulary. The strict consensus recovered **678/692 (97,98%)**, without wrong single prediction. A prediction is only unique when all surviving keys agree; a key that does not find a word in the dictionary blocks the statement of consensus.

The texts come from Baum and Barrie, already used in the project. The windows may overlap; they are two sources, not 108 authors or independent semantic observations. The adjustment words were conditioned to the vocabulary, while the held-out ones were not filtered. This benchmark qualifies a restricted lexical recovery, not a universal English detector.

There is also 12 fixtures of parsing without internal spaces, one per codec/restart/ feedback with period four. In them, only the generator model is provided and the goal is to preserve the true key. The 12 searches finished and kept the true key. We did not confuse this mechanical test with the search among all the models of the previous benchmark.

## The three priority texts

| Real adjustment | Complete Settings | Limited Settings | Keys found |
| --- | ---: | ---: | ---: |
| First ten groups of Avar Tar | 96 | 0 | 0 |
| Seven groups of Knightmare | 96 | 0 | 0 |
| Twenty groups of Avar Tar, diagnosis | 96 | 0 | 0 |
| Two parts of Chayenne, hidden inner spaces | 84 | 12 | 0 |

The 12 limited cases are the codecs A=0/A=1, periods 6/7/8, continuous mode, with and without feedback. The models with word restart are over. The limit is 20.000 states and 2.000 partial keys per model. Do not find key in the 12 limited cases of Chayenne **do not refute them**. The complete searches only exclude the exact fit in the lexicon and the specified mechanism.

Avar Tar's prefix should discover the key to his second half. Knightmare's key should be applied to the poem, Chayenne's interview and the numerical poll, without adjustment. As no key was found, these transfers did not produce predictions and do not constitute independent negative validations. The adjustment of the entire poem is diagnostic, not held-out test.

Chayenne was examined directly, inferring internal spaces. Resumption by word, when chosen, occurs in the inferred cuts; the continuous mode maintains anterior phase and digit between the two parts. The border indicated by the emoticons is assumed as word separation. The fragments remain reused in the books and do not represent semantically independent content of them.

## Controls and Limits

114 negative sets were executed, each searched in the 96 models. For Avar Tar and Knightmare, there are 19 global shuffles with length replacement and 19 shuffles of each distinct group, preserving its repetitions. For Chayenne, there are 19 shuffles within the parts and 19 pairs taken from the discovery books, with lengths 36 and 13.

The 76 controls of Avar Tar/Knightmare ended in all models, without keys. In the 38 controls of Chayenne were not found key, but each one also has 12 limited searches: 456 inconclusive searches in all. Therefore the absence of keys in these controls is not a proof of complete rejection. The final counts remain in `data/round21_summary.json`. Any limited search remains inconclusive; we do not calculate significance from it or empty sets. Finding isolated words in a control also does not demonstrate grammar.

No new transcription or authenticated number/English pair entered this round. We use the canonical inventory and the sources already assigned. Text out of vocabulary — including the game's own names — remains an important limitation. Results do not exclude syllables, words, morphemes, other states, other languages or other ways of serializing numbers.

## Reproduction

```
make test
make round21
```

**213 automated tests** have passed. Reference implementation and its manifesto remain preserved. An equivalent implementation of the segmentation avoids deciphering the same numerical prefix for each edge of dynamic programming; another batch filter, with NumPy, incompatible key assignments. The order of the candidates remains equal to the reference. The tests compare counts, outputs and ambiguities between the two versions in all 96 configurations, including disturbed data and status continuation. The hypotheses, search order and limits are the same. Replay uses this faster version.

The protocol was registered locally before the results; there was no prospective public record.The two initial lots of reference/partial optimization were interrupted before producing the final JSON; the log records the effective point.The optimization manifest contains an explicit correction of its initial description of this point.The optimized batch restarts the entire experiment; its counts are not added to previous attempts.

The audit also separates partial keys from their completions: with unknown word cuts, two partial keys can represent overlapping sets. The summary calculates the exact union within each real model, rather than adding these gross counts. The controls use the existence of some key, which does not depend on this multiplicity.

The computational to-do is to complete the 12 continuous Chayenne models already registered, with better pruning or processing, maintaining the control treatment. This does not require expanding the key family. In parallel, the next modeling path is to examine larger unit codes with an external pronunciation/morphemes vocabulary defined before targets, including control of missing terms. The choice of units should go through a new qualification; the learner of the 17 round will not be treated as validated. There is no justification in this round to extend periods indefinitely until a sentence appears. P01/P03/P05/P06 remain open.
