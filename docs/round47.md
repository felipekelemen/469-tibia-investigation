# Round 47 — one or two digit codes controlled by prefixes

**No reliable translation was found in the priority statements.** This round attacks a family other than integer conversions on 26 basis: a chart of letters directly on the digits. The evaluation recovers 8/10 long texts known, but remains weak in the shorts. The results below are heuristic searches, not an exclusion of the whole family.

## Tested rule

We chose two digits of prefix. The other eight digits represent letters directly. A prefix also consumes the next digit and forms a two-digit cell. The second digit may be another prefix; it does not start a new cell.  Thus, the table has 8 + 20 = 28 cells: 26 different letters and two unused positions. No cell is erased or produces space in this round.

We enumerate all 45 pairs of prefixes. A prefix pending at the end of the entry or more of 26 distinct cells observed invalidates that setting. Any injective attribution of the observed cells the letters can be completed to the entire table; the positions not observed are not predictions.

In Avar and Knightmare, we concatenate the raw digits of the groups before separating the cells. Cells and words can cross the spaces shown in the game. We keep the isolated zero of Knightmare. The two parts of Chayenne begin at cell borders and remain separate, with the same table. We do not cross this separation with words or quadrangles.

The direction is normal and each message starts at the beginning of a cell. There is no arithmetic layer, homophony, entire word code, inversion or digits removal. These limits are part of the hypothesis, they are not facts about 469.

The local review distinguishes the proposal from the R20/21 (ordinals/ASCII and decimal operations), R23 (digit for unit of letters) and R42 (compatibility with given phrases). The search in the records and archived sources did not locate previous execution of this specific attack; this does not establish world novelty.

## Search and selection control

[protocol](../data/round47_protocol.json), controls and [original manifest](../data/round47_reference/initial_execution_manifest.json) were fixed before the first setting. [current manifesto](../data/round47_execution_manifest.json) records the recording correction described below. No desired English phrases enter the attack.

We reused the model of quadrups, lexicon and word score from R45, with hashes checked. For each valid pair, two searches with fixed seeds use 32 Resumptions of 20.000 steps, up to eight candidates for refinement and even 12 exchange passes. We save the best output of each search, not all texts visited. The final selection maximizes the joint score by letter among all prefixes and searches, with deterministic tiebreaker.

Different prefixes produce different extensions. Letter punctuation is not a probability of the original numeric text. Evaluation with unknown prefix and controls repeat this complete selection; we do not provide the actual attack with the correct separation used to manufacture positive controls.

## Recovery of known texts

They are 30 natural windows of *Silas Marner* and *North and South*, ten per profile, without overlapping with the positions used in R46.  There is no integral occurrence of these windows in the sources that train the scorer; all the words are in the lexicon. The works have already been used on other fronts of the project.

A random table is drawn before selecting the window by length eligibility. Groups have exactly the decimal extensions of targets. The sixth group of the Knightmare profile is literally `0`. Chayenne has parts of 36 and 13 digits, separated at word and cell borders. We do not impose all repetitions, digits frequencies or absence of initial zeros of targets.

| Profile | Fully correct letters | Words and spaces entirely correct | Correct prefix pair | Average hit of letters with prefixes provided |
| --- | ---: | ---: | ---: | ---: |
| Avar | 8/10 | 6/10 | 10/10 | 99,00% |
| Chayenne | 1/10 | 1/10 | 10/10 | 33,90% |
| Knightmare | 0/10 | 0/10 | 5/10 | 11,81% |

Provide the correct prefixes, in a diagnostic analysis of the same searches, does not increase the number of messages fully recovered. They are not new samples. A wrong key exceeds the true score in 2/10, 4/10 and 10/10 complete selections, respectively; with provided prefixes, are 2/10, 4/10 and 9/10. Even a near correct word can be false: `COME THE LIFE HIDDEN WITH GOD` turns `COME THE LIVE HIDDEN WITH GOD`.

**Representativity limit:** random tables use many two-digit cells. The positives contain 64–74, 26–31 and 12–16 letters; the parsers valid in the actual inputs produce 88–104, 36–46 and 17–23. Equalizing the number of digits did not equal the number of letters or their distribution. We do not treat this evaluation as a certification of translation of real targets.

