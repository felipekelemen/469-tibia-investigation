# Plan v5, step 3 — context and authorship, with limited search

5 December 2026. Base published after audit: `8011aa5`.  **No new number–English pair nor authenticated authorial process.** Delivery is the classification of documented relationships, an executable concordance, and specific authorship questions, without turning context into translation.

## What has been examined

| Target | Relationship sustained by the source | What's still missing |
| --- | --- | --- |
| Chayenne 2009 | A question about language receives the two known fragments. They appear in the books. | The answer does not explain whether there was copying, coding or improvisation; no gloss. |
| Avar Tar | The indexed transcript associates the English entry `bonelord language` to the poem; it maintains `4378`. | The English comment is about the poem, not its translation. There is no new evidence of progression of quest by number. |
| Wrinkled Bonelord | `469` is a numeric keyword on language; `0` receives reprimand in preserved community transcript. `1` references Tibia and `486486` is the declared name. | They are dialogue/identifiers relations, already known, not a book translation mechanism. |
| Knightmare NPC | Maintained previous canonical transcription of 24 digits. | The current NPC page has not been fully recovered; no new context/trigger has been authenticated. |
| Knightmare, interview 2014 | The contemporary announcement and Portuguese translation remain available. | The original English was not recovered; refusal to explain does not confirm text or absence of it. |

Sources: [Chayenne interview](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/), [Avar Tar](https://www.tibiawiki.com.br/wiki/Avar_Tar), [Wrinkled Bonelord](https://www.tibiawiki.com.br/wiki/A_Wrinkled_Bonelord), [2014 announcement](https://forum.portaltibia.com.br/topic/29686-tibiaevents-entrevista-knightmare/), [translation of the interview](https://portaltibia.com.br/pt/tibiaevents-entrevista-com-knightmare/). Access details and trials are in the [source cards](../data/provenance_v5/source_cards.json).

The rereading of Chayenne used the same capture of R31, with hash conferred. The question and the two groups were located in the English section in correct order; the Portuguese version and subsequent citations on the page are not new observations. We did not conclude that Chayenne deliberately copied: numerical equality is verifiable, but the process she used remains unknown.

In the NPCs query, there was explicit route correction: the name is A_Wrinkled_Bonelord, and Knightmare has one person page and another of NPC. The three direct HTTP NPC readings have returned 403; we do not bypass the restriction. The content available in the index and previous captures is identified as partial/community. This prevents the conclusion that a NPC never responds to other numbers or that no quest depends on them. We have not done tests within the game.

## Delimited attempt to recover the original from 2014

The external link of the 16/10/2014 notice only leads to the homepage TibiaEvents. Two specific queries did not bring the English article. The 2014 CDX index returned four monthly captures of this homepage. The first post-advertising, 22/12/2014, was recovered with HTTP 200 and hash registered. It does not contain mention to Knightmare or interview link in the HTML examined. We do not infer that the interview did not exist: the address of the article remains unknown. The trail closes here without arbitrarily listing the entire file of the site.

There were four search queries, eight openings and two clicks by the reader; failures count as operations. There were also five direct GETs: three NPC 403, one CDX 200 and one historical capture 200. They are readings, not five independent sources. The file was consulted by the identified homepage, because the contemporary link does not provide specific article address. [Discovery log](../data/provenance_v5/discovery_log.json), [HTTP](../data/provenance_v5/http.json), [scope](../data/provenance_v5/scope.json). Tool returns hashes are not hashes of the pages; the catalog distinguishes this.

## Usable concordance without inventing locations

```sh
python3 scripts/concordance_469.py 3478 --context 12
python3 scripts/concordance_469.py 4378
```

The query only receives digits and searches for overlapping occurrences within each transcribed book or numerical group, without crossing borders. It returns ID, source type, group, position and context. It does not replace `4378` with `3478`, does not assign words and does not consider copies independent evidence. Known checks: 3478 in 24 books; 4378 in none of 70; Chayenne in 11 and 9 books. [Example 3478](../results/provenance_v5_concordance_3478.json).

The Avar index assigns Stonehome and 33249,31768,7. coordinates This data is stored as a location assigned to the NPC, not to books. Locations without sufficient source remain null. We do not convert text offsets into map. No correlation between motifs and regions was calculated with invented positions.

## checks and reproduction

The known counts, preservation of 4378/locations and rejection of invalid entries have been checked. The 3478 query reproduced exactly the output in a minimum copy of the four required public files, without private captures or network. [checks](../results/provenance_v5_checks.json) and [source verification](../results/provenance_v5_verification.json) record the result. Hashes of the five HTTP bodies and the four tool returns have been checked locally; this is not semantic independent validation.

The 422 cited tests belong to the previous audit, whose scientific code remained unchanged. This step adds a query and documentation utility without claiming a new cipher round or new scientific tests. [manifest](../data/provenance_v5/publication_manifest.json) fixes the artifacts of this delivery; README and memoirs remain as state documents.

## Decision and prepared material

The search adds organization and limits, but no new semantic restriction able to select a reading between alternatives. Therefore, the 4 step is not triggered by these data: there is no other source cipher or classifier to start automatically. The newly checked XLSX originals clarify the community representation, not the original authorship of Tibia.

The [authorship questions](authorship_questions_v5.md) are ready, with separate source, sequence and scope. **No contact has been sent.** A precise response distinguishes each message/version and allows verification; generic comment on mysteries, silence or refusal do not decide the mission.
