# Cycle v6 protocol — 20 December 2026

Base `00e190a`. [Plan](mission_plan_v6.md). Retrospective throughout.
Freeze this design before the development pilot and freeze code, pilot,
minimum effect and family requirement before the fresh controls. Do not
compute reserved-pair outcomes unless all gates pass. The interval catalogue
is a separate descriptive task and will be built last.

## Step 0. Is there a distinct prediction?

| Prior work | Actual observable |
| --- | --- |
| [R2](round2.md) | Divergences and code agreement in shared symbolic contexts |
| [R11](round11.md) | Costs of referenced cuts for Kharos, with histogram-preserving shuffles |
| [R12](round12.md) | Whether equal digit inventories can preserve imported codes |
| [R29](round29.md) | Compression, mixture classification, held-out snippets and copy connectivity |
| [R50](round50.md) | Token distributions and conditional ordering, including copied English |
| [Assembly](hellgate_assembly_v1.md) and [order review](hellgate_fragment_order_20261214.md) | Masked digits and a proposed fixed-inventory ranking, respectively. The latter stopped before scoring. |
| [Preprint](../data/calculator_source_20261212/reference/paper_extracted.txt) sections 5.6 and 6 | Reports 25 edits and zero substitutions in 2,592 alignments, bookcase continuity and seven incompletely specified order tests. |

This test predicts the exact contents of a length-changing edit from a
different book and compares its rate to equal-length insertions. A permutation
of a fixed inventory cannot create this event. None of the documented counts
reports how often a new block equals its immediate neighbour under these
controls. This establishes a concrete difference in prediction. It does not
establish priority over unpublished work.

## Step 1. One copy more

Use the pinned assembly files, verify their digests, and retain their split.
No imported labels or utterances. Each anchor has six digits, so the pair has
the same number of digits as the historical 12-digit reuse check. Test only
width nine, the shorter of Y and Z in [ID 55](serpentine_20261220.md).
The question concerns an exact local repeat. It does not require the whole
book to follow the example.

* Traverse families, directed pairs by numeric ID and then reference start.
  Enumerate every reference `L B R` of widths 6, 9, 6. Require L and R each
  exactly once including overlaps in both texts, in order without overlap.
  Locate the target by these anchors alone. No use of target interior, gap
  length or surrounding narrative to choose the reference or its boundaries.
* Exclude a reference if its complete B occurs in discovery IDs 16, 49, 55
  or, for reserved evaluation, any development text. This conservative veto
  also removes sites where a copied double could expose the answer. Apply
  the veto to every rotation of the same block. A synthetic unit test before
  the pilot showed an exposed B could re-enter through a shifted alignment.
  Remove
  cross-family reference blocks shared between candidate families. Keep the
  first occurrence of each B up to cyclic rotation in each family, since a
  single tandem repeat can produce shifted alignments. Log excluded intervals.
  No movement of books between families.
* The score is the mean across usable families of the fraction of retained
  sites with target interior exactly `BB`. Report single, other multiplicity,
  mismatched, excluded and empty families. At least two families with an exact
  event are necessary for a positive. Report family scores and leave-one-out
  sensitivity. No claim of historical direction.

### Calibration and qualification

Use only the seven multi-book development families as copy templates. Start
from a 21-digit passage shared intact with unique anchors. Inject nine digits
after B at one such site per family. For a positive paste B, for a local
negative paste a uniform contiguous nine-digit slice from the reference,
and for a distant negative draw a slice from another development family.
Allow accidental equalities. Preserve all other observed digits and copies.
Apply the same discovery veto to templates. The synthetic cases reuse
development structures. Hold out insertion sites by splitting the sorted
physical target positions into even (pilot) and odd (qualification) ranks,
choosing a single reference per position. The detector never sees the plant
location. Choose two large and two small families where possible to approximate
the reserved sizes 13, 6, 2, 2. For three use one large and two small, for
two use one of each. Draw without replacement per trial. Report mismatches.

For each size 2 through 4 run 30 pilot sets. Set a minimum excess of half
the reciprocal of the median number of eligible sites per pilot family,
representing one extra event in roughly half the families. Select the smallest
size with at least 24/30 positives meeting the two-family and effect floors
against both paired pilot negatives. If none qualifies, freeze four for a
last independent sensitivity measurement. Do not open the books after a
failed pilot. Use 30 fresh matched triples at the frozen size. Require at
least 24 detections and at most three false alarms per set of 30 negatives.
Report Wilson 95% intervals as simulation uncertainty conditional on templates.

### Conditional comparisons

After eligibility is locked, only interiors of length 18 can change an exact
double count. Condition on this geometry for randomization, including all
18-digit mismatches. Keep the first nine digits and resample the last nine
as a local or distant paste as above. Work on whole books, preserve all book
lengths and edits outside these sites, and repeat the full selection.
For overlapping replacement sites in one target use the earliest and skip
intersections, regardless of digit values. Do not use the true planted sites.
Require 99 different modified corpora per baseline within 2,000 attempts,
retaining the same usable families. An unchanged corpus is ineligible.
Compare to each null mean and use `(1 + count(null >= observed))/100` with
one-sided threshold 0.05 per baseline. Use identical gates in controls and
books. Record unassessable controls separately. Require 24 assessable trials
per negative baseline as well. Lack of valid resamples, failed sensitivity
or inadequate family count stops inference. If qualified use all eligible
reserved families once. No changes after qualification.

## Step 2. Can a terminal match identify a cut?

Index all maximal pairwise exact matches of length at least 12. Include every
tied position, book ends, and possible joins where another book spans the join
by at least six digits on each side. For every terminal 12 digits preserve
all witnesses and up to six subsequent digits. A cut flag requires at least
one six-digit continuation and agreement of all available following digits
with that continuation. Shorter follow-ups can contradict it. An exact
co-ending alone supplies no following digits. Retain `43485` examples only
as prior discovery. No parent assignment from length or book number.

Qualify on 30 pairs of synthetic families using development lengths and
copied passages. Each positive has a shared 24-digit suffix copied from
inside a longer passage. For ten negatives an intact ending has a coincident
short (six-digit) match, for ten the shared passage ends in both texts, and
for ten an intact text was the source of the same 24-digit suffix and new
material was appended in its descendant. The last stratum deliberately
reverses the history with identical final observations. Do not claim historical
cuts unless at least 24/30 positives and at most 3/30 negatives are flagged.
On failure release only descriptive intervals and the control audit.

## Steps 3 to 5

Use at most three new public sources for Tower evidence and three new public
paths for production evidence, excluding known transcript copies. Log retrieval
limits and sources. Freeze a game-state prediction or a reading before testing
only if a specific restriction emerges. Otherwise stop with per-source
verdicts under [v6](mission_plan_v6.md). No communication or publication.
