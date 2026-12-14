# Avar Tar: bounded evidence pass, 14 December 2026

**Verdict: inconclusive.** No new authenticated number–meaning pair or
state-dependent change in Avar's poem was recovered. No rule, translation,
prediction or cipher test was opened. This does not establish that the poem
has no meaning, or exclude any particular decoder.

Resumed from `73ada9b` on `assembly-heldout-20261212`, with a clean working tree.
Read the [priority audit](priority_audit_20261213.md),
[move audit](hellgate_moves_20261213.md), [plan v5](mission_plan_v5.md) and session
notes. Evidence acquisition ran from **00:33:36 to 00:41:34 UTC** (7m 58s), within
the 45-minute cap. The [scope](../data/avar_evidence_20261214/scope.json) limited
work to three acquisition routes, each allowing one selected candidate and its
provenance chain. These were **three discovery routes, not three primary
interactions successfully inspected**. One candidate recording was selected;
zero recordings could be viewed.

## Checked paths

| Path | Search and material checked | Result |
|---|---|---|
| P1: original numeric interaction | `"Avar Tar" "bonelord language" video`; archive movie catalog; public repository references. Selected [A Linguagem Bonelord (469) — Live de Mysteriando (1/2)](https://www.youtube.com/watch?v=hpLrzfkBntY). Examined its existing automatic transcript and archived page. | Transcript discusses the poem without preserving the full numeric recital. No authenticated meaning or controlled Avar response change. Recording date, game version and interaction timestamp remain unknown. |
| P2: contemporaneous quest recording | `"What a Foolish Quest" "Avar" video`, YouTube discovery, archive movie catalog and public repository references. | No eligible recording recovered. The archive phrase query returned two unrelated movies; neither was opened. No interaction or numeric sequence assessed. |
| P3: new official page/archive | `site:tibia.com "Avar Tar" "469"` and public references to official pages. | No new eligible primary page recovered. Skipped known transcript copies, poll 1009 and *Your True Colour* (already examined in R12). Generic lore references supplied no specific Avar rule; they were not pursued. |

Search access was limited: direct Google responses were redirect pages, normal
browser rendering reached an automated-traffic challenge, Bing returned unrelated
material, and YouTube discovery failed with a tunnel 403. No challenge was
bypassed. The archive catalog's zero Avar movie hits concern that metadata query
only. These failures do **not** show that relevant recordings or official pages
do not exist. Exact request URLs, outcomes and capture hashes are in the
[access log](../data/avar_evidence_20261214/access.json); repository discovery
queries and relevant links are in
[reference lookups](../data/avar_evidence_20261214/reference_lookups.json).

## What the selected reference actually supplies

The [pinned automatic transcript](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/blob/007dcf1707acc9b991642e68bcac08214a5bb38c/archive/agente3/sesion1_investigacion/transcripciones_raw.json)
identifies video `hpLrzfkBntY`, Portuguese automatic captions, 43,165 characters.
Its repository gives **23 March 2026** as extraction date, not recording date.
The [extraction script](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/blob/007dcf1707acc9b991642e68bcac08214a5bb38c/archive/agente3/sesion1_investigacion/fetch_transcripts.py)
joins caption text and discards timing. Consequently no video timestamp can be
reported from this artifact.

At character offsets `[12277:12309]`, the ASR text says
“eu não sei se é um poema de amor” (“I don't know if it is a love poem”). At
`[12314:12378]`, it speculates about repeating something heard elsewhere. These
are commentary, not translations. Discussion of changing Paradox/Mintwallin
answers concerns another interaction; it is not evidence that Avar's poem changes.
The transcript and repository analysis share one derivative chain. Their
independence from existing wiki material cannot be authenticated without footage.

Wayback advertises a [15 November 2025 page capture](https://web.archive.org/web/20251115031010/https://www.youtube.com/watch?v=hpLrzfkBntY).
Its retrieved body contains `LOGIN_REQUIRED` and “Sign in to confirm you're not
a bot,” with no video metadata or caption tracks. This is an archived challenge
page, not confirmation of a video date, client version or numeric interaction.
Exact excerpt offsets, artifact hashes and unknown evidence fields are recorded
in [findings](../data/avar_evidence_20261214/findings.json).

## Decision and reopening threshold

No evidence selects between competing readings, so no independent prediction
or comparison with matched controls is justified. **No scientific test ran;
there is no experiment replay command.** Documentation checks verified all 14
saved response lengths/hashes and exact excerpt extraction; these are provenance
checks, not cryptanalytic results.

The smallest useful new artifact is a public, dated/version-identifiable primary
record explicitly pairing **one actual Avar poem sequence** with a meaning or
operation. Alternatively, two independently documented full Avar interactions
could show a known input/state change and a specific numeric-response change.
Either could constrain a hypothesis; validating a decoder would still require
an additional independent example. A clearer static recital alone establishes
wording, not which translation is correct.

The canonical 20-group poem and literal `4378` remain unchanged. Neither `3478`
nor the 2020 “by herrera” alteration was used as a key. Book #5 and Kharos remain
unassessed. No historical experiment, masked-gap test or B42/B43 replay was run;
no R51, contact or push occurred. **Pass closed; no next experiment is queued.**
