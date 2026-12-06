# V3/V4 — broader scorer and search rewarming

This study preserves V1/V2 and its frozen sources. It does not adjust a translation in the books from lore words. It uses known synthetic positives to qualify the method before an exploratory application in 469.

## V3 Development

The previous scorer used only Alice's training stretch. V3 aggregates 586.447 tetragrams from six previously opened sources: Alice, Frankenstein, Austen, Conan Doyle, Wells and Dickens. There are different 41.988 tetragrams observed. Alice remains limited to the first 80%; the other texts use the first 100.000 characters A–Z. This material is already training/development, not independent qualification. Stoker, Melville, Twain and Charlotte Brontë do not enter the new scorer.

We kept C++, two banks,8 reinitiations×100.000 iterations per bank and temperature 12. We compared regularization weights 2/0,5 and two/four banks, fixed grid, in 12 cases of copied prose already opened. The weight 2 with two banks was chosen: 12/12 reached 95%, mean 99,26%, minimum 97,75%. The previous result in these cases was 8/12. This is development improvement, not new validation.

The change changes the scores of tetragrams and marginals used by regularization/initialization. The comparison does not isolate each component of this scorer; it maintains the nominal budget of search.

## V3 Qualification

Protocol was frozen before the exits. We used 30 fixtures by mode, 15 by Dracula and 15 by MobyDick: authors not employed in the scorer or in previous adjustments.  Each fixture has 5.668 training letters and 1.024 test, 99 codes and unequal allocation of homophones.  Three modes:

1. Eight motifs of 256 letters encrypted once and copied as numerical sequences.
2. Text mounted from the same reasons, with new homophones per occurrence.
3. Common prose, no mounting for reasons.

The different fixtures source windows do not overlap; the common prose mode is in other windows. The two copied modes share the underlying reasons, but use different keys and orders: they are not 60 independent contents, nor a causal experiment that isolates only the renewal of the homophones. There are also only two authors and style dependencies.

|Mode|V3 approved in 30|Medium|BaselineV2 in the same data|
|---|---:|---:|---:|
|Copied numerical sequences|24|86,16%|13|
|Copy text, new homophones|30|99,35%|not executed|
|Common Prose|30|99,42%|not executed|

Each approval requires 95% of the letters. The gate requires 27/30 in all modes; therefore **V3 failed globally** and was not applied to books. Paired comparison in the first mode has 28 improvements,2 regressions; we did not delete any. The gain 13→24 is real in this set and budget, but still insufficient.

## Diagnosis without adjusting the keys again

We compared the returned keys of the six faults with the true keys, reputing the same training goal. No additional search was made. In all six cases the truth had a higher objective, with differences between 1.336,57 and 6.281,19. Five had zero codes not seen in the test, and one had only two positions not seen. The lack of coverage does not explain the big errors of these cases.

This provides concrete witnesses of finite search failure; it does not prove that the true key is the great global or that the goal never prefers a wrong solution in other data. The analysis is after the opening of the qualification, and these cases are now development.

## Development V4: more exploration, same number of steps

We tested maximum temperatures 40,80,120 in grid fixed before the outputs of this new development, in the six open failures and three guards. Approvals were 6/9,7/9,9/9. Temperature 120 obtained mean 98,08%, minimum 95,12%, and was frozen. C++, wide scorer, regularization 2, banks and number of iterations remained equal. The nominal cost is equal; the trajectory and amount of accepted movements change, so we did not promise identical CPU time.

No V3 results were rewritten. V4 was qualified with new sources: TomSawyer and JaneEyre, authors not used in the scorer or adjustment. The same three modes and gate were maintained, with new windows and keys.

|Mode|V4 approved in 30|Medium|Minimum|
|---|---:|---:|---:|
|Copied numerical sequences|30|98,63%|96,29%|
|Copy text, new homophones|30|99,35%|97,17%|
|Common Prose|30|99,52%|98,44%|

V4 passed the operating gate. On the paired baseline with the same scorer and temperature 12,29/30 passed in the first mode, mean 95,48%. V4 had two improvements and 28 draws. This paired difference is not the comparison 24→30: this other comparison changed authors and keys. We did not attribute all the differences between studies at temperature, nor did we reinterpret the 24/30 failure as approval.

Qualification tests are closed: we do not change parameters by looking at new results. Gates are operational in sequential studies; they do not imply guaranteed population rate, 30 independent authors or proof that 469 uses the same mechanism.

## Conditioned application to books

The V3 search protocol was prepared, but its gate failed: zero new adjustments to the books in this version. The V4 protocol was frozen before its outputs and only released the setting after the 90/90. gate Uses the import code representation, the old held-out set 61 codes and 99 replicas per null, always with the same complete optimization. This test is exploratory and conditioned tokenization; the data did not become prospective by changing the scorer.

[Fifth round report](round5.md) displays the full results of the controls and the interpretation. Positive rating will not be used as automatic translation or rejection of any possible 469. algorithm

## Reproduction

```sh
make round5
make test
```

The target verifies the final results present without repeating them. For full replica, use separate checkout and remove only the end output JSONs, preserving protocols and source files. The `--freeze` commands refuse to overwrite existing protocols. Text and original licenses remain in `data/benchmark_reference_v3/` and `_v4/`, with preserved hashes and bytes.
