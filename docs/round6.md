# Sixth round: literal coherence, modules and decoding of digits

**No verifiable translation or long contextualizable candidate was found.** This round ran audits on the existing V4 key, qualified an independent evaluator and identified a stage still missing to translate unpublished digits. There was no new optimization of the key.

## Results and consequences

1. **Modules:** an inventory learned only in the 68 discovery books covers 4.012/5.668 codes (70,78%) and 59,75% of its tetragrams. None of the 61 held-out codes belong to references of this explanatory inventory with at least eight codes. Therefore, the proposed null exchange modules is locked in the reserve: there would be only shuffle characters. 99 diagnostic switching with fixed key, not new optimizations were executed. Their conditionals do not replace the previous controls. [Method, decomposition and limit](module_signal_audit.md).
2. **Independent consistency:** the lexical model trained with other authors was frozen and evaluated in 600 external paired conditions. None of the four lengths passes the gate. The evaluator accepts many sequences with scrambled words and loses English with unknown errors/names. Thus, its failure is not evidence of absence of language in books. [Protocol and all fees](word_validator_audit.md).
3. **Certifical reading:** 70 exits, 5.729 There are short fragments like `BUT I WAS`, but no passage identified with six words/25 continuous, grammatical and contextualizable letters without modifying letters. This minimum is an exploratory screening, not a certificate of translation. The recurrence of the fragments comes from shared reasons. [Examples and positions in original numbers](literal_candidate_review.md).
4. **Zeros and segmentation:** on imported codes, 195 initial zeros were omitted and 439 None of them were preserved. 1.024 deterministic policies by code reproduces all 68 Discovery books keeping the imported streams. Without providing the codes, the permissive one/two-digit step model admits multiple paths in all 70 books: between 14.930.352 and approximately 2×10^61 They're border paths and omissions, not message counts. [Exact counting and scope of exclusion](zero_restoration_audit.md).

## A real fragment, still insufficient

Under the previously selected V4 key, the numerical fragment of the book 0 `81911800356114`, tokenized as `81 91 18 00 35 61 14`, literally produces:

```text
BUTIWAS
```

It may receive the `BUT I WAS` spaces ("but I was/was"), but its context is `ERSEALSOUTEABUTIWASEANDANDDANSTHENYME`, which does not continue a coherent phrase.  There's no basis for connecting him to a lore event or character.  There are seven common letters, obtained by a key chosen to favor English: they are not message translation. The record also documents the fake candidate `ALL THE SAND`: the literal is `ALLETHESAND`, with an additional E that cannot be deleted.  There was no correction of letters or narrative filling.

## What remains demonstrated and what is missing

The V4 passed the synthetic benchmark specific to the fifth round and its tetragram score exceeded the zeros tested (exploratory 0,01/0,01/0,02). This round does not remove this structural signal nor demonstrates its origin. It also does not transform these p-values into semantic evidence.

The reconstruction of 5.729 codes has exact roundtrip **when the imported sequence and omissions are provided**. There is still no validated rule that chooses these codes from a new raw sequence. The code inventory has also been obtained from the full public corpus; the audit does not create an independent external test. An integral translator must resolve the raw→tokens step as well as tokens→English, without receiving the intermediate response.

The exclusions of this round are limited: a family of zero policies has been discarded for fixed streams; an evaluator has failed; a modular control has become unfeasible in the reserve.  This does not prove that 469 is meaningless.

## Next Priority Experiments

1. **Qualify the raw→tokens step.** Create external positives with known zero suppression, including contextual, and paired controls; separate border recovery from English recovery. Freeze small families before testing 469. Do not select segmentation only by apparent words; measure how many alternatives produce equal score in nulls.
2. **Collect authenticable external pairs.** Priorize new messages and explicit official translations, with data/fonte and search for overlap in books. Ancient reserveds cannot be blind tests again.
3. **Enhance consistency outside the game.** Evaluate a new criterion with better discrimination of order and robustness to names, in authors not yet used, before using it to select 469. keys or segmentations

A candidate who emerges from these steps should be published with the exact literal, complete algorithm, decisions made before validation and external testing. Without this, lore may suggest questions, but not provide missing letters.

## Check execution

```sh
make round6
make test
```

The first command confers hashes, integrity of the 70 readings, the 600 records and recalculates the dynamic count of the 70 books without adjusting keys. The commands to recalculate each study are in the specialized reports. The `data/round6_evidence_manifest.json` manifesto fixes the published artifacts; negative results and impediments are in the hypothesis log.
