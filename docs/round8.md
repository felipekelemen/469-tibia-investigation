# Eighth round: exact zero restrictions and plan position

**No translation was found.** 15 families of formatting rules were tested, without English: 13 are incompatible with imported codes, and two local tables reproduce the discovery books, but do not identify a rule for the held-out events. This is an audit of the numerical step, conditioned to public tokenization, not a raw→ingl solution.

The [position in the plan](plan_status.md) clarifies the count: seven fronts already started, three delimited batches executed and four fronts with outstanding main deliveries. Raw→tokens dependency and final semantic validation remain open; there is no guaranteed number of new rounds until the solution.

## Question and method

Is there a shared deterministic function that chooses to omit/preserve the first zero of each 00–09 code and exactly reproduce digits?

We kept the fixed code streams. A forward/backward algorithm counted **79 complete alignments** in 70 books: 61 books with one and nine with two. Of the 634 events of zero, 616 have forced action and 18 allow both. All alternatives were considered, preserving the dependency between events of the same alignment; we did not choose the annotation that favors a hypothesis.

For each family, the algorithm asks if there is any boolean table with the declared characteristics.  Thus, it does not depend on hitting a classifier or enumerating keys. A forced contradiction provides two events with the same inputs and opposite actions in all possible alignments. In other cases, exact search combines complete alignments.  Resource limits return "unsolved", never a rejection; not reached in the actual data.

The protocol was frozen before this execution. Adjustments use the 68 discovery books; the two old reserveds are already exposed and correlated. The held-out verification receives the imported codes and is not translation test.

Kim Lage's research already presents local zero associations in [compact rules](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/4d726a8de7af1f2216bd48d9b86165e0c50616b6/analysis/generator_search_20260618/zero_compact_rule_report.md). The current audit adds all alignments and verification of the existence of any table in the declared families. Paths, commits and hashes of the previous three reports are in `data/zero_rule_prior_sources.json`. Their results have not been used as glosses or as translation confirmation.

## Executed households

|Allowed entry of zeros function|Discovery result|
|---|---|
|Current code|Incompatible — Baseline already deleted in round 6|
|Current code and 1/2/3/4/8 previous codes|All incompatible|
|Current code and next code|Incompatible|
|Window of a code on each side|Incompatible|
|Three coded window on each side|Possible table: 262 entries|
|Eight code window on each side|Possible table: 359 entries|
|Current code and position in 2/4/8/16 cycles|All incompatible|
|Current code, previous and position in the 16 cycle|Incompatible|

They are families of conditioned formaters, not 15 complete deciphering algorithms. A table entry can be a memorized rule for a context; compatibility does not provide language or meaning.

## Two useful contradictions

**Book start:** Books 30 and 64 start with the same imported code `09`. In 30, zero is necessarily preserved; in 64, it is obligated to be omitted. Both have unique alignment. Under a common initial state and access only to the current/past code, any deterministic formatator would have the same initial decision. Therefore this causal class needs additional information: variable initial state, length, metadata, lookahead, randomness or other tokenization are still possible alternatives. The argument does not depend on limiting memory to eight codes.

**Cycle 4×4:** in the same book 6, the zero-based indices 61 and 77 contain the code `01`, both preceded by `16`. Both occupy the position 13 modulo 16. In one zero it is necessarily omitted; in the other it is preserved. The conflict persists under any constant phase or fixed permutation of the cells in that book.

This rules out function of zeros based only on current code, previous and cell of a fixed cycle of 16 codes. It includes using the amount of skulls in that cell as the only additional information.  **Does not rule out matrices as component of other algorithms**, state that changes between blocks, mix, lookahead or different tokenizations. It does not date the change in skulls or validate the BEHOLDER/BONELORD ratio.

Certificates with books, indexes, entries, raw positions and forced actions are in `results/zero_rule_constraints.json`; the logical extension is in `results/zero_rule_identifiability.json`.

## Two tables that fit, no prediction identified

The larger windows allow tables that reproduce the 68 books. However, the seven events of zero of the two held-out have characteristics not seen in training, in both families. The frozen default of preserving zeros misses the two books. This does not reject all possible extensions of the family:

- In the three-code window on each side, there are six new entries: **64 Boolean extensions** equally compatible with training.
- In the window of eight, there are seven new entries: **128 extensions**.

These are table counts, not messages or translations. We built two extensions of each table that preserve all the right discovery and produce different digits in the held-out ones. We also showed an extension that corrects the two held-out **after receiving their answers**: it is explicit retrospective adjustment, never forecast. This example records how leakage could produce a false success report.

## Controls and Range

- **15 positives planted:** a formatator known as family; all were recognized as compatible.
- **39 shuffles within code/book:** preserve the streams, code/book default counts and raw lengths per book. Change from 18 to 29 books per replica. No family explains all the discovery books in these replicas.
- **9 copied context controls:** a mechanical decision shared by window of seven codes; the families of windows 3 and 8 accept all replicas. They preserve codes and consistency between copied contexts, but not all observed raw counts/lengths.

The main test is logical, without p-values. Repeated copies do not transform a contradiction into independent observations. The controls measure the test capacity and formatting alternatives; they do not demonstrate absence or presence of meaning in the codes. The contextual signal also does not identify which original process generated writing.

## Practical consequence and next priority

A simple rule dependent only on past or fixed cycle 4×4 does not solve the zeros of this reconstruction. Broader tables can memorize the layer, but still do not generate new predictions. Before expanding the English scorer again, prioritize checking the provenance of tokenization and borders, with independent records of the digits and context of each book. Initial state, lookahead or length information should enter as explicit hypotheses, paying for its complexity, without different adjustments per book.

The exclusions keep the imported codes fixed; another tokenization may escape them. The three community copies of the digits share lineage, so the concordance between them does not replace independent observation of the game. No NPC name, lore word or English fragment scored these tests.

## Reproduction

```sh
make round8
make test
```

98 tests passed. Verification repeats alignments, 15 main decisions and certificates, without exchanging published artifacts. The full commands are `python scripts/zero_rule_experiment.py --run` and `python scripts/zero_rule_identifiability.py`; the first refusal to replace an existing result. Sources, limits and decisions are in the frozen protocol.
