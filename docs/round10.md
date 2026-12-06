# Tenth round: sources by modality and Kharos' external book

**No translation was found.** A fragment-based parser retrieved exactly the codes of all positive controls, but did not reconstruct Kharos's external book. The contrast between digit copy and copy of imported units exposes a concrete limitation of the transfer of tokenization. Speech sources, names, interviews and poems were reviewed without obtaining a new long pair explicitly certified.

## External text and source

The book [5159564611](https://www.tibiawiki.com.br/wiki/5159564611_%28Book%29) has **137 digits** and is associated by the wiki with Kharos/Ferumbras Citadel. The textual view, indicated revision 403186, fully matches the additional entry in `s2ward/data/books_sorted_unique_with_kharos.json`. It is neither of the 70 normalized Hellgate texts nor an integral substring of any of them.

This is an additional text for this experiment, already public and known upstream, not a new discovery in the game or a blind test. Parts of your digits occur in the training books. The wiki does not provide parallel English, and your local/version metadata have not been authenticated directly to the client. Source, commit and hashes are in `data/external_book_round10.json`.

## Copy parser with code borders

We built a dictionary using only the 70 books and their imported codes. All compatible 79 alignments were considered.

- it is wholly within a source book;
- starts and ends at code borders in that alignment;
- contains 8–96 raw digits;
- preserves all distinct code sequences that produce the same raw.

The dictionary has 89.665 strings and 89.887 code variants. The parser only receives the target digits; it does not receive its tokenization, number of symbols or zero positions. Minimize first uncovered digits and then number of fragments.  This is a fixed structural criterion, not a complete MDL or linguistic score.  Residues are left uninterpreted; letters are not inserted. All optimal alternatives are preserved up to the limit of 512 streams; reaching the limit prevents claiming uniqueness. No limit has been reached on the target.

The primary threshold of 16 digits and 8/12 sensitivities were frozen before the results.  Only an integral, unique reconstruction with the past positive gate could receive the V4 key fixed as an exploratory literal display. No new key has been set or chosen a path because it looks English.

## Positive controls and limits

Each of the 30 fixtures uses eight English motifs of 64 letters, random homophonic 99 cipher codes and IID omission of zeros. The target reorganizes four full raw motifs, with hidden borders to the parser. The authors Baum/Barrie had already been opened in previous studies: they are parser capacity controls, no new English coherence qualification.

The parser recovers **30/30 exact and unique streams in each threshold**. They are 30 matched contents in three thresholds, not 90 independent texts. The gate 27/30 passes to this exact copy condition. This does not qualify unknown key decryption or texts that do not preserve these units.

Three conditions were also performed per fixture/threshold:

|Control|Average fraction of uncovered digits, threshold 16|
|---|---:|
|Digit shuffling|100%|
|8 block shuffle digits|98,53%|
|Other order of full reasons|0%|

These 270 controls preserve length and frequency of digits. The last condition remains reconstructable because it preserves the reasons; this shows why copy coverage does not evaluate the coherence of the order or the meaning of a message. Reasons may contain true prose even reorganized.

## Result in the book of Kharos

|Minimum digits per fragment|Digits without reconstruction|Copied fragments|
|---|---:|---:|
|8|27/137|8|
|12|28/137|7|
|16 — primary|81/137|3|

The method passed the delimited positives and failed to obtain integral reconstruction of the target. **An English sequence was not produced for this book.** Complete the residuals with letters or choose another segmentation by English would violate the defined gate. The result does not prove a distinct cipher: there may be cuts, junctions, changes or borders other than the imported reconstruction.

There is external content, but also substantial leak. Between your raw windows, 67/130 long 8 and 15/122 long 16 already appear in Hellgate. For length 24, one of the 114 windows appears. This does not make the windows remaining independent observations or new plaintext attested.

## Subsequent diagnosis: copy digits without borders

After opening the result, we recorded a separate diagnosis, identified as exploratory: allow fragments in any position of the texts, without inheriting codes. With the same maximum 96:

|Minimum raw|Residue with code borders|Residue without frontiers|
|---|---:|---:|
|8|27|24|
|12|28|24|
|16|81|64|

Allowing fragments of a digit, all text can be trivially covered. The useful information is the minimum of parts: **14 fragments** cover the 137 digits.  Against 99 digits shuffles and 99 blocks of eight, the averages were 50,30 and 24,61 parts; the bottom tail exploratory ranks were 0,01 in both controls.  This measures the reuse/order of digits, not semantics. It is not confirmatory validation: the diagnosis came after the opening of the target.

In the representative coverage of 14 pieces, **seven have no occurrence that starts and ends at code borders**, considering all books and all alignments. The 16 target digits prefix itself is an example. It is not inferred that this is the historical edition made by the author: many occurrences can serve as witnesses of the same passage.

This contrast requires distinguishing raw copy and transfer from imported codes. It does not universally reject the table, nor does it prove that the text is meaningless. Encrypted texts can be cut into units, and another tokenization or fragment context can resolve part of the difference.

## Review of meanings by modality

The inventory of `data/source_review_round10.json` records 11 input from sources with separate access and reach. Main results:

- The [Chayenne interview](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/) has been reread: the answer contains the numbers and emoticons, without an English translation to the answer. The fragments remain reused in the books.
- The transcription of [A Wrinkled Bonelord](https://www.tibiawiki.com.br/wiki/A_Wrinkled_Bonelord) associates `1` to Tibia and gives `486486` as its own name. They are reference anchors, not licenses to translate each internal 1 digit into books or convert the numeric name into the English NPC title. The reaction to `0` is taboo context.
- The [Bonelord/Nostalgia](https://www.tibiawiki.com.br/wiki/Bonelord_%28Nostalgia%29) catalog associates `3478` with the creature. The note on name correction in 2023 is a wiki claim; we did not obtain primary ad in the delimited official search. The reference to the creature does not determine a general lexical translation of `3478`.
- [Elder Bonelord](https://www.tibiawiki.com.br/wiki/Elder_Bonelord) has listed English and numerical sounds, without explicit pairing. The presence of the two types does not authenticate the community reading of each number.
- In the transcription of [Avar Tar](https://www.tibiawiki.com.br/wiki/Avar_Tar), the English comment follows the poem, but is not presented as its translation. The character's reputation also does not prove that the numbers are false.
- In [interview assigned to Knightmare](https://forums.tibiabr.com/threads/378403-TibiaBR-entrevista-Knightmare), the indexed excerpt discusses the orc language and then tells a fictional story about a beholder writing texts. It does not provide a decoder or proof of no meaning in 469. The direct opening was in 403.
- The numerical option of the 2020 poll remains untranslated in the examined sources; the other alternatives do not provide its plaintext. A GET HTTPS direct to the official address returned 403, beyond the unavailability of the web tool. The status and hash of the response are in `results/official_poll_http_round10.json`; this failure of access does not prove the absence of a translation into unaccessed material.

These queries do not make transcripts authenticated catch of the game. Unavailable pages are coverage limits. **No new long pair explicitly certified number/English was found in this set**, without stating nonexistent in all possible sources.

## Relationships between numerical words, without assigning meanings

A [indexed Community discussion](https://www.reddit.com/r/TibiaMMO/comments/1u1i3ag/avar_tars_469_poem_seems_to_contain_scrambled/) motivated a separate test of Knightmare's words and the poem. The criterion counts entire words of at least three digits with the same multiset:

|Knightmare|Avar Tar|Relation demonstrated|
|---|---|---|
|3478|4378|Same digits, other order|
|345|453|Same digits, other order|

No pair is literal reversal: the reversion of `3478` is `8743`, and that of `345` is `543`. Calling these reversion relations would be to test an algorithm different from what the data shows. The entire token `67538` is also shared between the poem and the numerical option of the poll; we do not infer its translation by the theme.

Global renamings of non-zero digits were performed 999, maintaining zero, lengths, repetitions and multiplicity pattern. The top exploratory rank was 0,001. In other 999 permutations within each word, preserving exactly their digits, the statistic is invariable and the rank is 1,0. The first control shows association with the specific labels; the second makes it clear that the criterion does not distinguish ordering rules between anagrams. Correspondences were selected by the community before the test, without correction for all previously sought relationships.

This records a local numerical relationship, not equal meanings, algorithm sharing or translation. No English word has been ascribed to peers.  Result and exploratory plan are in `results/npc_digit_relation_audit.json` and `data/npc_digit_relation_plan.json`.

## History and next decision

Historical searches found indexed references to a discussion of 2008 and a later observation about a stack seems to have five skulls and reveal six when inspecting. The old discussion routes were not accessible; the later page had partial reading and then 403 in focused searches. We did not authenticate image of the room, count or transition in 2010. P06 remains open; the attempt to resolve human player verification of the previous round was not repeated.

The priority goes to a sample with plaintext explicitly attested or a serialization rule that can be verified outside the copied excerpts. The copy parser is available as a limited component. Plausible English in reused fragments alone does not satisfy the mission.

```sh
make round10
make test
```

108 tests have passed. Verification is offline and preserves frozen artifacts. Complete results: `results/copy_parser_experiment.json`, `results/kharos_copy_diagnosis.json` and `results/kharos_boundary_audit.json`.
