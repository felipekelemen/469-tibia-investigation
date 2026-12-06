# Thirteenth round: exact columnar transposition between anagram texts

**No translation was found.** A pure columnar transposition, with any order of 2–32 columns, incomplete rows without completion and global reversals, does not transform the book ID22 into Kharos. The rejection is exact for this relationship between two texts. It does not assume that one of them is plaintext and does not rule out transposition as component of an unknown cipher.

## Why Test This Relationship

The two books have 137 digits and the same histogram, but the previous round excluded the conservation of the imported codes of ID22. The new hypothesis operates directly in the digits, without tokens provided, learned omissions, arbitrary letters or English score.

No examined source provides a certified column rule for this pair. We tested a classical family requested in the plan, not an intention attributed to CipSoft. The data and equality of histograms were already public/exposed; the protocol preceded the new results, without making them blind confirmation.

The search for the first round tested natural columnar orders, 2–16, widths with projected representations 26 modulo and linguistic punctuation. Here the goal is complete raw equality and the order of columns is an arbitrary permutation. They are different questions, and the new test does not improve or replace a non-existent translation.

## Frozen family and exact key inference

In `data/columnar_pair_protocol.json` we fix:

- widths from 2 to 32, with all exchange rates of columns;
- Input writing on fixed width lines without padding;
- reading each column from top to bottom, in order given by the key;
- the last incomplete line, with lengths determined by the size of the input;
- direct and inverse operations and optional global reversal of input/output.

They are 248 parameterizations of width/operation/reversions; some may represent equivalent transformations. They are not only 248 keys: each width allows any order of columns. We do not add column reversals, line permutations, local corrections or exceptions after searching.

For a width, each column is a known string. The algorithm tests whether the output is a concatenation of all these strings, each used once. Dynamic programming counts the orders of identical column classes. The physical key count multiplicity number multifactorials of the classes. This prevents declaring a single key only because two columns are equal in the adjustment text.

The limit is 100 thousand states and 256 explicitly enumerated keys. A state limit returns inconclusive; never incompatible. A count greater than 256 keeps the exact count, but marks the incomplete key list. Each retained key needs to reproduce exactly the output. No Englishman is used to tie or choose a key.

## Qualification with second text not used in adjustment

For each width, synthetic pairs were generated: 30 decimal input IID of 137 digits and output encrypted with a random key.  Then we generate another entry of 173 digits, encrypted with the same key. The infer receives only the first pair and true width; it does not see the second output to choose key.  Therefore, this is a key recovery qualification with known **pair**, not a decryption without plaintext or an English coherence test.

The gate requires complete viability in 30 pairs by true width and single key with exact prediction and decoding of the second text in at least 27/30. All widths pass:

|Width|Pairs by width|Single key and exact second text|
|---|---:|---:|
|2–29|30|30/30 in each width|
|30|30|29/30|
|31|30|29/30|
|32|30|29/30|

All 930 pairs are viable. In the remaining three cases there are two keys compatible with the first pair and different predictions in the second. We didn't choose the real key by consulting the second exit.  They are identification flaws in that sample, not optimization failures or meaningless texts.

We also generate 30 controls with repeated columns, width 16, to verify the treatment of ambiguity. Each one has compatible 1.828.915.200 physical keys. The 256 keys retained in each case produce different 256 outputs in the second entry. The program preserves this ambiguity. An additional unit test uses a whole zero input: the correct count is exactly `16!`, although all keys reproduce the same adjustment input.

These controls measure mechanical capacity under the specified generation. They do not provide numerical/English equivalence for 469. The width is provided in the qualification; in the actual texts all widths and orientations are tested.

## Result in ID22/Kharos pair

None of the 248 parameterizations admits key. There was no limit reached. In all, the rejection happens in the first state: no complete column can start the required output string. Changing the order of the other columns cannot solve this contradiction.

After opening this result, we did an independent check of the necessary condition.  Another script builds the grid line by line, regardless of the infer or encryptor. For each column, it records the first digit that differs from the required prefix. 248 certificates were produced, with 4.216 divergence witnesses.  This is a posterior deterministic diagnosis, without further adjustment, statistical significance or confirmatory claim.  Valid peer tests, including operations/reversions, verify that the certificater does not reject positive examples.

This result only explains why the specified family does not relate the two strings. Books can contain different messages without a direct transposition between them. They are not a certified cipher/plaintext pair.

## Range over matrices and other pairs

The width 16 admits any permutation of the columns, including the orders that could be constructed by ranking the values of a matrix 4×4 of skulls. No order of this subclass explains the relation ID22→Kharos under this full column transposition operation.

This does not test dates, BEHOLDER/BONELORD renaming, Hill or other matrix operations. One matrix can participate in another layer without producing this direct relationship. We do not infer no matrix key from this result. Historical limitations remain.

The ten directional pairs of the five internal groups of equal histograms are also incompatible with the family. Kharos was also shuffled in 99 digit exchanges and 99 blocks of eight, preserving their length and histogram; the complete search was repeated in each control and all became incompatible. Therefore, the incompatibility of the target is not a signal that distinguishes these controls, nor evidence of presence/absence of language.

The protocol provided for applying any key that would adjust the primary pair, without changes, to the five canonical pairs of increasing IDs. Since there was no primary key, this step was not triggered. IDs do not provide historical order, and the other pairs would not automatically be semantic validation.

## Decision and next priority

Register the rejection of this columnar relationship without increasing the width or adding padding/exceptions to try to adjust the same pair. There is no identified key, candidate English reading or advance in externally confirmed meaning. This is a negative structural result, not a partial solution of a book.

On the matrix front, the next priority work goes back to historical evidence: to locate verifiable material from the room and its stacks before opening more key families. An external pair with attested meaning or a rule of serialization of independent origin remain priority. None of the four main pending deliveries has been completed.

## Reproduction

```sh
make round13
make test
```

The verifier reproduces all the positives, ambiguity controls, searches in the shuffles and real pairs, in addition to independent certificates. The tests include known vectors, comparison with exhaustive enumeration of permutations in small cases and protection against false unicity/limits. Results: `results/columnar_pair_experiment.json` and `results/columnar_prefix_certificates.json`.
