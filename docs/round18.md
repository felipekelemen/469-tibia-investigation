# Round 18 — context, borders and inference without arbitrary choice

**There is no new translation.** Exact adjustments have been executed 750 in combinatorial controls and a count of parses of the lines and 70 books. The advance is to distinguish observations that reduce ambiguity from more copies of the same blocks, keeping all the keys compatible instead of choosing one by cost.

The controls use a provided **family of candidates**. Do not qualify general learning of hidden vocabulary, do not replace the gate that failed in the 17 round and do not provide English meanings for 469.

## Context experiment

Each case has 32 numerical blocks of 10 digits. Each block can be divided into 4|6,5|5 or 6|4, forming two units. There are 64 units per key. The first three digits of the candidates certify that any fixed key is prefix-free.

The training has 70 messages with 16 blocks:11.200 digits, close to the size of the corpus studied. Each block appears 35 times; therefore each true unit also appears 35 times. As the two members of each pair never separate, **all the 3³2=1.853.020.188.851.841 keys** explain the same training. It was not necessary to enumerate them one by one.

The family, including the blocks and the three candidate positions, is explicit side information. It was not discovered in the books and is not attributed to CipSoft. The 30 cases have independently generated families/number keys; they do not contain English or constitute 30 linguistic sources.

Three types of observation were compared:

- More messages from the same full pairs, changing order and frequency.
- Raw messages with two units in new combinations without providing cutting.
- Short valid messages that isolate a unit from a group not yet observed.

The third case selects distinct groups; the second draws recombinations that can return to the same groups. Their message numbers are not a universal comparison of optimal cost or efficiency.

## Solver and validation

Each raw message generates an exact set of paths, which impose partial assignments to the cutting positions. A finite domain solver combines these constraints, preserves correlations, counts keys and calculates the values still possible. You can complete zero, one or several keys without forcing singleness.

The decoder considers only paths of a target that extend to a compatible key. It emits an analysis only when all viable paths agree; otherwise, it abstains. The validity and boundaries of the target itself also condition this local inference. The target does not enter the adaptation set or choose parameters.

The tests compare solve the independent exhaustive enumeration in small families and a fixed key prefix-free decoder. For complete cases, pairs and isolated units counts have analytical identities: 3³2 and 3^(32−a), respectively. The true key is checked in a separate checker without entering the state/cache used for inference.

Protocol and implementation were frozen before generating the results. All 750 adjustments were exact, without reaching the 4.096 limits paths or 100.000 nodes. The maximum observed was 349 nodes, including support and decoding queries. If any limit was reached, the result would be marked as incomplete, without claiming a single key. There is no adjustment of hyperparameters by English or lore.

## Control results

Remaining average uncertainty, measured as log2 of the number of keys. Bit interpretation is conditioned to the uniform prior of this provided family, does not estimate the actual entropy of 469.

| Additional comments | More full pairs | New recombinations | Separate isolated units |
|---:|---:|---:|---:|
| 0 | 50,72 | 50,72 | 50,72 |
| 8 | 50,72 | 30,66 | 38,04 |
| 16 | 50,72 | 18,33 | 25,36 |
| 32 | 50,72 | 6,71 | 0 |
| 64 | 50,72 | 0,85 | — |
| 128 | 50,72 | 0 | — |

Additional complete pairs do not identify any boundary. With 64 recombinations, 17/30 cases have a unique key; with 128, the count is 30/30. With 32 isolated units, all 32 variables are determined in all 30 cases, as predicted analytically. This demonstrates the value of breaking within-pair dependence, conditionally on this family.

There are two sets of 32 targets per adjustment: the deliberately ambiguous pairs and new recombinations, different from those used in the adaptation. In pairs, the decoder coverage comes out of 0% and rises as the cuts are identified. In recombinations, it already begins in 98,4%: the family provided and the target's own borders exclude almost all other local paths. **This high coverage does not mean that the global key has been learned**, nor is it performance in 469.

There was no wrong single prediction when family and observations were valid. This result is conditional: a control with a false border forces an incorrect cut, keeping 3³1 keys apparently consistent and excluding the true one. By adding the correct conflicting border, the solver returns zero. Internal consistency does not authenticate an external clue.

## You speak real: how much do spaces really restrict?

A second protocol, frozen before the new counts, examined the existing transcripts. The model is **hypotetic**: each two-digit code emits its two digits or, if it starts with 0, it can omit that zero. No non-zero digit repairs allowed. Numeric codes don't get letters.

We compared the observed inventory of 99 codes and the version of 100, including 39, to not treat absence in the corpus as a language prohibition. The comparison between united speech and separate groups assumes conditionally that each numerical group is a complete frame of codes. **It does not assume that it is a word or atomic unit.**

| Sample | Parses joining the numbers | Parses with observed frames |
|---|---:|---:|
| Knightmare, inventory 99 | 75.025 | 9.600 |
| Avar Tar Poem, inventory 99 | ≈1,85×10²³ | ≈3,03×10²⁰ |
| 20 Librarian Digits | 10.946 | 10.946 |
| Name 486486 | 13 | 13 |
| Reference 1, or 0 number alone | 1 | 1 |

Each parse includes code **and emission/output choices**, not just a distinct sequence of IDs. For example, `000` has three parses but two ID sequences: `00+0` and `0+00` use the same two 00 codes with different masks. [counting note](../data/round18_framing_scope_notes.json) explains this distinction without changing the numbers or the frozen algorithm.

These numbers **do not count translations or possible meanings in English**. The optional model allows any isolated digit like 0 d, so accept a string does not validate the cipher. For the 100, inventory the quantity is exactly Fibonacci(n +1), depending only on the length. Any label change or shuffle of digits preserves this count: it is not language detector.

The number 3478 admits five streams in this model, such as `34|78` or `03|04|07|08`. They are hypothetical representations with omitted zeros, without associated translation. The numerical uniqueness of 1 under this hypothesis also does not authorize replacing each digit 1 with the word Tibia.

All 70 books continue with many possible analyses: the 99 inventory counts have 8–62 decimal numbers per book. These numbers are not the 79 previously studied alignments: those fixed imported streams; here many different streams are allowed. None of them were chosen for producing an attractive word.

## Sources and decision

[limited revision of sources](../data/source_review_round18.json) found known transcripts, directly inaccessible pages and the artistic history of [Bonelord Tome](https://www.tibiasecrets.com/bonelord_tome). A new numerical/English pair or cryptographic specification was not accepted. This is neither an exhaustive search nor proof of such inexist evidence.

The new solver allows quantify ambiguities of a specified family; **there is no equivalent family anchored independently to 469**. Do not apply this limited success to books or reuse the learners who failed in the 17. round The counting of the speeches also does not validate their serialization model. No English reading was invented.

Prioritize contexts that separate units previously together, independent boundaries of origin and attested meaning. New copies of the same composition can add frequency without resolving ambiguity. P01/P03/P05/P06 remain open; independent English validation remains necessary.

## Play

`make round18` repeats the 30 cases and 750 adjustments, consultations by consensus, inconsistency controls and exact counting of the speeches and books. `make test` verifies independent enumeration, correlations of variables, limits, false clue effects and Fibonacci identity.

Artifacts: [contexts](../results/round18_context_evidence.json), [speech counts](../results/round18_npc_framing.json), [main protocol](../data/round18_protocol.json), [framing protocol](../data/round18_framing_protocol.json).
