# 469-tibia-investigation

**A calculator chain explains 64.91% of the books' digits through exact pieces of at least four digits. We independently reproduced the external finding. No English translation or absence of a hidden message has been demonstrated.**
The goal is a high-confidence reading of Avar Tar, Knightmare, Chayenne or an
important book passage, or evidence that a specific passage was created without
underlying text. Cycle v6 closed as inconclusive. Its duplication method
missed most planted cases. The same final strings can result from truncating
a passage or extending a copy, leaving the direction of copying unresolved.

| Project guide | Document |
| --- | --- |
| Cycle v6 results, historical evidence and decisions by passage | [Closure report](docs/cycle_v6_decision.md) |
| Experiment sequence, evidence requirements and stopping rules | [Plan v6](docs/mission_plan_v6.md) |
| Reddit readings, repeated blocks and the eight Tower papers | [Serpentine audit](docs/serpentine_20261220.md) |
| Fragment order and missing specifications of prior tests | [Order review](docs/hellgate_fragment_order_20261214.md) |
| Latest search for a meaning or controlled change in the poem | [Avar evidence pass](docs/avar_evidence_20261214.md) |
| Exact B43 → B42 move verified; December article claims unassessed | [Bounded move audit](docs/hellgate_moves_20261213.md) |
| Avar's dated transcripts and variants; article rearrangements awaiting source text | [13 December source audit](docs/priority_audit_20261213.md) |
| Bounded assembly experiment: held-out gaps, controls and failed gates | [Assembly v1](docs/hellgate_assembly_v1.md) |
| Calculator-source discovery: reproduction, credit and revised priorities | [12 December audit](docs/calculator_source_20261212.md) |
| What is known and what remains open | [State of knowledge](docs/knowledge_state.md) |
| External criticism: agreements and corrections | [Assessment](docs/external_review_assessment.md) |
| Latest cipher experiment and decision | [Round 49](docs/round49.md) |
| Subsequent audit: original XLSX files and available information | [Plan v5, stage 2](docs/information_audit_v5.md) |
| Context of the statements and limits of authorship research | [Provenance](docs/provenance_v5.md) |
| Previous bounded cycle and reopening conditions | [Decision v5](docs/cycle_v5_decision.md) |
| Latest tokenization experiment, controls and limits | [Round 50](docs/round50.md) |
| Tentative Reddit circle proposal: arithmetic and ambiguity audit | [Claim audit](docs/reddit_circle_20261209.md) |
| Two additional Reddit links: access limits and assessment criteria | [Source intake](docs/reddit_posts_20261212.md) |
| English migration and preservation of evidence | [Migration record](docs/english_migration.md) |
| Continuity | [Mission](docs/mission_memory.md) · [Session](docs/session_memory.md) |

Further variants of the recent prefix-table approach are suspended as a
priority. Even with an optional trailing space, R49 rules out a shared table
for Chayenne/Knightmare within the tested model and vocabulary. Individual
fits remain ambiguous. This does not establish that the texts are untranslatable.

The audit verified four original XLSX files without discrepancies in the
examined fields and measured reuse in the raw digits. Earlier targeted context and
authorship research yielded no new equivalence or production procedure. The
mission remains unresolved. Another attack requires a new restriction, an
untested discriminating structural prediction, or improved capability
demonstrated on controls.

The calculator finding supplies a new restriction: `1 → tan → sin → dms → ln`
generates the four matching values. Its core verifier and a separate
implementation reproduce the fit and rounding evidence. The source-fragment map
and bounded assembly test below are complete; the historical program and lack
of a message are not uniquely established.
[Evidence, limitations and next steps](docs/calculator_source_20261212.md).

The authorized assembly v1 experiment has now run: the frozen source-aware model
recovers 66.18% of masked gaps by family, versus 69.33% for a Markov baseline;
0/30 paired controls pass planted-signal qualification. It stops as inconclusive
about a message, without retuning or an unrestricted cipher search. Results are
local to the experiment branch; no push was made. [Report](docs/hellgate_assembly_v1.md).

The 13 December source audit preserves Avar's 20-group poem in 2019 archive
captures and traces later variants and transcript imports. It supplies no new
meaning or authoring rule. The requested Tales of Tibia article was inaccessible;
its Book #5 and Kharos cuts remain unassessed pending the article's explicit
inputs and moves. [Report and replay](docs/priority_audit_20261213.md).

R50 tested 15 representations with 99 controls of each of four kinds. Its
necessary-condition diagnostic passed 30/30 ordinary-English constructions but
only 9/30 copied-English constructions, below the required 24/30. Short digit
cuts retain order outside a 12-digit copy mask, but no segmentation was
authenticated and no R51 was opened. [Results and reproduction](docs/round50.md).

## Data and limitations

- 70 books and 11,263 digits, with substantial reuse; these are not 70 independent replicates.
- The layer of 5,729 codes is reproduced **conditionally** on an imported map
  and segmentation. It is neither a translation nor an authenticated tokenization.
  [Corpus audit](docs/corpus.md).
- 3478 is a documented contextual name, not a proven BEHOLDER/BONELORD equivalence.
- 3×3/4×4/5×5 matrix constructions have been tested. The chronology of the
  change and its cryptographic role remain unconfirmed. Failures exclude only
  the explicitly defined families.
- Code, tests and internal reproduction do not replace semantic evidence.

## Reproduction

Python 3.11+, NumPy (version in requirements.txt); historical tests also use
g++ with C++17. Recent reproductions use versioned references and require no network.

```sh
python -m pip install -r requirements.txt
make test
make round49
make round49-full
make information-audit
make round50
make round50-full
python3 scripts/check_round49_publication.py
python3 scripts/concordance_469.py 3478 --context 12
```

The concordance searches books and transcribed groups for numbers, preserves
Avar's `4378`, and marks unknown locations. It assigns no translations.
[Specific authorship questions](docs/authorship_questions_v5.md) have been
prepared; no contact has been sent.

Protocols, seeds, limits and hashes are in data/; scripts are in scripts/;
outputs and logs are in results/. Corpus sources: [manifest](sources/manifest.json)
and [preserved originals](data/round30_reference/SOURCES.json).

History: [R1–30](docs/rounds_01_30_review.md),
[historical conclusion v3](docs/mission_conclusion_v3.md),
[hypothesis register](docs/hypotheses.json), and
[previous complete README](README_history_through_R48.md).
Historical reports and protocols are retained. [Plan v6](docs/mission_plan_v6.md)
governs continuity.

Original code: MIT. Tibia text ©CipSoft GmbH; upstream sources retain their
terms. Independent project. [Attributions](docs/attribution.md).
