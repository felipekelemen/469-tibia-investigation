# Round 28 — whole in alphabetical bases in the three priority statements

Started in 21/11/2026, São Paulo time, on `5ab9a832b0614f4c2ec48dde57924d3ca7331a8e`. Consolidation completed in 22/11/2026, in the same zone.

**No new translation candidate has been found.** The 1.872 codec, frame and alphabet combinations examined do not explain an entire source of Avar Tar, Knightmare or Chayenne in the declared lexicon. The searches are complete in this finite family; they have not reached state limits. This does not reject other ciphers, words absent from lexicon or non-textual meaning.

The searcher recovered the key and all letters held-out in 532/540 synthetic controls. This result checks capacity within the provided family; it does not make the lexical detector a general 469. translator

## New hypothesis and rules

The 20–23 rounds treated digits such as letter codes or local units. Here, an entire decimal frame represents **a number**, expanded on an alphabetical basis. Thus, repeating a decimal digit does not require repeating a letter. The family is distinct from the previous ones and avoids assuming that `3222011` represents repeated units `XYYYZWW`.

| Codec | Representation | Treatment of zero integer |
| --- | --- | --- |
| Base 26 bijective | A=1...Z=26, as alphabetical numbering of columns | Invalid |
| Canon 26 base | Digits 0...25 in minimal positional representation | A 0 symbol |
| 27 base with space | 0 is space; 1...26 are letters | A literal space |

After this expansion, each letter symbol receives the same transformation:

```text
letter = (a × symbol + b) mod 26
gcd(a,26) = 1; 0 ≤ a,b < 26
```

They are 312 bijective related alphabets. They do not include all 26! alphabet permutations, multiplication of the integer, transpositions, or contextual keys.

Two frameworks have been set:

- **By numerical group:** each group is an independent integer; its edges are lexical borders. In the bases 26, there can be internal words without spaces.
- **By whole source:** groups are concatenated and read as a single integer; their original separation is treated as formatting.

This gives 3 codecs × 2 frames × 312 keys = **1.872 combinations per input**. The punctuation and the original text remain in the source artifact; we do not claim to indicate punctuation of the plaintext. Initial decimal zeros are declared numerical padding, without deleting other digits. On the basis 27, decoded spaces are preserved, including the group `0`; a source formed only by spaces is not accepted as text.

The lexicon maintains the 122.368 forms of the orthographic base of the round 23: Standard CMU and the hypothetical addition, already stated, of BONELORD. It includes names and abbreviations. We do not add lore words after examining the outputs. In the bases 26, an exact graph counts all divisions in words; in the base 27, only the effectively decoded spaces establish these divisions.

[Protocol](../data/round28_protocol.json) and [input manifesto](../data/round28_experiment_manifest.json) were fixed before the adjustments. We started with Knightmare because its seven groups and isolated zero discriminate the arithmetic rules, regardless of a desired reading.

## Controls with known English

We use *The Scarlet Letter*, by Nathaniel Hawthorne, and *Little Women*, by Louisa May Alcott, new authors in the project controls. The main Gutenberg returned HTTP 503; the public mirrors GITenberg were fixed by commit and SHA256. Complete texts and their warnings were preserved in [round28_reference](../data/round28_reference/SOURCES.json).

We selected 90 windows without overlapping positions, 15 per author in each profile. The selection considers only the length and presence of the training words in the lexicon; the held-out words are not filtered by the lexicon. Profiles approximate target lengths without reproducing exactly all decimal extensions: seven short words for Knightmare, ten for Avar and two parts of five and two words for Chayenne.

The same windows were paired between six configurations, producing 540 adjustments with hidden keys. They are **90 snippets, not 540 independent sources**. On the basis 26 canonical, we condition the choice of the key to avoid an initial zero symbol that would lose information. The qualification of this codec is valid in this domain; it does not solve the recovery of omitted initial letters.

Each setting lists all the 312 keys, preserving those compatible with the training. A held-out letter only gets certificate if all of them agree. The goal is at least 27/30 cases with 95% of correctly certified letters and no wrong certified letter in each cell separately.

| Codec / framework | Knightmare Profile | Avar Profile | Chayenne Profile |
| --- | ---: | ---: | ---: |
| Bijective 26 / groups | 30/30 | 30/30 | 30/30 |
| Bijective 26 / entire source | 29/30 | 30/30 | 27/30 |
| Canonic 26 / groups | 30/30 | 30/30 | 30/30 |
| Canonic 26 / entire source | 29/30 | 30/30 | 27/30 |
| Base 27 / groups | 30/30 | 30/30 | 30/30 |
| Base 27 / entire source | 30/30 | 30/30 | 30/30 |

The 18 cells passed the criterion of **letters with known codec/frame**. The true key remained among the solutions in 540/540 adjustments; in 532 it was unique and recovered the entire held-out string. The other eight are preserved ambiguity without wrong certified letters.

Word recovery is another measure: only **216/540** Word sequences were determined in a unique and correct way. The 27, base that transmits spaces, hit the 180; the two 26 databases hit 36/360. No base cell 26 qualifies automatic border recovery. There was also no selection rating between unknown families or general English recognition. [Results per case](../results/round28_qualification.json).

