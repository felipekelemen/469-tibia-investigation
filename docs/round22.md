# Round 22 — comprehensive completion of the 12 cases of Chayenne

**The 12 cases that were limited in the 21 round were completed, without compatible key and no verifiable translation.** We did not change the vocabulary, codecs, key family or presumed borders. With the 84 cases already complete, the 96 configurations of this family are now resolved for Chayenne within these premises. This does does not rule out other ways to encode 469.

## How the search was completed

The pending cases were A=0/A=1 in compact decimal, continuous period key 6/7/8 and zero/one feedback. The key and state cross the separation between the two parts of the response. The internal spaces are unknown; the limit indicated by the emoticons is treated as word border, as in the previous round.

The previous search explored word divisions from the 36 initial digits. The new starts with the fragment of **13 digits**, whose position in the previous stream and cipher digit are known. The feedback is removed in the original order of the message before changing the verification order. The key does not restart in the shorter snippet.

We built an automaton that recognizes concatenations of the decimal codes of the 7.713 words of the frozen vocabulary. It simultaneously maintains the possible divisions, gathering equivalent paths. For a `p` period, each key has exactly a numerical prefix deciphered length `p` in the chosen stretch: these positions visit all the key elements once.

We enumerate these prefixes and discard only those that cannot begin a concatenation of words in the dictionary. By completing a key, we check the remainder of the short stretch and the larger stretch. The implementation has no limit of states, duration or number of solutions.

```
verified keys + keys rejected by an impossible prefix = 10^p
```

is checked in each execution. They are neither statistical tests nor coverage estimates. An execution error or missing record prevents marking the case as completed. C++17 code and Python verifier are published; the executable is compiled locally and does not integrate the repository.

## Results in both fragments

| Codec | Period | Feedback | Keys that explain the 13 digits snippet | Keys explaining both parties |
| --- | ---: | ---: | ---: | ---: |
| A=0 | 6 | 0 | 475 | 0 |
| A=0 | 6 | 1 | 270 | 0 |
| A=0 | 7 | 0 | 3.157 | 0 |
| A=0 | 7 | 1 | 3.730 | 0 |
| A=0 | 8 | 0 | 34.935 | 0 |
| A=0 | 8 | 1 | 59.769 | 0 |
| A=1 | 6 | 0 | 306 | 0 |
| A=1 | 6 | 1 | 292 | 0 |
| A=1 | 7 | 0 | 1.563 | 0 |
| A=1 | 7 | 1 | 1.966 | 0 |
| A=1 | 8 | 0 | 19.365 | 0 |
| A=1 | 8 | 1 | 47.694 | 0 |

“Explaining” in this table means admitting exact segmentation in the dictionary without affirming grammar or meaning. A short passage can admit tens of thousands of keys; none of these keys explain the whole answer in this family. The larger part works as additional restriction. The two fragments were already known and copied in the books; they do not constitute blind semantic validation.

For the real response, the sum coverage **444.000.000 key combinations/model**:9.854.522 complete keys were checked and 434.145.478 were eliminated by impossible prefixes. We do not claim to have explicitly deciphered 444 million messages. Equivalent keys in different periods are also not independent observations.

No surviving key, there was no new prediction for Avar Tar, Knightmare or the poll. Your previous results remain those of the 21 round; we do not count an empty transfer as a new independent test.

## Controls and ambiguity

We run **828 complete adjustments**:

- 360 synthetic fixtures: 30 per configuration, using six consecutive Baum/Barrie words with hidden internal spaces. The generator model is provided, but the key is not; this tests the exhaustive conclusion, not general selection of models.
- 12 Chayenne response adjustments.
- 456 settings of the same 38 round 21, controls under the 12 models: 19 internal shuffles and 19 pairs copied from discovery books.

All 360 positives kept the key true. **270 had a unique key, but only 35 also had a single word path in both parts.** The maximum was 127 keys in a fixture. The true key retention should not be presented as a single translation of all fixtures.

All **1.253 candidates** produced in the qualification were checked by dynamic programming in Python, independent of the C++ automaton. When both parties had single lexical reading, this reading was recoded and compared byte to byte with the numbers. 456 negative adjustments ended without keys; no 456 limited cases were left corresponding from the previous round.

The preparation of the positives conditions the six words to the lexicon and ensures enough length to cover the key. They are two authors already used in the project, with possible window overlaps. They are not new sources 360, Tibia phrases or unrestricted vocabulary tests.

A subsequent audit explains a cause of ambiguity of codecs:

| Synthetic codec | Two Words of Vocabulary | Same decimal code |
| --- | --- | --- |
| A=0 compact | BY / ME | 124 |
| A=1 compact | AHEAD / READ | 18514 |

These are arithmetic certificates of the tested algorithm, without assigning meaning to 469. numbers identical decimal entries remain identical after the same key and feedback. Therefore, knowing the key can leave distinct lexical readings; grammar and external evidence remain necessary.

## Verification and reproduction

```
make test
make round22
```

Replay requires **Python, NumPy and a C++17 compiler available as `g++`**. The environment used has g++ 14.2.0; version and options stay on `results/round22_compiler.json`. Compilation and execution are offline.

**218 automated tests** have passed. New tests compare all native algorithm results with independent enumeration in small periods and with frozen Python search in smaller dictionaries. They include feedback between fragments, correct phase starting with the second stretch, initial zeros, multiple segmentations and the difference between valid prefix and complete word.

The protocol, fixture data and code were recorded locally by hashes prior to the new search.There was no prospective public record.The source of the controls remains the frozen result of the round 21, without new sampling selected by the results.The coverage identity is verified in all 828 cases, with the candidates reviewed separately.

## Range and next path

The result rejects the exact fit of these models in the lexicon and assumed borders. It does not reject missing dictionary names, larger units, other states, other languages or other algorithms. We do not authenticate new English parallel text in this round.

The pending completion of the 12 cases is closed. The next priority path is to test larger units — phonemes, syllables or morphemes — with an external vocabulary fixed before targets and hidden vocabulary qualification. Numerical relations with 639, 67538 and 3478 may restrict models but do not receive theme meanings. The learners who failed in the 17 round are not promoted by this result. P01/P03/P05/P06 remain open.
