# Round 23 — graphs, blocks of letters/phones and syllables

**There is no verifiable translation yet.** This round tests four fixed rules with a broader external vocabulary. Negative results have bounded lexical and algorithmic reach; limited searches remain inconclusive. A sequence composed of dictionary words is not automatically coherent English, let alone a Tibia translation.

## Source and frozen rules

We use the CMU Pronouncing Dictionary in the `74790861f652b15e4ac49015a90074ad62a27690` commit. The original files, license, URLs and hashes are in `data/cmudict_reference/`. There is no network during the replay. After documented normalization, the source contains **122.367 spellings and 131.132 distinct pronunciations by spelling**, with 39 phonemes without tonicity marking. There are own names, abbreviations and homophons; this is a permissive source.

Each digit must emit the same unit throughout the message. Different digits can emit the same unit. We do not allow empty units, text corrections, word exceptions or contextual key change.

| Template | Unit issued by a digit | Different forms in the bank |
| --- | --- | ---: |
| Digraph | Exactly two letters. | 122.368 |
| Letter block | One by three letters | 122.368 |
| Phoneme Block | One to three CMU phonemes | 114.787 |
| Operational silaba | A syllable of segmented pronunciation | 114.782 |

BONELORD is the only orthographic addition, explicitly hypothetical. BEHOLDER is in the source. We do not invent pronunciation for BONELORD: its two phonetic evaluations are **unavailable**, not rejections. Spelling score is withdrawn and pronunciation variants are maintained. Words of a letter are restricted to A/I.

Silabification chooses, between two vowels, the largest consonant suffix that appears as the beginning of some pronunciation of the bank. The remaining consonants close the anterior syllable. This produces 16.742 syllable types; it is a reproducible operational rule, not a statement that English silabification has been resolved.

The numerical spaces of Avar Tar/Knightmare are provisionally treated as borders of English words. Chayenne enters only in the transfer of keys without providing internal spaces. We do not test in this round keys learned directly from fragments without spaces, transpositions or multi-digit units.

## Search and limits

The solver lists all the divisions of each form in units, requiring equality whenever a digit repeats itself. Regular expressions only filter possible forms; their first capture is never chosen as true segmentation. The joint search maintains distinct assignments and checks the key against all the given groups. An missing digit of the setting remains unknown.

The protocol fixed 2.000 states, 2.000 solutions and 20.000 local assignments as limits. Overcoming any of them makes the search **incomplete**. Finding zero keys within the budget does not authorize rejection; finding several does not authorize consensus on possibilities not yet visited.

`data/round23_input_manifest.json` fixed source, normalization, protocol, fixtures, solve and execution before set adjustments. Previous small tests compared the algorithm with exhaustive enumeration. A later audit, `scripts/round23_certificate_audit.py`, uses explicit vectors of lengths and junctions of assignments, no matter the solver, to check negative certificates. This audit is not a new semantic validation.

## Synthetic controls and range

The local 120 fixtures — 30 per family — check the recovery of partitions when the English form is provided. They all maintained the true assignment. This result tests the enumerator, not the discovery of unknown translation.

The 40 fixtures together — ten per family — hide the key and use the entire bank. Each generator key has ten distinct units; the researched family also allows homophony. We select frequent units before adjustments, requiring at least twenty coded forms and use of the ten digits in the available set. Seven forms serve the adjustment and seven other to the transfer. The adjustment does not necessarily observe all ten digits.

**All 40 searches have reached the state limit; no true key has entered the listed portion.** 65.673 compatible alternative keys have been returned in 39 fixtures.  These figures reveal the ambiguity and limitation of the budget; they do not show that the real keys are irrecoverable.  There is no key recovery qualification or unique certified predictions of 280 held-out forms. The samples are lists of words conditioned by vocabulary, not grammatical prose or independent authors. The exact negatives of the game below are compatibility diagnostics, not application of a qualified translator.

## Results in the game

| Template | Avar: first 10 groups | Avar: 20 groups | Knightmare: 7 groups |
| --- | --- | --- | --- |
| Digraph | Complete, zero keys | Complete, zero keys | Complete, zero keys |
| 1–3 letters | Complete, zero keys | Complete, zero keys | Incomplete, 1.769 keys found |
| 1–3 phonemes | Complete, zero keys | Complete, zero keys | Complete, zero keys |
| Silaba | Complete, zero keys | Complete, zero keys | Complete, zero keys |

They are 12 main adjustments: **11 complete without key and a limited**. The Avar integral adjustment overlaps the prefix: they are not independent samples. As there is no key in the prefix, the remaining ten groups do not generate a translation validation.

