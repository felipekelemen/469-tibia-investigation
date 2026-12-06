# Round 33 — exact count of Knightmare lexical keys

26/11/2026 (UTC). Base: `d464846bb4b387c6d0122fa6fe20427dc35d88d5`.

**The Knightmare computational to-do in the family of 1–3 letters has been resolved: there are exactly 153.174.074 keys to the nine observed digits, in the fixed model and dictionary.** An independent implementation confirmed the same total. This does not equal 153 million translations, nor does it necessarily count 153 million distinct sentences.

No candidate translation has been produced. The mission remains inconclusive: there is no valid decoder or original process without authenticated text.

## Preserved hypothesis

The message is `3478 67 90871 97664 3466 0 345`. Each digit emits a fixed unit from one to three letters; different digits may have the same emission. Each numerical group must produce exactly one form of the dictionary. The spaces are therefore provisionally word borders.

We use the same **122.368 orthographic shapes** of R23, with normalization, versioned CMU and hypothetical addition BONELORD preserved. There are own names, abbreviations and unusual forms. We do not add words after seeing the results, we do not change digits and do not impose meanings of lore.

The R23 had found 1.769 keys before reaching its budget. We checked the 1.769 as distinct and valid witnesses. Its records remain unchanged: the new round closes that specific case by another algorithm, without reclassifying all the old searches as complete.

## How the countdown was completed

The new engine builds a relationship of possible assignments for each group. A line informs the units emitted by the digits present in that group. The relationships are combined only when they agree on the shared digits.

When a digit ceases to participate in future restrictions, its alternatives are added to a weight. This allows counting all combinations without listing each entire key. The elimination order uses the dependency graph and the size of relationships, without scoring English or querying the expected meaning. For Knightmare, the 1 and 5 digits appear in a single group each and can be added during local construction.

Operations are junction, multiplication of multiplicities and sum over a variable. By induction, each weight represents the number of extensions of the variables already eliminated; as these variables are eliminated only once, the final scalar counts full assignments to the observed digits. The program uses integers of 128 bits with explicit detection of burst.

The protocol limited each table to six million lines, the stable set of factors to twelve million, the visits to junction pairs to one hundred million, each process to 3 GiB addressing space and each adjustment to 150 seconds. Any limit results in unknown count, never zero.

## Independent verification

Before the main adjustments, **100 small cases** were compared with direct enumeration of all possible keys of A/B units. All totals coincided. This checks arithmetic in controlled problems; it does not qualify semantic English recovery.

After observing Knightmare’s total, we froze an additional protocol for a second program. It uses recursive word partitions and a specific combination of the seven constraints, without importing the primary engine’s code, tables or result. The total was again **153.174.074**. Two additional tests check this program through direct enumeration of lengths and an impossible case.

The second calculation is an arithmetic audit after the result, not semantic independent validation. Its 53.465 compatible central cases represent weighted extensions, not 53.465 keys or translations.

## 51 Settings Results

| Set | Complete | Incomplete | Result of completes |
| --- | ---: | ---: | --- |
| Knightmare | 1 | 0 | 153.174.074 keys |
| 3478 forced to BEHOLDER/BONELORD | 2 | 0 | Zero in both, reproducing the negatives of R23 |
| Known R23 generator key controls | 7 | 3 | All positive; from 71.424 to 42.791.921.919.291.633 keys |
| Internal shuffles of Knightmare groups | 19 | 0 | 18 positive; maximum 9.676.507 keys |
| Uniform numbers of the same group lengths | 15 | 4 | 12 positives and three zeros; maximum 241.916.343 keys |

**44 complete and seven limited adjustments.** The seven reached the line limit per table. Their totals were not estimated. The known controls were checked against their generating keys, but these keys were never provided to the engine. The seven complete results remain ambiguous; the count engine does not select the true plaintext between them.

The 19 shuffles are the same as the R23 already displayed. Now everyone has complete count in this family. Uniform controls have the same length sequence, but they can observe a different amount of digits. We do not calculate significance or a complete ranking. The numbers are descriptive comparisons between key spaces, not linguistic quality measurements. A larger count may reflect more permissive restrictions.

The main program recorded about 14 seconds for Knightmare, and the second about two seconds. The methods and concurrent load differ; these times are operational records, not a controlled benchmark.

## What this allows us to conclude

**H123:** The limited search for Knightmare can be closed by exact count. Confirmed in the declared lexical space, with two concordant implementations.

**H124:** the existence of a key that produces words is enough to recognize a translation. Not supported: the scrambled and uniform controls also admit many keys. Grammar, meaning and independent transfer remain necessary. We do not semantically evaluate the 153 million possible results, nor do we conclude that none can contain a legible phrase.

The digit **2 remains absent** from Knightmare and present in both parts of Chayenne. Its emission may vary without changing any restriction of this speech. Therefore the total refers to nine digits: a complete count does not solve this lack of information to transfer the key to Chayenne.

The tests with BEHOLDER and BONELORD preserve the rejection of only this hypothesis of fixed units, dictionary and borders. They do not refute 3478 as contextual name or word code. There was no new adjustment of Avar Tar or new Hellgate measurements in this round.

The next useful methodological advance would be to qualify a grammatical selection criterion in synthetic messages with known and held-out plaintext, including ambiguous cases and controls outside the family. A selection can only be applied to the statements of the game within the range shown. Another alternative is to obtain a confirmed semantic restriction. The complete count provides a basis for these tests; it does not determine which key was used by the author.

## Artifacts and reproduction

[Main protocol](../data/round33_protocol.json), [fixtures](../data/round33_fixtures.json), [arithmetic qualification](../results/round33_count_qualification.json), [all adjustments](../results/round33_counts.json), [independent audit](../results/round33_independent_count.json) and [computable synthesis](../results/round33_summary.json).

```bash
make round33
make round33-full
make test
```

The default replay checks artifacts, old witnesses, small 100 cases and repeats the Knightmare main count. `round33-full` also repeats all 51 settings, with the same limits. Times do not enter the comparison. The code requires Python 3.11+ and g++ C++17, without new dependencies.

The results and execution limits are shown in [round33_verification.json](../results/round33_verification.json).

326 tests, including nine new tests. The default replay passed in a temporary directory with only 23 public files without clones, private captures or old binaries. The integral repetition of the 51 adjustments was not performed in this consolidation: the 51 were performed once, and the main count was repeated. The audits of the R30–32 have passed. The already known non-fatal warning of the frozen R30 CSV reader remains in the log.

To repeat the independent contraction separately, export the same lexicon:

```bash
python -c "import sys; sys.path.insert(0, 'scripts'); from unit_morphism_lexicon import banks; print('\n'.join(sorted(banks()[0]['grapheme1_3'].reverse)))" > /tmp/469-r33-lexicon.txt
g++ -O2 -std=c++17 scripts/round33_independent.cpp -o /tmp/469-r33-independent
/tmp/469-r33-independent /tmp/469-r33-lexicon.txt
```
