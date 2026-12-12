# Audit of the tentative Reddit circle proposal — 9 December 2026

**The submitted examples do not establish a translation.** Their numerical
reductions largely reproduce digital roots. The proposed words require extra
letter choices and permutations, and `486486 → KILL` is incompatible with the
displayed pair table even after arbitrary cutting and reordering.

The contributor described this as unfinished experimentation, not a proven
solution. This audit evaluates the supplied examples without attributing a
stronger claim or intent. It does not exclude every circle, square or modular
cipher. No R51 cipher round was opened.

## Source and exact scope

The user pasted a Reddit response and an annotated image. No permalink, author
identity, authenticated game version or complete magic-square operation was
provided. The source claims, caveats and bounded procedure are in
[claim.json](../data/reddit_circle_20261209/claim.json). The image was viewed in
the conversation; no local image bytes or measured geometric key are claimed.

The four numerical inputs agree with the existing source inventory. The first
Wrinkled utterance occurs once in book 30; the second occurs in six books.
These copies are not independent evidence for the proposed meanings.
`486486` is an NPC self-name in the preserved transcript, not an authenticated
English gloss. The nine-digit shout is recorded for Elder Bonelord and Evil Eye.
No new in-game or source-author authentication was performed.

The operational reconstruction uses the displayed pairs:

| Value | Choices | Value | Choices | Value | Choices |
| --- | --- | --- | --- | --- | --- |
| 1 | B/C | 4 | H/I | 7 | O/P |
| 2 | D/E | 5 | K/L | 8 | Q/R |
| 3 | F/G | 6 | M/N | 9 | S/T |

`F/G` for 3 appears in the image but is absent from the pasted first letter row.
The role of zero is unspecified. Complete repeated decimal digit sums give
values 1–9 for positive groups and 0 for zero-only groups: this is arithmetic
modulo **9**, not a specified traversal of a 12-position circle. The missing
square, ordering and key operations have not been invented for this audit.

## What the displayed transformations actually support

| Proposed reading | Audited values | Finding |
| --- | --- | --- |
| CHING | `4 4 6 1 0 3` | Requires a rule for zero and a permutation of the remaining five letters. With zero omitted only for diagnosis, the same pairs also accommodate FINCH and ICING. |
| PROBLEM | Original cuts reduce to `7 2 5 4 4 1 7 6` | The final displayed row merges the adjacent `4,4` into `8`. After explicitly replacing the cuts `76 / 4` by `764`, `7 2 5 8 1 7 6` still needs a permutation. BLOOMER also fits these pair choices after permutation. |
| KILL | `4 5 4 5` | Impossible under this table, even as an anagram and even after changing every cut. HILL is merely a different allowable anagram, not an identified name translation. |
| NORTH / THORN | `6 8 7 9 4` | Choosing the required letters in the printed order gives NROTH. NORTH swaps positions 2/3; THORN needs another permutation. HORNS, SHORN, IRONS, NITRO, PRINT and PRISM also fit the same pair options after permutation. |

There is a minor arithmetic/transcription issue: the digit sum of `1180` is
**10**, not 100. Both reduce to 1, so this does not change the final root and
is not the principal objection.

The criterion for merging values was not supplied. A merge in the second
example and retained adjacent fours in the first are facts to explain; they do
not refute every possible state-dependent merging rule. Likewise, transposition
is a legitimate possible cipher component, but a permutation selected after
choosing a word is not an independent derivation of that word.

## Exact obstruction for KILL

For every decimal block `b`, its digital root satisfies `root(b) ≡ b (mod 9)`.
Cutting a digit string into blocks and adding the roots therefore preserves
the sum of all input digits modulo 9. Reordering the blocks/letters preserves
that sum too. Ignoring a zero-only block cannot change it.

```text
486486: 4 + 8 + 6 + 4 + 8 + 6 = 36 ≡ 0 (mod 9)
KILL:   5 + 4 + 5 + 5         = 19 ≡ 1 (mod 9)
```

