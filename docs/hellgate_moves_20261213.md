# Exact Hellgate rearrangements: bounded audit

13 December 2026, resumed from `f10b325` on `assembly-heldout-20261212`.
**One documented rearrangement verifies; no published recipe was refuted;
two December-article claims remain unassessed.**

## Verified: the documented B43 → B42 positive control

[s2ward's 2022 example, pinned lines 28–42](https://github.com/s2ward/469/blob/1446f046cea4453d1d10350620c772ab5e6df55e/05-rearrange.txt#L28-L42)
supplies both complete texts and their partitions. All match the `fc76070`
corpus exactly. The supplied IDs use the reference file's one-based numbering:

| Historical label | Reference ID | Normalized ID | Digits |
| --- | ---: | ---: | ---: |
| B42, target | 59 | 58 | 272 |
| B43, input `b` | 60 | 59 | 272 |
| B71, December Book #5 candidate | 5 | 4 | 140 |

The exact replay succeeds:

```python
b[141:193] + b[:141] + b[193:] == target  # True
```

| Output order | Input half-open slice | Length | Output half-open interval |
| ---: | --- | ---: | --- |
| 1 | `[141:193]` | 52 | `[0:52]` |
| 2 | `[0:141]` | 141 | `[52:193]` |
| 3 | `[193:272]` | 79 | `[193:272]` |

All **272 input positions are used exactly once**. There are no leftovers,
reused positions or output mismatches. The checker also verifies the partitions
printed in the source, not just the formula supplied in the request.

The source calls the pair “COPIES.” Their complete strings differ, and no
explicit target-derived ancestry is supplied; that ancestry remains unknown.
The result is a positive control for the checker. It establishes that one book
can be constructed by this permutation of the other, **not who copied whom**.
The 2022 document date is not a date for the original game composition.

## Negative control and refuted recipes

Changing B43's input digit at index **0 from `8` to `9`**, while retaining the
target and the same cuts, fails exact equality. Consumption remains one use per
position, but output position **52** differs. This synthetic negative is rejected
as required. It is **not a refutation of the published, unmodified recipe**.

Seven new tests pass, including deliberately deceptive cases where output equals
the target but input positions are omitted or reused. The checker flags an input
identical to the target or declared to descend from it, and rejects undeclared
sources, invalid indices and silent digit normalization. Mechanical equality
does not authenticate copy ancestry. **Published recipes refuted: zero.**

## Unassessed: December Book #5 and Kharos

One focused recovery pass is complete:

- The [December article](https://talesoftibia.com/blog/2026-12-12-the-469-calculator-proof/)
  again returned HTTP 403, `error code: 1010`.
- Archive availability returned no snapshot for that exact URL. This is not an
  exhaustive claim about all archives.
- The public site repository tree and a specific GitHub artifact search yielded
  no matching article or complete recipe. The tree remains at `9bc90ae`.

The historical [B71 row, line 148](https://github.com/s2ward/469/blob/1446f046cea4453d1d10350620c772ab5e6df55e/05-rearrange.txt#L148)
matches **all 140 digits** of reference ID 5, starts `9457655996`, and is annotated
`469`. This verifies the historical identification and supports treating it as
the requested candidate. It does **not** verify the December article's Book #5
crosswalk. The existing Kharos reference has 137 digits and no complete-string
match among the 70 frozen texts; its December-article identity is also unconfirmed.

For **each** article case, the missing evidence is the actual article target,
declared source passages and selection offsets, half-open cuts, ordered moves,
and copy ancestry. Dated source/target evidence is additionally needed for any
historical-direction claim. We cannot tell whether the unread article supplies
these details. No arbitrary fit was attempted and no 84% coverage calculation
was run. **Both cases are unassessed, not failed constructions.**

## Exact inputs and replay

[Inputs and full digit strings](../data/hellgate_moves_20261213/inputs.json),
[documented partitions](../data/hellgate_moves_20261213/b42_b43_excerpt.txt),
[results](../results/hellgate_moves_20261213.json),
[checks](../results/hellgate_moves_20261213_checks.json),
[bounded protocol](hellgate_moves_20261213_protocol.md).
For both replays, results record input IDs and SHA-256 hashes, target hash,
half-open cuts, ordered pieces, output string/hash, consumption and equality.
The synthetic case additionally records the changed digit and full mutated input.

From the repository root, Python 3 standard library only:

```bash
python3 scripts/replay_hellgate_moves_20261213.py
```

This reproduces the result byte for byte in a minimal public-only copy and runs
only the seven new checker tests. It requires no network or private captures.
Direct computation is `python3 scripts/audit_hellgate_moves_20261213.py`.

The verified permutation supports a specific assembly compatibility. It neither
establishes a message in the ordering nor excludes one. Avar was not reopened;
the website variant's “by herrera” reading was not used as a crib. No masked-gap
experiment or cipher search was run, no contact or push occurred, and this audit
stops here.