The audit confirmed the positions directly in the fixed texts. No held-out sequence reappears entire in the training of the case itself. A short pair of Chayenne profile words appears in the training of another case, with independent key. [auditable summary](../results/round28_summary.json) records this repetition; we do not claim the absence of common phrases between authors or cases.

## Results in the statements

Transcripts are the versions already checked in previous rounds, fixed by hash. We did not get a new official number/English pair in this round.

| Source | Compatible by groups, three codecs | Compatible by whole source, three codecs |
| --- | ---: | ---: |
| Knightmare, seven groups | 0 | 0 |
| Avar Tar, 20 groups | 0 | 0 |
| Chayenne, 36+13 digits | 0 | 0 |

They also ended with no keys the discovery adjustments of the first ten groups of Avar and the first 36 Chayenne digits in the three codecs per groups. Therefore, there was no key to predicting their held-out parts. This is the absence of an adjusted candidate, not a predicted translation and later refuted.

In the entire source frame, we do not cut the decimal integer in prefix and suffix to simulate a reserve: converting a base number does not preserve such cuts.  This framework uses the entire source as a diagnosis and could only predict other sources. No key survived or individually; the shared key and separate keys hypothesis did not match.

The code counts 12 bits for the configuration/shared key field or 36 for three separate settings. It is only parameter count; rules out program, lexicon and data, and **not** is a MDL comparison of authorship.

The 18 complete searches and six prefix searches total **7.488 key cases**. Each rejected key has its first contradiction registered in [round28_targets.json](../results/round28_targets.json). A second implementation uses length intervals and sum of powers instead of decoder divisions, as well as reverse dynamic programming instead of lexical trie. It confirmed the 7.488 cases, including all rejections: [certificates](../results/round28_certificates.json). It is internal independent implementation verification, not third-party review.

## Controls and model selection

We performed 99 joint replicas of each of the four controls, always repeating the 1.872 combinations in each of the three sources. All preserve group lengths; the other invariants vary according to the generator. All 99 results by source were different and changed the original data.

| Control | Additional properties | Replicas with some complete lexical adjustment |
| --- | --- | ---: |
| Uniform digits | Layout/length only | 33/99 |
| Global shuffle | Total histogram of digits | 27/99 |
| Shuffle of each distinct group | Histograms per group and repeated groups | 24/99 |
| Excerpts from books | Real substrings of the same length; repetitions reuse the same sample | 22/99 |

In the last control, we drew an eligible book among the 70 and then a position. These books are exposed and related by copies; they are not semantic reserves.

The fixed statistic maximizes, among all settings, how many of the three sources are completely segmentable in the lexicon with the same configuration. The real value was zero; the controls had zero or one, never two or three. The top tail with correction +1 was **1,0 in all four controls**. This is not probability of meaning, English or no meaning.

The 106 lexical sockets between 396 replicas demonstrate fitting opportunities under these generators. We do not call them translations nor promote a lexical score semantic validation. The complete selection is in the [results of the controls](../results/round28_nulls.json).

## Copies, names and decision

We reconfirmed 11 occurrences of the first part of Chayenne and nine of the second in the books. These copies do not provide independent plaintexts. Since there was no surviving configuration of the entire source, none was forwarded for decoding of the 70 books as transfer test.

In this family, `3478` produces at most three symbols before the affine alphabet; BEHOLDER and BONELORD have eight letters. Therefore, none of these settings can literally translate this isolated frame into one of the names. The conclusion is valid for this conversion and does not reject an identifier, word code or contextual reference to the creature. The historical decisions of the 25–26 rounds and the suspension of matrix expansion remain.

**Catalogue of new semantic candidates: empty.** Community proposals audited in the round 24 were not taken as ground truth and did not receive new validation. We don't correct exits, insert lore words, or choose anagrams.

We shut down the finite family in the declared frameworks and lexicon. We do not exclude vocabulary outside the CMU, other bases, arbitrary alphabets or other mechanisms. The mission follows **inconclusive**. R29 remains, comparison with textual/nontextual/mixed generators, and R30, award and replication. An explanation without text will still require origin of the original process to be confirmed.

## Reproduction

```bash
make test
make round28
make round28-full
```

The short replay checks hashes, repeats all real adjustments and independent audit, checks the first positive control and the invariants/aggregations of all replicas. The complete also repeats the positive 540 and the 396 control sets. The required sources are versioned; there is no need to access the network. `round28_summary.py` remakes the aggregation and audit of copies between synthetic snippets, without changing criteria or adjusting keys.

**279 automated tests** and `make round28` have passed. 540 positive adjustments and 396 control sets have been executed to produce the results; we do not repeat this entire battery during consolidation. The short replay has re-implemented all real cases and their independent certificates. Details in [round28_verification.json](../results/round28_verification.json).

The decisions are in [round28_decisions.json](../data/round28_decisions.json), with H110–H112 in the hypothesis log. [updated progress](../data/plan_progress_round28.json) maintains two planned steps: R29 and R30, with no promise of solution in these two steps.