## Actual outputs, without correction or complementation

Avar selects `0,7` prefixes, but mixes fragments like `INTO NAT REN DOOM` and `ON GROWN STOP IN GOT ON`, with two letters out of lexical segmentation. There is no coherent English message. The two searches agree on this output, showing again that convergence does not authenticate a read. The integral result and the key are in [round47_targets.json](../results/round47_targets.json).

Chayenne selects `1,5` and produces:

```text
WIT I THING WITH AND AILS TOO NO ME
[S] SURE LAY I
```

Knightmare selects `6,7` and produces:

```text
AN THE MORE IS AND MANY
```

They are out of the optimizer, not translations. `[S]` indicates a selected letter without a lexical word. We didn't fix WIT for WITH or complete sentences. Transferring keys without readjustment does not confirm English; unobserved cells are marked with `?`. The selected key in Chayenne leaves a prefix pending in Knightmare.  Texts already displayed and copies of books did not see blind validation.

## Random Controls

New controls, 114 were generated, 19 by source and family. We preserved the group extensions, the identity of repeated groups and the isolated zero; groups with multiple digits begin without zero. Shuffle further preserves the digits counts of each group. All receive the same search for prefixes, alphabet and segmentation, followed by the same selection of the highest score.

| Source | Shuffled with ≥ real score | Uniforms with ≥ real score |
| --- | ---: | ---: |
| Avar | 11/19 | 3/19 |
| Chayenne | 8/19 | 7/19 |
| Knightmare | 10/19 | 9/19 |

The tails with `+1` correction are, respectively, 0,60/0,20; 0,45/0,40; 0,55/0,50. Resolution is 1/20. None provides a convincing separation between real speech and controls that also admit English fragments. These numbers are not probabilities of correct translation nor correct all historical attempts. It is not a random proof of message origin.


## Exact result on 3478

With 3478 as full input, 15 prefix pairs produce four letters, 21 produce three, one produces two and eight leave prefix pending.  Therefore, **3478 cannot directly represent BEHOLDER or BONELORD in this family**: both have eight letters.  Each cell consumes at least one digit and emits one letter.

It is an incompatibility of the defined mechanism, not a conclusion on 3478 as identifier, entire word code or component of another cipher. [reproducible diagnosis](../results/round47_structure.json) lists the 45 cases. We did not add a not demonstrated association with Hellgate matrices.

## Verification and next step

The first processing completed the searches, but failed to serialize the total of controls that surpassed the actual score: `numpy.int64` is not accepted by the standard JSON. The fix only converts this counter to `int`. The initial code and manifesto, the failure record and the [explicit correction](../data/round47_correction.json) were preserved. The unsaved controls searches were repeated with the same data and seeds. The evaluation files and targets kept the same hashes.  This is not a new sample or change of attack after observing the exits.

The complete execution contains **10.526 solver calls**: 2.170 in the evaluation, 220 in the targets and 8.136 in the controls. Technical recovery repeated the 8.136 calls from the controls; these repetitions do not increase the sample.

`make round47` checks the data, hashes of the model, all keys and retained outputs, counts and controls. `make round47-full` repeats all searches and compares the complete results. Publication check also checks the enumeration of 3478 and the only change in the attack was counter conversion.

Complete copying only with public files confirmed identical results and passed the **398 tests**. The full work of the round took 485,6 seconds in this repetition; the suite took 22,9 seconds.  There was no network use or alteration of the copied files. It is a repetition in the same environment, not a review by external researchers.

The next priority extension is to explicitly assign a cell to the space between words, with 26 letters and an unused position.  This imposes verifiable borders and can reduce the ambiguity that the free scorer does not solve. Zero will not be removed arbitrarily: if it represents space, this rule should apply in all occurrences under the same key.  Prior to the targets, the rules of initial/final spaces, repeated and boundaries of the fragments will be established, with a new recovery assessment and equivalent controls. The evaluation should also include tables with frequent letters in short cells to reduce the density difference observed in R47 positives.  This extension has not yet been executed.
