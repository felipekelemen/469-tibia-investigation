# Modular decomposition of the V4 signal — audit performed

**The inventory learned in discovery covers 70,78% of the discovery codes, but none of the 61 held-out codes.** Therefore, a control that only exchanges these modules does not preserve modules in the reserve: there it becomes a literal shuffle. This control cannot be presented as modular assembly validation in the test set.

No translation has been found, no new key optimization has been performed. The analysis uses the already adjusted V4 key and the frozen wide scorer; it is a diagnostic conditioned to a previously selected key in the books.

## Inventory and borders

Each two-digit code is represented by a single injective character `chr(256+int(code))`; this does not assign letters or meanings. Candidate reasons have 8,12,16,24 or 32 codes, with at least two occurrences in 68 discovery books. Never extract windows crossing books.

Heuristics chooses incremental coverage gain without overlaps, paying for motifs and lengths. Generates maximum 128 entries. Compares 64/128 prefixes by the cost of discovery dictionary+tokens, with a bit by choice. The final parsing of each book uses dynamic programming with literal and prefixed references, without changing the inventory in the test. It is a finite, heuristic decomposition; we do not claim to have recovered the true modules of the authors.

64 entries were selected. Every book has exact roundtrip. For each four-character decoded window, we distinguish:

- **Internal:** the four characters belong to the same module reference.
- **Module border:** plays some reference, but does not remain entirely in one.
- **Residual:** All characters belong to literal.

Windows never cross book borders. The sum of the three categories reproduces exactly, except numerical rounding, the original V4 scores.

|Group|Codes|Codes in references|Internal windows|Border|Residual|
|---|---:|---:|---:|---:|---:|
|Discovery|5.668|4.012 (70,78%)|3.265|1.108|1.091|
|Reserved|61|0|0|0|55|

In the discovery, the internal windows represent 59,75% of all windows. Their average scores were −4,548867, against −4,681965 at borders and −5,238240 at residues. These fractions and means are not proportions of meaning or causal explanation: the key was chosen in the discovery itself.

The reserve has average −4,552778, score but no exact reference of 8 or more inventory codes. Therefore its signal is not explained by literal references to **these** reasons learned in discovery. Minor fragments, transformed relationships, homophones, higher order statistics and reuse between the two books themselves remain possible. There was no restoration of independence or demonstration of semantics.

## Change of order: what was really measured

In 99 replicas, we exchange the complete tokens within each book, keeping each reference indivisible and each literal. This preserves length, code counts, inventory and multiplicity of tokens. All internal windows of the modules and their sum of scores are invariant by construction. The punctuation differences come only from borders and residues. You do not reparate the swapped text to invent new modules.

The key and scorer remain fixed. Descriptive p conditionals were 0,01 in the discovery and 0,01 in the reserve. **They are not the p of the previous experiments with reotimized key in each null.** The previous selection of the key in the original order is not recalibrated, and the discovery analysis is post-selection.In the held-out without references, the permutation is only shuffle of individual codes.

Therefore, the operational status is `BLOCKED_NO_HELD_MODULE_COVERAGE` and the number of new nulls with reotimized key was **zero**. A low p of this diagnosis does not respond to the hypothesis of order between modules in the reserve.

## Positive control and semantic limit

A demonstration with eight known English excerpts from TomSawyer, each with 128 letters, used in 24 tokens in all (three of each), confirmed that permuting the order fully preserves all internal tetragrams. The example uses open text and does not intend to be independent qualification.

This mathematical fact is also an interpretive limit: modules can contain true prose. Changing their assembly can maintain meaning within them, even if it destroys relationships between sentences. Therefore, this control cannot be automatically called a generator without a message.

## Reproduction and verification

```sh
python scripts/module_signal_audit.py
python -m unittest discover -s tests -p test_module_signal_audit.py -v
```

Four tests passed: parsing lossless with references/literal; absence of learning and score between books; unchangeable inventory in the face of an unprecedented test; exact invariance of the internal score and possible change in borders. Protocols, list of reasons, categories, all 99 replicas, hashes and limits are in `results/module_signal_audit.json`.
