# Recover borders and zeros without receiving tokenization

This round tests a required component for a possible 469 translator: interpreting a raw string when initial zeros can be omitted. **The correct keys and emission distributions are provided in the tests.** This makes the problem much easier than deciphering 469. No result of this benchmark validates a key, tokenization or community translation of books.

## Probabilistic model and exact search

The encoder has 99 two-digit codes, all except 39, divided between 26 letters. The distribution and homophones are random, with unequal frequencies. The decoder receives the true map and `P(code|letter)`, standardized by letter; it does not receive the original length, borders or positions of the zeros.

In each raw position, a edge can consume two digits as an integer code or a `d` digit as `0d` with zero omitted. Its probability is the product of:

- probability of the letter in the character template;
- probability of code given the letter;
- probability of preserving/omitting zero when the code starts with zero;
- probability of continuing the message, `127/128`.

There is a final stop factor `1/128`, corresponding to the geometric prior `P(N=n)=(1/128)(127/128)^n`, for `n>=0`. Thus the goal does not use the naive sum of log-frequency combined tetragrams to compare different lengths. Linguistic transitions are normalized. Length distribution and language model continue approximations to real texts.

Dynamic programming saves the forward sum and the best Viterbi path by position, last letters and previous code modulo 3. This state is sufficient for the tested models. There is no beam nor sampling in the parser: all admissible paths are considered, merging equivalent states. Every possible result reproduces exactly their raw digits by serializing codes/nomissions.

Independent tests enumerate small paths and confer the total probability, maximum and later. They also confer the context of fourth order, normalization, absence of silent cleaning, rules and preservation of controls.

## Rules and experimental design

Four laws generate messages:

1. preserve all zeros;
2. omit the first zero of all code 00–09;
3. omit independently with probability 0,3;
4. omit if the previous code has left 1 modulo 3; at first, preserve.

In **oracle** mode, the decoder receives the true rule. In **selected** mode, it chooses between eight models using only the marginal probability of a separate calibration message with 512 letters: the two deterministic rules, five IID (0,1/0,3/0,5/0,7/0,9) rates, and the contextual one. The choice is fixed on the evaluation message and its controls. The contextual rule is a predefined synthetic control, not a hint of the lore nor hypothesis demonstrated for Tibia.

Each version has 30 cases per length/rule: 64/128 letters × four rules = **240 positive conditions**, coming from 60 snippets/keys. The four regimes are paired, not 240 independent plaintexts. Sources and implementations were frozen before each qualification. Windows can cut words/phrases.

The gate simultaneously requires F1 of internal borders >=0,95, F1 of code spans >=0,95 and accuracy by editing distance of letters >=0,95, in at least 27/30 cases of each cell. F1 does not count the mandatory endpoints. Spans and letters are distinct measures: borders may diverge even when the same sequence of letters is recovered by homophones.

For each case there are two controls: shuffle codes or exchange blocks of eight codes, keeping their multiset. In the rules without context, omission flags are also moved, preserving exactly the raw length. In the context it is necessary to reserialize according to the same law, and may change the length.  Both remain valid ciphers with known structural response, but changed order. It is not claimed that all control is meaningless.

## V1: qualification and diagnosis

New authors: Robert Louis Stevenson, *Treasure Island*, and Jack London, *The Call of the Wild*. Model: Standardized transitions of order 3 derived from the previous wide scorer. Baseline: Uniform letters, with the same key, emissions and true rule.

Cases that pass the three criteria:

|Letters|Rule|Oracle V1|Selected rule V1|Uniform Baseline|
|---|---|---:|---:|---:|
|64|Preserve|30/30|30/30|30/30|
|64|Always omit|20/30|20/30|2/30|
|64|IID 0,3|26/30|25/30|12/30|
|64|Contextual|28/30|28/30|13/30|
|128|Preserve|30/30|30/30|30/30|
|128|Always omit|25/30|25/30|0/30|
|128|IID 0,3|27/30|27/30|6/30|
|128|Contextual|28/30|28/30|13/30|

The two global gates fail. The oracle version passes 214/240 cases, but it is not correct to use this sum to ignore weak cells. Preserve all zeros is a trivial structural baseline of pairs, not evidence of cryptanalysis.

In 26 oracle cases that fail, the wrong path scores strictly above the true: advantages of 0,4872 to 20,8001 in log-probability. As the search is exact for this model, increasing attempts does not recover the truth using the same goal. The explanation is a limitation of the provided model/information, not search failure. This is does not rule out stronger models.

In the 240 scrambled code controls, only 60 paths are exact and the average accuracy of letters is 73,13%. In the blocks, they are 109/240 and 95,89%. There were respectively 1 and 5 wrong paths with later paths above 95%: this later measures confidence **within the model**, there was no real or semantic correction.

Quality limitation recorded after opening: 0 case of 64 letters of Stevenson contains index with Roman numbers. Results and gate V1 remain intact; we do not remove the case retrospectively. We do not describe all this benchmark as continuous grammatical phrases.

## Developer after failure

All 240 cases V1 are now development. Four interpolated models have been compared, with orders 4/6 and backoff 1/10. They use exactly the same external training segments of the previous scorer without crossing sources.

|Order|Backoff|They pass through development|Lower count in a cell|
|---|---:|---:|---:|
|4|1|219/240|24/30|
|4|10|231/240|26/30|
|6|1|220/240|22/30|
|6|10|229/240|25/30|

The selection maximizes the worst cell, then the total of passes and the lowest accuracy, with tie in the lowest order/backoff. Order 4/backoff 10. **231/240 is not independent qualification.** Development provides key, emissions and true rule; rule selection has not been reevaluated in this grid. Context and smoothing change together; it is not assigned separately the gain to the order.

## V2 and artifacts

The selected version was frozen before qualification in *Anne of Green Gables*, Lucy Maud Montgomery, and *The Secret Agent*, Joseph Conrad. The windows start at least 10.000 letters inside the books, to reduce the front matter problem identified in V1. The V1 baseline runs on the same new ciphers, avoiding confusing author/key exchange with model gain.

V2 results and operational decision are in [round synthesis](round7.md). Full sources, headers/licenses, URLs and hashes are in the `data/raw_parser_reference/` and `data/raw_parser_reference_v2/` directories. No data from 469 or lore word was used in these qualifications.

```sh
python scripts/raw_parser_benchmark.py --run
python scripts/raw_parser_benchmark_v2.py --run
make round7
make test
```

The `--run` commands refuse to replace an existing qualification. To reexecise fully, move the existing JSON to a preserved copy and rotate under the same protocol; the execution time will change the hash of the result. `make round7` checks the published artifacts and repeats 32 representative parses without reopening model selection or searching keys. The development also has its own artifact, `results/raw_parser_v1_diagnosis.json`.
