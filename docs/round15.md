# Round 15 — dimensions 3×3,4×4,5×5; names,3478 and speeches

**1.860 distinct settings** were executed in two representations of the 70 books, with **150 positive controls** and **468 complete searches on control corpora**. No verifiable translation was found. The 3×3,4×4 and 5×5 leaders inspected did not produce consistent English in the held-out texts. Kharos and NPC external predictions also did not bring a plausible reading. This limits a finite family; it does not eliminate matrices in general.

## What we really know from the matrix

| Table | Determinant | Invertible mod 25 | mod26 | mod29 |
|---|---:|:---:|:---:|:---:|
| Block 3×3 reported:111/136/114 | 6 | yes | no | yes |
| Former 4×4 provided | −7 | yes | yes | yes |
| Later 4×4 provided | −18 | yes | no | yes |
| Physics 5×5 | unknown | ? | ? | ? |

A matrix can have 3×3 dimension and contain the 6 value: a cell count is not a coordinate. The non-invertibility rules out a reversible Hill key in that module, not all direct transformation or algorithm with other layers. The full values of the 4×4 tables continue to be reported, with the historical limitations documented in the [round14](round14.md).

We did not obtain 25 authenticated counts for a 5×5 key. There are 16 unknown cells if only the 3×3 block is fixed, or 9 if a 4×4 table is accepted. Extending either 4×4 table with a uniform row/column of zeros or ones gives a zero determinant in all four attachment positions: 16 cases. This rejects these fillings as invertible keys, not dimension 5 itself.

As a mathematical counterpoint, diag(M,t),t=1 or 2, preserves table 4×4 and has determinant t·det(M). The four examples are invertable mod 29. They demonstrate that unobserved edges change the key; **are not proposed counts for Hellgate** and have not been adjusted to produce English.

A literal reading of 3478 as 3×3,4×4 or 5×5 square coordinates fails in the 0 and 1:7 and 8 databases stay out of the range. Does not rule out linear indices, cell values or an intermediate step.

## Experiment with names like Hill passwords

The [protocol](../data/round15_protocol.json), implementation, inputs and [catalog](../data/round15_candidate_catalog.json) were frozen by hashes before the book score. The password rule is explicit, but conjectural: repeat BEHOLDER or BONELORD until filling n2 positions by lines, with base ordinals 0 or 1. were also tested transposed, direct/inverse operation, normal alphabet or keyed by each name, and five options for 3478: none, periodic sum/subtraction before or after the matrix. The phase restarts in each book, without looking for offsets or other seeds.

Repeating an eight-letter name in a 4×4 matrix produces two lines repeated and zero determinant, for the two names and all tested alphabets/bases. This construction does not provide reversible key 4×4. Some constructions 3×3 and 5×5 are invertible mod 25/29; no password 3×3/5×5 of this rule is invertible mod 26. Mod 25 merges I/J; mod 29 adds space, point and question. This is a choice of representation of the experiment, not a discovered language property.

| Size | New Settings | Origin |
|---|---:|---|
| 3×3 | 960 | reported block and passwords; mod 25/29 |
| 4×4 | 480 | earlier/later tables; mod25 |
| 5×5 | 420 | only conjectured passwords; mod 25/29 |

4×4 mod 26/29 tables had already been examined in previous rounds. We did not repeat this search as new evidence. The catalog maintains aliases of numerically equivalent settings. Names are hypothesis entries; a candidate using BONELORD does not demonstrate that the word is the real key.

## Qualification, data and controls

The search recovered **150/150 texts held-out exactly**, in five size/module cells,30 cases per cell. Each case chooses the configuration in the training stretch of 300 characters and predicts other 180 without further adjustment. The module is known in these controls; the two English books were already exposed references of the project. It is an operational qualification within the family.

In the game, the two entries are fixed pairs of digits from the position 0 and the imported codes from the previous search. The latter remain conditional on a parser not demonstrated.  Positive control preserves zeros and does not validate omissions, variable segmentation or other real serialization. Incomplete tails and odd digits are explicitly uninterpreted, without padding/repair.

Training uses the existing 68 split books; IDs 20 and 54 do not choose the key. These two books have already been exposed and share short snippets with training: **are not blind or independent semantic validation**. Alice provides the fixed tetragram model. Different module scores are not compared to each other.

For each of the four branches, 39 replicas of each null remake the complete search. The p below are the maximum training, corrected by searching for keys within the branch, without turning correlation into evidence of meaning.

