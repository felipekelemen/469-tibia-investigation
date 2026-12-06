# P01 and P05 — source inventory and validation feasibility

**Completed execution: extended inventory and measured dependencies; no new plaintext certified and no promoted translation.** The analysis uses fixed local transcripts of s2ward, previous audit of sources and standard books. It does not represent new client-independent capture or new authentication of all original pages. URLs, lines, hashes and boundaries are in the JSONs.

## Inventory effectively examined

`data/source_validation_inventory.json` contains 16 samples: 15 game content candidates/developers and a hexadecimal control excludedThe new entries include the screams of Evil Eye and Elder Bonelord, two screams from the librarian, the question of Your True Colour by 2012, Secret Library numbers of 2018, option C of the survey 2020 and three nominal/tuboo anchors. The poll does not receive translation based on the answers of the other alternatives.

The date of occurrence shall be maintained according to the assignment of the transcription.  Catch dates and unchecked versions are `null`; one version of the game is not inferred by year alone. All samples were already public and known upstream: **zero new blind prospective tests** were obtained by this inventory.

| Sample | Digits | Complete occurrences in books |
|---|---:|---:|
| Chayenne, part 1 |36|11|
| Chayenne, part 2 |13|9|
| Knightmare |24|0|
| Avar Tar |115|0|
| Evil Eye / same scream of Elder Bonelord |9|0|
| Another cry from Elder Bonelord |11|0|
| Librarian, `485611800364197` |15|1|
| Librarian, `78572611857643646724` |20|6|
| Your True Colour 2012 |21|0|
| Secret Library 2018 |10|0|
| 2020, poll option C |26|0|

They are exact matches in original digits, without crossing book borders. Coverage by 8, 12, 16 and 24 digits has also been recorded. Short `1` and `0` tokens appear trivially; this is not lexical information. Absence of the complete string does not imply absence of transformed reuse, distinct cipher or semantic independence.

The relevant additional discovery is that the librarian's two screams also reuse the books. Therefore, the “NPC” category cannot be taken as synonymous with a word system separated from the books. The relationship needs to be modeled by source and sample.

## Projections for the intermediate layer

A projection was accepted only when an integral occurrence coincided with the boundaries of the tokens registered in a book whose alignment of zeros is unique (`alignment_count_capped_2 == 1`). This avoids inventing a new segmentation to make a phrase fit the table.

The first part of Chayenne has an admissible projection in this criterion; the librarian's first cry as well. The other occurrences do not satisfy the joint conditions of single alignment and full border.  This is not a fault of a cipher: it just prevents presenting a conditioned projection as if it were unambiguous. The inherited sequences are arbitrary labels, not translations. The analysis does not modify the table or choose English alignment.

## Is it possible to divide the books into three parts without an exact leak?

Components are formed transitively: if A shares a k-gram with B and B with C, the three remain together, even if A and C do not match directly. A threshold was not chosen after observing language scores.

| Threshold in row symbols 0 | Component sizes | Codes in components | Three parts not empty? |
|---|---|---|---|
|8|68, 2|5668, 61|**Unfeasible**|
|12|66, 2, 1, 1|5553, 61, 60, 55|Viable only for that exact threshold|
|16|65, 2, 1, 1, 1|5462, 61, 60, 91, 55|Viable only for that exact threshold|
|24|53, 3, 2 and 12 alone|Largest component: 4601|Viable only for that exact threshold|

The report also keeps components by thresholds in original digits. With 8 and 12 digits, the 70 books remain connected; the separation by this criterion is unfeasible. In the symbolic layer, allowing smaller coincidences than 12 symbols already produces small components, but it does not show independence: most of the corpus is still in the giant component, the test sets would be tiny and the actual RW representation 0 was learned upstream with the entire corpus. **A new confirmatory holdout was not created.**

## P05: code per word and identity

Leave-source-out screening of the inventory was done, recording repeated numerical groups in other sources and samples that reuse books. No division has an official long number/plaintext pair to evaluate the meaning.

Community interpretations “look at you”, “let me see you” and “be a wit than a foot” are recorded only as hypotheses. They were not used as training labels nor as truth to score the same table. References to `486486`, `1` and the `0` taboo are name, entity or context anchors in the transcription, not official dictionary of English phrases.

Result of semantic port: **BLOCKED_SEMANTIC_IDENTIFICATION**. You can consistently rename each latent word/concept and preserve all numerical repetitions; without external labels, structure does not identify the meanings. This does not prevent you from proposing a codebook, but prevents you from validating it against your own output or stating single translation. No sentence has received new repairs, anagrams or gloss in this execution.

## Reproduction and next authorised steps

```sh
python scripts/source_validation_inventory.py
python -m unittest discover -s tests -p test_source_validation_inventory.py -v
```

Four tests passed: transitivity that prevents a three-part division, prevention of artificial junctions between books, requirement of borders and unique alignment for projection and regression of Chayenne reuse.

The next batch of sources should look for really independent transcripts/captures and attested glosses, keeping the separation between external attestation of known numbers and new content. Without this, the work P05 continues a structural search with multiple possible interpretations, not a confirmatory translation test. P02 can advance in external positives without depending on this blocking of sources.
