# Incremental homophonic solver P02-v1

This component optimizes **only the discovery codes** against a frozen external scorer. It does not receive plaintext, true key, held-out books or qualification results as input. The function does not interpret its output as translation. The separate benchmark measures actual recovery in positives; this implementation itself does not demonstrate sufficient capacity.

## Interface and build

```python
from fast_homophonic import solve
result = solve(train_sequences, table, seed=123,
               restarts=8, steps=100000)
mapping = result['mapping']  # lista de 100 inteiros, A=0,...,Z=25
```

`table` contains 26^4 log 10-probabilities of tetragrams, not trained in the qualifying plaintext. The API accepts multiple sequences and does not score transitions between its borders. Entire 0–255 codes are supported, but the frozen configuration uses 100 slots. Slots not observed in the workout retain arbitrary values and must have explicitly reported coverage: this does not constitute recovery of a key that has never been observed.

C++ is compiled into a library shared by `g++ -std=c++17 -O3 -shared -fPIC`. The `/tmp` cache uses SHA-256 from the source, options and compiler identification. The torque is not versioned. Observed compiler: `g++ (Debian 14.2.0-19) 14.2.0`.  There are no `-ffast-math` or specific native instructions. `runtime_seconds` times delete build and initial loading.

Hashes frozen before qualification:

- `src/homophonic_solver.cpp`: `0d71f35474df0e2c9f76a230ab67fb9c897440de280fabb53e782e01122132a1`.
- `scripts/fast_homophonic.py`: `a3d0cb37527f7fbec6069c193ba320a6464051b2c2a1f4f2cfbc777be68118cc`.

The external protocol also records its own hashes and prevents changes in implementation files during qualification.

## Algorithm and objective

Code tetragrams are aggregated with their multiplicities. Each code has a list of tetragrams it affects. A mutation reevaluates only the union of these lists, without counting several times a tetragram containing the same code in multiple positions. The score uses the weighted sum of the log 10-scores, avoiding excessive temperature in relation to the tiny average differences of the previous Python prototype.

The frozen objective is:

```
S = soma(log10 P(tetragrama))
J = S - 2 * soma_a ((C_a - N*pi_a)^2 / (N*pi_a + 5))
```

`C_a` is the decoded frequency of the letter, `N` is the number of characters of discovery and `pi_a` is the marginal of the first inferred letter of the normalized tetragram scorer. The penalty discourages degenerate solutions that concentrate codes in few letters. It is a regularization, not a chi-square statistical test. The function returns `train_score=S/numero_de_ngrams` and `objective=J` separately.

Restarts alternate approximate startup by frequencies, disturbed variants, random mappings and perturbation of the best solution. There are three movements: reassociate a code (65% of choices), exchange the values of two codes (30%) and exchange two whole groups of letters (5%). Choices that do not change the key are skipped; `steps` counts proposed iterations, not only effective movements. They are four fixed cycles of cooling and reheating by restart, with maximum temperature 12, factor 0,55 per cycle, exponential cooling and floor 0,04.

Frozen configuration P02-v1: **8 restarts × 100.000 iterations**, temperature 12 and frequency weight 2.0. Optimizes `J` without checking correct or plaintext to select the key within an adjustment. The report also includes the number of accepted movements and divergence between incremental score and integral computing of the best solution.

## Developer executed before qualification

The primary scorer remains Alice, first 80%, produced by `cipher_battery.english_model`. The development text is Frankenstein, SHA-256 `2b97b7f8aad508649481d8dd4f6b54f9b965ddb3ba634e9151c815f537b49e42`. After removing the Gutenberg header/wheel and maintaining A–Z, we use the range started in the 5000 offset: 5668 training letters and 1024 later to evaluate development recovery. These data were used to choose hyperparameters and **not** are independent qualifiers.

One initial series, two letter disjoint homophones with exchanged IDs and uniform choice (encryption seed) 469, Search Seed 123), revealed:

| Development search | Frequency weight | Approximate time | Subsequent accuracy |
|---|---:|---:|---:|
| 4 × 20.000, temperature 12 | 0,1 | 0,34 s | 75,78% |
| 4 × 100.000, temperature 12 | 0,1 | 1,67 s | 86,13% |
| 8 × 100.000, temperature 12 | 0,5 | 3,23 s | 92,87% |
| 8 × 100.000, temperature 12 | 1,0 | 3,51 s | 95,21% |
| 8 × 100.000, temperature 12 | 2,0 | 3,53 s | 97,27% |

Other temperature settings 25/40, weight 0/0,05/0,3 and 4–12 restarts were explored in this same development.  Hyperparameter adjustments, no independent tests or causal comparison with the old 42,6% result, which used another fixture and budget.

**Limitation of the scorer demonstrated:** the true plaintext of this training has average Alice score -4,65844. An incorrect solution reached approximately -4,59146, above the truth. Therefore optimization of the tetragram score does not equal correct recovery; increasing only the budget can deepen this error. The regularization was chosen in the development to reduce this effect, without replacing the independent recovery tests.

Before freezing, we repeated six scenarios using `encode` and `segments` of the harness: same development text, 469, search seed 123, 128 codes and the final configuration:

| Codes | Distribution | Subsequent accuracy | Observed time |
|---|---|---:|---:|
| 52 | balanced | 98,14% | 3,73 s |
| 52 | skewed | 99,22% | 3,78 s |
| 75 | balanced | 98,63% | 3,30 s |
| 75 | skewed | **5,66%** | 3,10 s |
| 99 | balanced | 96,29% | 2,77 s |
| 99 | skewed | 98,83% | 2,43 s |

The explicit failure in 75/skewed prevents claims of guaranteed recovery, even in development. We did not adjust an exception to the scenario to delete it. The next step is the separate qualification with frozen parameters; if it fails, the confirmatory application to the books remains blocked.

## Algorithm verification

Four tests on `tests/test_fast_homophonic.py` passed:

1. Incremental Deltas versus independent Python computing in random inputs, repeated codes, and multiple sequence borders.
2. Correct count of tetragrams and audit of the final key integral score, without scoring transitions between books.
3. Key/score determinism under the same seed and preservation of unseen code slots.
4. Rejection of entries without tetragrams, negative codes, fractional or outside the supported domain.

The corpus Tibia has not been read or optimized in this development. No result of this implementation constitutes translation of 469.
