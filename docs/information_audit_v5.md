# Plan v5, step 2 — information available and dependencies

Executed in 4 of December and consolidated in 5 of December 2026 on `d49426838fa08527fab88c5f15785a66c7ee85e8`.  **The gap in the spreadsheets was closed. Tokenization remains unauthenticated; no translation or nontextual origin has been demonstrated.** This is an audit of plan v5, not another cipher family nor an automatic R50.

## 1. Original XLSX recovered and compared

We downloaded the four LFS objects referred by the upstream commit already registered `4d726a8de7af1f2216bd48d9b86165e0c50616b6`. HTTP 200, size and SHA-256 coincide with each pointer. The first connection in the sandbox failed the proxy; normal access outside this sandbox worked. We did not change the frozen clones/sources.

| Workbook | Bytes | Comparative Books | Divergences in the five verified columns | Code table |
| --- | ---: | ---: | ---: | --- |
| bonelord_469_iter129.xlsx | 18.110.642 | 70 | 0 | 99/99 equal labels and counts |
| bonelord_469_iter129_frontier.xlsx | 15.698.350 | 70 | 0 | 99/99 equal labels and counts |
| bonelord_469_iter129_stab.xlsx | 15.698.340 | 70 | 0 | 99/99 equal labels and counts |
| archive/bonelord_469_iter141.xlsx | 579.102 | 70 | 0 | DigitCodeMap_Auto sheet absent |

Columns: `Digits`, `DecodedBase`, `DigitsLen`, `BaseLen`, `InsertedZeros`, associated by `BookID`. All IDs appear exactly once.  They are the same 11.263 digits, 5.729 symbols and 195 omissions. 70 digits cells in each file are XML strings; no long integer has been converted to float. The selected cells have no formulas. We do not recalculate workbook formulas or audit their translation columns as if they were true of reference.

The name iter 129 does not imply that all tabs have the same version: the files contain many iterations. File names are not dates of authorship. Preliminary extraction required correcting the treatment of an empty inlineStr cell; this occurred before the implementation freeze, with specific test.

A second reader, by complete XML tree instead of iterparse by lines, checked **3.148 selected cells** against the original bytes. The concordance is mechanical between artifacts of the same community lineage. It is not evidence that CipSoft used the table, nor proof of single borders or English letters.

The 50 MB of workbooks stay in ignored local cache; URLs, pointers, hashes, pertinent cells and scripts are public. This allows you to download and check the same objects without inflating the repository again. [Fonts](../data/information_v5/workbook_sources.json), [extractions](../data/information_v5/workbook_extracts.json), [HTTP/hash record](../results/information_v5_workbook_fetch.json).

## 2. What conclusions depend on representation

[dependencies map](../data/information_v5/dependency_map.json) covers the main conclusions of R1–49 in 14 manually reviewed groups. It is not exhaustive static analysis of each program. Mixed rounds have more than one line.

- Imported codes/symbols condition reconstruction, various homophonic attacks on books, zero rules and residual channel by label.
- Digit equality, containment, histograms and literal reuse are independent of these codes. Reading `normalized_books.json` does not imply using its symbols: it is necessary to check which field the calculation uses.
- Kharos/ID22 exemplifies the distinction: equality of histograms is raw; rejecting conservation of imported inventory is a different conditional conclusion.
- R17 failed in targeting discovery controls; R18 counted ambiguities in provided families. Neither XLSX consistent nor compression solve this point.
- R44–49 use numbers/digits of their own speech and templates. Their negatives do not depend on accepting the 99→14 map or removing 195 zeros from the books.
- R29 failed in the origin rating and did not assign the game a T/N/M label.

There is no reason to discard all the negatives because of tokenization; nor to promote the imported layer to a discovery now that the XLSX have agreed.

## 3. Reuse measured directly in digits

Numeric input: original copy s2ward packaged in R30, checked against the normalized raw field. Overlay windows are counted within each book, without concatenation between books. There is no English, key or tokenization adjustment.

| Length k | Observed windows | Different Strings | Strings in more than one book | Equity-covered positions with another book | Different internal contexts on both sides |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8 | 10.773 | 1.956 | 1.149 | 11.034/11.263 = 98,0% | 40 |
| 12 | 10.493 | 2.497 | 1.347 | 10.801/11.263 = 95,9% | 23 |
| 16 | 10.213 | 2.818 | 1.427 | 10.573/11.263 = 93,9% | 5 |
| 24 | 9.653 | 3.246 | 1.494 | 10.258/11.263 = 91,1% | 4 |

