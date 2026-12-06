# Homophonic solver V2 — a study with new authors

V1 and its qualification remain intact:99 unequal codes failed in 26/30 against minimum 27. We did not remove this scenario or change its result. The fixtures already opened have become explicitly development.

## Chosen change in development

V2 executes two independent banks of the search V1, each with 8 restarts of 100.000 iterations. The seed of the second bank is the one of the first plus 1.000.003. Choose exclusively the highest regularized goal **of training**; draws favor the first bank. The goal, C++, Alice scorer, temperature 12 and frequency weight 2.0 have not been changed. The search cost is approximately double; the improvement is neither free nor compared to the same budget. The first bank provides a paired baseline in the new test.

In development, the second bank recovered three of the four previously good serious flaws of V1 with greater accuracy than 98%. The fourth one continued to fail(0%). Three previously good additional cases continued to exceed 95%. These seven cases were chosen with knowledge of the result and **not** constitute a new qualification. In an additional case the second bank was bad, but lost in the training goal; the selection did not consult the correct match. Full output: `results/homophonic_v2_development.json`.

## New qualification

Before opening the results, we freeze `data/homophonic_benchmark_v2_protocol.json`. Uses 30 disjoint snippets from two new authors:15 deH.G.Wells and 15 deCharlesDickens. None of these authors were used in the development or qualificationV1. The training has 5.668 letters and the 1.024 test; the 30 plaintexts are reused in the six scenarios 52/75/99×balanced/unlike, so they are not 180 independent texts. They are also not 30 authors: there still exist style and phrases dependencies. Keys and seeds are new and registered.

The gate remains 95% of correct letters in at least 27/30 fixtures by scenario, requiring all six scenarios.  Hashes also cover the implementation of the scorer, as well as wrappers, C++, generator and texts. Gutenberg files are preserved byte a byte, with original licenses; `.gitattributes` prevents their normalization. Solver does not receive plaintext, real key or test codes. The result contains the evaluation of the first bank and the selection V2, allowing us to compare the gain and losses without retraining.

This is a second study planned after the failure of V1, not a test with sequential control of statistical error.  Gate is a necessary operating condition for this pipeline.  Even if it does, it does not prove that 469 is a homophonic cipher or that an English output is semantically correct. No parameters will be adjusted by looking at this qualification. A new version will again require unused test data to adjust it.

## Result of V2 qualification

All six scenarios passed:30/30 fixtures in each hit at least 95% of correct letters. In the scenario 99 uneven, the average was 98,59%. The duration was 553,74 seconds on this machine. The first isolated seat would also pass through the six scenarios of this new sample(29,29,27,28,28,29 fixtures), without changing the historical failure ofV1. The paired comparison is 180/180 paraV2 against 170/180 on the first seat:10 improvements, no regression and 170 draws. The cost is approximately double. This comparison distinguishes the benefit of the additional bank from the change of authors between qualifications, without assigning all gain only to the algorithm.

### Additional sensitivity to copied prose

A separate exploratory protocol, frozen before the exits of this test, set up eight motifs of 256 letters of Frankenstein, encrypted once and copied as numerical sequences.  They were 12 fixtures, not a new 30. gate Only 8/12 reached 95% correctly; the worst was 46,19%.  This test uses development data and shows that the common prose qualification does not guarantee power for every copy scenario. It didn't alter the parameters or the formal gate.

We repeat exactly the worst case for diagnosis, with no new seed. The true key had an objective −25.681,78, against −29.538,18 of the key found: a difference of 3.856,40 in favor of truth. This identifies insufficient search in this selected case, not incompatibility of the objective in this case. It is neither universal diagnosis nor new qualification. Encrypted copies and other mechanisms remain possible; a reading failure in books cannot be promoted unrestricted rejection of homophony.

## Conditional application to books

The `data/protocols/qualified_search_v2.json` protocol was also frozen before the new results. If V2 does not pass globally, the script closes before reading/adjusting the books. If it passes, it performs an exploratory search, with the same two banks, on the rebuilt imported codes and 99 replicas per null: shuffle per book, Euler bigrams and 8. blocks Each replica receives complete adjustment with identical budget. The old reserve of 61 codes has already been exposed and belongs to a correlated component: it will never be called independent prospective validation. Nules Euler may not change short books and their distribution is not uniform on trails. Do not accept translation by score or small p and do not repair the outputs by hand.

## Reproduction

```sh
python scripts/homophonic_benchmark_v2.py --run
python scripts/qualification_gate_v2.py
python scripts/qualified_tibia_search.py --run
```

Run commands silently refuse to overwrite existing results; for a replica, use separate checkout and remove only the corresponding output JSONs, preserving the protocols. Do not perform `--freeze` on frozen studies. The tests verify selection by training objective, paired baseline, new sources, non-overlapping intervals, known key, code coverage and preservation of frequencies/bigrams in the controls.