Thus `KILL` cannot follow from these operations and this pair table. This is
an exact invariant, independent of a dictionary or English score. The test
suite accepts synthetic `5455 → KILL` under independent per-occurrence choices,
so it does not simply prohibit the word. A changed mapping or additional
operation would define a different model that must be specified separately.

## Choice and ordering ambiguity

Even the generously reconstructed displayed cuts allow 1,920 possible strings
for the first utterance, 322,560 for the second, 96 for the name and 3,840 for
the Elder shout when independent pair choices and arbitrary permutations are
allowed. These counts precede any dictionary selection.

The fixed cuts admit **21 CMU spellings** for the Elder shout after permutation,
including the examples above. CMU includes names and abbreviations; this is not
a count of 21 equally plausible English translations.

CHING needs both H and I from value 4; PROBLEM needs both P and O from value 7.
A single global value-to-letter choice therefore does not produce those words.
A position/context rule could in principle choose between the letters, but
none was supplied. This observation does not reject polyalphabetic mechanisms.

There is also **no common fixed permutation of five positions** that produces
CHING and either NORTH or THORN from their displayed values, even allowing
independent pair choices and omitting the first example's zero. Exhaustive
permutation checks establish this narrow result; message-dependent keys remain
unspecified, not universally excluded.

## Complete finite cut census and controls

All positive-length cuts at the declared group counts were enumerated: 2,002
for the first input (six groups, exactly one zero-only group removed for this
permissive diagnostic), 27,132 for the second (seven), 10 for the name (four)
and 70 for the Elder shout (five). The first input's six-group/zero treatment is
one declared family, not a search over every possible interpretation of zero.

None of the proposed target words appears **in order** under these tested cut
families. CHING, PROBLEM, NORTH and THORN enter the permissive anagram census;
KILL does not. The concession of arbitrary anagrams is explicitly separate
from the literal audit, rather than silently applied as a decoding rule.

For each input, 99 digit shuffles and 99 IID samples from its empirical digit
distribution received the **same complete cut and dictionary search**. The
fixed dictionary contains 11,784 eligible A–Z forms of lengths 4/5/7 using the
displayed alphabet. These controls account for this declared search, not every
unknown upstream choice by the contributor. The example words were already
exposed; no inferential p-value or blind semantic test is claimed.

| Input | Real ordered / permuted CMU matches across all tested cuts | Shuffled controls with any permuted word | IID controls with any permuted word |
| --- | ---: | ---: | ---: |
| First Wrinkled utterance | 4 / 193 | 99/99 | 89/99 |
| Second Wrinkled utterance | 6 / 561 | 99/99 | 99/99 |
| Name 486486 | 0 / 12 | 99/99 | 98/99 |
| Elder shout | 0 / 95 | 99/99 | 99/99 |

Finding a dictionary item under this freedom is therefore not a useful
translation criterion. The full 792-control census is preserved; alternative
spellings are diagnostic examples, not new proposed Tibia translations.

## What would make this testable as a translator?

Request one deterministic procedure covering: cuts, reduction/merging, zero,
letter selection, and the exact circle/square permutation and key. Record any
key derivation independently of the desired words. Apply it unchanged to
additional messages and appropriate controls before attributing English meaning.
The magic square's entries, orientation and operation are still missing.

No Reddit reply or other external message was sent. The useful outcome of this
intake is an explicit list of constraints and exact failures, not a new free
search for a key that would force the supplied words.

## Reproduction

```sh
python3 scripts/audit_reddit_circle.py
python3 -m unittest discover -s tests -p 'test_reddit_circle.py' -v
```

[Results](../results/reddit_circle_20261209.json),
[frozen inputs](../data/reddit_circle_20261209/input_manifest.json),
[minimal-copy replay](../results/reddit_circle_20261209_checks.json),
[full-suite log](../results/reddit_circle_20261209_tests.log).
The complete census was recomputed in a fresh public-only copy on the same
runtime, without network or private data. This is internal reproduction, not
external semantic validation. The full suite passed 440 tests, including seven
new tests. Earlier scientific rounds and their protocols remain unchanged.
