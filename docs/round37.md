# Round 37 — Knightmare associations origin and test

**Result: inconclusive. No new validated translation.** This round follows the targets `345` and `90871` identified in the R36, without reopening the search M1 failed in the R35. Three published associations were tracked and executed exact checks, keeping separate the rules of digits and numerical pairs.

The analyzed text remains `3478 67 90871 97664 3466 0 345!`. No word has been accepted as the correct answer provided by the authors of the game.

**Sources and assignment.** Limited search used 12 queries, 13 page operations and nine HTTP attempts. The queries do not literally repeat the 83 scheduled in the R24, R26, R31, R32 and R34.  This avoids repetition of consultations, does not make the sources independent or demonstrates exhaustion of the internet.  Of the nine HTTPs, four failed by connection, four returned 403 and one, 200. Some pages were readable by the search connector despite HTTP lock.

- A [comment of TibiaBR](https://forums.tibiabr.com/threads/444776-Misterios-de-Knightmare/page4), with displayed date of 22/01/2012, associates `345` to **knowledge**, citing an example image of another participant. Only the indexed snippet has been recovered; the full page, the image and its origin remain missing. Several URLs of results point to the same discussion. They are not independent confirmations, and the displayed date does not equal a capture archived in 2012.
- **Wit** and **fool** appear in the adjusted reading of [Community article by Antonio Stradivarius](https://www.tibiasecrets.com/article160), with displayed date of 06/05/2024. The proposal has already been audited on R24. R37 makes explicit its transformation choices; it does not present it as a new discovery. The article link to Tibia forum has returned 403. To be in a forum in the official domain nor does it transform a community post into author translation.
- The [final report of kimlage](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/4d726a8de7af1f2216bd48d9b86165e0c50616b6/docs/469_final_report.md) identifies the seven Knightmare entries as documentary reconstruction and acknowledges that its meaning tests compared the proposal to itself. It does not provide independent confirmation of CipSoft. We have not adopted its universal conclusion of the non-translation of the books.
- [Community inventory in Reddit](https://www.reddit.com/r/TibiaMMO/comments/g3b9g8/469_bonelord_language_vocabulary/) lists `345` and `90871` without meaning. The WordPress language page and other Mathemagics discussion did not provide the requested match.

URLs, access levels and ratings are in [round37_sources.json](../data/round37_sources.json). Full captures are out of print; its hashes and parameters are in [discovery record](../data/round37_discovery_log.json).  Hashes check integrity, not authorship and veracity.  There was no contact with third parties.

**Test by digit.** We kept the family R33/R36: each digit observed always emits the same unit from one to three letters; each group needs to form a fixed CMU lexicon word, with the hypothetical addition of BONELORD. There are 122.368 forms. The digit `2` does not appear and continues without determined emission.

| Hypothetical Association | Keys to whole speech | Conclusion in this family |
|---|---:|---|
| `345 → KNOWLEDGE` | 0 | Incompatible with fixed lexical assembly |
| `345 → FOOL` | 3.976 | Compatible and still ambiguous |
| `90871 → WIT` | 0 | Five non-empty emissions do not produce three letters |

Three new executions of the R33 counter agreed with the marginals of R36. For KNOWLEDGE, the only possible division is `3=KNO`, `4=WLE`, `5=DGE`. Thus, `3466` would need to produce `KNOWLE` followed by two copies of the same unit from one to three letters; no form of the lexicon meets the condition. This result depends on the rule and the lexicon. It does not prohibit a whole word code, or other mechanism, from associating `345` to knowledge.

We also consulted the exact counts of the five internal word shuffles previously fixed in the R36. The three associations leave zero keys in these controls, while FOOL leaves 3.976 in the actual speech. This difference is descriptive: the controls were already exposed, the word came from interpretation after the observation of the text and there are only five cases. We did not calculate p-value nor claimed to be a finding of meaning. The protocol of this diagnosis was fixed after the actual result and before consulting the conditioned counts.

**Peer test.** We extract the table and expansions of the representation of the article provided by the connector and check the values used in the code. The rule adds a zero to the left of the groups of odd length. The literal application produces:

```text
BE A TIV TAN BE * VF
```

The adjusted reading proposed in the article is:

```text
BE A WIT THAN BE A FOOL
```

We list all relevant expansions, keeping the limits between words:

| Allowed operations | Different sequences | Does it contain the adjusted reading? |
|---|---:|---|
| Order preserved, expansions per occurrence | 22.464 | No, I don't. |
| Permutation of symbols of each word, then expansions per occurrence | 6.469.632 | Yes |

In the second rule, `TIV` is reordered as `VIT`, using `V=W`, and `VF` passes to `FV`, using `V=OOL`. For THAN, `T=TH`; for WIT, `T=T`. The wildcard receives A. These choices depend on the occurrence; they do not constitute a fixed global emission. The counts are products of possible word sets in each position, with fixed spaces. They do not count grammatical phrases, probability of meaning, or evenly distributed cryptographic keys.

The article explicitly allows anagrams. Therefore, the failure of the version that preserves the order **does not refute the whole proposal**. The relaxed version reproduces the chosen phrase between many outputs, without a previously fixed selection rule or demonstrated transfer to messages of held-out meaning. We change the symbols before expanding, keeping the expanded blocks intact; other anagram definitions may allow even more outputs.

The WIT and FOOL associations remain a known community conjecture, not a new candidate obtained by this round. The whole word code hypothesis was not refuted by the failure of the digit model.

**Reproduction and limits.** `make round37` checks hashes, renumbers expansions and rechecks the six fixed censuses. `make round37-full` also recompiles the counter and repeats the three conditioned counts. New tests cover zeros on the left, word limits, order versus anagram, duplicate outputs, explicit wildcard and comparison of partitions with independent enumeration of small keys. The detailed results are in [round37_claim_checks.json](../results/round37_claim_checks.json) and [round37_controls.json](../results/round37_controls.json).

Replay in public copy, without private sources or network, is registered in [round37_clean_replay.json](../results/round37_clean_replay.json). The three new counts were repeated; the 337 tests passed and none of the 977 snapshot files were changed. The closure audits v3 and the publication R36 have also passed.  This confers reproduction in the same environment, not revision by an external institution.

The v3 cycle remains closed with **I** result. This complementary search did not find enough evidence for T (translation) or G (original process without text). Avar Tar, Chayenne, 3478 and the matrices did not receive new evidence in this round. The next useful advance depends on recovering the image and its origin, obtaining a verifiable authorial pair or specifying a new mechanism that passes by qualification before being adjusted to the messages. Repeat the phrase conjectured as training truth does not meet this requirement.