“Different context on both sides” means at least two previous digits and two later digits for the same string; it does not count book borders as digits. Examples and all their occurrences/positions are in the result. There is also separate count that includes borders. These strings overlap: **23 are not 23 independent samples**, nor words discovered. Branches can be copying with recombination, coincidences, or properties of another encoding.

We reproduce components 70; 70; 68+2; 67+2+1, respectively. Connectivity is transitive: it does not mean that all pairs share the same snippet. We reproduce the 31 targeted containment relationships involving 20 contained books. We do not infer effective sample size or bits of content from these counts.

### What really are the 58 digits

In historical division 0–55 versus 56–69, the held-out contains 2.499 digits:

| k | Covered digits | All uncovered | Excerpts remaining with size | Digits in these passages |
| --- | ---: | ---: | ---: | ---: |
| 8 | 2.460 | 39 | 1 | 28 |
| 12 | 2.414 | 85 | 3 | 58 |
| 16 | 2.390 | 109 | 3 | 70 |
| 24 | 2.340 | 159 | 4 | 126 |

In k 12, other uncovered 27 digits were in shorter stretches than 12 and were excluded from that held-out.  Neither 85 nor 58 measure all the corpus information. 50/20 division of R29 has also been reproduced: 3.394/3.489 coverage in k 12 and 3.304/3.489 in k 24. Repeat measurement does not make this data blind.

### Agreeance of priority statements

We reproduced the parts of Chayenne in 11 and 9 books. `3478` occurs 24 times in 24 books; `4378` does not occur in 70 books, and remains literal in Avar. `345` occurs 40 times in 37 books; `453` once.  They are exact group searches, including occurrences within larger strings; they do not identify borders or meanings. Small numbers do not receive chance or translation by this count.

## 4. Statistics: measurements, gaps and limits

[Inventory of gaps](../data/information_v5/statistical_gaps.json) and [capacity design](../data/information_v5/diagnostic_design.json). We did not implement or apply a new origin classifier at this stage. The design is prospective; it is not another already qualified experiment.

In the corpus, empirical entropies H0/H1/H2 are 3,2647/2,9184/1,9044 bits. We measure numerical equality and correlation in the distances 1/2/5/10/20/50, plus average distance in two explicit layouts. No p-value or probability of origin was assigned. Empirical conditional entropy is not entropy rate; short samples, rare contexts and copies strongly affect the estimate.

In the statements, the groups displayed were treated as separate fragments for these measures, without transitions invented between groups. This is a descriptive convention, different from the attacks that concatenated some groups. Compare the small estimates with 11 thousand digits without equalizing length/structure would be misleading. Chayenne, being copy, does not validate authorial process independently.

Crude distances between linear and numerical keyboards have different geometries; the lowest average does not show preference for keyboards. Without independent data of human typing and positive encrypted/copied, they do not identify authorship. Existing generation and compression tests, especially R29, remain relevant.

A future comparison needs to have delimited operational question, new controls, copy cases and ciphers outside the family. The design includes the limit of text identification with random mask: failure in this case prohibits a universal verdict of absence of text. We will not build a classifier if it cannot discriminate an actionable hypothesis.

## Verification, decision and next step

Protocol and 13 inputs were frozen before the new raw measurements. The headers and the preliminary concordance of the spreadsheets had already been inspected, as stated; we did not claim blind discovery. Another implementation verified 280 covers per book and 136 masks held-out with direct peer searches, in addition to XML reading. Minimal public playback passed without workbook cache or network. **422 automated tests passed** at checkout; the six tests of this audit also passed this minimum copy. They are internal checks on the same infrastructure.

```sh
make information-audit
# Optional reproduction from the original XLSX files; requires network/cache:
python3 scripts/information_v5_workbooks.py --fetch
python3 scripts/check_information_v5.py --workbooks
make test
```

**Step 2 delivered:** dependencies map, copy audit, closed XLSX gap, descriptive measures and design for future capacity. There is no translation candidate. The 23 branched contexts are inputs to compare structure/proventy; they are not enough alone to reopen another cipher variant.

**Next step: 3** step, targeted search of authorship gaps/context and concordance with attested locations. Before any new attack, maintain the conditions of plan v5. No new restriction or discriminating capacity, terminate the inconclusive cycle; do not convert the audit into unlimited sequence of tests.
