# Round 27 — Key recovery and ambiguity certificates

Started in 20/11 and consolidated in 21/11/2026, São Paulo time, on `85aa411a24a834d83a5d0e5f73a78c031825a0be`. This round evaluates recovery capacity in synthetic data. **No speech or book by 469 was adjusted in this round, and no synthetic English presented here is translation of Tibia.**

**The 120 adjustments have ended. No scenario has reached the 27 target cases approved in 30.** The round distinguishes partial recovery, demonstrated ambiguity and lack of response within the budget; it does not demonstrate that 469 is impossible to translate or does not contain text.

## Results

[Complete results](../results/round27_qualification.json), including each query, witness, forecast, abstention and synthetic ground truth:

| Scenery | Cases approved | Certified held-out forms | Certified whole keys |
| --- | ---: | ---: | ---: |
| 30 groups, separate units in the generator | 17/30 | 261/300 | 7/30 |
| Seven groups, same keys | 4/30 | 117/300 | 2/30 |
| Groups containing a digit removed | 0/30 | 104/300 | 0/30 |
| 30 groups, two digits with equal emission | 13/30 | 268/300 | 5/30 |

No certified prediction was wrong. The scenario with digit removed is a deliberate control of insufficient information: each case has at least one held-out message affected. There was abstention in 126 messages with some missing digit. Your 0/30 result should not be interpreted as a failure to retrieve information that was available.

| Scenery | Two proven training keys | First key not found in budget |
| --- | ---: | ---: |
| 30 groups | 22/30 | 1/30 |
| Seven groups | 25/30 | 3/30 |
| Digit removed | 26/30 | 2/30 |
| Homophonic digits | 25/30 | 0/30 |

An entire ambiguous key can still give a unique read to a target that does not use its ambiguous parts. So the numbers of certified messages and entire keys are not interchangeable. Paired conditions are not independent samples; we do not use the sum of the 1.200 predictions as such.

In messages with names excluded of the training lexicon, 48/54 instances were certified, involving different names 17. This demonstrates transfer outside this lexicon in the controls, without constituting reading Tibia names.

The new method certified 20 forms more than the comparator in the short scenario (117 versus 97), in four cases. The total number of approved cases remained in 4/30. Consume 184.038 states against 45.163, about 4,07 times more.  Thus, we do not show any gain in qualification or advantage at equal cost.

### Borders and spellings

Of the 150 concatenated pairs, only 30 had unique lexical division with the **true key provided**; the other 120 admitted more than one division. With entire key learned and certified, only four messages had correct single division. None of the 30 cases hit the five pairs in a single way, both in the provided key condition and in the learned one. There is no qualification to recover words from training without borders.

The 30 phonetic controls recovered the phonemes with key provided and preserved alternative spellings. The 30 hidden vocabulary controls confirmed the construction of two dictionaries that explain the same bytes. They are specific diagnoses of ambiguity, not 60 translations nor 30 independent proofs that a real corpus lacks meaning.

### Audit of re-use of excerpts

The entire forms of training and testing are distinct, but this does not ensure novelty of all numerical fragments. [audit after adjustment](../results/round27_overlap_audit.json) does not change the target or choose new cases:

| Scenery | Reserved that reappear within a training group | Certificates among those who do not reappear |
| --- | ---: | ---: |
| 30 groups | 62/300 | 203/238 |
| Seven groups | 39/300 | 102/261 |
| Digit removed | 34/300 | 79/266 |
| Homophonic digits | 65/300 | 208/235 |

Solver does not receive training plaintexts, but the scenario already provides the lexicon that includes the forms of testing. Therefore, neither the full result nor this subset replace prose validation of independent authors, open vocabulary or unpublished fragments of the game.

## Question and method

The 23 round preserved the true partition in local tests, but its 40 joint searches reached the budget. Enumerating many alternatives without exhausting them does not establish consensus. The new method looks for a compatible key and then a second key that contradicts the first:

- **SAT:** There is a key witness, published and checked against training.
- **UNSAT:** complete search, without counter-proof; allows to certify uniqueness only in the model and set of digits specified by the query.
- **UNKNOWN:** Budget exhausted; does not allow to choose a reading.

