# Audit of corpus and reproduction of the symbol layer

> First audit history log. 5/12/2026, a
> [stage 2 of plan v5](information_audit_v5.md) closed the XLSX gap described
> below: four LFS objects checked and no divergence in fields
> compared. This does not authenticate tokenization or semantics. Current criteria
> discovery/validation are in [mission memory](mission_memory.md).

The execution `python scripts/audit_corpus.py` verified **70 single books, 11.263 digits, 37 odd lengths**. Copies of `s2ward/books.json`, `arturo/data/books.json` and `kimlage/analysis/audit_20260609/books_digits.json` fully agree in the same order. This verifies consistency between shared community copies; it does not replace independent comparison with the game or historical captures.

## What has been played

We import the `kimlage/analysis/audit_20260609/hs_corpus.json` code streams and the `kimlage/analysis/row0_origin_parallel_20260621/data/row0_pair_table_canonical.csv` map. An independent dynamic programming alignment implementation confirmed that each stream can produce exactly the original digits by removing only initial two-digit code zeros. There are 195 removals and 5.729 codes/symbols in 70/70 books. The map contains 99 observed codes for 14 labels: `*ABCEFILNORSTV`. Label counts play the published counts.

**This result is conditioned to the imported tokenization and map.** We did not discover this table independently.The identity `11263 + 195 = 2 × 5729` and the roundtrip demonstrate mechanical consistency; they do not prove historical origin, uniqueness, true letters, language or translation.In the books 2, 10, 13, 14, 19, 27, 35, 57 and 67 there are two or more choices of removal positions compatible with the same imported stream; the count is truncated in 2. The interpretation that the removals were deliberated by the authors has not been demonstrated.

The three `.xlsx` files of the kimlage copy are Git LFS hands of 133 bytes. Therefore **we do not** independently compare the `decodedbase` values of the workbooks. The playback here uses the versioned JSON/CSV artifacts, and this limitation is contained in the structured result.

## Leakage and validation division

There are 31 targeted exact containment relationships involving 20 books contained in others. A graph connects two books when they share any exact stretch of minimum length `k`; related components also include transitive connections.

| k (digits) | Component sizes |
|---|---|
| 8 | 70 |
| 12 | 70 |
| 16 | 68, 2 |
| 24 | 67, 2, 1 |
| 32 | 65, 2, 2, 1 |
| 48 | 55, 4, 2 and nine isolates |

There is no non-empty division of books that eliminates all 12 sharing digits. Split by 16 components digits reserves the 2 component books; ensures no exact coincidences of 16 or more digits between sides, but allows smaller shares and does not imply statistical independence.

A second exploratory protocol reserves the candidates 56–69 and masks every position belonging to a 12-gram present in the books 0–55. Only **3 fragments, 58 digits** in excerpts of at least 12 digits. This tiny set shows why a random division of books would be misleading. Transformed fragments, smaller units and semantic relationships remain possible; we do not call this set of proof of total independence.

The initial experiments remain exploratory. None of the splits have plaintext attested, and the complete set has already informed the community research that produced tokenization. A hypothesis derived from this research needs unpublished external fragments and official cipher/plaintext pairs for a convincing confirmatory evaluation.

## Artifacts and tests

- `data/normalized_books.json`: original digits, codes, labels and removal positions chosen per book; zero-based identifiers, preserving the community order.
- `data/normalized_code_map.json`: imported map without promoting labels to meanings.
- `data/normalized_splits.json`: groups and fragments with exact starting/end positions.
- `results/audit.json`: metrics, provenance, commits, hashes and limitations.
- `tests/test_corpus.py`: six tests verify roundtrip of all books, rejection of illegal deletions, identification of ambiguity, transitivity of components and absence of prohibited k-grams in both splits.

The digits are derived from *Tibia*, from CipSoft GmbH. The local copy preserves the sources; the numbers are included only for investigation and reproduction, without claiming rights to the content of the game. The map/tokenization and its assignment come from Kim's research by Amorim Lage (2026); upstream code and documentation are under MIT, and the game's data have the explicit exception of `sources/kimlage/NOTICE`. The three copies are not three independent sources of truth.
