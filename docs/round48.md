# Round 48 — an encoded space and verifiable boundaries

**No reliable translation has been found.** Avar Tar is incompatible with the strict family and the tested dictionary, with separate verification. Chayenne and Knightmare continue to admit many lexical readings without a coherent message identified. The conclusion is not that the original texts have no translation.

## Executed hypothesis

We keep the codes of one or two digits of R47, but now the table contains 26 different letters, **a cell that emits space** and an unused position. We enumerate the 45 prefix digits pairs and the 28 possible cells for space: **1.260 structural choices by message**.

A prefix consumes the next digit literally. The direction is normal, each entry starts at a cell border and no zero is deleted. Avar and Knightmare concatenate their numerical groups before cell separation. The two parts of Chayenne remain separate, with the same table and no words crossing the separation. Encoded spaces at the beginning, at the end or repeated are prohibited. A space may not occur in the message; in this case, their possible positions not observed are grouped and have not seen predictions.

All words must belong to the fixed lexicon of 122,368 CMU forms, including names, acronyms and historical addition BONELORD. We reuse the R44 restriction solver, with injective correspondence between cells and letters, up to 100.000 nodes and 1.000 solutions per adjustment. A search that reaches a limit remains **incomplete**, even if it finds many words.

The word bigram scorer and the frequency search order also come from R44. The context resumes in each part of Chayenne. We keep the top five candidates by adjustment and hash of all the found texts. We select the best text **found**; a capped search does not establish the global maximum. No desired phrase or lore gloss has been provided to the program.

[Protocol](../data/round48_protocol.json), [positive data](../data/round48_fixtures.json), [controls](../data/round48_null_inputs.json) and [manifest](../data/round48_execution_manifest.json) were fixed before the adjustments. There was no correction of the attack after observing the results of this round.

## Recovery assessment

We selected 60 natural windows from *Silas Marner* and *North and South*, without overlapping positions with each other or with those used in R46/47. The works have already appeared on other fronts of the project. There is no full occurrence of the windows in the scorer sources; all the words are in the lexicon.

Each profile has ten texts with random table and ten with the eight most frequent characters of training in short cells: space, E, T, A, O, I, N and H. The table is drawn before choosing the window by length, without using the search result. We conserve the numerical extensions of the groups, the sixth group `0` of Knightmare and the parts of 36/13 Chayenne digits.

| Profile / table | True text found | Full text chosen, with spaces | Single recovery and complete search | Cases with a limit |
| --- | ---: | ---: | ---: | ---: |
| Avar/random | 9/10 | 8/10 | 1/10 | 2/10 |
| Avar / frequent in short codes | 10/10 | 10/10 | 1/10 | 0/10 |
| Chayenne / random | 4/10 | 3/10 | 0/10 | 8/10 |
| Chayenne/common in short codes | 9/10 | 6/10 | 0/10 | 4/10 |
| Knightmare / random | 3/10 | 1/10 | 0/10 | 10/10 |
| Knightmare/common in short codes | 5/10 | 0/10 | 0/10 | 10/10 |

The prefixes and space cell are not supplied to the attack. In the Knightmare profile with frequency table, providing the correct structure as diagnosis would select two true readings; the selection among all structures chose others. The ambiguity is not limited to the search for the alphabet.

The windows are different between the designs; it is not a paired comparison with R47 nor a causal proof of frequency gain. We also do not match all repetitions or frequencies of the game. In the random tables, the profiles contain 63–78, 26–33 and 13–16 characters, counting spaces. In the frequency tables, they contain 81–89, 34–39 and 16–21. The letters numbers are smaller. Synthetic groups can start at zero because they are cut from a raw stream.

## Avar: Exact negative within the defined family

Of the 1.260 structural choices, 446 violate prefix/space rules. The remaining 814 do not allow an assignment of letters that form only words from the lexicon. Grouping unobserved space cells reduces the latter to 484 lexical adjustments, all complete and without reached limit.

A second implementation traverses the digits using states and verifies the space rules. For each lexical adjustment of Avar, it found at least one word whose pattern of repetition of letters is incompatible with **all** the words of the same length in the lexicon. It does not depend on the English score.

