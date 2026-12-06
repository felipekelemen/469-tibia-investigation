# literal audit of possible V4 key readings

**I did not identify a noun English translation candidate.** I examined the full 70 outputs,5.729 letters, produced by the same V4 key that was selected before this revision. No key was set to create lore words or improve this opinion. Linguistic review is an assisted inspection of these outputs, not an automatic grammar classifier.

## What counts as a candidate in this triage

A substantive reading would require at least six words and 25 continuous letters, grammar English and justifiable contextual interpretation without inventing content. This threshold does not make a true sequence; it only avoids promoting short words and local coincidences. It is only allowed to add spaces/point to the same string of letters. It is not allowed to insert, remove, change or rearrange letters, change the key or choose an anagram from the lore.

The literal 70, book IDs and papers in the setting are in `results/literal_candidate_audit.json`. The IDs are zero-based. The 68 discovery books have informed the key; the two held-out books have already been examined and relate to each other. Nothing here creates a new blind test.

## recognizable fragments, not enough reading

There are real short sequences, and it wouldn't be right to hide them. Nor are they a translated phrase or independent evidence of lore:

|Spacing possible without changing letters|Events|Source example|
|---|---:|---|
|BUT I WAS|13|book 0, 28–34 codes|
|I WAS|16|book 0, 31–34 codes|
|WAS TO THE|15|book 0, 3–10 codes|
|THE SAND|8|book 17, 110–116 codes|
|IN THE|2|book 4, 29–33 codes|
|THERE|5|book 4, 31–35 codes|

Occurrences reuse reasons between books and do not equal 13 or 15 independent messages.Probes were recorded after inspection, as exploratory examples; they are neither a preregistered test nor offer semantics.

In the book 0, the original numerical stretch `81911800356114`, raw positions 54–67, separates exactly in `81 91 18 00 35 61 14` and produces `BUTIWAS`. The literal context is:

```text
ERSEALSOUTEABUTIWASEANDANDDANSTHENYME
```

`BUT I WAS` is readable, but the surroundings do not continue as coherent English phrase without repairs. There is no complete predicate, an identifiable lore event or an official pair of plaintext. A sequence of seven letters and three common words is not the translation of a book.

In the book 17, `58576594344215` produces `THESAND` within:

```text
IFEALAREALLETHESANDHILEANTTOEAUARRDDO
```

Tempting reading `ALL THE SAND` **does not appear**. The corresponding literal is `ALLETHESAND`; to produce that expression it would be necessary to delete anE. This repair is prohibited and was not used. The word `SAND` does not relate to game deserts by itself; choosing a place of lore after seeing the word would be an additional interpretation without evidence.

Other apparent expressions that deserve negative control — `THE NAME`, `OF THE`, `AND THEN` and `THE OTHER` — have zero literal matches under that key. This is also not a test of language absence; it documents only the proofs of this inspection.

## Reserved and apparent names

The two held-out exits continue:

```text
TSICASAWREYALHEATHERMABELIESTOTE
LWREYALHEATHERMABELIESTOTERES
```

There are substrings that resemble names or words, but not a continuous phrase with verifiable meaning. We do not insert letters to convert these shapes into NPC names, places or a narrative. Lore information should help you check a reading that the algorithm has already produced, do not provide missing letters, or select ad hoc corrections.

## Provenance and reproduction

`scripts/literal_candidate_audit.py` applies the fixed map without fitting. For each short fragment, record book, code range, original raw digits, raw interval, context and ambiguity of zeros restoration. The original positions are calculated from the chosen reconstruction and have roundtrip checked. In the nine books with multiple compatible alignments, this location is conditional on imported alignment, not an independent resolution.

```sh
python scripts/literal_candidate_audit.py
```

This conclusion prevents promoting **these outputs** as translations at this time. It does not reject other keys, codes per word/syllable or algorithms not yet validated. No contextual translation has been manufactured to satisfy the search.
