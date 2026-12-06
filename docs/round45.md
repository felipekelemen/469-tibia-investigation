# 45 round — hidden words within numeric groups

**No translation of high confidence has been found.** The new search recovers letters well in long controls, but still fails in shorts. Chayenne produces English fragments and a relatively high score; the complete phrase, alternatives, controls and low recovery in the short profile do not support a translation. This round does not prove a family incompatibility.

## Executed hypothesis

A decimal integer represents a block of letters based on 26, under a shared unknown permutation. The block may contain **several words**. The R44 required one word per group; the R28 allowed internal segmentation, but only 312 related alphabets. Here we search for arbitrary alphabets and internal divisions.

A restriction remains: words do not cross the original boundary between numerical groups. We tested canonical/bijective 26 base and both directions. The isolated zero invalidates the bijective; it was not erased to make Knightmare fit.

The attack uses two steps: exchange of letters that preserve the bijection, optimized by tetragrams; then refinement together with lexical segmentation. For each key, dynamic programming finds the best division into words under a model of unigrams. Uncovered letters receive a penalty and are placed in brackets.  Therefore, the program can return an approach outside the strict lexical model; this approach is not valid translation testimony.

Each configuration receives two searches with different seeds, each with 32 reboots of 20.000 proposed, up to eight refined candidates and fixed limits of local improvement. We keep the different readings found and select the highest joint score by letter. **It is not exhaustive search**; the candidate count does not measure all the ambiguity possible.

The [protocol](../data/round45_protocol.json), [fixtures](../data/round45_fixtures.json) and initial manifesto were frozen before observing the actual outputs. The scorer uses four works, separated from the two evaluation sources. The lexicon maintains 122.368 CMU forms, including names and abbreviations. No desired phrases or lore glosas were provided.

## Retrieval of known English

30 were natural windows: ten per profile, of two authors, without overlapping positions and without integral occurrence in the model sources. Adjacent words were grouped, hiding at least one border in each window. Extensions approximate targets, but do not exactly reproduce all their repetition lengths and patterns. Each window appears under four codecs; they are 120 encodings, **not 120 independent texts**.

| Profile | Correct letters, by configuration1 | Correct text and spaces, by configuration1 |
| --- | --- | --- |
| Avar, 80–100 letters | 10/10; 8/10; 10/10; 9/10 | 8/10; 6/10; 8/10; 7/10 |
| Chayenne, 31–39 letters | 1/10; 1/10; 1/10; 1/10 | 1/10; 1/10; 1/10; 1/10 |
| Knightmare, 17–23 letters | 0/10; 0/10; 0/10; 1/10 | 0/10; 0/10; 0/10; 1/10 |

1 Order: normal canonical, reverse canonical, normal bijective, reverse bijective.

In the long ones were 37/40 adjustments with all the correct letters and 29/40 with the correct segmentation. These totals reuse ten texts. Even providing the true key to the segmenter for diagnosis, two of these ten texts have spaces chosen incorrectly. Identifying letters and identifying words are distinct problems in this model.

There are two measurable limitations in shorts: the search sometimes does not find the true key, and the scorer sometimes prefers the wrong key. In 17 of the 40 profile adjustments Chayenne and 24 of the 40 profile, an incorrect output scores **above** from the true key. Increasing only the search budget does not solve this selection criterion defect.

These evaluations receive the correct codec as known; they do not qualify the selection between unknown families in the actual texts. An initial test with phrase written by us recovered the full sentence, but it was only function check and does not integrate the above evaluation.

## Actual outputs without editorial corrections

Avar remains without coherent message. Its best key, normal bijective, leaves 15 letters out of the lexical segmentation. None of the four settings produced concordance between the two searches on the winning text.

In Chayenne, the winner was the normal bijective:

```text
RU BUT HE COUNTED THROW MANY IS
GS WELL WALK
```

