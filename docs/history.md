# Historical and lore audit — first round (2026-11-10)

## Conclusion

The user-provided later matrix is reproduced literally by an external community source consulted in this round. The Beholder → Bonelord renaming is dated by Tibia Wiki BR in the 8.61, patch in **23 August 2010**. **No verifiable date was found for the matrix change**, so the historical coincidence with the renaming remains not demonstrated. No referenced source provides an authorized translation of 469 book into English.

## Method and preservation

HTTP queries were made without running page code. Original responses and metadata (URL requested, final URL, status, UTC time, SHA-256, bytes) are in `data/historical_sources/`; `.txt` files are auxiliary extractions without scripts/styles. HTTP 200 is not automatically treated as pertinent content: some TibiaSecrets routes return homepage and `tibiawiki.com` redirects to domain sale.  Raw files should remain local; metadata and this report are sufficient for publication without republishing full third-party pages. We do not request or redistribute Tibia server owner files.

## Evidence and strength

| Proposition | Source actually consulted | Result | Limit |
|---|---|---|---|
| Beholder was renamed Bonelord in 8.61 | [Bonelord](https://www.tibiawiki.com.br/wiki/Bonelord), 441181 revision | Confirmed as wiki statement | Secondary source, not official announcement |
| Patch 8.61 released on 23/08/2010 | [Patches/8.61](https://www.tibiawiki.com.br/wiki/Patches/8.61), 354750 revision | Explicit text; rename list | Official attached announcement [id 1437](https://www.tibia.com/news/?subtopic=newsarchive&id=1437) returned HTTP 403 |
| later matrix is `1111/1361/1141/4611` | [469](https://www.tibiawiki.com.br/wiki/469), Mystery section in Hellgate; s2ward README | Exact textual reproduction | Wiki observes hidden skulls behind pillars; superficial visual count may be wrong |
| earlier matrix provided is prior to rename | Initial sources and historical search | **not demonstrated** | Unlocated snapshot dated with exact old count |
| Change of matrices coincides with rename | same as above | **Open** | Missing date of change; currently untested correlation |
| 3478 is a creature name in nostalgia event | [3478](https://www.tibiawiki.com.br/wiki/3478) | Wiki date addition 9.44 in 13/01/2012 and informs corrected name for Bonelord in 2023 | Use as an identifier does not establish lexical or decoder equivalence |
| Knightmare says `3478 67 90871 97664 3466 0 345!` | Wiki 469, section NPC Knightmare | Transcripted sequence | No gloss; tokens are not text pairs→translation |
| Avar Tar recites numerical poem | Wiki 469, section Avar Tar | Transcripted sequence contains **4378**, not 3478 | Do not silently correct to fit in hypothesis |
| Formula Honeminas uses vectors `(4,3,1,5,3).(3,4,7,8,4)` | s2ward README, complete transcription; arturo and kimlage | Agreement between research on this expression | Page BR of the book was obtained, but formulas are missing from HTML: it is not primary independent confirmation |
| NPCs and books share even algorithm | No source with common gloss | **not demonstrated** | Spacing and grouping style differs; only external testing can decide |

## Risk of spread of unproven statement

`kimlage/analysis/lore_audit_20260618/source_report_pt.md`, §13, states that s2ward registers a earlier matrix pre -2010 and changed post-rename. The consulted s2ward README only says that Cip changed the amount of skulls some time after player speculations.  **It does not provide this date or explicitly connect the change to renaming.** So we do not use the kimlage phrase as independent historical confirmation.

The initial sources strongly disagree in the semantic plan: arturo announces German solution, while kimlage classifies the substrate as non-linguistic.  None of these verdicts replace the independent controls of this project. In particular, confirmation of server file numbers, reported in `arturo/docs/investigation/primary-source-7.7.md`, validates maximum transcription if the file is audited; does not authenticate the proposed translation.

## Honemines: limited mathematical consequence

If the point means ordinary scalar product, the expression is worth `4×3+3×4+1×7+5×8+3×4 = 83`. This is verifiable arithmetic, but does not demonstrate that the same operator encodes books. `g` is explained as gate, and `e` as magical energy in transcription; there are insufficient definitions for a single physical system or decoder. The s2ward README also mentions abbreviations `43151 34783` that do not match the transcribed vectors: treat variants as candidate extraction errors, without selecting the one that gives the most attractive result.

## Poem and speech: anchors with no meaning attributed

Avar Tar on the wiki:

> 29639 46781! 9063376290 3222011 677 80322429 67538 14805394, 6880326 677 63378129 337011 72683 149630 4378! 453 639 578300 986372 2953639!

The subsequent English speech ("I know it rather short, but still, this poem I like best") comments on the poem; **is not its translation**. Using it as plaintext would be to manufacture a crib.

The article report states that the poem does not exist in the server material 7.7 and that screams `653768764` appear in Elder Beholder/Evil Eye. This is a secondary statement auditable in the future, was not verified against server in this round. Absence of reading under a community key does not prove two distinct systems, because the key may be wrong.

## TibiaSecrets and Files

- [Bonelord Tome](https://tibiasecrets.com/bonelord_tome) has been successfully consulted. The page describes the conceptual creation of the item by fusion of the tomes and 469. language It does not offer a validated algorithm or gloss.
- The `/articles`, `/sitemap.xml` and `/?s=469` routes returned the same hash from the homepage; they do not count as complete searches in the article file.
- The official forum [thread 4141645](https://www.tibia.com/forum/?action=thread&threadid=4141645&pagenumber=1), indicated by the wiki, has been consulted: contains Community speculation dated December 2013. Do not authenticate a change of matrix in 2010.
- Wayback CDX returned records from the Hellgate page at tibia.wikia.com of 2008, 2009, 2011 etc. The index is preserved. Attempts to get snapshots of 2009 and 2011 returned HTTP 429; they were not interpreted as lack of evidence at the time.
- Fandom returned HTTP 402 to Bonelord, Hellgate, 469 and Honeminas. This limits the coverage of this round.

## Next Prioritized Historical Experiments

1. Get screenshots or map legally made available with version/date and exact count of each cell, prior to and after 23/08/2010. Also require status of movable objects and hidden skulls; isolated image does not fix autoral status.
2. Check official announcement 1437 for archived snapshot and patch notes: seek explicit mention of Hellgate formation, in addition to the rename already reported in the wiki.
3. Retrieve the full expression of ingame source Honemines with version/date; freeze bytes before testing mathematical variants.
4. Collect numerical phrases from NPCs accompanied by official independent gloss, if any. Identifiers such as 3478 and 486486 should be registered as names until evidence of semantic equivalence arises.