[certificate](../results/round48_certificates.json) identifies the cases. This rules out precisely the table, frame, strict spaces, injection of letters and declared lexicon. Does not rule out other languages or vocabs, homophony, beginning in the middle of a cell, whole words/concepts or other layers of cipher. It is not proof of absence of text in Avar.

## Chayenne: structural restriction, no identified translation

Five settings remain: `0,1`, `1,2`, `1,3`, `1,8` or `1,9` prefixes, always with the `5` cell as space. All have lexical witnesses; one reaches the limit of solutions. Different texts were found **1.323**, a lower limit for the complete family.

The first output, with `1,3` prefixes, is:

```text
HE I WEB SHE WYBLE US NOBORU
SSN OU UY BE
```

Another nearby output is `HE A FEB SHE FIBRE YS NOBODY / SSN OY YI BE`. These are combinations allowed by lexicon, not coherent English phrases. We do not assign meaning to names, acronyms or fragments to complete a translation. The restriction to `5` is **conditional to family and lexicon**, not an authenticated discovery that this digit means space in Tibia.

## Knightmare: many alternatives and search limits

30 configurations with lexical witnesses remain; ten reach the solution limit. We found **11,339 distinct texts** without exhausting the possibilities. The first outputs include:

```text
SHE DAELIM TO ASK
SHE GAELIC TO ASK
THIS KIND NOVELTY
```

None sets a verifiable message. We do not correct words or insert terms as OF to improve grammar. The poor performance in short positives and alternatives prevent treating the first score as deciphering.  Selected keys transferred without readjustment also do not confirm text; unobserved cells remain `?`.

## Controls and selection

We run 114 new controls, preserving lengths, repeated groups and isolated zero. Shuffled ones further preserve the digits counts of each group. Each control receives the entire structural and lexical search, the same limits and the same selection.

| Source | Shuffled with some lexical reading | Uniforms with some lexical reading | ≥ Real score: shuffled / uniforms |
| --- | ---: | ---: | ---: |
| Avar | 0/19 | 0/19 | Not applicable: no actual text found |
| Chayenne | 2/19 | 3/19 | 0/19 / 1/19 |
| Knightmare | 19/19 | 19/19 | 13/19 / 4/19 |

Chayenne distinguishes itself from these controls in the lexical/scoring diagnostic, with `+1` tails of 0,05 and 0,10. This does not overcome the incoherent outputs, 1,323 alternatives and search limit. A uniform control of Chayenne is also incomplete. The 38 Knightmare controls are incomplete; their tails are 0,70 and 0,25. No incomplete case was left unwitnessed.

The resolution is 1/20; these numbers are not probabilities of correct translation and do not correct for the history of hypothesis testing. For Avar we do not produce a score when no reading exists. The failure in the controls also does not show that Avar was produced randomly.

## Joint consequence and next hypothesis

[secondary diagnosis](../results/round48_joint_diagnostic.json) compares all settings that are still possible, including incomplete ones. Chayenne and Knightmare sets are disjointed. In the five Chayenne settings, Knightmare ends in the `5` cell, which would emit space at the end of the message, prohibited in this round. Therefore, a shared table is also impossible under these rules. It is a consequence of the same results, not a new sample or independent statistical evidence.

The next prioritized experiment will allow **an optional end coded space**, evenly, and test a shared table between Chayenne and Knightmare. The hypothesis adds an explicit border and joint restrictions, without choosing desired words. First you will need to qualify the recovery of pairs of messages known with a shared key and equivalent controls. The start of messages, internal spaces and the treatment of the two fragments will be fixed before the search. This extension has not yet been executed; it does not reclassify the negatives of R48.

## Reproduction

There are **71,087 lexical solver calls** per complete run: 23.153 on positives, 1.178 on targets and 46.756 on controls.  Many immediately close by empty domain. The 223.020 structural choices include direct rejections and unobserved space cells grouped.

`make round48` audited the data, the retained keys, the selection and the certificates; `make round48-full` repeats all searches, including the hashes of the found text sets. Independent implementation confirmed all the complete negatives of the targets: in addition to the empty domains, 48 adjustments required searching with direct dictionary filtering, without the bitsets of the solver.

Complete copying only with public files confirmed identical results and passed the **408 tests**. The round searches and checks took 59,0 seconds in this repetition. The suite took about 22 seconds.  There was no network or change of copied files. The repetition occurred in the same environment and does not equate the review by external researchers.
