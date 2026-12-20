# 469 cycle v6 — what a copied passage can establish

**Closed as inconclusive on 20 December 2026.** We cannot identify a reliable
reading or document production without text for any priority passage. The two
structural methods failed for different reasons. One missed most planted
duplications. The other confused a cut with an addition to a copy. Neither
failure is a negative finding about the existence of a message.

[Plan](mission_plan_v6.md) at `00e190a` · [Protocol](cycle_v6_protocol.md)
initially committed at `89efaaf` · [Freeze](../data/cycle_v6/freeze.json)
at `26465fc` before fresh controls. A synthetic unit test before calibration
showed that a shifted block could slip past an exact-string exclusion. We
extended the exclusion to all nine rotations and recorded the clarification
before running the pilot. No adjustments followed qualification.

## 0–1. Could a rule predict a second adjacent copy?

The [prior-work comparison](cycle_v6_protocol.md) separates a change of
multiplicity from the published edit count and order studies. The details of
seven old order tests remain unavailable. The discovery examples in books 55,
16 and 49 inspired the question and were excluded from measurement. The test
asked whether `L B R` predicts `L B B R` in a related book, using six-digit
anchors and a nine-digit B. The reference order has no historical meaning.

Only F21, F22, F24 and F25 have multiple books among the eight reserved
families. Using development templates, the [pilot](../data/cycle_v6/pilot.json)
passed its two-family and minimum-effect requirements in **2, 5 and 2 of 30**
trials at sizes two, three and four respectively. None met 24/30. We therefore
ran only the planned independent sensitivity check at size four. The minimum
excess was 0.5 / 58.5, or 0.855 percentage points in the mean family rate.

| Fresh synthetic sets | Decidable | Detected | Missed | Indeterminate |
| --- | ---: | ---: | ---: | ---: |
| Exact second copy planted in each family | 21 | 6 | 15 | 9 |
| Nine digits pasted from the reference | 18 | 0 | 18 | 12 |
| Nine digits pasted from a different family | 21 | 0 | 21 | 9 |

The positive detection rate was **6/30**, Wilson 95% interval 9.5–37.3%.
Among decidable positives it was 6/21 (13.8–50.0%). Each decision required
99 distinct modified corpora per baseline, reselecting the sites each time.
Five positive sets had no eligible resampling site. Four more allowed too
few distinct local pastes within budget. Neither negative arm reached 24
decidable sets. Zero alarms among those evaluated is insufficient assurance.

The simulations reuse seven development templates, with different physical
insertion positions for pilot and qualification. Sizes 9, 11, 2, 2 approximate
the reserved 13, 6, 2, 2 in number of books. The pilot and qualification can
share underlying passages. Intervals describe conditional simulation variation.
The procedure detects a set-level excess and does not reconstruct the entire
history of a book.

**A success and a failure.** In synthetic trial 16, family F14 retained
`127788943` twice in modified book 67 at `[79,97)`. The trial scored 2.336%
against two null means of zero, with `p = 0.01` each. In trial 1, all four
planted families scored zero, with `p = 1` each. For F08 the canonical
choice retained a reverse comparison with an empty interior instead of the
plant `725108165`. Neither example is an observation of a real duplication.

A [post-test trace](../results/cycle_v6/checks.json) explains the loss. Of
120 planted positions, 25 survived directly. The first-occurrence rule chose
another alignment of the same block or a rotation in 84 cases. Only one of
those recovered the double at a shifted position. Another 11 were vetoed for
cross-family reuse. This is a limitation of the selector. We did not change
it or score reserved pairs. The hypothesis remains unassessed on Hellgate.
[Full controls and truth records](../results/cycle_v6/duplication.json).

## 2. Which book was cut?

The continuation rule detected 30/30 planted cuts and incorrectly flagged
**19/30 intact endings**, over the limit of three. It made no errors in ten
short-match controls. Nine of ten co-ending controls retained another internal
occurrence, which the rule mistook for evidence of truncation. All ten examples
in which a copy was extended also triggered the rule.

Trial 20 gives an exact counterexample. In the synthetic pair of lengths 129
and 137, the first text ends in `604215857744`. In the second, a shared run
of 24 digits includes that suffix at offset 36 and continues with `545190`.
One history copies a passage and stops early. Another starts with the intact
suffix and appends material to the copy. The final strings are identical in
both histories. A rule given only these strings must give the same answer
in both cases. This rules out **unique direction from continuation alone**
under these operations. It does not imply equal historical probabilities.
[Control records](../results/cycle_v6/continuation_controls.json).

The [descriptive catalogue](../results/cycle_v6/intervals.json.gz) contains
1,898 maximal exact matching intervals of at least 12 digits, 262 potential
joins spanning at least six digits on either side in a third book, and all 70
lists of terminal witnesses. These are occurrences, including overlaps and
ties. They are neither independent events nor confirmed parent–child links.
The checker independently enumerated every interval, endpoint list and join.
No cut labels or word boundaries were assigned to the books.

