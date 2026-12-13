# Avar Tar provenance and the requested Hellgate rearrangements

13 December 2026. Local branch `assembly-heldout-20261212`; pinned corpus and
calculator-source audit `fc76070`; completed assembly report `343583f`.

**Avar:** the canonical poem is confirmed in dated community transcripts, but
this search recovered no authenticated meaning or authoring rule. No new cipher
test was opened. **Hellgate:** the requested article could not be read, so its
Book #5 and Kharos rearrangements remain **unassessed**, not disproved.

This is a source audit, not a rerun of R1–R50, the calculator experiment or the
masked-gap experiment. No messages were sent and nothing was pushed.

## Avar: exact input and dated witnesses

The source literal pinned in `fc76070` remains:

```text
29639 46781! 9063376290 3222011 677 80322429 67538 14805394, 6880326 677 63378129 337011 72683 149630 4378! 453 639 578300 986372 2953639!
```

It has **20 groups, 115 digits**, with punctuation after groups 2, 8, 15 and 20.
Group 15 is literally `4378`. We did not change it to `3478`. Whitespace from
each extracted witness is preserved separately; a collapsed-whitespace literal
is used for comparisons. Digits, grouping and punctuation are checked separately.

| Witness | Observed result | What its date establishes |
| --- | --- | --- |
| [Brazilian Wiki, 22 August 2019, 02:22:29 UTC](https://web.archive.org/web/20190822022229id_/https://www.tibiawiki.com.br/wiki/Avar_Tar), revision 184064 | Exact canonical poem; `bonelord language` trigger and surrounding English comment | Earliest **recovered full canonical poem in this bounded audit**, not its first publication or introduction into the game |
| [English Wiki, 11 December 2019, 08:55:31 UTC](https://web.archive.org/web/20191211085531id_/https://tibia.fandom.com/wiki/Avar_Tar), revision 766157 | Exact canonical poem; a typographic apostrophe in the following English comment differs | Another archived representation; common ancestry or cross-wiki copying remains unresolved |
| [s2ward transcript import, 6 April 2023](https://github.com/s2ward/tibia/blob/35cdb4efd048e1bc639f28e131e0653217d4da79/npc/Edron/Avar_Tar.md) | Exact canonical poem, same trigger | Git import date, not recording date or game version |
| [Current pinned s2ward transcript](https://github.com/s2ward/tibia/blob/8824eb38872a1174b0f0c923e08719e981f32ecc/data/npcs/text/Edron/Avar_Tar.txt) | Same numerical text | A later representation of that import, not an independent observation |

The following English sentence says Avar likes the poem; it does not translate
it. Neither Avar's boasting nor the absence of calculator matches identifies
how its digits were produced. No fresh calculator-match calculation was run.

We retrieved the earlier English Wiki main-page captures labelled 2007, 2008,
2009, 2011 and 2013, its transcript subpages from 2010, 2012 and 2013, and Brazilian
Wiki captures from 2012 through 2017. Their recovered bodies omit the poem.
Some are partial dialogue inventories; omission is not proof the poem was absent
from the game. Two requested dates redirect: the March 2008 request returns the
December 2007 capture; the February 2009 request returns March 2009. The public
records preserve both requested and final URLs. We did not count these as new
dated witnesses. The 2008 tibia.org response also looks truncated and contains
no poem; it cannot establish when that website acquired the later comment.

The [s2ward timeline](https://github.com/s2ward/469/blob/4b1c4d3d2b07ed373f4cca44ac1270638614cef5/00-timeline.md)
labels Avar “probably 2008 as of Wydrin.” This is an explicit inference from
another NPC, not a recovered Avar source from 2008. We do not promote it to a
verified game date. The bounded archive survey is not an exhaustive search of
every revision, alternate hostname or forum.

## Variants and copy ancestry

**The website replacement is now directly documented.** The
[15 September 2020, 22:58:04 UTC tibia.org capture](https://web.archive.org/web/20200915225804id_/http://www.tibia.org/)
contains this HTML comment:

```text
29639 46781! 9063376290 3222011 677 80322429 67538 14805394, 6880326 677 62792068657272657261 337011 72683 149630 4378! 453 639 578300 986372 2953639!
```

All 19 other groups and the punctuation agree. Group 11 changes from `63378129`
to `62792068657272657261`, making **127 digits**, still 20 groups. It is therefore
not an exact copy of the preserved game transcript. R34 already established the
replacement's hexadecimal ASCII reading, **“by herrera”**; that operation was
not rerun and is not a translation of the canonical group.

The timeline links a [screenshot attributed to herrera](https://preview.redd.it/ywq8a5fsg1pd1.png?width=1004&format=png&auto=webp&s=bb3471d18f7dad0051600eb7b5bfd6d2ec401005).
We downloaded and inspected it. The account claims it altered the website around
September 2020 and calls the hexadecimal value an easter egg. The screenshot
has a relative “today” timestamp; its original message permalink, absolute date
and account identity were not authenticated. This is contextual support for a
website alteration, not a CipSoft authoring note. The page's `CipSoft GmbH` HTML
metadata cannot authenticate the comment. Neither this screenshot nor its
republication establishes who originally wrote Avar's game dialogue.

**A separate research input changes the grouping.**
[Kimlage's archived source file](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/4d726a8de7af1f2216bd48d9b86165e0c50616b6/archive/old_attempts_2024/source_content.md)
has `29639 467 81 ...`, drops punctuation and uses 21 groups. Its complete digit
stream equals the canonical 115 digits. The extra boundary is after digit 8.
No original-game witness was recovered for this changed boundary. The folder
name `old_attempts_2024` is not a game version date. It is not a valid independent
variant for validating a decoder.

**The current transcript has a traceable import ancestor.** A
[18 April 2023 commit](https://github.com/s2ward/tibia/commit/d4e9be43023f3ab9010fe164b34763682b2e62da)
renames the Avar file to `Avar_Tar_(TibiaSecrets).txt` with zero content changes;
later renames restore the shorter name and relocate the directory. The current
database labels Avar `VERIFIED`, but we did not recover the underlying dated
recording. Treat the import and its descendants as one lineage. The research
README, timeline and Arturo's archived copy also repeat the wiki-linked passage
and commentary; they add no independent semantic evidence.

Kimlage's Q19 script points to the same 2020 website capture. It mentions a
provisional “NARCISSIST” solver label while explicitly recording zero
source-attested meanings. We did not accept that label as a plaintext anchor.

## Original-author evidence and Avar verdict

We revisited the previously captured publisher interviews with Knightmare:
[18 May 2004, archived in 2011](https://web.archive.org/web/20111105153731/http://www.tibianews.net/component/content/article/83-interviews/682-interview-with-cipsoft-knightmare.html)
and [1 September 2005, archived in 2011](https://web.archive.org/web/20110820173042/http://www.tibianews.net/component/content/article/87-old-articles/618-inside-tibia-knightmare-unscripted.html).
They discuss NPC writing, Edron, editing and game mysteries. They do not supply
an Avar encoding instruction or numeric–English equivalence. These are reused
author-interview sources, not newly discovered independent confirmations.

Current Wiki/TibiaQA reads failed; the official-site archive index request timed
out. No authenticated original game script, dated game recording or specific
authoring note was recovered. Full access outcomes and URLs are retained.

**Verdict:** the text and several copying relationships are better established;
the poem's meaning remains unresolved. The website variant and the 21-group
research input cannot be substituted for the preserved target as if they were
authenticated independent game versions. No new clue constrains a predictive
rule, so there is no candidate reading, held-out translation test or cipher
control score to report. This does not rule out a translation, handwritten
origin, mathematical origin or another process.

## Hellgate: precise access and specification gap

The requested [Tales of Tibia article](https://talesoftibia.com/blog/2026-12-12-the-469-calculator-proof/)
returned **HTTP 403**, with `error code: 1010`. We did not read its body.
Wayback's availability API returned no snapshot for the exact URL or its `www`
version; a wildcard CDX query timed out. This does not prove no archived copy
exists. The public `s2ward/talesoftibia.com` default branch ends at a January
2024 commit and its recursive tree contains no matching article. Relevant
public GitHub repository/file searches did not recover a copy. We requested the
article's two sections and linked proof inputs from the user; none had arrived
when this report was completed.

Consequently, we cannot say whether the article itself specifies enough detail.
We can say exactly what this audit lacks for **both** claimed cases:

1. An unambiguous target string and article-to-corpus ID mapping.
2. Literal source passages, source versions and the offsets selecting them.
3. Explicit cut coordinates and the ordered sequence of moves.
4. Copy ancestry excluding the target and its copies from the inputs.
5. Source and target dates, if a historical direction is claimed.

“Book #5” alone is insufficient. These are three **different existing numbering
conventions**, not three guessed article targets:

| Convention | Frozen local ID | First ten digits | Length |
| --- | ---: | --- | ---: |
| Local zero-based ID 5 | 5 | `2758576519` | 273 |
| Fifth entry in the frozen corpus | 4 | `9457655996` | 140 |
| Library number 5 in the existing shelf listing | 16 | `3834350812` | 174 |

Their complete strings and SHA-256 digests are in the machine-readable results.
The quoted title “469” cannot resolve the identity without the article's text.
We did not equate a title with a digit prefix or choose the convenient numbering.

The existing [s2ward Kharos reference](https://github.com/s2ward/469/blob/4b1c4d3d2b07ed373f4cca44ac1270638614cef5/README.md#kharos-library)
is this **137-digit** text:

```text
51595646114145190584521765219727830464879636612527578967212778894388727857261185764217614588952196180031651288899751121615127215196805970
```

It is not a complete-string match to any of the frozen 70 texts. This is an
external-location reference, not an article-resolved target or a 71st Hellgate
training item. No cuts were inferred from it. We did not substitute the earlier
63-digit calculator example for either requested case.

**Verdict:** zero article rearrangements assessed, zero verified, zero refuted.
No historical copying direction established. Once a witness is supplied, it must
consume every declared source position exactly once and reproduce the target
digit for digit, without circular dependencies. A valid witness would establish
construction compatibility; it would not establish whether the ordering carries
meaning. The 84% coverage claim remains unverified and was not recalculated.

## Reproduction and separation of conclusions

[Protocol](priority_audit_20261213_protocol.md),
[frozen input references](../data/priority_audit_20261213/inputs.json),
[source excerpts and access metadata](../data/priority_audit_20261213/source_excerpts.json),
[provenance assessments](../data/priority_audit_20261213/provenance_judgments.json),
[results](../results/priority_audit_20261213.json),
[checks](../results/priority_audit_20261213_checks.json).

From the repository root, Python 3 standard library only:

```bash
python3 scripts/audit_priority_sources_20261213.py
python3 -m unittest discover -s tests -p 'test_priority_sources_20261213.py' -v
python3 scripts/replay_priority_sources_20261213.py
```

With the ignored raw captures available, optional evidence verification is:

```bash
python3 scripts/audit_priority_sources_20261213.py --verify-private --output /tmp/priority-audit-private.json
```

The six new tests cover preservation of punctuation and `4378`, a spurious
boundary, the changed website group, HTML-comment versus rendered dialogue,
archive redirects and the distinction between missing evidence and a failed
construction. All 46 new capture hashes pass private verification. Public replay
uses minimal attributed excerpts rather than requiring full website bodies.
Hashes establish file consistency, not authorship. Source text remains attributed
to its publishers and, for game dialogue, CipSoft; wiki excerpts retain their
source links and applicable wiki licensing.

The established calculator digit-source finding is unchanged. The previous
assembly rule still failed its predictive and planted-message gates. This audit
adds dated Avar representations and dependency information; it adds no new
assembly validation or semantic result. **Neither Avar nor Hellgate has been
shown to lack a translation.**
