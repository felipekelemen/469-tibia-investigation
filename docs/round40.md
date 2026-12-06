# Round 40 — reproducing a translation claim using Hellgate

29 November 2026, UTC. **The proposal published in the issue 18 of s2ward/469 does not produce the translations assigned to it.** Its supposed inverse matrix is also incompatible with the two Hellgate matrices provided to the project. This is a verifiable negative for this proposal, not for every matrix cipher or for the existence of text in 469. The mission continues **I — inconclusive**.

## Selected source and search limits

[issue 18, opened in April 2023](https://github.com/s2ward/469/issues/18) presents a possible translation of Avar Tar and assigns Knightmare the phrase **“EYE OF THE BEHOLDER!”**. It publishes Python code and receives a comment with another version. The author also reports asking the model to make `46781` result in `BEHOLDER`. This correspondence is a condition imposed on the generation of the answer, not an independent meaning discovered.

GitHub provided the body of issue and its four comments. We downloaded and visually inspected the four attached images, which contain other chat responses. Chat captures do not prove code execution or CipSoft authorship. The closed status of issue also does not validate the solution.

The [acquisition protocol](../data/round40_protocol.json) was fixed before **12 textual queries**, two web readings, two readings by the GitHub connector and four image downloads. Direct reading of the old forum failed with 403. Some extensive queries returned many irrelevant results; we kept this in the record, without presenting the search as an exhaustive survey.

Other clues were classified without inventing an algorithm:

- [Historical claim on Khundahamar](https://forums.tibiabr.com/threads/61176-linguagem-dos-behloders-decifrada): indexed excerpt, no full recovered rule. Disputes raised by participants is not evidence of fraud.
- [Question about semiprimes and RSA](https://www.reddit.com/r/cryptography/comments/lmbjfk/squarefree_semi_primes_in_a_cypher_text_is/): no specified exponent, modulus or serialization; does not provide an executable decoder.
- Avar Tar's morphology proposals and the codebooks of the initial repositories had already been examined in the R24. The recovered excerpts did not add new rules that would justify repeating them.

[Catalog](../data/round40_sources.json) and [search log](../data/round40_discovery_log.json) preserve these distinctions. There were no messages to third parties. The next protocol was frozen after reading the proposal and before executing its mechanisms; it is not a blind discovery.

## The supposed inverse is not an inverse

The numerical matrix published as inverse is:

```text
-1  1  1  0
 1 -2 -1  2
 0  1  0 -1
-1  2  0  1
```

Calling it B, we calculated AB and BA for each of Hellgate's old and later matrices. No product is identity. More precisely:

| Matrix A | GCD of the entries of AB−I | GCD of the entries of BA−I |
|---|---:|---:|
| Earlier | 1 | 1 |
| Later | 1 | 1 |

For a product to be the identity modulo m, every entry of its difference from I must be divisible by m. GCD 1 rules out **every integer modulus m≥2** for these exact pairs of matrices. There is no need to try hundreds of moduli. Two implementations verify the products; controls with known integer inverses pass in both multiplication orders.

This does not refute any other matrix, permutation or compound transformation. Nor does it solve the historical measurement of stacks or the date of their change.

## What scripts really do

We ran the two complete code blocks in bounded subprocesses without repairing their algorithms. We then checked their outputs against public implementations of the described operations. Block hashes are in [round40_code_sources.json](../data/round40_code_sources.json); external source code and complete images remain in private captures.

| Version | Literal result for Knightmare |
|---|---|
| Original code | Stops with `ValueError` when trying to convert `!` to an integer |
| Comment code | Produces characters and repetitions of `AAAA`; does not produce the alleged phrase |

As a separate and previously stated diagnosis, we removed only punctuation from each group, preserving the spaces. The original then produces:

```text
:S@J B9@O 1`J@ 9NCO <N@I AAAA BA@D
```

Therefore, the problem is not limited to punctuation. In the four combinations of version and representation, none reproduces Knightmare's claim.

The original code transforms each group into a vector of **four digits**: completes short groups with zeros and discards the rest of the long groups. For example, `46781` and `46789` both produce `;P?N`; `46781` does not produce BEHOLDER. For the two parts of Chayenne, the outputs are `<NAD` and `?@AN`, after discarding respectively 32 and 9 digits. This is not reading the full content of these texts.

The comment version changes the unit: reads each group as a single integer. Its transformation, in cases that fit the used integer type, is reduced to `(−n,n,n,0)`, followed by reduction modulo 128 and addition of 65 before generating characters. Thus, it depends only on `n mod128`, and `3478` and `3606` produce the same output. The first part of Chayenne causes `OverflowError` in the conversion to the native integer of 64 bits. Reduction modulo 128 is applied after that conversion; it does not prevent the overflow. Tokens containing punctuation can be silently discarded and converted into the `AAAA` block.

We did not introduce modulo 26, a new segmentation, additional words or other matrix to get English. The collisions demonstrate loss of information in these procedures without proving that the entire game was generated without text.

## Image checks, including 5×5

The first image presents `[2,9,6,3]` and later matrix, assigning them the result `[2,6,8,1]`. The displayed layout, vector 4×1 to the left of the matrix 4×4, does not define a valid multiplication. Checking the two usual orientations:

- Matrix times column vector: **[20,68,38,71]**.
- Row vector times matrix: **[29,53,83,20]**.

None matches the result displayed. No full mapping was provided to justify the additional conversion to English.

The following images call the procedure a Nihilist cipher and display a 5×5 grid. They assign `34 → G` and `78 → A`, ending with another English phrase. We literally test the coordinates with indices starting at 0 or 1, in both row/column orders: **34 does not result in G at any of the four conventions; 78 is off the grid at all**. The 25 grid elements pass the positive indexing controls at each convention.

This check isn't a search of the entire Nihilist family. The previous steps between the digits and the supposed intermediate symbols remain unspecified enough; we do not fill the gaps.

## Controls, qualification and range

The NumPy implementation and an independent scalar implementation agree on **426 comparisons**: 200 random tokens, nine boundary cases and four unit vectors, in two versions. The comparison includes results and exception classes. The environment and scope of integers of 64 bits are recorded.

**792 controls**:99 shuffles and 99 uniform digit sequences for each of the four priority records. All preserve group lengths; shuffles preserve their histograms and treat repetitions consistently. Chayenne parts are not independent sources. Each control was evaluated by the two versions:

| Version | Assessments completed | Exceptions |
|---|---:|---:|
| Original, with numerical groups only | 792 | 0 |
| Comment | 594 | 198 overflows, all in the first part of Chayenne |

Some short controls contain only letters A–Z, and a shuffle keeps the output of the first part of Chayenne in the original. None of these facts are evidence of meaning: the code discards digits and compresses integers in few characters. Metrics are descriptive, without fluency test or p-value. We do not choose words by lore.

The [complete results](../results/round40_mechanical_audit.json) include the 16 real diagnostic cases, the 792 controls, certificates and comparisons. The [literal execution record](../results/round40_exact_source_runs.json) preserves the error and the characters issued by the two published scripts. The actual texts were already displayed; there was no semantic validation held-out.

## Decision and reproduction

**H140:** the inverse and scripts of the issue 18 do not support the translations assigned. **H141:** the matrix and coordinate operations displayed in the images do not reproduce their alleged results. These two proposals are closed in their explicit scopes.

The result does not reopen M1 or change the overall conclusion. The next useful acquisition is a complete rule or primary source for claims still without origin, not free adjustments of this already contradicted proposal.

Offline public replay: `make round40`.  Optional checks of captured bodies and execution of exact scripts, when available: `python scripts/run_round40.py --check-private`. The public replay checks the implementations and published records; without private captures, it does not rerun the original external blocks or authenticate the sources by itself. The final check is at `scripts/check_round40_publication.py`.

Completed public replay: **350 tests passed**, with 1071 preserved copy files and all new recalculated results. The closure audits v3 and the publication R39 have also passed. It is a copy on the same machine without network; it does not constitute external review.
