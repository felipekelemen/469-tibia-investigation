# Hellgate fragment order: duplication gate, 14 December 2026

**Verdict: test is inconclusive because the prior order-test specifications are
missing.** The requested first gate could not establish a meaningful difference
from the preprint's seven order analyses. Work stopped before cuts, fitting,
qualification or Hellgate scoring. This neither rejects an ordering rule nor
supports absence of a message.

Resumed from `d827e70` on `assembly-heldout-20261212`, with a clean working tree.
Read the [calculator audit](calculator_source_20261212.md),
[plan v5](mission_plan_v5.md) and [assembly report](hellgate_assembly_v1.md).
The four-source inputs, 70-book snapshot, complete fragment map, family split
and assembly documents still match `343583f` byte for byte. Nothing was rerun.

## What was already tested

| Preserved work | Actual reported target and controls | Relation to the requested test |
|---|---|---|
| [Preprint §6](../data/calculator_source_20261212/reference/paper_extracted.txt), lines 315–319 | Seven advance-specified tests of piece order; no signal. Two reportedly detect a planted message slightly over half the time; five almost never. §8 says these power figures were not rerun by the main session. | Direct topical overlap. Statistics, cuts, inventory conditioning, partitions and control recipes are not specified. We cannot tell whether a same-source offset-order rule was among them. |
| Preprint §5.6 | Bookcase-neighbour continuation: 13 neighbouring joins appear inside other books; reported maximum five in 10,000 random book orders. | Order of whole books, not prediction of fragment order conditional on each passage's inventory. Not independently replayed here. |
| [Published verification script](../data/calculator_source_20261212/reference/verify_469.py) | Four-value arithmetic, coverage against digit renaming/random sources, rounded endings and one supplied reconstruction. | No implementation of the seven order tests. A supplied reconstruction is not a fitted ordering prediction. |
| [R2](residual_channel.md), [R29](round29.md), [R50](round50.md) | Imported-code contextual/cycle statistics; generative coding and held-out digit prediction; token-order diagnostics against shuffles and copying controls, respectively. | Related conditional-order questions, but not a same-source calculator-offset rule on unambiguous fragment inventories. Their previous limitations remain unchanged. |
| [Assembly v1](hellgate_assembly_v1_protocol.md), `343583f` | Development-fitted source transitions; masked-digit predictions against IID/Markov baselines; source-symbol recovery in planted controls. | Predicts gaps while marginalizing cuts. It does not predict the order of a supplied inventory. Both prior gates failed. |
| [B42/B43 audit](hellgate_moves_20261213.md) | Checks an explicitly supplied block permutation for exact digit conservation. | Construction compatibility, not out-of-family order prediction. Not replayed. |

The concrete candidate considered was **relative ordering of same-source
fragments by their original offsets**, with direction chosen only on development
families. Its distinction from our masked-gap experiment is clear. Its novelty
relative to the seven unspecified external tests is **unknown**, not established
by the absence of code. We did not select or fit this candidate.

## Companion-material check

Both preserved original ZIPs match the SHA-256 values recorded in the earlier
[source audit](../data/calculator_source_20261212/SOURCE.json):

- `469_verification_kit.zip`: 15 files, including **one Python script**, the
  corpus, expected output, documentation and ten screenshots.
- `469_provenance.zip`: four files: `PROVENANCE.md` and three discovery outputs
  (`04_oeis.txt`, `06_ladrilho.txt`, `11_cadeia.txt`). These concern source
  discovery and tiling, not specifications of the seven order tests.

The complete member inventories and hashes are recorded in the
[result](../results/hellgate_order_gate_20261214.json). No external search or
contact was made. This establishes a gap in the **preserved deposit**, not that
the authors never performed those analyses or have no other materials.

## Stop and reproducibility

Step 1 required novelty before implementation. Therefore no cuts were accepted,
no exclusions or usable-sample count computed, no direction chosen, no positives
or negatives generated, and no order randomizations scored. Statistical gates
were not invented for a test that did not open. The already examined 70 books
would in any event support only a **retrospective** evaluation, not a blind split.

The [frozen audit config](../data/hellgate_order_gate_20261214/config.json) and
[evidence seal](../data/hellgate_order_gate_20261214/frozen.json) pin the reviewed
materials. Replay **only the provenance/duplication checks** with:

```sh
python3 scripts/audit_hellgate_order_gate_20261214.py --archive-dir /tmp/469_zenodo_files
```

For another checkout, use a directory containing the two original ZIPs from
[the preserved Zenodo deposit](https://doi.org/10.5281/zenodo.25071596); exact
download URLs and SHA-256 values are in the config. Replay does not execute the
original analysis programs. A minimal public-file copy with those ZIPs reproduces
the audit result byte for byte.

The smallest missing package is the seven tests' protocols or scripts specifying
their predictions/statistics, fragment cuts and ties, inventory/copy-preserving
nulls, splits, and planted-control results. That would permit a concrete overlap
comparison before committing another experiment. No translation follows from
this audit. No Avar reopening, fifth-value search, coverage increase, masked-gap
rerun, new cipher round, push or contact occurred. **Stop; no test is queued.**
