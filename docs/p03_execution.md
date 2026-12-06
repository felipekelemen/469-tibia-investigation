# P03 run — generational comparison and variant prediction

**Result: strong compressibility for reasons, but copy compression does not identify absence of message. No translation was found.** The positive test is decisive for interpretation: the same advantage of copy assembly appears when modules contain real encrypted English.

## Fixed models and criteria

`python scripts/generative_comparison.py` compares three encoding models in the original digits and the imported 0 row representation:

1. **Uniform:** literal width `ceil(log2 K)` and lengths of books encoded with Elias gamma. The alphabet is given and its cost is omitted in all models. Two bits identify the model family.
2. **1 order markov:** Start and transition counts learned in 68 discovery books, each count serialized as gamma(+1 count), 0,5 smoothing and frozen probabilities. The cost of the data is the ideal length of arithmetic encoding plus two bits per book, not a binary file of fractional size actually produced.
3. **Statistical copy grammar:** motifs of the lengths 4,8,12,16,24,32, selected only in discovery by incremental coverage of positions without overlap. Up to 128 entries; dictionary size chosen at discovery cost between 0,1,2,4,8,16,32,64,128, paying four bits for choice.  Each literal reason and its length is paid, the dictionary size, the lengths of books and each literal/reference token. A parsing by dynamic programming finds the lowest cost of data in the fixed dictionary. The held-out test does not create entries, updates frequencies or chooses the dictionary size.

The dictionary is serialized as literal text. The frequency of overlapping windows is used only to propose reasons; the coverage discounts already covered positions, and the final compression is measured by the exact parsing, preventing counting the same interval several times as real economy. The emission of tokens has roundtrip checked in all sequences. The rules are not a linguistic algorithm and the row map 0 does not get meaning by presumption.

A development version that only chose the 128 most frequent reasons wasted the dictionary with displacements of the same phrase and failed even in artificial assemblies. The coverage heuristic was developed to correct this deficiency in synthetic controls. This comparison remains exploratory, not a confirmatory analysis preregistered. The final controls use 12 seeds, but not independent authors and their windows may overlap.

## Results in the game data

| Representation | Copy: paid total bits | Markov 1: paid total bits | Uniform |
|---|---:|---:|---:|
|Original digits|21.296|35.386,45|46.084|
|row0|14.650|19.157,63|23.824|

The final dictionary has 128 input in the digits and 120 in row 0. These results are description lengths for three specific finite models. They do not reproduce every upstream MDL competition nor cover all forms of language or generational models. The raw and row bits 0 should not be compared as if both representations encoded the same information: row 0 collapses the identity of the homophones and depends on a globally imported table.

In the two books held-out, grammar uses 16 short references in the digits, covering 63,33% of the 120 positions, and 6 row references 0, covering 39,34% of the 61 symbols. In the digits the conditional cost is 372 bits versus 395,14 bits Markov; in row 0 are 253 bits versus 209,31. Short fragments remain shared, as split rules out just raw coincidences of 16 or more digits. Therefore this partial prediction does not demonstrate generalization to entirely new motifs. The total benefit is mostly learned in the repetitive corpus of discovery. We do not use the books held-out to improve or readjust the dictionary.

## Positive and negative: power test

We use the last ones. 20% *Alice's Adventures in Wonderland*, preserved in the project's external reference. A random monoalphabetic replacement creates ciphertexts with known plaintext. The lengths and separation of books are the same as row 0(5.729 total symbols,5.668 discovery and 61 are held-out). 12 synthetic replicas by scenario:

- **Continual Encrypted Prose:** Real English successive segments.
- **Coupled encrypted proof:** 16 modules with English fragments of 24–96 letters, mounted repeatedly in the books. There is meaning in the fragments; the random order does not promise coherent whole book essays.
- **Mount without plaintext provided:** Same choice of modules, lengths and assembly of the previous scenario, but the letters of each module are shuffled once before copying it. This preserves the marginals of the modules and their reuse. The label describes the generator, does not prove absence of any mathematical interpretation possible.

| Scenery | Medium(copy−Markov),bits/symbol | Replicas in which copy wins |
|---|---:|---:|
|Encrypted continuous prose|+0,471|0/12|
|Copyed encrypted prose|−1,902|12/12|
|Assembly of shuffled modules|−2,468|12/12|

The rule **“copying beats Markov ⇒ nonlinguistic data”** would correctly classify 12/12 negative assemblies, but would also incorrectly classify 12/12 copied-prose positives: **100% false positives in this scenario**. This does not refute every upstream statistical analysis; it refutes the sufficiency of this rule for a semantic conclusion. There is no new test establishing that language 469 means nothing.

## Prediction of out-of-set homophones

Three predictors conditioned to the symbol row 0 were adjusted in the 68 books: marginal frequency per symbol; transition from the previous homophone of the same symbol; and two previous symbols as context. Context distributions are interpolated with the marginal one, with weight `n/(n+5)` and smoothing 0,5, without adjusting these values to the held-out one. The current code is the target, not the input of the predictor.

| Forecaster | Hits in 61 codes held-out | Bits/code |
|---|---:|---:|
|Marginal by symbol|6/61(9,84%)|3,3482|
|Previous homophone of the same symbol|17/61(27,87%)|3,3471|
|Two previous symbols|21/61(34,43%)|2,6250|

The context provides mechanical gain in the cutout, but the set has been historically examined and its 61 codes belong to a correlated component. The list of codes allowed by symbol comes from the entire public corpus as a condition of the imported map; we do not claim independent inference of that list. We do not attribute confirmatory p or translation to these correct answers.

The exact sharing graph of 8 symbols has only two components, 68 and 2 books. We also calculate the two directions leave-component-out; one trains in only 2 books to predict the other 68, with close hits of 20% for all models. This imbalance limits comparative validity. There are no three independent partitions on this threshold, and smaller/transformed dependencies remain possible. 9 alignment ambiguities of zeros are not resolved by this experiment, which is conditional on imported streams and does not use zeros as a predictive channel.

## Tests, exits and next steps

Six tests passed in `tests/test_generative_comparison.py`: cost calculated by hand and roundtrip; frozen dictionary during test; absence of reasons and transitions across books; frozen Markov counts even before new state; frozen variant model; and known positive compression/roundtrip. JSON contains seeds, hypotheses, counts, costs, dictionaries and outputs of controls. Execution only uses the Python standard library.

The next step for P03 is to increase controls with independent authors and generators and evaluate variants in really new external content. A richer competition can discriminate particular scenarios, but must first show power to separate copied encrypted prose from mount without plaintext. Do not treat compressibility, contextual dependency or code prediction gain as proof of a translation or universal message absence.
