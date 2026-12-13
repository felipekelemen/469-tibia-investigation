# Exact Hellgate move audit: bounded scope

13 December 2026. Start from local `f10b325`, preserve
`assembly-heldout-20261212`; corpus files remain pinned to `fc76070`.
No push, contact, Avar work, cipher search or masked-gap rerun.

1. Validate the explicitly supplied B43 → B42 recipe against s2ward's 2022
   documentation and complete frozen strings. The reference corpus IDs are
   one-based: 60 → 59; normalized corpus IDs are 59 → 58. Do not conflate these
   namespaces. Record both and compare by complete string, not prefix alone.
2. The sole allowed operation is concatenating forward half-open slices of
   declared inputs. Count consumption of every input position. Each must be used
   exactly once. Reject out-of-range/empty cuts and unknown source IDs; report
   leftovers and repeated positions. Output equality and conservation are
   separate conditions. No automatic trimming, digit normalization, substitution,
   reversal, completion of missing intervals or search for cuts is allowed.
3. Replay the same recipe with input digit 0 incremented modulo 10. This synthetic
   negative must fail exact equality. Its failure is not a refuted publication.
   Add mechanical tests for omission, reuse and circular-source flags.
4. Flag exact identity with the target, declared copy lineage and the historical
   author's description of the pair as copies. Unknown copy ancestry stays
   unknown. Mechanical equality does not authenticate ancestry or date a copying
   direction. This documented pair is a positive control, not independent
   predictive evidence of an authoring process.
5. One focused article pass: the exact article URL, its archive availability,
   the public site repository tree and a specific GitHub artifact search. Stop
   if no complete recipe is recovered. Old B71/reference ID 5 (normalized ID 4)
   is a candidate for the December Book #5 only. Resolve its 2022 row by full
   string; do not promote the candidate to a December crosswalk without evidence.
6. Article cases need exact target and source strings, source selection offsets,
   cut indices, ordered moves and copy ancestry. A historical direction also
   needs dated source/target evidence. If unavailable, mark unassessed, not
   refuted; do not solve for a convenient fit. Do not examine 84% coverage.

Deliver one short English report, public exact inputs/results, new checker tests
and a minimal offline replay. Stop after this audit. This protocol documents the
bounded checker contract; it is not a preregistered statistical discovery test.
