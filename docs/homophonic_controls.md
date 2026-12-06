# Second round: homophonic replacement with optimization controls

**Result: no verified translation.** The punctuation advantage in training against scrambled sequences decreases when controls preserve exactly the bigrams. The held-out set shows no convincing advantage.  Moreover, the budget does not recover prose even in the positive synthetic control: we do not have the power to exclude the homophonic family.

## Model, selection and budget

`python scripts/homophonic_controls.py` reuses the `cipher_battery.py` tetragram scorer, trained in the first 80% of *Alice's Adventures in Wonderland*. The numerical corpus does not adjust the scorer. An arbitrary map of 100 codes for 26 letters is adjusted only in 68 discovery books; the books 20 and 54 are held-out, with 61 codes in total. Blocks of tetragrams do not cross books. The map that maximizes training is applied to held-out set, without further change.

The annealing algorithm is exactly the one used in the first round. Each adjustment receives two restarts of 5.000 mutations, both in the data and in the nulls and in the positive control. The seeds are distinct and recorded by the code from the main seed 23469478. 40 adjustments were executed: observation, 19 nulls of marginal shuffle, 19 nulls of bigrams and one positive. Time recorded: 25,3 seconds on this machine; NumPy 2.3.5. This budget is short and does not intend to approximate the optimal global.

## Nulls and what they preserve

1. **Shuffle per book:** exchanges the complete codes; preserves length and count of each code. It does not preserve bigrams, the original zeros omitted or the repetition of motifs between books.
2. **Euler per book:** each code transition is a directed edge of a multigraph. The lists of exit edges are shuffled and Hierholzer builds an eulerian trail started in the first original code. They are preserved exactly length, first/last codes, unigrams and directed bigrams. The function checks these equalitys in each sample. The resulting distribution **is not uniform** on all compatible sequences; it preserves less information than long modules or shared motifs between books.

In the bigram controls, 66–68 of the 68 training books have changed. The held-out sequence is short and has few alternatives: none of the two samples changed in 5 of the 19 replicas; one changed in 9 and both changed in 5. This fact limits the variability of the null.  Both books held-out presented different sequences in each marginal control.  Each replica receives its own training optimization; therefore, no adjusted map in the data is compared to unadjusted random maps.

## Real results

Scores are log averages 10 of the probability of tetragrams, higher is better. `p` of top tail uses `(1 + controles >= observado)/(1 + 19)`; minimum resolution 0,05. There are multiple exploratory metrics without comparison correction. None of these values is likely to be correct.

| Measure | Observed | Medium shuffle | Mean bigrams |
|---|---:|---:|---:|
| Training | -5,6439 | -6,1399 | -5,8103 |
| Reserved | -5,9035 | -6,2045 | -5,9089 |
| p of the training score | — | 0,05 | 0,10 |
| p of the held-out score | — | 0,20 | 0,45 |

The less held-out training gain of the observed is 0,2596. The p of this gain are 0,30 against shuffle and 0,20 against bigrams; this metric describes overfit, not semantic evidence. The literal held-out output is:

```
livro20: EANOOUOTENTTELTORENEOTHTSLLGHLAL
livro54: ETENTTELTORENEOTHTSLLGHLALSDT
```

These sequences do not constitute a translation and did not receive repairs, segmentations or narrative interpretations.

## Positive control and power of the method

We have held-out Alice's last 20%, which did not adjust the English model. Each letter receives two separate homophones: A→00/01, B→02/03, ..., Z→50/51. The choice of the homophone is random by occurrence. The positive uses the same lengths of books, training separation and held-out and search budget. Thus, the true key exists and is known, but is not provided for adjustment.

- Decoding by the true key: exact recovery in all parts.
- Keyless search: 26/61 correct held-out letters, **42,6%**.
- Score booked by the real key: -4,1545.
- Score booked by the estimated key: -5,2310.
- The estimated output does not recover coherent prose.

This demonstrates some partial recovery and, above all, insufficient for the demanding criterion of translation. The positive has only 52 possible codes, less than the 99 of the corpus. Even this simpler case was not solved by the budget. Soon the failure in the books does not allow to reject homophonic substitution. The next algorithmic improvement should first resolve external positives with different seeds, homophones and texts, before returning to books with frozen budget and selection.

## Reproducibility and limits

The full outputs, maps and replicas are in `results/homophonic_controls.json`. The four tests in `tests/test_homophonic_controls.py` check:

- Euler track counts and ends in branched, degenerated, unitary and empty cases;
- ability to produce different trails when there is freedom;
- accurate positive generation and decoding with a known key;
- preservation of the original object and counts by zero transformation.

The holdout contains a single component of correlated books. Repetitions remain smaller than 16 digits, possible transformed relationships, global use of corpus in upstream tokenization and absence of official plaintext. The controls are tests of a specific model and a short algorithm, not complete test of language, homophony or any hidden message.
