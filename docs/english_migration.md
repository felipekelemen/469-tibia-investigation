# English presentation migration

Completed on 6 December 2026 at the user's request. This is a repository
language change, not a cipher experiment or a translation of language 469.

The migration translates 107 authored files: the README and its historical
version, contributor instructions, reports, plans, memories, hypothesis
statements and explanatory metadata. Scientific code was already in English.
Authored comments and explanatory variable names in Markdown examples were
also translated. New project prose should be written in English.

## What remains verbatim

Original corpus digits, code maps, upstream material, licenses, exact source
quotations, actual search queries, author names, identifiers and encoding-test
fixtures retain their original content. In particular, the Portuguese source
phrase matched by the historical parser and the accented word used to test
encoding are evidence, not untranslated project documentation. The place name
São Paulo and a compatibility anchor for an old link are also intentionally retained.

## Historical integrity

The exact pre-migration repository is preserved at
[`c64b8ba8515245a8785ae2a57ea299df682b7454`](https://github.com/felipekelemen/469-tibia-investigation/tree/c64b8ba8515245a8785ae2a57ea299df682b7454).
Use that commit to inspect the original Portuguese wording, original manifests
and original recorded snapshot hashes.

Current manifests and recorded hash references resolve the English presentation.
This changed 71 additional files containing hash references. It does **not**
claim that the historical experiments were rerun against the translated
presentation. Scientific measurements, algorithms, search limits, fixtures,
keys and outcomes were not changed. Historical claims were translated as
historical claims; their later corrections remain in the later reports.

The [migration manifest](../data/english_migration.json) records every affected
file's original and current SHA-256 and the hashes of 437 unchanged source,
code, test and corpus/reference files. Its original-commit link makes the
presentation changes traceable without replacing historical evidence.

## Translation and verification

A local OPUS-MT Portuguese–English model, packaged by Argos, assisted the first
pass. The project texts were not sent to a translation service. Its package
hash, source and runtime versions are recorded in the manifest. The underlying
OPUS-MT work is credited to Jörg Tiedemann and Santhosh Thottingal; the packaged
README identifies its original model license as CC-BY 4.0. Model weights and
the temporary translation environment are not distributed in this repository.

The review corrected technical terminology, restored omitted clauses, checked
negation-sensitive statements, and revised the main navigation, mission,
current plan and latest cipher report. Protected numbers, links and code
examples were checked separately. English punctuation was used for numbers
in the manually reviewed current documents; historical numerical typography
is otherwise retained. These are editorial checks, not semantic evidence for 469.

JSON object keys, array order, numbers, booleans and nulls were preserved.
The audit examined 18,884 existing manifest references. There were 70
pre-existing differences between historical snapshots and the current tree;
these were recorded rather than silently treated as new failures. No reference
that was valid before the migration became invalid.

Run:

```sh
python3 scripts/check_english_migration.py
make test
make information-audit
make round49
python3 scripts/check_round49_publication.py
```

Verification results accompany the migration in
[checks](../results/english_migration_checks.json),
[test log](../results/english_migration_tests.log) and
[audit log](../results/english_migration_audits.log).

## Pending research

The user's R50 tokenization proposal remains a draft. Its
[methodological review](round50_protocol_review.md) explains the invariant
metrics, conflicting acceptance rules and required controls. No R50 corpus
experiment, qualification benchmark or new 469 reading was produced by this
language migration. The original translation mission remains unresolved.
