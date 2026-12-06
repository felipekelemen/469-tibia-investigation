# Residual channel of homophones and zeros — second round

**Result: strong contextual dependence; no translation discovered.** The analysis is conditioned to the tokenization and the imported 0 row table. Symbolic labels are not assumed true letters.

## Question and unit of analysis

We asked if the same sequence of at least eight symbols can appear in different books using different numeric codes. Yes: from 779 distinct symbolic contexts of length 8 present in at least two books, **56 have more than one stream of codes**, with maximum 4 variants. In contexts of 24 symbols, 19 of 664 have two variants. Examples with real representatives of variants and their zero-based positions are in JSON.

These counts are from different contexts, not occurrences. There are still overlapping windows and dependent books:56 variable contexts do not mean 56 independent messages or events. It is not correct to infer positive message capacity from variants, nor infer null universal capacity for not having found translation.

| Window length | Contexts between books | With multiple streams | Average exact code agreement |
|---|---:|---:|---:|
|4|656|249|78,112%|
|8|779|56|96,262%|
|12|789|41|97,113%|
|16|765|33|97,650%|
|24|664|19|98,293%|

The agreement is the proportion of pairs of occurrences **of different books** with identical numerical stream, calculated separately for each symbolic context; then the average is taken with equal weight per context. This prevents the frequency of a single repeated sentence from mastering all statistics, but does not make contexts overlapping independent.

## Null preserving the substrate

In 199 replicas, each code is shuffled only between positions of the same symbol **within the same book**. Thus, exactly length, sequence of symbols and counting of each code in each stratum book/symbol are preserved. The association with the local context and with the specific occurrence is destroyed. The seed is 46920261110. A uniform distribution of 100 codes is not used as null, which would change the intermediate layer itself.

| Statistics | Observed | Null average | relevant exploratory p |
|---|---:|---:|---:|
| Accurate context code agreement 8 |0,962622|0,000008147|Top 0,005,|
| 8 context with distinct variants |56|779|Lower 0,005,|
| Next homophone equals adjusted modal successor |0,367674|0,267580|Top 0,005,|
| H(next code\|previous code, symbol),bits |2,437582|2,855109|Lower 0,005,|
| Successor in increasing numerical cycle |0,110426|0,116494|Top 0,960,|

The first line has a full value 0,9626220722 in JSON; rounding in the table is not used in the calculations. The modal forecast is adjusted again in each control. The succession of homophones is measured between consecutive occurrences of the **same symbol**, restarting in each book; not between adjacent letters in the text.

Cycle sorting was predefined as a numerical order of the codes of a symbol; its rate shows no advantage. This does does not rule out cycles with another order, states per word or context-dependent rules. The lower tail of this same test is 0,045, without multiple correction; it is not interpreted as discovery.

The strong results show that the codes keep contextual relationships beyond marginal ones. The reuse of previously coded fragments is compatible with this result, as well as other deterministic mechanisms. **We do not discriminate authorship by copy, encrypted text or artificial structure with these tests.** The p are randomization of this model, not message probabilities. There are five statistics and two tails, without multiplicity correction; no semantic conclusion is promoted.

## Entropy, deduplication and limits

H(code\.ymbol), weighted by the observed positions, is 2,879726 bits. It is descriptive uncertainty of code distribution, not channel capacity or number of hidden bits. For contexts 8, the mean entropy of the numerical variant is 0,060110 bits per window, assigning weight equal to each shared context and using its internal empirical frequencies.  Larger windows show less ambiguity.  These quantities cannot be added between overlapping windows to estimate a message.

Deduplication is limited to grouping by distinct symbolic sequence and exclusion of pairs from the same book.  There is no independent source sample, plaintext attested or complete generation model. The value 99 code→14 labels has already been built from the upstream entire corpus.

## Zeros omitted

195 removals from initial zeros are accounted for by code, with total eligible codes in the result. Nine books have ambiguous compatible alignments. Positions are a conditional alignment solution to imported streams, not direct observations of the authorial process. No algorithm was found that translates this mask in English, nor does the mask promote the independent channel. Comparisons without treating ambiguity would be fragile.

## Positive controls and reproduction

```
python scripts/residual_channel.py
python -m unittest discover -s tests -p test_residual_channel.py -v
```

Five tests have passed. They confirm exact conservation of conditional marginals, detection of variants in artificial contexts, exclusion of repetitions of a single book, known entropy values and cycle/entropy sensitivity. In the control with known rotation of four homophones, the successor rate is 1 and the conditional entropy is 0. In the iid control with the same alphabet the rate is close to 1/4 and the entropy near 2 bits. These controls validate measurement, not decipherment.

## Classification of variants in maximal contexts

We extended each pair of equal symbolic occurrences to the left and right up to the limits of equality, then deduplicated by symbolic sequence and unordered pair of numerical streams. This leaves 106 maximal passages with discrepancies. Grouping removes shifted windows from the same pair, but passages from different pairs may still be nested or overlap.

In the 181 divergent positions accounted for in these 106 records:

-51 are two-digit reversals, such as 34↔43; -130 are other pairs of homophones, such as 06↔65; -0 are 19↔91.

There are 52 distinct types of diverging code pairs.  These 181 positions are not 181 independent events. In the imported table, 19→I and 91→N: the reversion 19↔91 is not invisible in the symbolic sequence and therefore cannot occur as homophony within the same contexts of this analysis. We do not assume a universal rule of reversal of digits.

An example of 105 shared symbols occurs in the book 46 from the code 20 and in the book 51 from the code 25 (zero-based indices). The first 102 codes are identical; the three endings are 06/51/59 against 65/15/95. This is a concrete divergence in long context, but located at the border of a shared sequence; it is not evidence of hidden message. The eight longest examples are in the JSON with coordinates and integral codes for playback.

## Digit orientation as bits

We test a limited hypothesis: different digits code with first minor→0, first largest→1; palindromic codes are omitted. Bits are grouped into big-endian bytes, rebooting by book. We enumerate 0–7 offsets and 0↔1, total 16 candidates. The score is the proportion of bytes that are English letters, spaces, whitespace or common score; the printable ASCII ratio is reported separately. It is not a prose scorer.

The best candidate(offset 5, without inversion) has 581 bytes,29,776% in the defined character set and 39,071% ASCII printable. In 99 controls with code shuffle within each layer book/symbol, choosing again the maximum among the candidates 16, top tail p=**0,28**. No sequence has been promoted to English. Hexidecimal and literal escape previa are in JSON. This test is exploratory in the entire corpus; it does not claim holdout or rules out other bit conventions, palindromes, byte order or additional cipher.

The positive test builds the bits of `HELLO WORLD`, converts 0→12 and 1→21 and recovers exactly its bytes. The rating of reversals and the deduplication of maximal contexts have their own tests. Total updated: **8 tests pass**.
