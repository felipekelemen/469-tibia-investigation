# First cryptanalytical battery: limited negative result

No verifiable translation was found. There is no external English text matched with these books. The result `NO_VERIFIED_TRANSLATION` describes the battery executed; it does not prove that every cipher or every message is impossible.

## Replicable protocol

Run `python scripts/cipher_battery.py --nulls 19` after audit. Dependency: NumPy (registered execution: 2.3.5). Independent English source: *Alice’s Adventures in Wonderland*, Lewis Carroll, Project Gutenberg, fully preserved with `data/english_reference` license. SHA-256 and URL are in the result and `SOURCE.json`. We remove Gutenberg headers/wheels and everything except A–Z. The first 80% train tetragram probabilities with additive smoothing 0,01; the last 20% are positive control, without adjusting the model to Tibia numbers. Log average 10: higher is better. This measures local similarity to literary English, not translation or meaning.

The discovery group contains 68 books. The books 20 and 54, together a single component of repetitions are held-out: 61 codes/120 digits. They have no shared literal snippets of at least 16 digits with discovery. They share content among themselves; they do not constitute two independent observations. Smaller and transformed repetitions remain possible. The corpus was already public; it is a computational holdout of the selection, not a totally blind prospective test. The strictest fragmentary audit protocol leaves only 58 digits, insufficient for convincing evidence.

## Implementations effectively executed

The grid contains 1.092 candidates over three representations: two-digit codes restored as integers; original digits as integers; intermediate layer letters as A=0...Z=25, with the `*`=26 mask (reduced to 0 in the 26 modulo operations). The apparent lexical value of intermediate letters is not assumed to be true.

- Affins: `(a*x+b) mod26`, all 12 invertable multiplier and 26 displacements, in each representation. This includes Caesar/identity and alphabetic reversals.
- Vigenere: periodic sum/subtraction of the `469`, `3478`, `BEHOLDER`, `BONELORD` keys, with digits such as their values and letters such as A=0. The phase starts again in each book.
- Keyless columnar transposition: 2–16, widths reading left-to-right columns, irregular lines allowed; direct/inverse directions.
- Rail fence: 2–8 rails, direct/inverse directions.
- Separate exploratory homophonic substitution: Arbitrary map of 100 codes for 26 letters; four restarts of annealing, 5.000 mutations by restart, selection only in discovery. There are many great locations and this short search does not rule out the family. No semantics has been assigned to outputs.

They are finite conventions, not covering all transpositions, substitutions or polyalphabetic ciphers.  Not all orders of columns or general Vigenere period searches were tested in this round.

## Controls and selection

Each control receives the same entire grid of 1.092 candidates; the best is chosen in discovery and only then scored in holdout. For each of the three classes there are 19 replicas with seed 4693478: uniform values in the representation alphabet; shuffle of the values of each book (preserve marginal frequencies); shuffle of contiguous blocks of eight values (preserve order within the blocks). The representations are controlled separately: it is not a generational model set of digits/codes/symbols. 8 blocks do not exactly preserve all bigrams.  Minimum resolution of p is 0,05; p values are descriptive of this score, never probability of correct translation. The homophonic search does not receive nulls with new optimization: therefore, it has no p or statistical affirmation of success.

## Results

| Measure | Medium score |
|---|---:|
| Secret English by Alice | -4,1437 |
| Even shuffled English | -6,4541 |
| Best candidate in discovery | -6,3077 |
| Same candidate in holdout | -6,3074 |
| Homophonic replacement in discovery | -5,6169 |
| Same homophonic map in holdout | -6,0291 |

The candidate with the highest score in discovery was the columnar transposition of the symbol representation 15 width. The empirical top tail p in the holdout were 0,25 against uniform, 0,40 against marginal shuffle and 0,15 against blocks. It does not convincingly surpass the controls. The complete outputs are in `results/cipher_battery.json`; none constitutes coherent English. The discovery/holdout difference in homophonic replacement is compatible with overfit; it does not offer validated translation.

The score correctly recognizes the positive English control and distinguishes it from its shuffle by 2,31 units log 10 per tetragram. This test demonstrates basic sensitivity, not power for all text, domain, or algorithm.

## Tests and next step

`python -m unittest discover -s tests -p test_ciphers.py -v` validates the classic Vigenere vector ATTACKATDAWN/LEMON→LXFOPVEFRNHR, an irregular columnar transposition with known vector, the sensitivity of the score and the absence of 16-grams shared between groups.

The priority before increasing searches is to obtain a long and external pair number→English or a really new historical fragment. For additional computational work: null with accurate bigram preservation; homophonic optimization with optimization-by-optimization controls; domain independent scorers; and decoding with explicit criteria of words/phrases and external pairs. Increase ngram score without validating reading does not meet the goal.