This is **output of the optimizer, not translation**. The dictionary coverage is complete, but depends on ways like RU and GS and does not produce a convincing message. The normal canonical alternative starts with `GAWAIN SHE ALIS FINGER COLD MU` and ends with `BURST TROOP`; evocative names or words do not authenticate sense. The two searches disagree in all four settings. All candidates found are preserved in the public artifact.

Knightmare, in reverse canonical, produces:

```text
SHE | DO | NALE | TIME | THE | [R] | UP
```

The bars indicate the conserved numerical borders. We do not correct NALE, we do not delete R and we do not re-arrange words. No reliable message has been identified. The two searches also disagree with the two valid settings.

We apply each selected key to the other sources without redoing the adjustment.  Symbols not seen in the discovery text were masked with `?`, avoiding using arbitrary letters of the undetermined parts of the key. Transfers do not provide textual confirmation. No entire book has been translated or treated as a block with frame already shown. The fragments copied from Chayenne remain dependent on books, not independent validations.

## Controls with the same search

114 control messages, 19 per source in each family. We preserve original lengths and repetitions; shuffle also preserves the digits of each group. The isolated zero remains. We repeat all codec selection, direction, two searches and candidates in each control.

| Source | Shuffled ≥ real score | Uniforms ≥ real score | Tails with correction +1 |
| --- | ---: | ---: | --- |
| Avar Tar | 8/19 | 5/19 | 0,45; 0,30 |
| Chayenne | 2/19 | 0/19 | 0,15; 0,05 |
| Knightmare | 3/19 | 3/19 | 0,20; 0,20 |

Chayenne deserves to record this numerical difference, but **0/19 does not mean zero probability**: the resolution is 1/20 and the corrected tail is 0,05. The control that preserves the digits leaves two cases above speech. It is not semantic p-value, does not correct all historical hypotheses and does not demonstrate the authenticity of a sentence. The low recovery in shorts and the disagreement between searches prevent promoting this output the translation of high confidence.

## Recording and playback correction

The first execution finished the 114 control messages, but failed to record a NumPy `int64` count on JSON. The code, tests, manifest and initial log were preserved. The only experimental correction converts this count to `int`; samples, solver, scorers and budget have not changed.

We re-executed the experiment. Qualification files and real text files remained **identical byte a byte**. The initial numbers of controls were not saved and cannot be compared directly; the batch was reproduced by the same seeds and rules. See [correction](../data/round45_correction.json) and [checks](../results/round45_correction_check.json).

The averages checks also had a documented adjustment: the sum of `float64` NumPy and the sum of Python's `float` differed only in the last bits. The verifier started using absolute tolerance of `1e-12`, preserving the previous verifier and manifesto. No experimental results were changed; differences are in [record](../data/round45_audit_correction.json).

The segmenter agreed to all cuts in 1.092 small chains. Native scores are recalculated in Python; we checked bijections, borders, preservation of unknown letters, determinism and serialization. There are valid 1.020 executions of the solver in the full battery: 240 in the qualification, 20 in the speech and 760 in the controls. This is not separate key count.

Playback: `make round45` confers origin, keys, words, scores and saved controls; `make round45-full` repeats all searches. No test of this round authorizes to conclude that there is no translation.

Full reproduction in public copy passed, as did the **386 tests**. Repeating the searches and checks of this round took 107,9 seconds; the suite took 21,8 seconds on this machine. This repetition in the same environment is not a review by external researchers.

## Next priority experiment

There remains an untested border in this sequence of attacks: **spaces between numbers can delimit cryptographic blocks without delimiting words**. The next attack should allow words to cross these blocks in Avar and Knightmare, maintaining a single permutation and the two parts of Chayenne as separate sources.  This removes a restriction, without inventing exceptions per word. You must repeat controls with the same effort and maintain the distinction between letter recovery, spaces and meaning. The next round has not yet been performed; Chayenne's score is no reason to impose a desired translation.
