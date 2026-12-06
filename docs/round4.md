# Round four — robust homophonic search and controlled application

**No translation of 469 has been validated.** The new version has passed in the qualification with common prose of new authors and has been applied to books with 297 reotimized controls. The advantage against simple shuffle has disappeared before more structured controls. An additional test has shown power failure in part of the copied encrypted prose scenarios.

## What's changed?

V1 and its results remained intact. V2 uses two independent banks of 8 restarts × 100.000 iterations, selecting only for the training objective. It did not change C++, Alice, regularization or temperature. The cost is approximately double; it is not an improvement with equal budget. The four old failures became development. Three were corrected in this development, and one continued in 0%; this data was not hidden.

The texts of the new qualification are from H. G. Wells and Charles Dickens, separated from the authors used earlier. They are 30 disjoint snippets and new keys in each scenario. The same excerpts are reused between six scenarios: 180 adjustments are not 180 independent texts. There are also style relations and phrases between excerpts from the same author.

## Frozen qualification

The previous criterion was maintained: at least 95% of the letters held-out in at least 27/30 tests of each scenario. The hashes of the algorithm, generator, scorer and texts were frozen before opening the outputs.

|Codes|Distribution|V2 approvals|V2 average correct letters|First bank, same tests|
|---|---|---:|---:|---:|
|52|balanced|30/30|99.10%|29/30|
|52|unequal|30/30|99.20%|29/30|
|75|balanced|30/30|98.52%|27/30|
|75|unequal|30/30|98.85%|28/30|
|99|balanced|30/30|98.27%|28/30|
|99|unequal|30/30|98.59%|29/30|

All six scenarios passed, with 180/180 approvals. The first isolated database would pass in 170/180 tests and also in the six gates of this new sample; this does not change the historical failure of V1. The paired comparison recorded 10 improvements, no regression and 170 draws. It measures the effect of the additional bank on the same material; the comparison with the older authors is not matched.

The gate is an operational qualification of the measured scenarios, not a proof that the success rate is 90% with specified statistical confidence. This study was planned after V1; there is no sequential alpha control between versions. Passing does not demonstrate that the actual 469 mechanism is the same. Details: [V2](homophonic_v2.md).

## Book application: 1 tuning and 297 controls

The second protocol was frozen before the results V2. After approval, the search received the 68 discovery books; the selected key was applied to the two old held-out books, with 61 codes in total. These data have already been examined and are correlated, not prospective independent validation. The two-digit tokenization with restored zeros is imported and conditions this entire analysis.

For each null, replicas were made 99 and the same complete optimization of two banks. Scores are mean log 10 of tetragrams, not semantic quality:

|Control|What preserves|Top tail p in reserve|
|---|---|---:|
|Shuffle per book|Code length and counts|0,02|
|Euler per book|Also bigrams and extremities|0,92|
|8 Code Blocks|Order within blocks and marginals|0,78|

P use (1 + null >= observed)/(1 + 99).  They are exploratory, depend on the null model and are not probabilities of correct translation. The Euler tracks are not sampled evenly; in 16/99 replicas the two books held-out remained unchanged.  Blocks do not preserve all motifs and their borders.

The training reached -4,877077 and the held-out -5,835898. The literal output was:

```text
RTEIECEHHEWDHLINAREAIEDIGEEATHEE
HHHEWDHLINAREAIEDIGEEATHEESBY
```

It is not coherent English, it has not received anagrams, convenient segmentations or manual repairs. The advantage against simple shuffle did not persist in the other two controls. No key or translation was promoted.

## Encrypted and copied English sensitivity

We performed a separate exploratory test with 12 assemblies of eight English 256 motifs letters of Frankenstein, encrypted once and then copied as numerical sequences. The protocol preceded their outputs; it does not replace the 30 fixtures gate nor changes the parameters. The text was already development, and the test shares motifs with training per construction.

Only 8/12 tests reached 95%; the worst was 46,19%. Therefore common prose qualification does not demonstrate sufficient power for all encrypted prose with repetitive assembly, relevant to the case of books. A 469 failure cannot unrestrictedly exclude the homophonic family.

We reproduce exactly the worst case for diagnosis, without new seed. The true key scores 3.856,40 units above the key found in the same training goal. In this selected case, the failure is the search: the algorithm did not achieve a known solution with the highest objective. This does not diagnose all other errors, does not prove the universal adequacy of the scorer and does not convert the development test into independent qualification.

## Result and next decision

The objective of this stage was fulfilled in the common prose scope: there is a more stable solver and a real controlled comparison in the books. The result remains zero translations. The next improvement must first attack the search failures in copied prose, with new positives held-out for their qualification, without reusing the 12 open cases as confirmation. Adaptive restarts or broader movements can be studied, charging your budget and keeping the test out of the selection. New external data and mechanisms of segmentation/concepts remain important; increasing the score in the same books is not enough.

## Reproduction and artifacts

```sh
make round4
make test
python scripts/copied_prose_stress_v2.py
python scripts/diagnose_copied_fixture_v2.py
```

`make round4` verifies completed results without repeating them; if they do not exist, performs qualification and conditional search. For a full replica, use a separate checkout and remove only the corresponding end-out JSONs, preserving protocols. Never overwrite a frozen protocol with `--freeze`. Numerical times and details may vary between machines.

Sources, parameters, seeds, maps, 180 results and all controls are in `data/` and `results/`. The previous full report and temporary checkspoints are not republished. This round requires Python, NumPy and g++ C++17.