The model remains strict: each digit emits a fixed unit from one to three letters; each training group corresponds to a form of the lexicon.  Empty units, context-dependent state, punctuation, word order and syntax do not enter.  Two digits can emit the same unit, including in the analysis of the controls generated with different units. We don't provide the lengths or the true units when we solve them.

The transfer admits strings outside the lexicon. For each held-out message, we separately certify the concatenated string and the units that compose it. String uniqueness does not imply unit or word uniqueness. Digits never observed remain unknown. True solutions only enter the generator and evaluation, never in the discovery restrictions.

## Data, freezing and budget

[Protocol](../data/round27_protocol.json), [fixtures](../data/round27_fixtures.json) and [manifest](../data/round27_experiment_manifest.json) were fixed before the adjustments. We reused the normalization and the versioned CMU of the 23. round Thirty pre-declared names are removed from the lexical restrictions of the training; other names, surnames and abbreviations of the CMU remain. Therefore, satisfying the lexicon is not producing coherent prose.

Keys were generated 30 with ten distinct units and other 30 with two digits emitting the same unit. Acceptance requires at least 60 coded forms, a held-out name and coverage of the ten digits in the seven groups chosen by a greedy coverage rule. The seven are extended to 30; ten different forms are held-out. No case was chosen by the success of the solver. Generation required 144 and 220 attempts, respectively, within the previous limit of 20.000 per family.

The same 30 first keys originate the scenarios of 30 groups, seven groups and removal of all groups containing a chosen digit. They are paired conditions, not 90 independent keys. The 30 homophonic keys are additional. Names share these settings without new key or training.

Each query admits 2.000 states and 20.000 local attributes per state; the set of queries of an adjustment and its transfers admits 20.000 states. There was no increase in budget after observing the results. The target is 27 of 30 cases with at least 95% of held-out forms recovered with certificate, F1 average spans of units of at least 0,95 and no wrong certified affirmation. There are ten ways per case: 95% recovery requires ten correct answers. Abstentions receive zero, including in F1 certificate.

They are lists conditioned to a dictionary, not texts of new authors. This test does not alone satisfy the prose qualification or open vocabulary provided for in the plan. We do not inherit to hidden borders the eventual capacity of a model that receives the separate training groups.

## Borders and identification

For each of the 30 base keys, we concatenate the ten groups held-out in five pairs. We count all the paths in the lexical graph, allowing word boundaries only between units emitted by digits. This restriction is from the generator, which encodes each word separately. There are two distinct evaluations: true key provided and key learned fully certified. It is not about joint learning with training without spaces.

Thirty pronunciation controls provide the true key and preserve all CMU spellings compatible with the same phonemes. They check the need for orthographic abstention; they do not qualify the discovery of phonetic keys.

Thirty new digits permutations check the following hidden vocabulary counterexample, derived from the construction of the round 17:

```text
A = {1234, 5678, 9012}
B = {12345, 678, 9012}
training = (123456789012) repeated three times
discriminating message = 12349012
```

Both dictionaries are prefix-free, have three units, sum of lengths 12 and each unit appears three times. Rebuild exactly the same bytes of training, with different borders. Discriminant message is accepted only by A. This demonstrates no identification **of these data in this model**, without proving that Tibia's books do not contain messages. It is not a new qualification of the successful segmenters in the round 17.

## Comparison with the previous method

[supplement](../data/round27_baseline_protocol.json) was frozen after the first results of the new method were visible before running the comparator. It is an exploratory comparison explicitly after the start of the main test, without changing its target or selecting cases by the result.

The round enumerator 23 remains unchanged. We use the same 30 base cases, seven training groups and ten held-out groups, with 2.000 state limit, 2.000 solutions and 20.000 local assignments. The presence of the true key in the list is diagnostic only; it cannot be chosen using ground truth.  Only a complete enumeration can certify consensus. The new method can spend up to 20.000 states on several queries, so the comparison does not show superiority under identical total budget.

In the comparison, the previous method completed the enumeration in 11/30 cases; the other 19 reached 2.000 states. The true key was among the alternatives visited in 14/30, but this is not a prediction. It certified 97/300 held-out forms without certified error; four cases recovered all ten forms and their units. It consumed 45.163 states in the set.

## Implementation and equivalence

