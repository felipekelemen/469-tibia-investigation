# Round 43 — Avar Tar, factor 13 and source revision

**Result: the four divisions by 13 are correct, but do not demonstrate a encoding nor justify the proposed translation.** The comparison was performed with 2.997 controls, preserving different properties of the poem and repeating the search among all dividers from 2 to 100. No candidate translation has been promoted. The mission remains **I — inconclusive**.

[initial protocol](../data/round43_protocol.json) prioritized source gaps and published rules for Avar Tar, Knightmare and Chayenne. The search recovered a sufficiently defined arithmetic claim for testing, but no complete decoder. [additional experimental protocol](../data/round43_experiment_protocol.json) was frozen after reading the allegation and criticism already existing before calculations. It is an audit of the claim; not a new English fit to the numbers.

## Sources and assignments

There were six queries, four page operations and no new direct GET. There was no literal repetition of the 133 queries previously scheduled. Three interviews preserved in R32 were reread in full in their extracted bodies, expanding the old search for terms. Rereading does not mean new publication or independent evidence.

| Source | Reading result | Limit |
| --- | --- | --- |
| [TibiaNews, Knightmare interview with date displayed from 18/05/2004](https://web.archive.org/web/20111105153731/http://www.tibianews.net/component/content/article/83-interviews/682-interview-with-cipsoft-knightmare.html) | Discuss map editing, NPCs, ambiance and rumors | General scenario comments do not establish nontextual origin for 469; 2011 capture |
| [TibiaNews, unScripted, displayed date 01/09/2005](https://web.archive.org/web/20110820173042/http://www.tibianews.net/component/content/article/87-old-articles/618-inside-tibia-knightmare-unscripted.html) | Ten questions about exploration, quests and content production | Incomplete or apparent quest does not equal meaningless language; capture of 2011 |
| [Rookie, 5 Questions to Knightmare, page assigned to 2016](https://web.archive.org/web/20190302203457/https://rookie.com.pl/Thread-5-Questions-to-Knightmare) | Rookgaard context and game design | No coding rule or number–English pair; 2019 capture |
| [Portal Tibia, Chayenne interview article](https://portaltibia.com.br/pt/entrevista-com-chayenne-lider-do-time-de-content-management-da-cipsoft/) | Confirms the two known numerical fragments | Same 15/05/2009 event published on the forum; no translation, is not independent validation |
| [Torg, Hellgate topic, 2 page](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-2.html) | Indexed Excerpt assigns Knightmare a hint about prime numbers | Full reading blocked by 403; no original author recovered |

None of the three old interviews provides a decoding procedure.
469. The reference indexed to cousins continues a community assignment without original source recovered. Its repetitions on other pages do not solve this. Nor do we find a specific and authenticated statement that the numbers were created without textual message.

[catalog](../data/round43_sources.json), [acquisition record](../data/round43_discovery_log.json) and [inspection of old catches](../data/round43_cached_review.json) preserve URLs, scopes, hashes and limits. Shown dates, file timestamps and read date are handled separately. Complete bodies stay in local storage ignored by Git; public audit does not depend on them.

## The allegation about Avar Tar

The [discussion 2 de arturoornelab](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/discussions/2), already identified in the R24, relates repeated groups, division by 13 and displacements from `49 × 13`. It proposes a hymn connected to the eyes of the bonelords, including reading **“Behold the greatness”**. This Englishman is an allegation of the source, not an output of our algorithms.

The maintainer already contests the interpretation in the same discussion. We reproduce the arithmetic points and add explicit controls; we do not present this previous contestation as our discovery. None of the two opinions serves as confirmation of the original meaning of Tibia.

The poem was maintained with the same 20 groups, including `4378`. “Group” describes the transcribed separation; we do not assume that each group is a word.

| Position counting from 1 | Number | Exact division |
| --- | ---: | ---: |
| 4 | 3222011 | 13 × 247847 |
| 13 | 72683 | 13 × 5591 |
| 14 | 149630 | 13 × 11510 |
| 20 | 2953639 | 13 × 227203 |

We checked the entire published range, **2–100**, and not only 13. The 2 and 3 divide eight and seven groups, respectively; the comparison of these gross counts alone is not an exceptional test, as the expected rates differ between dividers.

## Controls and selection between splitters

We froze three ensembles of **999 samples each**, with seed `4346901`:

- **Reorder groups:** conserves the full 20 numbers and their multiplicities; changes only the positions.
- **Sharing digits within groups:** conserves the lengths and multiset digits of each position. A repeated group receives the same transformation in their occurrences.
- **Uniform digits with the same lengths:** also preserves equality between repeated groups, generating new digits.

In the last two ensembles, the first digit remains different from zero and originally distinct groups remain distinct. Complete samples repeated between draws are not removed. Thus, the two `677` did not see two independent observations by convenience. Each sample was examined in the 99 splitters.

| Control | At least 4 multiple 13 | Same requirement and 13o multiple group of 13 | Some splitter with at least multiple 4 and divisible own position |
| --- | ---: | ---: | ---: |
| Reorder Groups | 999/999 | 182/999 | 699/999 |
| Shuffle digits preserving repetitions | 205/999 | 24/999 | 999/999 |
| Uniform with lengths and repetitions | 57/999 | 10/999 | 847/999 |

In the last column, only dividers up to 20 can satisfy the position condition, because the poem has 20 groups. The 999/999 result of the shuffle has a simple explanation: the divisibility by 3 is conserved by the sum of the digits, including in the third group. This column shows the effect of allowing the divider to be chosen; it is not proof that the poem was generated randomly.

There is an exact conclusion, independent of the simulation: keeping the 20 numbers and reordering them evenly, the chance that the 13o is one of the four multiples of 13 is **4/20 = 20%**. Conditioned to the observed numbers, the position signature does not eliminate coincidence.

We also used a comparison that considers the nominal rate different from each divider. The frozen score was `(C_d − 20/d) / sqrt((20/d)(1 − 1/d))`, where `C_d` is the count. It serves as **sorting criteria**, without assuming normal or binomial distribution of the groups. The highest value among the 99 dividers of each control was compared to the score observed for 13, approximately 2,066.

This score was reached or surpassed in **936/999** controls that shuffle digits and **937/999** uniform controls. In the poem itself, 13 does not maximize the criterion. We do not promote another splitter the translation hypothesis after seeing this result.

The isolated fractions of 24/999 and 10/999 are also recorded; they are not omitted because they are smaller.  They treat 13 and its position as fixed, while the proposal reports a search among many dividers. The controls repeat this local selection, but **do not correct the entire history of community hypotheses**.  There is no p-value of translation or identification of the original process of creating the poem.  Complete results include Wilson ranges of 95% for simulated proportions, not for the probability of 469 having meaning.

## Other operations and proposed English

`49 × 13 = 637`, `639 = 637 + 2` and `677 = 637 + 40` are correct equalitys. Without a rule that determines the displacements before knowing the numbers, `x = 637 + (x − 637)` serves for any target. These equalitys do not determine English words.

Under common concatenation, the `01` and `11` codes produce **`0111`**, not `011`. Get `011` requires an overlap or other step that the rule mentioned does not specify. This limits this literal justification of the suffix; does not rule out every system that can allow overlay or deletion of characters.

Repetitions of numbers are legitimate observations. Assigning eyes, greatness or knowledge requires additional verifiable correspondence. An operational rule that manages the proposed English anthem or translates new messages has not been recovered. Therefore, **no candidate has been promoted**.

## Implementation, correction and reproduction

Arithmetic was checked using arbitrary-precision integers and remainders computed digit by digit. Qualification includes 100 strings of up to 200 digits against 99 divisors, and 30 controls with known counts of 0, 4 or 20 multiples of 13. The independent divisibility check also covered all real and control cells. These tests validate the calculation, not translation or semantic independence of the data.

A test detected a rounding defect: Wilson's upper limit, with 999 hits on 999 attempts, appeared as `0,9999999999999998`. We fixed the extremes on 0 or 1 in the corresponding cases. [correction](../data/round43_correction.json) preserves the scripts and the initial manifesto. [comparison](../results/round43_correction_check.json) confirms that only three extremes of the recorded intervals changed; samples, scores and scores remained identical.

The public result uses a compact format, keeping **all 2.997 samples and all 99 counts per sample**. Redundant positions and scores are recalculable from the numbers. The complete initial file of approximately 59 MiB is local and ignored, with registered hash; it is not required for replay.

```sh
make round43
make round43-full
python scripts/check_round43_publication.py
```

Results: [arithmetic and controls](../results/round43_arithmetic.json), [legible summary](../results/round43_arithmetic.log) and [progress](../data/plan_progress_round43.json). The optional catch checks uses `python scripts/run_round43.py --check-private`.

**H148:** No new rule or authorial glosa was obtained in the limited revision. **H149:** published arithmetic has been reproduced; the literal justification of the suffix fails and semantic derivation remains absent. **H150:** controls do not support the claim of eliminating coincidence through the 13. factor

The hypothesis of 13 as sufficient proof is closed in this scope. The cycle v3 remains closed and inconclusive. `3478`, BEHOLDER/BONELORD and Hellgate matrices have not received new evidence in this round. The next advance of translation needs a complete rule or primary material that binds numbers and meaning; choosing another coincidence of this scan does not fill this gap.

[public reproduction](../results/round43_clean_replay.json) passed the four commands provided: closure v3, publication R42, full repetition R43 and **370 automated tests**. The 1.186 copy files remained intact. All samples and corrected results were reproduced; execution uses the same environment without network, private capture or external review. The later manifest links this final report and logs.
