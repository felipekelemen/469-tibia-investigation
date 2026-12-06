# Round 16 — numeric groups such as words or other units

**No translation was found.** The round verified a finite dictionary of 45 numerical groups observed, tested its transfer to the 70 books and produced certificates of the cuts in the speech copies. The most useful new result is a serialization restriction: the cry of 20 digits of the librarian ends within an imported code in the six occurrences in the books. This prevents using it directly as a complete block of this stream.

## A raw copy does not automatically provide the same codes

The `78572611857643646724` scream occurs in the 12,21,24,26,30 and 56. IDs All compatible alignments of the books have been examined without selecting what would produce words. The six relevant books have an alignment each.

| IDs | Start of the cry | End of the cry | Context outside the cry, in the book |
|---|---|---|---|
| 12,21,24,30 | within code 27 | within code 43 | 2 digit before and 3 after |
| 26,56 | code border 78 | within code 43 | digit 3 after |

In the first four, the smallest surrounding section bounded by codes is:

`27 85 72 61 18 57 64 36 46 72 43`

In the other two, it's:

`78 57 26 11 08 57 64 36 46 72 43`

In these last two zeros of 08 is omitted in the imported serialization. The two different lists contain the same raw snippet of the NPC, with the sections shown. The other scream, `485611800364197`, occurs once in the 30 ID and has both ends aligned: `48 56 11 80 03 64 01 97`, with default in 01.

The neighboring digits are **context observed in the books**, not speech corrections. We did not add 2 or 3 to the NPC transcription and did not assign English letters to these lists. The finding is conditional on imported codes: they are not yet a demonstrated tokenization of the actual language.

There are 7 explicit certificates, also verified by reconstruction of the books from each code and its emission raw. The six copies are not six independent observations of meaning. The evidence restricts the hypothesis of transfer of complete blocks; it does not prove that NPCs and books have different ciphers or that the NPC transcription is wrong.

A concrete counterpoint: the isolated speech also admits the fixed pairs `78 57 26 11 85 76 43 64 67 24`, all present in the imported inventory. This does not choose a true reading; it shows why we cannot reject another segmentation or other framework of speech from the cuts in the books. None of these lists receive English gloss.

## The observed dictionary is consistent but incomplete

The inventory includes 13 records outside Chayenne's interview, with 49 numerical groups and 45 distinct values. They are groups observed between spaces or scores, not proven English words. Chayenne stayed out of this group test; this does not assume that she uses another algorithm.

The exact test of Sardinas–Patterson found **unique decodeability** for the 45 values. Although there are prefix relations, such as 67/677, no finite sequence of units of this dictionary collides with another. The algorithm explores residual states without artificial limit;12 states suffice in the complete case. An independent implementation by sets checks the method in small codebook tests, including cycles and collisions built.

When removing spaces, the 13 records return to be segmented exactly with the complete dictionary. It is consistency in the inventory itself provided to the parser, **not predicting unpublished words or translation**. A larger vocabulary can change the unique decoding property.

None of the 70 books admits complete segmentation using only these 45 groups. This rejects the completeness of this vocabulary for books, not the general hypothesis of codes of words, syllables, morphemes or concepts.

## Coverage, cost and control of copies

Four variants were frozen before the new statistics. Dynamic programming measures the smallest amount of digits without known unit. A separate codec chooses literal references or digits at the lowest cost in bits. The two measures have different objectives: coverage does not mean compression.

| Dictionary | Units | Increased concatenation coverage | Conditional savings in books | Balance paying dictionary |
|---|---:|---:|---:|---:|
| All groups | 45 | 31,73% | 41 bits | −1.213 bits |
| Length: 3 | 42 | 6,50% | 38 bits | −1.191 bits |
| Without the two screams copied | 43 | 30,84% | 0 | −1.096 bits |
| Length: 3, without shouting | 40 | 5,46% | 0 | −1.071 bits |

The high coverage of the first model comes mainly from short units such as 0, 1 and 67. We don't read them as English. Small savings of 41/38 bits occur only in the 24 and 30 IDs and disappear when removing the two predefined screams. In the 20/54 IDs of the exposed reserve there is no savings in any variant.