A simple Avar certificate is `3222011`. Any key in this family transforms it into `X Y Y Y Z W W`, with no spaces between the units. No form of the bank meets this pattern in the four rules. The independent audit has explicitly covered the 81 length vectors in the variable rules and the single vector in the two fixed ones. It has also checked `337011` certificates and complete Knightmare junctions in the digraph and syllable rules. The search for Knightmare phonemes has ended after 1.611 states; this variable joint search has not been re-impled by auditing fixed junctions.

The 1.769 partial keys of Knightmare produce bank words, but not demonstrated translations. For example, a literal output is `ADRA ER GAARDER GREED ADEE A ADA`: proper names and a recognizable word are not enough to form a message. The enumerated set only associates the first group with ADRA, ADSS, BAAB or BAAR; this describes only the visited portion, does not rule out other outputs beyond the limit. We do not correct letters or choose names by lore.

All these keys are unknown to the digit **2**, absent from Knightmare and present in both parts of Chayenne. 1.769 transfers to each part are marked `unknown_digits`; are not 1.769 refutations or translations of the interview. Group transfers to the other texts also preserve gaps and words outside the bank. There was no validated independent semantic transfer.

### Hypotheses BEHOLDER/BONELORD

We separately force `3478` to each name and demand that the same key explain the seven Knightmare groups. This is sensitivity analysis to a hypothesis.

| Rule | BEHOLDER: isolated partitions of 3478 / keys for all speech | BONELORD |
| --- | --- | --- |
| Digraph | 1 / 0 | 1 / 0 |
| 1–3 letters | 19 / 0 | 19 / 0 |
| 1–3 phonemes | 16 / 0 | Unavailable pronunciation |
| Silaba | 0 / 0 | Unavailable pronunciation |

The available adjustments ended complete without key. Isolated partitions are not translations: they need to survive the rest of the message. The digraph restriction resumes a hypothesis already examined in the round 15, now conferring lexical compatibility of the entire speech; we do not present it as a new idea. Variable and phonetic rules expand the test explicitly.

### Shuffled controls

152 adjustments were: 19 shuffles for each of two texts, under four rules. Each word is scrambled internally and repetitions receive the same version, preserving lengths, digit counts and repetition of the groups.

| Rule | Full Controls / 38 | Controls with some key found |
| --- | ---: | ---: |
| Digraph | 38 | 0 |
| 1–3 letters | 20 | 18 |
| 1–3 phonemes | 32 | 6 |
| Silaba | 38 | 0 |

The 76 controls adjustments of Avar ended without key.  Among Knightmare controls, 18/19 admit combinations of letters and 6/19 admit combinations of phonemes in the visited portion. 24 uncompleted controls have keys found; we do not estimate the total keys nor calculate significance with truncated searches. The fact that mixed data also admit words reinforces the need for grammar, context, and external transfer before claiming translation.

In total: **210 sets adjustments** — 40 synthetics, 12 mains, 152 nulls and six with names — in addition to the 120 local tests. There are 65 limited adjustments (40 synthetics, a principal and 24 nulls), explicitly preserved as such.

## Interpretation and next experiment

No meaning of 3478 has been confirmed. An association of the creature to this number does not prove that it encodes its English spelling. The hypotheses with names are not certified parallel texts and do not count as independent validation. Copyes of Chayenne's speech in the books also do not provide semantic confirmation.

The next methodological step is to test the recovery of units with more informative controls: all the digits observed in the adjustment, more distinct contexts and explicit separation between common spellings, proper names and homophones.  These criteria need to be established before new results. The comparison between preserved spaces and non-lexical spaces requires another protocol and controls with hidden borders. We don't pick keys for how much they match the lore.

P01/P03/P05/P06 continue with outstanding main deliveries.  This round does not prove that 469 is random or meaningless, and does not close the mission.

## Play

```sh
make round23
python3 -m unittest discover -s tests -v
```

Python 3.11+ is enough for this round. The replay repeats the 120 local cases, the set, real and shuffled settings, and the independent audit, comparing the results with the published artifacts. General repository tests maintain the requirements of the previous rounds.

Artefatos principais: `data/round23_protocol.json`, `data/round23_fixtures.json`, `data/round23_summary.json`, `results/round23_qualification.json`, `results/round23_targets.json` e `results/round23_certificate_audit.json`.


Delivery validation: **229 automated tests passed**. A clean copy of the Git index played offline all adjustments and certificates without divergence. The frozen files of this copy were compared by hash to the final files; registration on `data/round23_verification.json` and log on `results/round23_offline_replay.log`. Approval of the software tests does not mean semantic qualification: the 40 synthetic searches remain limited.
