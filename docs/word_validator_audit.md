# Independent lexical evaluation — round 6

**The evaluator did not pass the qualification as a general judge of coherence.** His costs serve to order exploratory readings; do not allow to confirm translation or reject English in 469. No key has been set in this round.

## Model and protocol

The model uses words and transitions between words from *The Secret Garden* and *My Man Jeeves*: first 80% of the tokens for training, last 20% for development. 106.204 Training tokens and 3.833 words in vocabulary. These authors do not integrate the tetragrammaton scorer V4. Full sources, including headers and licenses, are in `data/word_validator_reference/`with URLs and SHA-256 ed `SOURCES.json`.

A trie and a segmentation search with beam 8 insert only spaces. There is unigram backoff in the transitions and explicit cost of unknown words; lore names do not receive bonuses. Four settings have been compared in development. The chosen one uses unknown cost 2,5 and 20, backoff with thresholds separated by length. The protocol was frozen before opening the qualification, along with existing implementation hashes, sources and key.

Qualification: *The Wonderful Wizard of Oz* and *Peter Pan*, 15 excerpts per author and length, in 32/64/128/160 letters. Each excerpt generates five conditions: original English, English with about 3% of exchanged letters, shuffled letters, shuffled words, and Markov sequence of order 3 sampled from the existing character scorer. They are **600 ratings**, not 600 independent texts: the five cases of each snippet are paired. There are no new key searches. The windows start at word borders and end at exact length, and can cut the last word or phrase. They are fragments of English prose, not necessarily complete sentences; this also limits the interpretation of gate as grammar evaluation.

The operational gate requires, at each length, to accept at least 90% of each positive condition and at most 10% of each control.  Text with scrambled words can save valid phrases by chance; the test measures the ability to distinguish order, does not certify that all control is meaningless. The text with errors is also not necessarily grammatical: it measures robustness to the type of imperfect output that motivated the evaluator.

## Result executed

Acceptance rates (30 observations per cell):

|Letters|English|English with Errors|Entangled letters|Shuffled words|Markov|
|---|---:|---:|---:|---:|---:|
|32|66,7%|50,0%|0%|50,0%|10,0%|
|64|50,0%|13,3%|0%|10,0%|0%|
|128|96,7%|86,7%|0%|70,0%|0%|
|160|80,0%|23,3%|0%|16,7%|0%|

No length passes all the requirements. The model separates well random letters, but fails with names/errors and accepts many word permutations. We do not adjust new thresholds by looking at this qualification. These texts are now displayed and can only serve as development in a next version.

## Exploratory application to V4 fixed key

After qualification, we applied the model without changes to the 70 outputs V4. All literals were preserved; the concatenated tokens reproduce the 5.729 letters. The two old books held-out have already been seen and overlap.  There are books shorter than the shorter calibrated length; we do not extrapolate thresholds or produce p-values per book.

The best lexical score is from the book 4, but the literal space continues:

```text
SHE M AND EASTEANCIESTRATHINEAME IN THE RENHBERYA THE FOOT HHEDINATSIDGNEDCONT TH
```

This illustrates why a cost rating is not translation: common words coexist with unknown sequences and do not form a message. [literal revision](literal_candidate_review.md) also did not find a long and grammatical reading on fixed outputs. It is linguistic inspection, not a blind statistical test, and does not rule out other keys or mechanisms.

## Reproduction

```sh
python scripts/word_validator_experiment.py --run
python -m unittest discover -s tests -p test_independent_word_validator.py -v
```

`--run` recalculates 600 cases and 70 readings, replacing JSON and its execution time. To check the published execution without replacing artifacts, use `make round6`. Development and freezing are separate commands; do not thaw the existing protocol to retrospectively improve this result. A new version requires new qualification.
