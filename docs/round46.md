# 46 round — words across the numeric blocks

**No reliable translation was found.** Removing the word boundary between numbers greatly improves the recovery of known English when blocks cut words, but did not reveal a coherent message in the actual statements. The increase in the score also occurs in the controls. The search is heuristic; we do not mathematically exclude the whole family of ciphers.

## Hypothesis and execution

Each group continues to be converted **separately** from decimal to base 26, with a shared permutation of the letters. After conversion, the segmentation into words can cross the old spaces. We do not concatenate the digits before converting and do not reverse the entire message: the direction continues to be applied within each block.

We reuse exactly the scorers, lexicon, limits and seeds of R45. In each configuration, we perform two new searches and also reevaluate all the candidate keys of R45 under the free border rule. Selection takes the highest letter score of this set. The same procedure is applied to controls, with its own previous keys. This takes advantage of previous work without favoring only the actual texts.

Knightmare preserves zero as a symbol on the canonical base. The bijective base remains invalid for that input. The two parts of Chayenne remain separate; their calculation is identical to that of R45 and its result has been explicitly reused, **not counted as a discovery or a new attack**.

The [protocol](../data/round46_protocol.json), [evaluation data](../data/round46_fixtures.json) and [manifest](../data/round46_execution_manifest.json) have been fixed before the searches. We do not provide a desired English phrase to the program.

## Positive controls with cuts within words

We select 40 natural windows, without overlapping positions, in *Silas Marner* and *North and South*.  These works do not train the scorer or integrate the evaluation of R45; they have already been used in another historical front of the project.  There is no integral occurrence of windows in the sources of the language model.

They are 20 88 letter windows and 20 19 letters. The cuts follow the extensions of the Canon blocks of Avar and Knightmare, respectively, with 4 to 18 cuts inside words per window. In the Knightmare profile, the choice of the key ensures that the sixth group is literally `0`, without losing initial symbols. This selection is conditioned to representation and vocabulary; it does not impose all repetitions or decimal extensions of the actual text. Bijective novar, the actual text has 86 letters, while the controls retain 88.

| Profile / configuration | Fully correct letters | Words and spaces entirely correct | Average hit per character |
| --- | ---: | ---: | ---: |
| Avar, each of the four configurations | 17/20 | 13/20 | 99,72% |
| Knightmare, normal canonical | 0/20 | 0/20 | 26,58% |
| Knightmare, reverse canonical | 0/20 | 0/20 | 33,95% |

Versions of each window share the same text. We do not treat 120 settings like 120 independent messages. The evaluation provides the correct codec; it does not qualify choice between unknown families or semantic interpretation.

We repeat the R45 in the same entries as comparison: it does not select the correct entire sequence as the first output in no adjustment. These new cuts violate the R45 border hypothesis; this **does not invalidate** the previous results obtained within its domain. It shows that the assumed border can prevent a recovery that would be possible with another representation.

There is one additional limitation: the two searches agree on the 20 long controls, including the wrong three. For example, a true text contains `BE SURE ... BRING HER UP`; both chose `BE PURE ... BRING HER US`. Another case swaps `DIXON` for `LID ON`. These outputs receive a higher score than the true key. They are five wrong letters in 1.760 by configuration. **Convergence and high average correctness do not guarantee the translation of each word.**

## Outputs from real texts

Avar selects the bijective base in the normal direction and still leaves eight letters out of the lexical segmentation. The text mixes fragments like `RE OR THE ALL HIPS` and `BEAK NO WISS DANER`, without coherent message. The four settings disagree between their two searches. The improvement of 1,4824 in the letter score does not stand out in the controls.

Knightmare selects the reverse canonical:

```text
SHE RANDLE TIME THE YOU
```

In the normal canonical, the first exit is:

```text
EAST HE MORE LINE AND BY
```

They are out of the optimizer, not translations.  There are other readings like `USED ON THE RIVER SELF A`, but none establish complete message or verifiable meaning in lore. We do not correct RANDLE, we do not complete sentences and we do not treat AST or RIVER as instructions of the game.  Both canonical configurations disagree between searches, and the short profile did not recover any true text in full. In 16/20 and 17/20 cases, respectively, a wrong key scored above the true one.

The selected keys were transferred without readjustment to the other sources, but did not provide textual confirmation. Symbols not observed in the discovery remain masked by `?`; Avar's bijective key does not admit Knightmare's zero. Copied books and fragments were not used as semantically independent false tests.

## Paired comparison with controls

We reuse exactly 76 messages from R45, 19 by source and family. They are not new independent samples. They all receive the new searches and re-evaluation of their own old keys. The score considers the complete selection of codec, direction, searches and reused keys.

| Source/control | Final score ≥ real | Gain over R45 ≥ real gain |
| --- | ---: | ---: |
| Avar, shuffled digits | 7/19 | 5/19 |
| Avar, uniform digits | 6/19 | 7/19 |
| Knightmare, shuffled digits | 3/19 | 12/19 |
| Knightmare, uniform digits | 5/19 | 16/19 |

The `+1`-corrected tails for the final scores are 0,40; 0,35; 0,20 and 0,30. For the gains, they are 0,30; 0,40; 0,65 and 0,85. Resolution is 1/20. These are scorer diagnostics, not probabilities of correct translation or a correction for all historical attempts.

Allow more cuts **mechanically increase** the best lexical score of a fixed key. So we recorded the gain also in controls, rather than presenting any increase as evidence of text. The recovery of known English improves; the evidence of translation of the real lines did not improve.

## Verification and limits

The tests confer conversion of each integer, block inversion, zero preservation, Chayenne separation, words through cuts, lexical monotonicity and reuse of the previous keys. All keys, scores, segmentations and saved samples are recalculated in the audit. They are 948 new calls from the solver: 480 in the paired evaluation, 12 in the targets and 456 in the controls. The historical adjustment of the real/random keys of R45 is not counted as new.

Playback: `make round46` listens to the saved material; `make round46-full` repeats the searches for this round. Positive controls do not reproduce each property of the game; heuristics does not guarantee optimal global; the lexical model fails in names and contexts; none of these limitations allows to conclude absence of translation.

Full reproduction in public copy confirmed the results and passed the **391 tests**. Round searches and checks took 110,1 seconds; the suite took 18,5 seconds on this machine. Repetition in the same environment does not equal review by external researchers.

## Next hypothesis prioritized

The R44–46 did not support local readings by the entrant route on the basis 26. We will reduce your priority and test a different mechanism on the raw digits: **codes of one or two digits per letter, controlled by prefix digits**, in the *straddling checkerboard* style. The segmentation would be determined by the prefixes, and the alphabet would be discovered together, without deleting zeros.

The revision of the R20/21 identified ordinals/ASCII with decimal permutations or periodic key; R23 treats digit images in units; R42 verifies compatibility of given sentences. These investigations are not an unknown English search with the specific prefix rule proposed here. Before executing the new attack, confirm its scope in front of the complete record, fix the treatments of extra cells and borders and measure recovery in comparable positives. The hypothesis has not yet been performed.
