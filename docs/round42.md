# Round 42 — qualified verifier and two negatives with certificates

**The two historical phrases do not fit in a fixed code not empty by letter.** The conclusion is exact for the phrases and numbers preserved in the R41, in this model. We did not find a translation of 469 and did not show absence of text. The result of the mission continues **I — inconclusive**.

The R41 had interrupted these tests because its verifiers reached the limit in coding with known solution. In this round, a different method passed the qualification, completed the two tests and the **396 controls**. A second implementation confirmed the negatives by enumeration of two-letter lengths and dynamic programming. There were no new web queries, contact with third parties or changes in sentences to facilitate adjustment.

## Frozen Question and Scope

The [protocol](../data/round42_protocol.json) was registered before the new implementation. The entry remains [claimed R41 pairs](../data/round41_claims.json), not plaintext authenticated.  Each letter A–Z shall receive a single non-empty decimal string, concatenated in the order of the text.  Different lengths, equal images for different letters and overlapping prefixes are allowed.  There is no arbitrary limit of 1–3 or 1–4 digits in the solver: the total length limits the search.

Standardization only removes spaces from the numbers; from the prose, it conserves A–Z after converting to capitals. It does not remove functional words or change spellings.  This detail matters: the historical source on minotaurs admits to dispensing certain words, but does not specify an algorithm.  **We do not test this additional freedom**. Nor do we cover homophony by occurrence, transposition, deletion, completion, contextual rules or word/concept codes.

The two presentations of Khundahamar remain one pair. Their presence in the local books `12`, `21` and `26` does not create independent validation. The pair on minotaurs corresponds to the book `38`. R41 documents the origin and authentication limits of the claims; this round does not change these facts.

## New method and qualification

[matcher](../scripts/round42_matcher.py) consumes images already assigned to both ends. Among the letters still unknown to the extremities, chooses the one that has the least candidate images, with deterministic tie-off. It enumerates all lengths allowed by length conservation and maintains the required restriction of disjoint occurrences of R41.

The central improvement is also to verify the occurrences **internal** of the letters already assigned. For this, it solves a more permissive problem: each occurrence of an unknown letter can emit any non-empty string, regardless of other occurrences.  If even this more permissive problem admits the fragment, the assignment is impossible in the exact model. The implementation uses set of positions represented by bits.  This condition does not require images to be distinct or form a code without prefixes.

The budget remained in **2.000.000 states per case**, with external limit of 120 seconds per step. `UNSAT` requires complete search; reached budget generates `UNKNOWN`. No case of this round has been limited. The count of states has different granularity from the search for R41 and should not be used as a direct speed ratio between the methods.

| Verification | Result | Independence and scope |
| --- | --- | --- |
| 60 R41 positive encodings | 60 verified solutions | Development with data already seen, including previously limited cases |
| 60 new encodings | 60 verified solutions | 12 new synthetic phrases, five keys per sentence; 56–65 letters per sentence |
| 12 special positive cases | 12 verified solutions | Empty, initial zeros, collisions, prefixes and long images |
| All A/B patterns up to four letters × 0/1 chains up to seven digits, including void | 7.905 concordances | Comparison with independent enumeration of all cuts |
| Relaxation with partial assignments | 300 concordances | Comparison with independent enumeration of the cuts, without equality between unknown occurrences |

The different 132 positive encodings have been recoded from the solutions found.  Not 132 independent English texts: batches reuse sentences with different keys, besides special cases. The qualification tests **compatibility of a given phrase**, undiscovered from English, uniqueness of the key or transfer to messages without plaintext. Small tests are not a universal proof of implementation.

[qualification protocol](../data/round42_qualification_protocol.json), [fixtures](../data/round42_fixtures.json) and the results of [development](../results/round42_development.json) and [qualification](../results/round42_qualification.json) were preserved. New cases were frozen prior to execution; actual data were only evaluated after approval.

## Result of phrases and controls

| Reported pair | Letters / digits | Complete result |
| --- | ---: | --- |
| Khundahamar, phrase that begins with `Forgotten through ages` | 62 / 137 | `UNSAT`, three search states |
| Minotaurs, short form that starts with `Minotaurs are threat` | 66 / 134 | `UNSAT`, three search states |

