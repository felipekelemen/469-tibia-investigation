# Ninth round: zero states, metadata and historical evidence attempt

**No translation was found.** We tested 18 additional zero-rule families, with lengths and changing states throughout the book. All of them are incompatible with imported codes. The audit also identified a community field incorrectly described as physical position. A historical recording was opened in the browser, but the content was behind human verification; no picture of the skull room was examined.

## Metadata audited before seed testing

Arturo's README describes `book_positions.json` as a physical position in the game. The code that produces it uses `master.find(books[i])` and records book index, string offset and length. **It is position in a textual reconstruction, not geographically coordinated.** Of the 70 entries, 56 have offset -1. None of the 70 matches the search in the `master_text.txt` currently versioned, showing also an inconsistency between these artifacts. This does not validate the reconstructed narrative or indicates hidden coordinates.

This file was excluded as location seed. Evidence comes from [offset generator](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/blob/007dcf1707acc9b991642e68bcac08214a5bb38c/scripts/experimental/master_text.py) and [DATA READM](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/blob/007dcf1707acc9b991642e68bcac08214a5bb38c/data/README.md), in the fixed commit. Small snapshots, MIT license and hashes have been preserved in `data/metadata_reference/` for offline playback.

The distinct file `bookcase_mapping.json` was checked with a parser independent of the textual list: **71 occurrences, 70 unique texts and 40 bookcases**, with full match of digits. The same text, book 61, occurs on the shelves listed as 19 and 26. We kept both occurrences, without choosing a convenient location or separating copies between training/test.

The numbers of the shelves are ordered categories of a community listing, without x/y/z authentication per book. TIBN numbers from another wiki can use a different scheme; we do not treat them as the same scale or as position contradiction. Numeric labels of the books were also not accepted as plaintext or metadata independent of writing itself.

## Limited external corrosion

The accessible transcription of [0943435084](https://www.tibiawiki.com.br/wiki/0943435084_%28Book%29), indicated revision 403238, coincides with the 150 digits with the 30. A book of [9521991184](https://www.tibiawiki.com.br/wiki/9521991184_%28Book%29), 403321, review coincides with the 151 digits with the book 64. This corroborates the initial writing difference discussed in the 8, round without confirming the latent codes.

The first came from the indexed snippet, as the direct opening returned 403; the second came from an indexed textual view of the page. These mechanisms are not authenticated raw capture of the game. Wikis and repositories can share transcripts, so no new blind semantic tests or glosses have emerged. URLs, method, specified revisions and exact comparisons are in `data/metadata_web_evidence.json`.

## State and length: frozen test

In each family we ask if there is any Boolean table which, receiving the current code and the declared state, choose the zeros in order to produce the digits. It was not used English, creature name or lore score.

The state is calculated before the current decision. In the written digit counters, it changes according to alignment; each complete path was considered with its own states. One of the nine ambiguous restorations was not frozen. The test maintains dependence between decisions and can exclude a family by contradiction in the same book or among all compatible book options.

|Family|Quantity|Result|
|---|---:|---|
|Code + code length/gross 2/4/16 modulo|6|Incompatible|
|32, modulo code counter initiated by code length|1|Incompatible|
|Written digit counters modulo 16/32, started by length|3|Incompatible|
|Sum of previous code 16, modulo started by length|2|Incompatible|
|XOR of the previous 16, modulo started by length|2|Incompatible|
|Length parity + cell 16 + block parity|1|Incompatible|
|Ordinal shelf modulo 16, with constant state/sum/counter raw|3|Incompatible|

There were 16 forced contradictions between book options and two families without any internal alignment compatible with a book. No alignment or search limit has been reached. The exact certificates and entries are in `results/zero_state_constraints.json`.

Lengths require care:

- **Gross length:** observable in digits.  Using it as the final seed defines a possibly non-causal restriction; a encoder would need to resolve the consistency of the length it produces itself.
- **Length in codes:** derives from imported tokenization. It is extra information in a raw→text test, not a frontier already recovered by the algorithm.
- **Ordinal shelf:** Conditional community metadata, not authenticated physical position. Models use 69 discovery occurrences, including copy of the book 61, but continue only 68 discovery contents.

Each model receives only the reported information. Two defaults have been frozen for new entries — to preserve zero and most by code with average on training alignments. As no family adjusts discovery, no default has been promoted to prediction in held-out ones.

## Controls and Stopping Decision

**18 corporative positive**, with eight synthetic messages each, were generated by a known shared rule: all were recognized as compatible.In families conditioned to the gross length, the generator sought a fixed point and repeated the sampling when there was no one; were 20 attempts discarded in total. This tests the restriction solver, without qualifying these rules as universal encoders.

**39 corpora shuffled** preserves length per book and counting of omissions per code/book. Only after shuffle of the 70 texts reproduces the duplicate occurrence of the listing, preserving its identity. The 702 combinations of corpus/family were incompatible.

**39 rack permutations**, keeping members of each shelf, have been tested in the three location families. 117 combinations have also been incompatible. This shared failure is not interpreted as evidence that the actual number of the shelf is a key.

The stop criterion was fixed before execution: to close this grid of 18 families and require new evidence of serialization before increasing states or tables to absorb exceptions. This criterion was followed. Exclusions are conditioned to imported codes; different states, alternative tokenizations, lookahead and other mechanisms were not universally excluded.

## Historical recording: blocked playback

The [Tetuni recording in Hellgate](https://tibiacams.com/watch/e15cded1cdfb?t=0) catalog indicates 10/01/2007, client 7.80, duration 9:54 file and `.rec` file. The page was opened in Chromium/Playwright, with a new session and no submission of forms. The player loaded the client's features, but the playback request returned **403**, accompanied by a human Cloudflare check window. Screen capture was inspected and remained local, with registered hash.

**Zero frames of the recording were examined.** The camera was not confirmed to visit the matrix or any skull was counted. The date of the catalogue remains an assignment of the site; the loaded features are not proof of reproduction. Sanitized registration does not include cookies, browser status, or challenge URLs.  Result: `results/historical_cam_probe_round9.json`.

A [license page](https://tibiacams.com/licence) informs that the renderer is tibiarc/AGPL-3 and that the recordings come from collections of players. We do not distribute customer assets, renderer or recording. The optional probe is in `scripts/historical_cam_probe.py`; offline testing does not depend on browser.

P06 is still open. The next historical collection should seek another accessible recording or capture with origin and version, especially in the 2010, window before relating the skull change to the creature's name. The front of enlarged formaters is suspended until a verifiable serialization track; P01 and P05 follow priority for attested sources and meanings.

## Reproduction

```sh
make round9
make test
```

102 tests passed. `make round9` confers snapshots, list relations, textual corroborations and repeats the 18 main and positive tests, without network or artifact change. Full execution of states is in `python scripts/zero_state_experiment.py --run`, which refuses to replace an existing result. The historical probe is optional, requires Playwright/Chromium and network access, and does not solve human checks.
