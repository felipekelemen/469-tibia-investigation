# Round 39 — origin of 345/knowledge and Culper code numerical test

Execution date: 29 November 2026, UTC. Supplementary round after inconclusive cycle closure v3. **No translation of 469 has been obtained.**

We find a historical illustration that associates exactly `345 → knowledge`.  This provides a possible origin for the example cited in the forum in 2012, but **does not recover the image of that post or authenticate a word in Tibia**. The numerical test of the track of the historical code also does not provide a complete reading of Knightmare, Avar Tar or Chayenne in English.

## What has been demonstrated and what remains open

| Observation | Evidence and limit |
|---|---|
| An illustration of the Washington/Tallmadge code contains `345 → knowledge` | CMU PDF, 26, page downloaded, rendered and visually inspected. No reference to Tibia. |
| The institutional transcription of Mount Vernon contains `345 → know` | Delimited entry in the excerpt of the recovered table. Not changed to match the illustration. |
| 2012 indexed comment associates 345 with Knowledge and cites an example of Elminster | The full body and address of the image remain unavailable. We do not demonstrate that this is the illustration of the CMU. |
| Culper code uses numbers for words, names and places | The institutional presentation describes 763 codes. The instructions also include letters and special tags; they are not just a digit-free sequence. |
| An authorial relationship between Culper and 469 | **Not established.** No new English correspondence–469 authenticated. |

Central sources:

- [CMU PDF illustration, 26 page](https://www.cs.cmu.edu/~16385/s17/Slides/8.2_Bag_of_Visual_Words.pdf#page=26).
- [Culper code table on Mount Vernon](https://www.mountvernon.org/george-washington/the-revolutionary-war/spying-and-espionage/the-culper-code-book).
- [Presentation of primary source and instructions](https://www.mountvernon.org/education/primary-source-collections/primary-source-collections/article/culper-code-book).
- [Discussion of 2012 in TibiaBR](https://forums.tibiabr.com/threads/444776-Misterios-de-Knightmare/page4).

The PDF's `s17` directory does not prove availability prior to 2012. The files consulted on Commons have later dates and do not identify the old attachment either. The difference `know`/`knowledge` remains explicit: we do not infer a rule that converts to each other.  Historical push-ups instructions do not authenticate this replacement or its application in Tibia.

## Search with registered limits

**12 textual queries, two images, 15 page operations and nine direct GETs** were executed. The count includes failures, repetitions and a PDF capture that expired. The conventional download followed by local rendering worked. None of the 12 queries literally repeats the 95 queries that were scheduled in previous rounds; this does not mean semantic independence between searches.

Four CDX queries returned empty lists.  That goes for those requests, it doesn't prove that the forum was never filed. The two Wikipedia public API queries for previous post reviews returned 403. We did not bypass locks or contact third parties. The search was closed within the limits; the identity of the attachment remains a gap.

[source catalog](../data/round39_sources.json), [discovery record](../data/round39_discovery_log.json) and [visual record](../data/round39_visual_record.json) distinguish direct reading, indexed snippet, inference, and failed access. PDFs, images, and full pages stay out of the publication. Their hashes link the captured files, but do not replace a human review of the sources.

## Executed experiment

After recovery of the sources, we freeze a [numerical protocol](../data/round39_structural_protocol.json) before calculations. It uses all integers from **1 to 763**, in canonical decimal writing, as a permissive track. The complete transcription was not recovered and contains uncertain entries; therefore **we did not create a complete English dictionary**.

Two fixed rules were compared:

1. Each numerical group provided shall be a single code from 1 to 763.
2. Each group can be cut into codes of this interval, without deleting digits or crossing spaces. We count all breakdowns by dynamic programming.

The second rule is an explicitly relaxed diagnosis, not a recovered historical instruction nor an algorithm discovered for 469. The counts allow for cut-by-occurrence choices; they do not count distinct English keys, messages or translations. The isolated `0` is not code. We do not remove zeros, we do not turn them into letters and we do not add offsets or matrices to repair faults.

| Priority source | One code per group | Decompositions with internal cuts |
|---|---:|---:|
| Knightmare | Incompatible | 0 — `0` group prevents full message |
| Avar Tar | Incompatible | 1.596.099.519.147.524.751.360 |
| Chayenne, part 1 | Incompatible | 96.069.645 |
| Chayenne, part 2 | Incompatible | 662 |

Among the **15 canonical records**, only the `1` fragment passes through the first rule; 11 pass through the second. There are repetitions and shared sources: these numbers do not represent 15 independent testimonies. `3478` is outside the range as a single code; it admits seven cuts, without identification demonstrated with BEHOLDER or BONELORD. No new evidence changes previous results on Hellgate.

## Controls and qualification

For each priority record, 99 controls were generated per family, preserving the lengths and spaces. Shuffle keeps the digits of each group and treats repeated groups consistently. The other control draws uniform digits. Duplicates are maintained; the two parts of Chayenne share origin.

| Registration | Composite shuffles / 99 | Uniform decomposable digits / 99 |
|---|---:|---:|
| Avar Tar | 24 | 8 |
| Knightmare | 0 | 40 |
| Chayenne, part 1 | 95 | 79 |
| Chayenne, part 2 | 92 | 89 |

In total, **427/792 controls** admit cuts.  Everyone fails to rule one code per group. Zero remains in Knightmare's shuffles, explaining its incompatibility in this family. Numeric decomposition alone does not demonstrate English; we do not calculate p-value or choose a reading by lore plausibility.

The dynamic programming count has agreed to a separate implementation that lists all sets of cuts in **200 sequences** up to ten digits. Four known positive numerical controls have been preserved. Automated tests also check boundaries, zeros and ban on crossing spaces. This qualifies the count, **not a translator**.

All the texts used were already known. This round does not create an independent semantic validation set nor states generalization. [complete results](../results/round39_numeric_compatibility.json) include 15 records, 792 controls and numerical checks.

## Decision and next step

**H138:** Confirmed historical association; exact origin of the Tibia not demonstrated annex.  **H139:** Direct numerical transfer from the Culper range incompatible with priority messages; relaxing cuts brings ambiguity and still does not cover Knightmare.  This does not refute all word codes or proves that 469 is textless decoration.

We close this direct transfer of Culper. The origin investigation should only reopen with the address of the original attachment, dated copy identifying it or primary declaration relating to 469. A coincidence in 345 is not enough. Another decoding mechanism needs its own specification and qualification before further adjustments to the priority texts. The cycle v3 remains closed with **I — inconclusive**, without new semantic candidate.

Offline playback: `make round39`. Additional local catch checks if available: `python scripts/run_round39.py --check-private`. Public replay runs by `scripts/round39_clean_replay.py`; its result, logs and manifesto are checked by `scripts/check_round39_publication.py`.

Full playback: **344 tests passed**; the 1040 files of the public copy remained intact. All new numerical results were recalculated; the closure audits v3 and R38 also passed. The copy used the same machine without private network or captures; it does not constitute revision by an independent institution.
