# Round 44 — discovering words with a completely unknown alphabet

**We did not find a reliable translation.** We performed a new attack to discover English and key together, without providing a desired phrase nor requiring a official gloss. Avar Tar is incompatible with the defined family; Knightmare admits many lexical readings without identifying a message. [plan v4](mission_plan_v4.md) adopts local translations of high confidence as a sufficient objective. The plan v3 remains a historical record.

## Hypothesis and difference in relation to previous work

Each decimal group is an integer that represents a word on the basis of 26. Your digits on this basis receive letters for an unknown permutation, constant throughout the message. Canonic and bijective representation, in normal and inverted order, is examined. The isolated zero is a symbol in the canonical; it is invalid in the biject. An exception is not invented to erase it.

The R28 examined 312 related alphabets. Here, the keyspace includes all **26! permutations**, implicitly searched for by exact restrictions between words. We do not enumerate 26! keys one by one. The border of one word per group is a more restricted assumption than the possibility of internal words allowed in the R28; therefore, this round does not encompass that whole family.

The lexicon retains the 122.368 standard forms of the CMU, including names, abbreviations and hypothetical addition BONELORD already declared. No word of the lore was added after seeing the outputs. The first ten groups of Avar were also adjusted separately, with previously defined transfer to the other groups and other sources, if there was compatible key.

[Protocol](../data/round44_protocol.json), [40 text and 160 encodings](../data/round44_fixtures.json) and [execution hashes](../data/round44_execution_manifest.json) were fixed before the actual searches. Adjusted limits: 100.000 nodes or 1.000 readings. A limit is never called incompatibility. Observed readings are counted, not indistinguishable permutations of letters that do not appear.

## Real Attack Capability

We have selected 20 long windows and 20 short, without overlapping positions, in *The Scarlet Letter* and *Little Women*. The scorer sources are another four works. The full text of each window does not appear in the scorer sources. The windows are continuous prose, not necessarily complete sentences.

Each window has been encoded in the four settings. This produces 160 settings, but are **40 texts**, not 160 independent observations. The four versions preserve the same restrictions of letters and have had equal results per profile. The true alphabet is not input of the solver.

| Profile, by configuration | True text found | Unique and correct | First among those found | Search complete |
| --- | ---: | ---: | ---: | ---: |
| 20 words, 70–105 letters | 20/20 | 2/20 | 17/20 | 20/20 |
| 7 words, 17–25 letters | 1/20 | 0/20 | 0/20 | 0/20 |

All short adjustments reached 1.000 readings.  Find the truth in only one of them **does not rule out** its presence in the untraveled parts. The unigram/bigram model ranks only the outputs found; it does not calculate a global maximum or a probability of the translation being correct. Long controls are sufficient to demonstrate recovery in part of this domain; short ones show that this method does not qualify the semantic choice of Knightmare.

## Speech and control results

| Entry | Normal canonical | Inverted canonical | Normal Bijective | Inverted Bijective |
| --- | --- | --- | --- | --- |
| Avar Tar, 20 groups | Incompatible | Incompatible | Incompatible | Incompatible |
| Avar Tar, first 10 | Incompatible | Incompatible | Incompatible | Incompatible |
| Knightmare | ≥1.000 readings | ≥1.000 readings | Invalid zero | Invalid zero |

All of Avar's incompatibilities ended without reaching limits. As there was no key in the prefix, there is no transfer to his other ten words, Knightmare or Chayenne. The long Chayenne fragments **were not rejected by size**: we do not assume that each entire fragment is a word. There is no new reading of the books in this round.

Literal examples of the top found for Knightmare, **not translations**:

```text
HAS TO HUNG HELD HAD I MY
WAS TO BUDS HERS HAS I MY
```

These examples illustrate the limitation of gathering compatible words: they do not form a convincing English message or offer confirmation in lore. Keys and other outputs are in the [real results](../results/round44_targets.json). It is not said that they are the best ways out of all possible solutions.

We repeat the entire search, with the four variants, in 396 control messages: 99 internal shuffles and 99 uniform sequences per source. We keep lengths, repetitions of groups and the isolated zero; shuffles also keep the digits of each group. Different groups can collide by chance: only the original repetitions are imposed.

| Control | Messages with some lexical reading | Can not open message |
| --- | ---: | ---: |
| Avar, shuffled digits | 0/99 | 0/99 |
| Avar, uniform digits | 0/99 | 1/99 |
| Knightmare, shuffled digits | 99/99 | 0/99 |
| Knightmare, uniform digits | 99/99 | 0/99 |

They are 1.584 control settings. Two guidelines of an Avar control have reached the limit of nodes. In Knightmare controls, 391 adjustments have reached 1.000 readings, five have been incompatible and 396 have had invalid zero. All 198 Knightmare controls have at least one read in some configuration. Therefore, lexical compatibility does not distinguish the actual speech of these controls. This measure is not a meaning test nor a semantic p-value.

## checks and limits

The solver agreed with an oracle of all injections in 400 small cases. A second implementation, with dictionaries and lists instead of bit sets, agreed with another batch of 200 cases and confirmed the full four negatives of Avar. She examined 7.264.342, 90.694, 3.175.722 and 81.896 candidates, respectively; this is not the complete number of keys. Numerical conversion was also compared with the previous implementation.

A later diagnostic attempt to obtain a minimum subset of words failed: its fixed order verifier reached 5.000.001 attempts. The [of this limitation](../data/round44_diagnostic_attempt.json) record and its code were preserved. We do not claim minimum certificate. Alternative verification uses the entire messages and selection of the most restricted variable. Failure did not change the frozen results of the main attack.

The negative is for **one word per group, these two codecs, these two directions, a global permutation and this lexicon**. No rules out multiple words per group, absent vocabulary, another language, homophony, state or transposition. The actual texts were already exposed; the predicted transfer would not be a blind semantic validation. Nor is there new evidence of nontextual origin.

Reproduction: `make round44` audita artifacts, inputs, testimonials and the second implementation; `make round44-full` repeats all searches and controls. The next priority attack is unknown internal segmentation, keeping alphabet shared and accounting for competing readings.

Reproduction in one copy only of the public files repeated the results and passed the **380 tests**. Were 131,8 seconds for full playback of this round and 18,6 seconds for the suite, on this machine. It is a clean execution in the same environment, not a review by external researchers.
