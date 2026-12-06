# Round 29 — comparison of generators and limits of compressive evidence

Executed in 23/11/2026, São Paulo time, on `22b4d09c3fbd0e4827beed8055fe672c1194cee4`.

**The comparison was not qualified to identify the origin of 469.** Synthetic corpora 240 were executed with known construction process. By the total cost, the numerical model won all, including encrypted English whose correct key was recovered. By the held-out prediction, there was recognition of texts and mixtures of the predicted family, but failures in structural controls and ciphers outside this family. None of these results proves no text in the game. The mission remains inconclusive.

**No new candidate; potential unidentified translation.** There is no new translation of Avar Tar, Knightmare, Chayenne or the books. We did not attribute textual/nontextual origin to the corpus using a criterion that failed the controls.

## What has changed since the 3 and 24 rounds

Previous comparisons already showed that copying modules also compresses encrypted English. Here, we added an explicitly trained model in English, key search, a mixed class, implementation costs and parameters, new authors, held-out prediction, paired controls and a test outside the cipher family.

| Hypothesis | New test | Result |
| --- | --- | --- |
| H113: Less description distinguishes text, numbers and mixture | Three classes with key/dictionary/paid costs, 240 corporate | Failure: All chosen as N, including known texts and mixtures |
| H114: better predicting the held-out snippets solves the origin | Same frozen adjustments, no model cost in the held-out score | Failed in shuffled modules and out-of-family permutations |
| H115: a book division provides independent evaluation | Equal snippet components and reserve cover | All 70 connected; strong overlap in fixed division |