The codec transmits the orderly list of groups once, charging lengths and four bits per digit. Each book receives gamma length and a bit to choose raw or references. A reference costs flag+fixed width index; a literal cost flag+four bits. All bitstreams have been decoded and compared to the original numbers. It compares between these formats, without claiming optimal compression or MDL of all language.

As baseline, dictionaries of substrings chosen by frequency in 68 discovery books, with exactly the same number and lengths of inputs, save 2.194–2.733 liquid bits. They do not receive English meanings. The advantage shows that this codec takes advantage of repetitions without identifying semantics; baseline is not proof of absence of message.

Nomenclature note: the field JSON `minimum_covered_fraction` contains 1−minimum_of_digits_without_covering/total, therefore it is the **widest possible coverage** in this problem. The scope note explains this name; it is not a translated percentage estimate.

## Nulls and transfer between sources

99 controls of each family,297 dictionaries were generated in all:

- Global digit bijection only in the dictionary.
- Shading the digits within each distinct group, preserving their histograms.
- Substrings distinct from the discovery books, sampled with lengths equal to the groups.

The books remain intact, with all copies and dependencies, in each control. Each dictionary goes through the same four ablations and the same exact parser: 1.188 models evaluations. Input collations are resampled according to the protocol to preserve cardinality and lengths.

Primary statistics is the highest net balance among the four models; p=1,00 in the three families. This goal prefers the smallest dictionary, which does not save bits in books. Individually, the models with the screams give p=.01 against the two randomizations of digits and p=.64/.68 against substrings of the books themselves. The two models without the screams give p=1,00. The floor is .01 with 99 replicas. The specific matching signal is compatible with the already known copies, not with a discovered translation.

Leaving each entire source group out, only 3/13 records are completely segmented: the same cry played by Evil Eye/Elder, counted twice, and the 0 already seen in Knightmare. No new non-trivial phrase has been reconstructed. The 67538 group is shared by Avar Tar and the poll, without gloss; this reuse also does not provide meaning.

The boundary diagnostic finds 205 raw occurrences of groups of length ≥3, reduced to 73 context signatures. In 22 occurrences, both ends align in every supplied parse; 183 have no parse with both ends aligned. For example, 3478 has 18 aligned and 6 unaligned occurrences. A short match does not guarantee that the occurrence is a lexical unit. These signatures are not new independent observations.

## What has been qualified

They are 30 base passages of two authors already exposed, in two paired forms: 120 contiguous words and assembly per copy. For each passage three numerical dictionaries were created: free of prefixes, with prefixes but only decodable, and with planted ambiguity.

The parser retrieves exactly the units in 120/120 decodable cases and detects ambiguity in 60/60 planted cases. All 180 serializations return to the original numbers. The six 30 gateways pass cases. **The dictionary is provided to the parser:** this qualifies segmentation and detection of ambiguity, not inference of unknown vocabulary, key or English.

The [protocol](../data/round16_protocol.json), code and entries were frozen by hashes before the new statistics. Context certificates are a later explanation of the predefined diagnosis, without adjusting parameters or reopening the search. The corpus and sources were already exposed; there is no new English pair/numbers or independent semantic validation.

## Next decision and reproduction

P05 has gained formal consistency from an inventory and a concrete border restriction. It still needs inference with unknown units and/or independent semantic pair. Do not use the six copies of the cry as a cry from the same imported vector, nor complete the dictionary with lore words until a sentence appears. The next segmentation qualification should hide the vocabulary, measure borders, and control sharing snippets.

`make round16` regenerates the entire analysis, including 297 controls, 180 qualifying targets and 7 certified, and compares the published artifacts. `python scripts/wordcode_transfer_experiment.py --run` regenerates the main results; `python scripts/wordcode_boundary_certificates.py` regenerates the explanations. Do not exchange the published protocol via `--freeze`.

Artifacts: [transfer and codecs](../results/round16_wordcode_transfer.json), [decodability](../results/round16_decodability.json), [borders](../results/round16_boundaries.json), [certificates](../results/round16_boundary_certificates.json), [qualification](../results/round16_qualification.json).