The R41 control plan was preserved: seed `4146902`, 99 digit shuffles and 99 uniform chains of the same length for each pair. The first group preserves exactly the frequency of each digit. Duplicates would not be discarded and limited cases would be maintained as inconclusive.

**The 396 controls also gave `UNSAT` without search limits.** None exceeded nine states. Therefore, the actual pairs do not show a special compatibility with their sentences in this test. This is not a semantic p-value nor evidence that the original numbers were produced without text. The conditional family is restrictive: negative in controls do not identify the origin of the corpus.

Full inputs and outputs: [pair fixtures and controls](../data/round42_claim_fixtures.json) and [results](../results/round42_claims.json).

## Independent certificates for the two negatives

After observing the results, we freeze a [explanatory protocol](../data/round42_certificate_protocol.json). This step is after the discovery of the negatives, not blind semantic validation. Its purpose is to check the exclusions without depending on the pruning, direction choice or bit operations of the matcher.

For Khundahamar, the text ends in `NE`. The letter E appears seven times and N, four. If its lengths are `e` and `n`, both positive, length conservation requires:

```text
7(e − 1) + 4(n − 1) ≤ 137 − 62 = 75
```

There are **117 positive integer pairs** that satisfy this condition. Each pair fixes the E and N images by the last digits. For minotaurs, the beginning `MI` and the frequencies of M and I provide:

```text
3(m − 1) + 5(i − 1) ≤ 134 − 66 = 68
```

They are **175 pairs**. Each one fixes the two images by the first digits. We did not only choose short lengths or images that seemed promising.

A [separate implementation](../scripts/round42_certificates.py) builds a boolean table of positions for each assignment. The other letters receive the same extended freedom: **each occurrence can emit any non-empty string**.  If a fixed encoding existed, it would necessarily pass through this table to some pair of lengths.  **None of the 292 pairs pass.** Thus, it does not depend on hitting the images of the other letters to delete the model.

This table was compared with the oracle of the same 300 small cases already declared; they are not counted as 300 new independent cases. It also accepted the true images of the ends of the 72 new and special encodings in both directions: 144 checks. [complete certificates](../results/round42_certificates.json) include all pairs of lengths and their images, without omitted survivors.

## Layout of hypotheses and next steps

- **H145:** the new verifier has passed the finite qualification criterion for compatibility; this does not qualify it as a translator.
- **H146:** The explanation for non-empty fixed images of letters is excluded for these two exact phrases and their numbers, with independent certificates between internal implementations.
- **H147:** Controls do not provide semantic distinction favorable to claims.

The conditional step left pending at R41 is complete. It is not necessary to increase the budget or look for other keys in this same family for these two pairs. We do not conclude historical fraud or rejection of every possible mechanism associated with sentences.

Avar Tar, Knightmare and Chayenne remain priority, but without new authenticated plaintext or decoder. No adjustment to your messages has been made in this round. `3478`, BEHOLDER/BONELORD and Hellgate matrices have not gained new evidence; previous exclusions maintain their scopes.

The verifier can now be reused for a full pair and a explicitly defined compatible model. To advance in translation, the priority remains to obtain an operational mechanism or primary material that binds numbers and meaning, especially in NPC messages. Codes by words/concepts and systems with per-occurrence choices remain open, without a new specific rule favored by the results of this round.

## Reproduction

```sh
make round42
make round42-full
python scripts/check_round42_publication.py
```

The first command confers hashes, fixture regeneration, results and certificates. The second repeats development, qualification, real pairs, controls and certificates. No need for private nets or captures. Frozen protocols and scripts are linked by SHA-256. manifests Public playback is a copy of files in the same environment, not revision by third party or an independent installation of the operating system.

The [public replay](../results/round42_clean_replay.json) passed the four commands: closure v3, publication R41, integral repetition R42 and **365 automated tests**. The 1.154 snapshot files remained intact. All experimental and certified results coincided with the original records. The subsequent publication manifest links this final report and the logs.
