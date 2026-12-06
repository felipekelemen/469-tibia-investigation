# Round 20 — direct search for English in Avar Tar, Knightmare and Chayenne

**No verifiable translation found.** This round searched for keys to an integral mechanism of digits into English in the three priority texts. It did not depend on the imported layer of the books. The actual searches ended without reaching the calculation limits and without finding key in the family and vocabulary specified below.

## Tested translation family

We tested seven letter encodings: ordinals A=0 and A=1, each in compact decimal or with two digits; capital ASCII; compact tiny ASCII or with three digits. After converting the letters, a fixed permutation of the ten digits can exchange any digit for another. The same map should explain all the fragments used in the adjustment. They are up to 10! permutations by convention, solved by restrictions without having to go through each key.

The vocabulary contains **7.713 words** taken from *The Secret Garden* and *My Man Jeeves*, with deterministic box normalization and apostrophes. A and I are the only words in a letter. We do not add Tibia's names or chosen terms to complete a sentence. Compact ciphers can have more than one letter segmentation: they all remain possible. There is no change in letters, error correction or selection of a phrase because it seems appropriate to lore.

The negative result is conditioned to this vocabulary, to the seven codecs, to the fixed bijective permutation and to the assumed borders. Does not rule out other ciphers, missing names, syllables, word codes, homophony, state or text in another language. A word outside the dictionary may be enough to prevent an adjustment.

## Avar Tar and Knightmare: Search with spaces

For Avar Tar, we used the first ten groups to discover the key and reserve the other ten for transfer. For Knightmare, we used its seven groups and planned to apply the same key to the poem and Chayenne. The entire poem was examined separately as a diagnosis; this adjustment would not validate the test with prefix. The texts and their transcripts were already known in previous rounds.

| Adjustment | Households examined | Compatible keys | Search complete |
| --- | ---: | ---: | --- |
| First ten groups of Avar Tar | 7 | 0 | Yes |
| Seven groups of Knightmare | 7 | 0 | Yes |
| Twenty groups of Avar Tar, diagnosis | 7 | 0 | Yes |

No key has reached the transfer stage. Empty fields at this stage mean no adjusted key, no failure of an independent prediction. Nor have we counted the second half of Avar Tar as independent confirmation of rejection based on the first half.

In Avar Tar, certain groups do not even have a compatible word in the dictionary under compact conventions, before imposing a common key. In Knightmare, each isolated group has candidates in the two compact ordinal conventions; however, no key explains all together. This contrast shows why isolated English sockets are not enough to translate the speech.

420 synthetic examples were executed, with seven or twenty words of adjustment and seven next words held-out. The texts came from Baum and Barrie, authors different from the two used for vocabulary, but already used in previous rounds. The adjustment snippets were conditioned to contain words from the dictionary; the following were not filtered. Treches may overlap and do not represent 420 independent sources.

All adjustments ended and preserved the true key. The 14 cells passed the previously registered criterion: at least 90% of the held-out words present in the dictionary recovered in a single way, without wrong singleton. This success is lexical and conditioned to the family provided in the benchmark. It does not qualify general detection of English or choice between unknown families.

The difference between decoding letters and imposing words is material: in the compact ordinal variants, only 9–34 of the 210 words per cell had unique literal reading without the dictionary, even with this good lexical recovery. Ambiguities are preserved in the result, not hidden by a score.

In **396 negative controls** —99 per text and by type — there were also no keys. One type shuffles all digits and restores the original lengths; the other one shuffles each distinct group, preserving its counts and repetitions. Global renaming of digits preserved key counts, as expected by construction. These controls do not indicate that the actual texts are random.

## Chayenne: direct attack without internal spaces

After the previous result, we recorded a second protocol for Chayenne. We kept the vocabulary and the seven families, allowing any division into words within each numerical part. The separation marked by emoticons was treated as a possible boundary between words; this is an explicit hypothesis. The key is shared between the two parts. The algorithm seeks divisions and key simultaneously, without providing the English phrase.

| Convention | States visited | Compatible keys | Search complete |
| --- | ---: | ---: | --- |
| A=0 compact | 3.184 | 0 | Yes |
| A=0 with two digits | 9 | 0 | Yes |
| A=1 compact | 2.441 | 0 | Yes |
| A=1 with two digits | 2 | 0 | Yes |
| Capital ASCII | 9 | 0 | Yes |
| Small compact ASCII | 1 | 0 | Yes |
| Small three-digit ASCII | 1 | 0 | Yes |

The limit was 10.000 states and 1.000 maps per family. No real search was truncated. In fixed width conventions, the lengths of the fragments already strongly restrict the possibility of encoding.

**70 synthetic examples**, ten per family, have hidden the internal spaces of two fragments of three words each. They all ended up with the true key between the solutions. This checks retention, without stating a single key or phrase; the six terms were conditioned to the dictionary. They are not poems of independent meaning nor qualify all possible lengths.

We also run **38 negative controls**:19 shuffles within the parts and 19 pairs of fragments taken from the 68 discovery books, with the same lengths 36 and 13. All finished without key. Copied controls include the repetitive structure of the corpus. No translation statistics were attributed to these results.

## Review of sources and implication

The transcripts consulted on Tibia Wiki and TibiaSecrets preserve the numbers of the poem. Avar Tar's comment describes the passage as a poem; it does not provide its translation. Chayenne's interview and Knightmare's speech remain without authenticated parallel English text in the sources used.

The search also located thematic reconstructions of the poem and a community codebook that attributes words to Knightmare's speech. We do not use them as true plaintext: there is no independent derivation that predicts new messages. The repetition of an assignment in repositories does not authenticate it. URLs and scope of the review are listed in `data/source_review_round20.json`.

## Reproduction and next steps

```
make test
make round20
```

The project has **198 automated tests**. The scripts check the manifests, reexecut 490 synthetic fixtures, real adjustments and 434 negative control sets. The primary and secondary protocols were frozen at different times, both before their respective results. No new or full-body page capture is required for offline replay.

Priority goes to mechanisms capable of representing larger units or varying by context. For the next tests:

1. Avar Tar: Test an explicit family of syllable/morphome codes that simultaneously explain repeated groups and endings with 639. Require synthetic qualification with hidden vocabulary before assigning English; use the external occurrence of 67538 in the survey as transfer restriction, without assuming meaning.
2. Knightmare: test variable or contextual codes with a single rule for the seven groups, reserving other lines for transfer. Any proposed reading should explain why it works outside the phrase used to adjust it.
3. Chayenne: keep the two fragments as a transfer test and identify all excerpts from the books that need to receive the same literal output under a proposed key. Their known copies do not create independent validation.

The four largest deliveries P01/P03/P05/P06 remain open. The advance of this round is a comprehensive search executed and limited with precision, not a new translation or proof of no meaning.