There was no new lore search in this round. We reused the priority transcripts already audited. The only new sources are literary controls: [*Silas Marner*, George Eliot](https://github.com/GITenberg/Silas-Marner_550/tree/a4c56c3b0a355f69ceba3fb73adf25579ad3ddd9) and [*North and South*, Elizabeth Gaskell](https://github.com/GITenberg/North-and-South_4276/tree/aeffaffe76f31ee5bf6e9608e825e3b38947c025). Full files, Gutenberg notices, commits, dates and hashes are in [round29_reference](../data/round29_reference/SOURCES.json). The English model uses other authors: Lewis Carroll and Jane Austen, in preserved sources.

## Protocol and models

[Protocol](../data/round29_protocol.json), [fixtures](../data/round29_fixtures.json) and [20 manifesto inputs](../data/round29_experiment_manifest.json) were frozen before qualification adjustments. Small software tests were performed before freezing; they were not used to calibrate the gate.

- **T:** decimal pairs 00–25 represent letters under a key in order 26. modulo We enumerate the 312 keys. A model of English bigrams provides probabilities; 26–99 pairs are paid exceptions, with total mass 1/16. Odd final digit is paid separately. Not all substitutions, bases or homophonies are tested.
- **N:** Uniform digits, first order IID or Markov frequencies, with counts learned only in training. They are statistical codes; their ability to represent a text does not indicate how it was created.
- **M:** a T component and a N component, with a bit per document choosing which one to use. The bit is transmitted; we do not claim to predict the origin before reading the document.

T and N can use the **same copy feature**: up to 64 modules, learned exclusively in training, in predefined lengths. The dictionary is paid; each reference or literal is paid; the lowest cost path is calculated exactly. M pays the shared dictionary once needed. References update the context by the recovered digits. No new module is learned in the held-out.

By corpus, we compared 624 configurations T, six N and 3.744 M. All keys, bases and copy options are selected by the cost of parameters plus data of **training**. Then we calculated two different rules, previously fixed: lower total cost and lower cost of the held-out data. We did not adjust the choices with the held-out one. We were 240 finite searches complete, without truncation.

### Explicitly charged costs

- Match key: nine bits; class selectors, base and copy: fixed fields.
- English model: 26 marginal counts and 676 transition, encoded by gamma, totaling **7.998 bits**. Source texts do not need to be transmitted beyond the statistics that the decoder effectively uses.
- Numerical models: serialized IID or Markov counts; uniform without counts.
- Dictionary: quantity, lengths and content of each module; seven bits per decimal pair. Paths, references and exceptions are not free.
- Length of each document and two bits of arithmetic ending; number of documents in each set; one bit of route per document in M.
- Common program: **210.184 bits**, measured in the bytes of the two decoding implementations, plus 20 common bits for document quantities. This cost is identical between T/N/M and does not change the winner.

Python, NumPy and the description language are shared conditions. No adjusted model uses a seed to reconstruct the data: zero seed cost, declared; control seeds are not free codec keys. Costs are ideal lengths of prefixed/arithmetic codes with explicit overload, not compressed files measured or universal minimum complexity.  Another language of description or a shared English model would change relative costs; we did not test this change after seeing the results.

## Controls and evaluation

They are 30 windows of positions not overlapping, 15 of each new author, paired between eight profiles: **240 corpora, not 240 independent sources**. Each corpus contains 70 documents, with lengths derived from the real books and rounded down to the pair of digits. The actual corpus has not been modified. They are 11.226 synthetic digits: 7.746 in the first 50 training documents and 3.480 in the last 20 held-out.

In the profiles with copy, 16 modules of 32 letters are available in the workout; the held-out can use these modules and eight additional ones. The shuffled control keeps the same draws and histograms per module, permutating the order of its letters only once. In the mix, entire documents alternate encrypted prose and numeric Markov. Challenge permutations do not belong to the 312 related keys. No case was selected by the searcher result.

| Control process | Expected operational label | Hits for total cost | Allocations by booked forecast |
| --- | --- | ---: | ---: |
| English prose, cipher in order | T | 0/30 | 30/30 |
| English fragments copied, cipher in order | T | 0/30 | 30/30 |
| Uniform digits | N | 30/30 | 30/30 |
| Numerical markov | N | 30/30 | 30/30 |
| Shuffled modules, same copy structure | N | 30/30 | 2/30 |
| Encrypted prose mix and Markov | M | 0/30 | 30/30 |
| Prose, replacement not in order | T | 0/30 | 0/30 |
| Copied fragments, non-affine substitution | T | 0/30 | 8/30 |

The default threshold was 27/30 per profile. No rule has passed, even considering only the six profiles within the declared families. The 28 scrambled controls that failed in the held-out rule were chosen as T; in the copies with non-like permutation, there were eight T, twenty N and two M.

The N label of the scrambled modules designates a structural control. Its composition comes from English and its origin is preserved; it does not prove that there is no recoverable textual information. The failure says that the criterion does not discriminate the specified operational processes. English prose counterexamples chosen as N for the total cost are independent of this caveat.

The protocol fixes 30 cases per profile, but also contains the ambiguous expression "in pooling ... authors". The execution has 15 cases per author and applies the threshold to the 30 profile; there is no separate qualification of 30 cases per author. We publish the author counts in [abstract](../results/round29_summary.json). We do not claim to be qualified by author; the discrimination failures appear in both, so this ambiguity does not authorize applying the method to 469.

### Why the numerical winner does not show absence of text

In the 60 encryption T controls affine, the textual component recovered the true **key in all**. Still, N won by the total cost. For common prose, T saved on average 1.545,8 bits in the held-out data, but its total cost was 2.372,1 bits above N. For copied fragments, the differences were −1.345,8 bits in the held-out and +6.063,4 in total. The header of the English model was not amortized in these samples.

In addition, the affine relabeling key was recovered in the 30 shuffled module controls. Retrieving frequencies or a symbol transformation does not automatically reconstitute the original or valid English meaning order.

These are concrete counter-examples to the inference "smaller numerical model implies nontextual origin", within this comparison. They are not a theorem against all statistical comparison of generators, nor an identification of the Tibia cipher.

## Dependency and application to the game

The two rules failed before any origin score in the game. According to the protocol, **we did not perform the real corpus T/N/M rating**.We performed the dependency audit, without choosing new division to improve metrics.

All 70 books belong to a single component when an equal 12 digits creates a link. In the last 20 books of the fixed division:

| Criteria | Windows equal to training | Covered held-out digits |
| --- | ---: | ---: |
| 12 digits | 2.968/3.269 | 3.394/3.489 = 97,3% |
| 24 digits | 2.510/3.029 | 3.304/3.489 = 94,7% |

Equality does not in itself identify the cause of repetition. In the prose controls without intentional copying, 12 windows digits cover on average 31,5% of the reserve; with 24 digits, 1,9%. Therefore, we do not treat every short window equal as proof of author collage. Real dependencies remain inadequate to claim independent semantic validation between books.

The parts of Chayenne of 36 and 13 digits continue to appear 11 and nine times in the books. The survey by group of length at least 12 does not include the short groups of Avar/Knightmare; it is not claim of absence of other dependencies. The three statements remain priority, but none receives new plaintext. `3478`/names and Hellgate matrices had no new evidence or new search: the delimited decisions of the 25, 26 and 28. remain

## Verification, reproduction and decision

Independent implementation uses scalar probabilities and dynamic programming in the opposite direction to the main code. Checked **50.400 document/model costs**, in addition to headers, with maximum difference of 1,82×10−12 bit. Checks the selected templates; does not claim an independent audit of the entire selection or revision by third parties.

**293 automated tests have passed**. The playback records are in [round29_verification.json](../results/round29_verification.json). The complete replay has also ended: the corpora 240 have been readjusted and all the results match the original files.

```bash
make test
make round29
make round29-full
```

The short replay confers hashes, regenerates fixtures and English statistics, re-audits, certificates and aggregations and resets the first eight corpora. The complete repeats the 240 adjustments. No need to access the network. The scripts refuse to overwrite experimental results already produced.

We have closed R29 as **compare executed, non-qualified discrimination**. No original Tibia generator has been authenticated; no lack of text has been demonstrated. R30 is the only remaining step of this batch: consolidate the certificates and limitations of the 29 rounds, verify the reproduction and award T/G/I in the scope of the evidence. A new classification attempt would require model and criteria fixed with new controls, do not reset these samples already exposed until a desired conclusion is reached.
