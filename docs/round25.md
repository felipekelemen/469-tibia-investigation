# Round 25 — 3478: name, code and key are distinct hypotheses

Executed in 19/11/2026 on `be870129208e613cb8fe90ed948e6676834da27b`. **There is more accurate historical documentation of the name 3478, but no verified translation of BEHOLDER/BONELORD and no identified cryptographic key.** The track of the anagrams remains structural; its force depends on the control. Mission result: inconclusive.

## History recovered

Three public queries to the MediaWiki API recovered metadata and 14 versions with content. We checked SHA1 informed by the API against each text and also registered SHA256 from HTTP bodies. [complete record](../results/round25_history.json) contains links to each version.

| Review | UTC date | Name and context field |
| --- | --- | --- |
| [52205](https://www.tibiawiki.com.br/index.php?oldid=52205) | 28/03/2012 | `3478 (Nostalgia)`; associates the creature to the birthday of 15 years |
| [52214](https://www.tibiawiki.com.br/index.php?oldid=52214) | 29/03/2012 | Simplified field for `3478` |
| [383313](https://www.tibiawiki.com.br/index.php?oldid=383313) | 18/12/2022 | Still `3478` |
| [386341](https://www.tibiawiki.com.br/index.php?oldid=386341) | 08/01/2023,22:12:26 | Page drive log; content still saves 3478 |
| [386343](https://www.tibiawiki.com.br/index.php?oldid=386343) | 08/01/2023,22:13:45 | `Bonelord (Nostalgia)`; note reports correction of name in the game |

These are dates from the current wiki history, **not authenticated dates of updating the CipSoft server**. There is no evidence of internal object ID. The 2012 query had continued not collected: the first ten revisions located the page's registered creation, but do not represent all its history.

This supports 3478 as a creature label, without establishing letters, common word, own name or key. The general renaming BEHOLDER→BONELORD in 2010 and the correction of a nostalgic name reported in 2023 are different events. Neither implies coordinated change of skulls alone.

## New experiment: families of transformations and selection of examples

The 24 round confirmed 3478/4378 and 345/453, examples previously selected by the community. We froze [protocol](../data/round25_protocol.json), code and hashes before the new calculations. The texts were already known; there is no semantic held-out in this round.

We use 45 positions of numerical groups in eight sets of origin, representing 44 distinct groups globally. We remove repetitions within each set and gather identical screams of two creatures. Chayenne keeps its fragments whole. They are operating units, not words demonstrated. Groups smaller than three digits and problematic attribution to tibia.org stay out.

We compare the 28 pairs of sets under seven families: identity, whole reversal, cyclic rotation, mirroring within fixed pairs, peer permutation, mirroring more peer permutation and permutation of all digits. For pairs families, an initial zero fills odd groups. The original length remains in the signature; filling is an explicit hypothesis.

The score counts shared signatures that admit different originals. Exact copies do not score as transformation; identity has zero score per construction. Several variants of the same signature count once. This does not eliminate the common ancestry of the fragments of the books: the eight sets are not treated as semantically independent samples.

| Family | Non-identical relationship found between sources |
| --- | --- |
| Cyclical rotation | `345↔453` |
| Mirroring of pairs, with or without permutation | `3478↔4378` |
| Exchange of all digits | Both pairs |
| Identity, whole reversal, peer permutation without mirroring | None |

Only Avar/Knightmare have non-identical relationships in these rules. The maximum observed is 2, in the most permissive family.  Mirroring pairs alone does not explain both; cyclical rotation does not either.

We run 9999 draws by control, **29.997 in all**, repeating in each draw the selection of maximum among all sources and families.

| Control | Avar/Knightmare tail with anagrams attached | Maximum flow rate in 28 pairs×7 families |
| --- | ---: | ---: |
| Shuffle digits of each set, preserving counts and lengths | 0,0003 | 0,0014 |
| Global exchange of digits labels, independent by group | 0,0004 | 0,0015 |
| Redeal whole groups between positions of the same length | 0,0343 | **0,0906** |

The tails are `(acertos+1)/10000`. In the last control, 905 cases have maximum 2. Counts and histograms: [round25_structure.json](../results/round25_structure.json). The last model retains the sequences and their anagram relations, testing the concentration by source. The others change these relationships. They answer different questions, and none should be chosen alone for favoring a conclusion.

**Interpretation:** Pairs are unusual under two models that alter digits. The concentration by source is less exceptional when preserving the existing sequences. This limits the semantic interpretation of the track without erasing the observed relationship. The maximum corrects only this finite family, not the entire historical exploration of the community. We do not calculate the probability of 469 having or not meaning.

Structural predictions of 3478 reach only 4378 in the families of mirroring pairs and complete anagrams. `34334` and `486486` do not belong to the same class; no rule provides their meanings. These texts were already displayed. Sorting digits produces a signature, not English.

## Delimited decisions

| Hypothesis | Decision | Evidence required to reopen |
| --- | --- | --- |
|3478 is a creature name | Documented in recovered revisions; event date in the game not yet authenticated | Versioned game capture or record |
|3478 is internal ID | Suspended, no evidence of internal field | Original file/specification with origin |
|3478 encodes BEHOLDER/BONELORD in the rules already tested | Delimited negatives of the 15/23 rounds maintained; not repeated in this round | Error demonstrated or new rule that explains all speech and provides another message |
|3478 is word/concept invariable to permutations | Unidentified semantically | Independent Gloss or new semantic forecast |
|3478 is password, period, seed or parameter | Negative specific families; non-specified suspended generators | Fixed algorithm and discriminant forecast |
|Names and matrices changed together | Suspended, depends on the round 26 | Comparable records of names, texts and cells in the same eras |

[round15](round15.md) evaluated specified combinations of Hill, names and 3478, without validated translation. [round23](round23.md) concluded without key six available lexical adjustments that forced a name and required Knightmare's entire speech. Two phonetic evaluations of BONELORD were unavailable due to lack of pronunciation at the source; this does not reject the phonetic hypothesis. Free adjustment with variable blocks of letters reached limit, as recorded then. We did not turn these results into rejection of any possible cipher.

We close the active expansion of this track without new mechanism or source. It is an operational suspension, not proof of irrelevance of 3478. The word hypothesis may reappear in the 28 round by further evidence, not by filling the poem with lore. The coordinated story remains pending for the 26. round

**Candidates: no new candidates; unidentified potential translation.** The English proposals of the round 24 remain unvalidated. No English output was attributed to the anagrams or the history of the name.

## Reproduction and continuity

```sh
make round25
python3 -m unittest discover -s tests -v
```

The replay checks manifests and repeats 29.997 simulations without network.  Historical captures are local; extraction is in `scripts/round25_history_audit.py`. Offline replay checks your published metadata/results without pretending to recover API bodies again.

Seven new tests check control properties, copy count, fill-in, and maximum against pairs independent enumeration. **243 software tests passed**, without equivalence with semantic validation. Replay in temporary copy without HTTP sources: identical results.

The 25 round is completed in the intended award scope. Five planned rounds remain,26–30. The next awards matrices 3×3,4×4 and 5×5, preserving historical gaps and without inventing skull counts.
