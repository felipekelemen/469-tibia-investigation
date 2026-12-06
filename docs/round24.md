# Round 24 — published sources, claims and independent controls

19 run November 2026, over `2d8aa534765bb38cfb65f433754ed0ae9ff3ff67`. First round run of [revised plan](mission_plan_v2.md). **Mission result: inconclusive. No validated translation and no original generator without authenticated text.** The most promising contribution is structural: Avar Tar/Knightmare anagram pairs deserve an expanded test.

## Scope and sources

**16 distinct queries**, 14 opening operations by the web tool and 10 direct GETs were made. The catalog has 28 entries, of which 20 had relevant content reviewed in this round; it includes partial reading, indexed text and repository files, explicitly differentiated. They are not 20 independent testimonials. The 80 limits queries/40 documents were ceilings, not promised coverage. The search was closed after reproducing the selected claims.

The three initial repositories remain in the same commits already audited:

| Source | Commit checked in remote |
| --- | --- |
| arturoornelasb/tibia-bonelord-469-cipher | `007dcf1707acc9b991642e68bcac08214a5bb38c` |
| s2ward/469 | `4b1c4d3d2b07ed373f4cca44ac1270638614cef5` |
| kimlage/tibia-469-cipher-casestudy | `4d726a8de7af1f2216bd48d9b86165e0c50616b6` |

Playing an old test now does not make it a new post. [catalog](../data/round24_sources.json) records URLs, dependencies and limitations; [consultation log](../data/round24_discovery_log.json) records searches and hashes of the local returns of the tool. These hashes are not hashes of the pages. Separate HTTP metadata record hashes of the bodies actually received. Complete bodies and clones become local/ignored; the reused code has preserved MIT license.

Findings of origin:

