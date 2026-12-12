# Calculator-source finding: independent audit and mission update

**The central numerical finding reproduces.** The chain
`1 → tan → sin → dms → ln`, in degrees, generates four values whose rounded forms
with 33 significant digits cover **7,311 / 11,263 corpus digits (64.9117%)** with
exact pieces of at least four digits. This is strong evidence for the source
material of the books. It supplies neither English plaintext nor a proof that
the selection and assembly of that material carries no message.

Credit for the source-chain finding belongs to the external contributors, not
this project. We reproduced and examined their core result after the user
provided screenshots on 12 December 2026. This is a bounded source audit, not an
automatically opened R51 cipher round.

## Sources and scope

The user's seven screenshots show the posts by `u/001745506493` and `u/gmarthos`,
plus comments by `Dupletor` and `s2w`. Some lines are obscured by the mobile
interface. They are not a complete comment archive.

[Marthos and Claude, preprint v1.0](https://doi.org/10.5281/zenodo.25071596), its
complete nine-page paper, verification kit and provenance archive were downloaded
from Zenodo and checked against its MD5 checksums. The record is labelled a
preprint, not peer-reviewed work. [Attribution and hashes](../data/calculator_source_20261212/SOURCE.json),
[paper text](../data/calculator_source_20261212/reference/paper_extracted.txt),
[original script](../data/calculator_source_20261212/reference/verify_469.py),
[author chronology](../data/calculator_source_20261212/reference/PROVENANCE.md).
The paper/kit text is CC BY 4.0; the script is MIT. Exact source text, including
Portuguese provenance excerpts, is preserved.

The earlier [access failure](reddit_posts_20261212.md) remains an accurate record
of that attempt. These newly supplied images and the successful Zenodo retrieval
resolve the main-content gap; they do not authenticate every comment.

## Did our study influence these posts?

**Possible in principle, but not established by the available evidence.**
Our published R50 work predates the external publication. Temporal order alone
does not show that its authors read it or derived their method from it.

The paper and visible screenshots do not cite `felipekelemen`,
`469-tibia-investigation` or our R50. The paper cites s2ward and kimlage, among
other prior research. It explicitly says its starting point was Blan Regi's
forum post of 6 December, thread 5004019, claiming an unidentified numeric source.
It says Claude proposed a search against the full OEIS. These are author reports,
not a reconstruction of their private reading history.

| Event | Evidence and limitation |
| --- | --- |
| Our R50 publication, 7 December | Commit `35f1f69` and this project's publication record; it did not identify the calculator chain. |
| Their derivation, 8 December | Author-maintained logs/file times, with excerpts deposited later; no independent timestamp, as the authors acknowledge. |
| First Reddit chain disclosure, 10 December at 14:07 UTC | Identified by the paper/provenance as `u/001745506493`; direct Reddit timestamp metadata was not independently retrieved here. |
| Zenodo record, 10 December at 21:37:24 UTC | Creation timestamp retrieved directly from the public Zenodo API. |

We have no verified URL/time for the user's own original Reddit post in this
intake and no citation trail from it to this discovery. Do not infer copying,
plagiarism, independence or causal credit from timing or shared use of AI.
Finding the mathematical source was a gap in our investigated models, and this
external result fills an important part of it. Similar standards of controls
are not distinctive evidence of borrowing.

## Executed reproduction

The 70 source texts match our frozen corpus **as complete string multisets**.
Different local book IDs do not affect the comparison. The reviewed author script
ran with 10,000 digit derangements and 2,000 random-source sets. Its entire output
matches the supplied expected output after newline normalization.

Our separate standard-library implementation computes pi using Gauss–Legendre
iteration instead of the kit's Machin formula, uses separate trigonometric
recurrences, and counts coverage with indexed position bitsets. Calculations at
260 and 300 digits agree through the requested 200-digit profiles. Full-precision
intermediates are used; only source display strings are rounded.

For this small angle, `dms(B) = 0.36 B`. The digits cannot uniquely distinguish
that key from multiplication by 0.36. The key chain is a compact explanation,
not a uniquely identified historical sequence of keystrokes.

| Minimum exact piece | Covered digits | Coverage | Author derangement maximum, 10,000 trials | Our unrestricted-permutation maximum, 999 trials |
| --- | ---: | ---: | ---: | ---: |
| 4 | 7,311 | 64.91% | 20.13% | 15.17% |
| 6 | 4,025 | 35.74% | 5.14% | 3.81% |
| 8 | 1,958 | 17.38% | 2.32% | 0.44% |

No trial reaches the real coverage in these comparisons. Our permutations allow
fixed points, unlike the authors' derangements. Both preserve the books' exact
reuse structure and equality patterns; neither preserves the frequency assigned
to each named digit. These are conditional checks for the supplied sources, not
a reproduced significance level for the original adaptive search through
functions, seeds, versions and OEIS sequences.

The longest runs are 15, 12, 9 and 19 digits for tan, sin, dms and ln. For dms,
two longest pieces tie: `967340579` and `401525517`. The ln piece is
`3646724353452756019`. These are numerical matches, not English readings.

The complete 63-digit book beginning `0174648349` reconstructs with the published
cuts. Its six tan pieces use all 34 source positions once; the sin pieces use
positions 1–18 once. The decomposition also has two explicit stray digits,
`5` and `1`. This verifies a construction, not the unique historical editing
path. We did not reproduce the separate minimal-nine-block uniqueness claim for
the merged 69-digit text.

## Rounding provides a useful restriction

All the kit's suffix counts reproduce, including:

| Sequence | Occurrences | Interpretation within the proposed source |
| --- | ---: | --- |
| `2197278` | 33 | Tan's ending at 33 significant digits |
| `88952197278` | 4 | Longer run reaching that ending |
| `847709` | 13 | Ln rounded at 33 significant digits |
| `8477089` | 0 | Corresponding unrounded continuation |
| `219728`, `84771` | 0 each | Alternative endings at 32 digits |

Counts include copies, not independent attestations. The C ending is not attested;
B's precision is less firmly constrained. The evidence favours a finite rounded
display over unlimited decimal expansions. It does not alone uniquely identify
Windows 98. We did not run an emulator or authenticate a historical binary.
The paper acknowledges these limits. The screenshot comment reporting Windows
2000/ME comparisons is an additional report, not our independently verified test.

## The 97% comment needs a matched baseline

We did not access or replay Dupletor's spreadsheet. Under our declared
union-coverage diagnostic, 200 significant digits per value give **97.14% coverage
with pieces of at least three digits**. This resembles the comment numerically;
it does not establish that its algorithm or figures were reproduced.

| Source length / minimum piece | Real coverage | Mean of 999 equally long IID-uniform source sets |
| --- | ---: | ---: |
| 33 significant digits / 3 | 81.75% | 29.57% |
| 200 significant digits / 3 | 97.14% | 88.80% |
| 200 significant digits / 2 | 100.00% | 99.9996% |

The 97.14% still exceeds all our 999 controls, but the percentage alone overstates
the additional information. With two-digit pieces, 976/999 random-source sets
also reach 100%, as does every unrestricted relabelling. Longer sources add
opportunities for accidental short matches. They also change rounded endings,
so these profiles are not strictly nested. Seek longer identifiable pieces and
historical display constraints, not 100% coverage through ever more digits.

## Conclusions and limitations

- **Supported:** the four values have a strong, reproducible relationship to the
  books; their rounded prefixes explain substantial material without the
  imported 99-code table. This goes beyond merely observing repetitions.
- **Unresolved:** a unique original program/version, the historical authoring
  acts, and absence of any message. Fragment identities, starting positions,
  lengths and order could carry information. "Only order remains" is too narrow
  unless it includes those other choices.
- **Not reproduced here:** 780 million candidate searches, 128,027 cipher
  readings, roughly 90 riddles, the foreign-material estimate, seven order-test
  power calculations, wiki chronology and global multiple-search probability
  bounds. Most corresponding programs are absent from the kit. The paper itself
  distinguishes figures not re-run by its main session. Reported failures do not
  exclude every possible encoding.
- **No blanket transfer:** poor fit to these four values does not prove NPC
  utterances use a different system or lack text. Chayenne shares book fragments;
  priority sources retain separate provenance and ambiguity constraints.
- **Lore supports interpretation, not proof:** "great calculator", "1" and
  mathemagic fit retrospectively; they do not independently validate a key or
  English translation. Exact copies also do not uniquely identify the copying tool.

## Revised next step within the mission

The goal remains a high-confidence local translation or a precise bounded
conclusion. This finding supplies the new external restriction required by plan
v5. More free digit-to-letter models are no longer the priority.

1. Build a **source-fragment map** on raw books: every compatible source,
   position and length, with ambiguities and residuals. Preserve the observed
   33-digit endpoints. Do not select boundaries because they spell a word.
2. Use that map for **one bounded assembly test**: compare fragment identities,
   coordinates, lengths and order with known numerical cut-ups and planted
   messages of comparable size/copying. Qualify recovery before using an English
   score. Include the identified constants in controls for any interpretation
   of R50's residual structure.
3. Keep Avar, Knightmare and creature utterances as separate targets. Transfer
   only a fully specified rule, accounting for Chayenne's copies. A fifth number,
   Hellgate matrix or 3478 key needs a discriminating prediction beyond matching
   a short fragment.

If the assembly test cannot distinguish controls, close it as inconclusive.
If it rejects a mechanism, report that scope. Neither proves no message exists.
An authenticated authoring record could settle origin for a particular source;
no external contact has been made.

## Artifacts and checks

[Protocol](../data/calculator_source_20261212/protocol.json),
[independent results](../results/calculator_source_20261212/independent.json),
[author replay](../results/calculator_source_20261212/author_replay_check.json),
[minimal-copy replay](../results/calculator_source_20261212/replay_checks.json),
[full-suite log](../results/calculator_source_20261212/tests.log).
The protocol was fixed after reading the claims and expected outputs; this is
not blind discovery or public preregistration. The complete new audit replayed
in a minimal public-only temporary copy without network or private files.
**444 project tests passed**, including four new tests.

```sh
python3 scripts/audit_calculator_source.py
python3 data/calculator_source_20261212/reference/verify_469.py
python3 -m unittest discover -s tests -p 'test_calculator_source.py' -v
```

Historical R1–R50 artifacts remain unchanged. New evidence changes priorities
without retroactively turning an old failed diagnostic into a success.