The execution was divided by indices into two disjoint intervals, keeping all 120 adjustments.  After partial results, we introduced only a partial key cache of the lexical domains. A filtered domain depends on the intersection of key constraints with the initial domain, not on the query that reached it. Reuse this intersection does not alter the search tree, order, exclusions, or state count. We do not store query answers to infer answers from others.

The original frozen code remains intact. [Implementing supplement](../data/round27_execution_protocol.json) records the subsequent change and the [additional manifest](../data/round27_execution_manifest.json) Set your code before the sequel. 1.056 small queries, varying exclusions and limits of local states/attributions, in addition to the transfer in a complete adjustment. We also repeat the basic adjustments 00/30 groups, base 18/7 groups and base 01/7 groups: all results, witnesses and counts were identical, including cases of 10.687 and 20.000 states. [Registration](../results/round27_cache_equivalence.txt).

Complete adjustments prior to optimization were preserved 24; unfinished work was remade under the same limits, without being classified as failure. Record times are not a comparable benchmark of performance: the load of competing processes was different. This change does not increase the statistical capacity attributed to the method.

## Logical limits of interpretation

A certificate is conditional on the model, lexicon and declared borders. Even a unique reading in this space does not prove the original plaintext of a game that may use another mechanism. Zero certified errors in controls generated by the model itself do not measure the rate of false translations outside of it.

If a digit does not appear in the workout, simply change its emission from `A` to `B` preserves all training constraints. In the model without injectivity restriction, there is 26 + 26² + 26³ = 18.278 possible strings from one to three letters to it. No longer search solves this lack of information. This explains the required abstention in the targets using the removed digit; it does not explain, by itself, the flaws in the observed digits nor any property of 469.

The coverage of the ten digits in the training does not guarantee uniqueness of the key. The 30 base cases mix identifiable and ambiguous instances; they were not filtered by the success of the solver. Therefore, the approval rate does not alone estimate the recovery in 30 previously proven identifiable instances. We did not obtain this stronger qualification in this round.

An example **exclusively synthetic** is `base_00`: For the held-out `36`, the witnesses allow `BAN` and `DAN`, while the ground truth is `FAN`. Each witness key satisfies all the 30 training groups in the lexicon. Choosing the most convenient word would not be deciphering. The same round contains single key cases recovered; we do not confuse these two results.

## Candidates, decision and next step

**469 translation candidates in this round: none.** No new algorithm is qualified for the statements of Avar Tar, Knightmare or Chayenne. The results also do not authenticate an original generator without text. The mission remains inconclusive.

Previous decisions on 3478/names and matrices remain: documented contextual name, without cryptographic equivalence demonstrated; expansion of suspended matrices up to new data or mechanism with independent prediction.  This round does not reopen these searches or produce new historical evidence.

The next step is R28, with the three priority statements: use only qualified methods in their scope and exact tests of explicit finite hypotheses. A complete incompatibility can exclude that model; a limited search cannot exclude the general family. No word will be completed by lore or chosen only by plausibility. The 28–30 rounds remain from the revised plan; its conclusion does not guarantee the discovery of a translation.

## Verification and reproduction

**265 automated tests**, and `make round27` passed. [check log](../results/round27_verification.json) distinguishes the original execution from the 120 adjustments of a second integral execution: the latter was not performed in consolidation. Software tests are neither translation cases nor replace the recovery goal.

The 120 main adjustments, the 30 comparator adjustments, the 60 ambiguity diagnoses and the equivalence checks described were performed. The result does not depend on network. The CMU corpus and its license are included in the versioned inputs of the [round 23](round23.md).

```bash
make test
make round27
make round27-full
```

`make round27` checks hashes, aggregations, all SAT witnesses, 60 diagnostics and repeats the first fit with the original implementation. `make round27-full` repeats the 120 adjustments with the equivalent cache, in temporary directory, and compares the integral result. The cacheless reference remains available by `python3 scripts/run_round27.py --full`.

The comparator is `scripts/round27_baseline.py`; to repeat it, use a temporary copy without `results/round27_baseline.json`, preserving the original result for comparison. The program refuses to overwrite it. Descriptive audit can be redone with `python3 scripts/round27_result_audit.py`.