| Input/module | Shuffled values | 60 Blocks | Digit labels |
|---|---:|---:|---:|
| Raw/25 pairs | .025 | .200 | .025 |
| Raw/29 pairs | .100 | .400 | .725 |
| Imported codes/25 | .025 | .075 | .100 |
| Imported codes/29 | .025 | .725 | .900 |

Label control applies a global bijection 0–9 to two-digit codes, preserving equality and repetitions in this representation. The control of blocks exchange blocks of 60 values, **including the eventual short tail**; preserves histograms and internal motifs, but not all phase/alignment.  None of these nulls remove the dependence between books.  With 39 replicas . 025 is the resolution floor. The additional correction for the four branches gives p minimum . 10. There is no consistent emphasis against structured controls or coherent English that justifies freely expanding the parameters.

As a literal example of 5×5 leadership over imported codes/mod 29, ID20 results in `?PEWWDE.AREQOCWDWP.ARQN KZ BLX`. Global leadership raw/mod 25, 4×4, old, produces `PZTVNHKWBFRLBDBQOPQXHWFTATUT`. We did not do anagrams, removal of letters or corrections guided by lore to transform these outputs. 280 outputs from global leaders and 700 from dimension leaders are preserved in the results.  Dimension separation is a later descriptive diagnosis, without new parameters or specific p.

## Different hypothesis:3478 represents four digraphs

Conditionally to 3478→BEHOLDER, we obtain 3=BE,4=HO,7=LD,8=ER. For BONELORD,3=BO,4=NE,7=LO,8=RD. This **adjusts the example itself** without translation evidence. Only 35,49% of the digits of the books are covered; the other mappings remain `??`, without completions chosen to form words.

Independent predictions of the adjusted example:

| Numerical text | BEHOLDER Hypothesis | BONELORD Hypothesis |
|---|---|---|
| 4378, in the poem | HOBELDER | NEBOLORD |
| 486486, NPC name | HOER??HOER?? | NERD??NERD?? |
| 34334, other sample | BEHOBEBEHO | BONEBOBONE |

The `NERD` fragment is an automatic consequence of the assumption 4=NE and 8=RD, not a discovered translation or a confirmed reference to the NPC. Repeats of 3478 are also not valid. A new pair with attested meaning has not appeared. The isolated reference 1 to Tibia suggests the possibility of entity codes, but does not allow the license to replace each digit 1 with the word TIBIA.

A very simple connection to the skulls was falsified: read each 3478 digit as linear index 1-based by lines, and emit a dependent digraph **only from the cell count**. The four names digraphs are distinct, but the selected cells have at most three distinct counts in all eight symmetries of each 3×3/4×4:0/24 table compatible cases. Position-dependent reading, other indexing or a physical key 5×5 are still other hypotheses.

## ♪ You talk and next steps ♪

The global raw keys were applied without adjustment to Kharos, speeches, poem and name of the NPC. Both the whole speech framework and the reboot by numerical word were preserved. Short words often do not complete a block: the empty output is marked with the waste, not translated as silence. There is no imported parser defined for these external sources.

The observer dependent formula, the names and 3478 continue lore clues, not algorithm specifications. The historical coincidence between matrix and renaming continues without demonstration as round 14.

Next priority: to test a finite specification that treats codes such as syllables/words/entities and compares the structure of the lines with that of the books, preserving segmentation uncertainty and copy controls. Do not expand edges, seeds and arbitrary matrices without new evidence. For the physical matrix, verifiable counts and capture version/date remain necessary. P01,P03,P05 eP06 still have open deliveries; this round does not close the mission.

## Play

`make round15` revalidates hashes, regenerates the 150 controls, remakes the observed searches, recodes literal and confers the 468 null winners and their p. `make round15-full` also repeats the integral search for each null. `python scripts/dimension_name_experiments.py --run` regenerates the main results from the frozen protocol; the duration is variable metadata. `python scripts/round15_dimension_leaders.py` regenerates the diagnosis by dimension. Do not use `--freeze` to silently change the previously published protocol.

Main artifacts: [algebra/digraphs](../results/round15_dimension_analysis.json), [search and literal](../results/round15_matrix_search.json), [leaders by dimension](../results/round15_dimension_leaders.json), [qualification](../results/round15_qualification.json), [sources and limits](../data/round15_source_notes.json).