- The [Chayenne interview](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/), with displayed date of 15/05/2009,, preserves the two sequences of 36 and 13 digits. The three occurrences of each part of the page are versions/quotes of the same response, not three new messages. There is no certified parallel English.
- [transcription of Avar Tar](https://tibiasecrets.com/Avar-Tar) preserves the 20 groups, including `4378`. Your comment about the poem is not your translation.
- The [wiki 469 page](https://www.tibiawiki.com.br/wiki/469) contains Knightmare's numerical speech. The specific NPC page in this capture contains the context of Excalibug/bonelords, but **not** numeric speech. They are distinct roles.
- [nostalgic creature wiki](https://www.tibiawiki.com.br/wiki/Bonelord_(Nostalgia)) describes `3478` as a displayed name, records the 9.44/2012 version and reports correction of the name in 2023. This does not demonstrate an internal ID or universal lexical equivalence. The chronology still requires versioned sources.
- The [Knightmare interview on Rookie](https://rookie.com.pl/blogs/890/interview-with-knightmare) was read in the indexed text: the direct GET received only the JavaScript structure. The creator discusses deliberate ambiguity and mysteries that gained later interpretations. The answer to the question that quotes 469 does not provide algorithm nor specifically states that 469 is devoid of text. The official news that discloses the interview was accessible only as an indexed result.
- [Honemines formula](https://www.tibiawiki.com.br/Honeminas_Formula) confirms `(4,3,1,5,3).(3,4,7,8,4)`. The conventional scalar product is **83**. This corrects the use of variants in secondary summaries, but does not define a decoder. The initially attempted title, `Mathemagics_(Book)`, was a presumed URL and returned 404; this was not interpreted as non-existence of the book.
- Reprints of interviews, a quote on solvency/primes and videos remain with gaps in origin. Videos found were neither watched nor had transcript recovered. The search did not add a new authenticated historical record of all Hellgate cells; the qualified audit of [round14](round14.md) remains.

## H97 — anagrams between Avar Tar and Knightmare

A [Community publication](https://www.reddit.com/r/TibiaMMO/comments/1u1i3ag/avar_tars_469_poem_seems_to_contain_scrambled/) points out `3478↔4378` and `345↔453`, and reports simulation about 1 in 10000. Were not made available in the text read code, seed, and definition enough to reproduce exactly that probability.

The [protocol](../data/round24_anagram_protocol.json) and the [manifest](../data/round24_anagram_manifest.json) were frozen **after knowing the published examples and before the new calculations**. Therefore, it is neither blind nor confirmatory test previously recorded in relation to the data.

We confirm the two pairs in whole groups. At Avar Tar, `4378` and `453` are the 15 and 16 groups and are adjacent through the score. The expanded statistic counts all the distinct signatures of Knightmare groups with at least three digits, not just the two highlighted pairs. We do not use English interpretation.

Each control had 99.999 draws, fixed seeds and the same statistics:

| Control | Tail: both named pairs, in any position | Tail: at least 2 Knightmare subscriptions | Tail: adjacent named pairs |
| --- | ---: | ---: | ---: |
| Shuffle Avar digits, keeping total lengths and counts | 5/100000 | 31/100000 | 1/100000 |
| Shuffle distinct vocabulary and replace repeated words | 6/100000 | 15/100000 | 2/100000 |
| Globally change Avar digits labels | 7/100000 | 9/100000 | 7/100000 |

The fractions use Monte Carlo `(acertos+1)/(sorteios+1)` correction; they are not gross counts. Crude hits are in the [complete result](../results/round24_anagram.json). The second control retains repetitions and frequencies of the distinct vocabulary, but not necessarily the frequency weighted by occurrence. The third one preserves the entire structure of equality and repetition, but changes the frequencies assigned to the specific digits. None is a complete model of authorship of 469.

Under the first model, there is only an adjacent position of lengths 4/3. The exact hypergeometric calculation gives `0,0000082248085` to the two multisets named in that position. An independent enumeration of small examples validates the formula. We do not multiply position probabilities as if they were independent.

Shuffle only within each word preserves these statistics by definition: tail 1. Thirty checks confirm invariance. This control does not discriminate semantic intention.

**Decision:** Retrospective structural signal that deserves follow-up. We do not estimate the overall chance of finding *some*coincidence among all theories, operations, texts and positions already examined by the community. Prior selection, possible copy and choice of the test family prevent interpreting these numbers as a probability of language having meaning. Nor do they show that pairs are the same word. There is no English produced by this test.

## H98 — Community phrase table

We literally reset the 13 table to [kimlage report](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/4d726a8de7af1f2216bd48d9b86165e0c50616b6/docs/469_final_report.md) entries. The report itself qualifies the meanings as community proposals, not confirmed by CipSoft. Seven entries are documentary reconstructions associated with Knightmare phrase. The original SQLite bank was not executed.

| Canon input | Literally output from the published table | After withdrawing all assignments from the source itself |
| --- | --- | --- |
| `653768764!` | `look at you` | no full parse |
| `659978 54764!` | `let me see you` | no full parse |
| `3478 67 90871 97664 3466 0 345!` | `be a wit than be a fool` | no full parse |

Each entry has a single pair with the complete table and the preserved spaces. Only `764` has a proposed meaning shared by two sources; the other necessary assignments do not transfer. We do not silently correct Knightmare's phrase to a more natural English maxim.

In 999 permutations of the English labels between the 13 codes, **2997/2997** evaluations remain segmentable and equal to their own output. It is an independent demonstration of the circularity of this criterion, **not** of the execution of the original SQL gate nor of a control fluency measure. The shuffled English does not pass in a semantic evaluation; precisely this independent evaluation is missing.

These three outputs were chosen because they are the three claims of the published code, not by maximizing punctuation. The complete key is in [phrase_claims.json](../data/round24_reference/phrase_claims.json), the parser in [round24_claim_audit.py](../scripts/round24_claim_audit.py), and the playback in `make round24`. They remain **out of a proposed table, without translation validation**. For promotion, it would be necessary to fix the rule and predict a confirmed meaning in another message that did not provide their own assignments. No test of this round found this pair.

The [arturo repository 2 discussion](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/discussions/2) also proposes an Avar hymn with inferred meanings for roots and affixes. The alleged initial reading is `Behold the greatness!`. We do not reproduce it as an algorithm output: in the revised excerpts there is no complete rule, univocal choice of units and held-out text with independent translation. The claim remains external; proximity to the lore does not validate its words.

**No new candidate for translation was generated in this round.**

## H99 — compression and nontextual origin hypothesis

We inspect the public script `c2_generative_mdl.py` and perform only its functions `tile`, `gamma_bits` and `two_part_module_code`, extracted without modification by AST. We do not perform your SQL queries, remaining comparisons or the database of about 1GB. Snapshot and your license are in [round24_reference](../data/round24_reference/).

With the 70 canonical books in numerical order, we reproduce:

- **62 modules**, inventory with 4464 digits;
- 9180/11263 coverage digits per copies and 2083 literal digits;
- **24.627,84616864669 bits** for the idealized cost published;
- exact reconstruction of 70/70 books, checked by serializer/decoder itself;
- the cost independently recalculated coincides with the original.

The size is bit estimate, with fractional cost references; it is not a compressed file packaged exactly that size. The inventory and literals have been extracted from the targets themselves. Reconstruction is neither new text preview nor tool recovery used by the game authors.

[supplementary protocol](../data/round24_claim_protocol.json) was frozen before execution. We applied the same procedure to controls:

| Set | Digits | Modules | Estimated Bits | Reconstruction |
| --- | ---: | ---: | ---: | ---: |
| Real Books | 11263 | 62 | 24627,85 | 70/70 |
| Known English messages, ASCII decimal 3 digits | 15225 | 8 | 6410,15 | 70/70 and exact English |
| Same messages, scrambled digits within each message | 15225 | 0 | 51920,36 | 70/70 |
| Uniform digits in the lengths of the real books | 11263 | 0 | 38736,88 | 70/70 |

Positive control uses eight original synthetic phrases combined in a fixed and repeated rule to form 70 messages; it does not intend to statistically imitate the 70 distinct books. It is a deliberately simple counterexample to the inference that *to be reconstructable by copies/literal* implies *not to contain English*. The absence of modules in the scrambled controls relates to the 20, threshold not to the absence of any short repetition.

Subsequent reports from the upstream itself also distinguish from origin explanation compression. The source removal experiment remains unpromoted; the exact external tape program preserves seeds, literals and copying information. The review recorded these caveats, avoiding summarizing the entire repository by the strongest claim of a previous report.

**Decision:** Reproduced compression; universal absence of rejected text inference.The non-textual production hypothesis remains open and requires evidence of origin or a model with discriminant predictions, as foreseen in round 29.

## Decisions and continuity

| Front | Status after this round | Next test |
| --- | --- | --- |
| Avar/Knightmare | Confirmed Anagrams, Unknown Senses | Freeze operations and compare all eligible households, accounting for selection and copy |
| Chayenne | Transcription 36+13 reconferred, no gloss | Keep book parts and dependencies; do not use mirrors as held-out |
| 3478/BEHOLDER/BONELORD | Contextual name supported by wiki; key and lexical equivalence not demonstrated | 25 round will separate name, word code and key; search for versioned sources |
| 3×3/4×4/5×5 Matrixes | No new physical key authenticated in this round | 26 Round saves historical restrictions and previous negative results |
| Solvability/non-textual | No overall decision | Seek new predictions; do not convert compression, indirect quotes or lore into proof |

There are six rounds left, 25–30. This is a work sequence, not a promise that six rounds will solve the mystery. A candidate who produces verifiable predictions anticipates independent validation.

## Reproduction and verification

```sh
make round24
python3 -m unittest discover -s tests -v
```

Replay is offline: checks the manifests, repeats 299.997 draws, reproduces the four compression conditions, sentences tests and compares the saved results. Do not download pages or execute upstream network code.  Optional check of local HTTP bodies uses `python3 scripts/round24_context_audit.py`; these bodies are not distributed. New catches need another batch name and do not overwrite the originals.

**236 software tests have passed**, including new 7: probabilities compared with complete enumeration of small examples, anagram borders and parsing, independent reconstruction, cost with zero modules and exclusion of HTML scripts. This verifies implementation, does not qualify a decryptor. Offline replay in temporary copy without HTTP clones/sources: completed with identical results.

The previous protocols and results, including the frozen state of the 8, round, have been preserved. The current state is in [plan_progress_round24.json](../data/plan_progress_round24.json) and the H97–H100 hypotheses in [hypotheses.json](hypotheses.json). The commit of this round and its publication are identifiable by the Git history; there is no claim of solution.