## 3. Serpentine Tower

The existing [library listing, revision 406768](https://www.tibiawiki.com.br/index.php?title=Bibliotecas_de_Ankrahmun_City&oldid=406768)
was last edited on 2 November 2023. We checked its eight IDs against the
[previously captured papers](../data/serpentine_20261220/evidence.json).

| Location in that listing | Reports |
| --- | --- |
| Library shelves 01, 03, 05 | 35-22 D and 74-08 G on 01, 56-09 A on 03, 33-16 H on 05 |
| Library shelves 06 and 07 | 77-04 D on 06, 88-04 F on 07 |
| Lower room, table and drawer | 44-33 C on the table, 02-56 A in the drawer |

[Meadek, 13 May 2023](https://tibiasecrets.com/article141) describes six
papers in the library including 88-04 F, Divination on the table and Cat-eye
in a drawer below. This agrees at room and furniture level. The article
does not independently establish all shelf numbers, and the accounts may
share sources. The [2011 feature](https://web.archive.org/web/20110314184335id_/http://www.tibia.com:80/news/?subtopic=latestnews&id=1612)
quotes players on 88-04 F and 469. It does not document an interaction.

Three new paths were checked. The old [TibiaMysteries link](https://www.tibiamysteries.com/quests/serpentine-tower-arguably-the-most-famous-tibian-mystery/)
returned 404. [TibiaQA 25628](https://www.tibiaqa.com/25628/someone-tried-continue-exploring-more-about-serpentine-tower-how-come)
was closed as a duplicate of [8219](https://www.tibiaqa.com/8219/serpentine-tower-thoughts).
The latter includes switch speculation and older references. The two pages
are a single discussion lineage. No specific numeric input, controlled state
and reproducible response emerged. No additional subset search or gameplay
test ran. The previously known sum does not establish a quest trigger.

## 4. What the designers actually said

* **Chayenne, 20 March 2006.** The [TibiaNews interview archived 8 April](https://web.archive.org/web/20060408185538id_/http://tibianews.net/article.asp?Id=385)
  predates the 2009 numeric reply. Asked about taking the Sword of Fury,
  Chayenne jokes “if I remember correctly it had something to do with 469...
  *scratches head* ... code...” before mentioning switches and fish. She
  describes liking Hellgate in a separate answer. This documents an earlier
  reference to 469. It provides no gloss, writing procedure or specific
  connection between either set of books and the sword.
* **Lionet, [19 December 2022](https://tibiasecrets.com/article137).** Asked
  what he would say to a Bonelord in real life, he replies “No sweat, I’d
  simply say „1/0”.” His comments on fictional languages describe diverse
  purposes. The hypothetical answer cannot assign a meaning to a passage.
* **Eudocia, [10 March 2024](https://tibiasecrets.com/article152).** Her
  account dates her design work at CipSoft from summer 2014. General remarks
  on unsolved mysteries provide no production evidence for the priority texts.

[Source log](../data/cycle_v6/evidence.json) includes URLs, dates, extraction
anchors, HTTP outcomes and digests. Two index searches returned HTTP 202
without usable results. Previously collected indexes supplied the leads.
No new evidence constrained a reading or justified a prediction. We did not
fit the NPC material, propose words or start R51.

## 5. Decision by source

| Target | Verdict and smallest useful new evidence |
| --- | --- |
| Hellgate | Numerical source supported. Ordering, meaning and authorial purpose unresolved. A dated draft showing how a passage was assembled could establish direction or origin. For the Reddit readings, an indexed source and explicit cuts for Books 7 and 11 would permit a consistency check. |
| Avar Tar | Unresolved. Preserve the [20 groups and literal 4378](priority_audit_20261213.md). A versioned number–meaning pair or a controlled response change could constrain a prediction. |
| Knightmare | Unresolved. An independent exact restriction on the 24-digit message is needed to discriminate between readings. |
| Chayenne | The 2006 allusion predates the 2009 response. Neither explains the two shared passages. An annotated original reply or a meaning independent of the book copies would change the assessment. |
| Tower | Unverified as a quest action. A recording showing a specific numeric input and matched alternative in the same state could justify testing that action. |

Stop here. The strongest exclusion concerns inference of copy direction.
It does not establish that the texts lack meaning. No live contacts, push,
old experiment reruns or follow-on search.

## Replay

Run from the repository root with Python 3.12, standard library only.

```sh
python3 -m unittest discover -s tests -p test_cycle_v6.py
python3 scripts/cycle_v6.py
python3 scripts/check_cycle_v6.py
```

The main replay verifies the input seal and compares the pilot and all
outputs byte for byte after decompression. It also reproduced in a minimal
14-file copy. The second script verifies interval completeness and accounting,
then traces the frozen selector on the planted examples. The source log and
prior metadata suffice for its offline checks. If the original ignored HTTP
captures are present, `python3 scripts/check_cycle_v6.py --captures` additionally
checks the page digests, excerpt order and shelf associations. The source
assessment itself requires reading the linked records.
