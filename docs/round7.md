# Seventh round: exact parser of digits, two benchmarks and format limits

**No translation of 469 was found.** We ran two versions of a parser of borders/zeros in external ciphers with known answers. The second improves recovery, but both fail in global qualification, even getting correct key and true odds from the homophones.  There was no key search or new reading of Tibia's books in this round.

## Independent result V2

V2 was chosen in development and frozen before opening new authors: Lucy Maud Montgomery and Joseph Conrad. Baseline V1 uses exactly the same new ciphers, keys, emissions, and rules. The decoder does not receive borders, omissions, or the true number of letters from the evaluation message.

Each cell has 30 cases. Passing simultaneously requires >=95% of F1 of borders, F1 of code spans and accuracy of letters by editing distance. Gate requires at least 27/30 in all cells.

|Letters|Zero rule|V1 paired, known rule|V2 known rule|V2 rule selected|
|---|---|---:|---:|---:|
|64|Preserve all|30/30|30/30|30/30|
|64|Always omit|20/30|22/30|22/30|
|64|IID 0,3|25/30|27/30|27/30|
|64|Contextual|30/30|28/30|28/30|
|128|Preserve all|30/30|30/30|30/30|
|128|Always omit|19/30|24/30|24/30|
|128|IID 0,3|27/30|29/30|29/30|
|128|Contextual|30/30|30/30|30/30|

The paired improvement is **211→220 cases approved in 240** under known rule condition. The average accuracy of letters reaches 99,12%, but only **185/240 plaintexts are fully accurate**; the baseline has 165/240. These numbers should not be confused with 99% of correctly translated messages. In the selected rule mode, 183/240 plaintexts are exact.  Neither gate oracle nor gate selected passes globally; the two total default scenarios remain below the minimum. We didn't readjust the model using these results.

The IID and contextual scenarios pass the predefined cells of V2. This qualifies only these favorable cases with key/emissions provided, in the two tested extensions. It does not establish the law of real zeros nor recovers the key of 469; it does not promote a partial qualification the solution of the problem.

## What was executed before V2

V1 had 240 positive conditions of Stevenson/London and 480 paired order controls. The linguistic model greatly improves the baseline of uniform letters, but passes only 214/240 oracle conditions and fails in three of the eight cells.

The search is accurate for your probabilistic model. In all 26 cases that fail, the wrong path has greater objective than the true one, with advantages between 0,4872 and 20,8001 in log-probability. Soon more attempts from the same search would not solve these failures. The solution requires other information or model, not just more optimization budget.

After opening V1, four context/backoff settings were compared in these same data: 219, 231, 220 and 229 240. Passes was selected order 4/backoff 10, keeping the same external training segments. **231/240 is development**, distinct from independent V2. V1 includes a case with index in Roman numbers; it was not removed retrospectively.

## Controls and constructive ambiguity

The two versions add up **480 positive conditions and 960 paired controls**; the scenarios share 120 snippets/keys from four authors. They are not 1.440 independent plaintexts. The controls keep the codes and their frequencies, shuffled units or blocks of eight. Default flags are preserved in cases without context; in contextual law, reserialization can change the size.

In V2, there was a wrong plaintext with later path >95% in the scrambled code controls and two in the block controls.  Confidence is conditional on the model; it is not a certificate of grammar or translation.  Some blocks can keep true words/phrases, so these controls are not universally declared meaningless.

There is also a demonstrable ambiguity before using English. If all initial zeros are omitted, the same raw `10` represents:

```text
[10]       → 10
[01, 00]   → 1 | 0
```

If the omission is optional IID, `00` may come from preserved `[00]` or `[00,00]` with both omitted initial zeros. Witnesses have been built and verified in the imported inventory. Thus, these serialization classes are not injectable without additional restrictions: they do not guarantee accurate recovery of any code sequence. This does not demonstrate two valid English phrases, it does not prove that 469 uses these rules and does not rule out delimiters, state, context, checksums or linguistic redundancy that resolve particular ambiguities.

## Consequence and next priority

The segmentation component now has reproducible implementation, separate measures of borders/codes/letters, controls and measured limits. It is not yet a decryptor: providing the key and true emissions was a strong advantage, unavailable in the real books. The V4 map and the `BUT I WAS` fragment of the previous round do not gain further confirmation with these external experiments.

Prioritise an additional rule of borders/zeros, which can be checked without choosing apparent words, and external templates with stronger words/context, including known names and collisions. Any new family should be frozen and qualified in new data, keeping the copy structure in controls. A distribution of omissions by code/state should also be compared to IID without treating copied occurrences as independent. Joint search of key and targeting needs its own benchmark with hidden key; this conditional gate does not replace it.

## Play and check

```sh
make round7
make test
```

93 tests passed. `make round7` checks hashes, totals and 32 exact representative parses, of both authors/lengths/rules of each version. The complete protocols, synthetic data, controls and metrics are in `data/raw_parser_v{1,2}_protocol.json` and `results/raw_parser_v{1,2}.json`. The [method report](raw_parser.md) explains the probabilities, design and integral reexecution. `results/raw_parser_summary.json` distinguishes approximate recovery, exact plaintext, exact path and confidence in controls.
