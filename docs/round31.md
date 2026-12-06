# Round 31 — interviews, assignments and acquisition of evidence

Search started in 24/11/2026; consolidated publication in 25/11/2026 (UTC). Base: `3196a8d3507ea35f04efca09ebb7cdbe26659603`.

**Result: inconclusive. No new candidate translation.** This round followed the priority of obtaining semantic evidence or authorship. It solved a source gap, but did not find a new pair of numbers and English or an original generation process. It did not perform another cipher search: the condition of getting a new numerical response did not occur.

The batch of rounds 24–30 remains complete. This additional investigation does not renumber that plan and does not presuppose another fixed round sequence.

## Findings and their limits

| Source | Result | Consequence to the mission |
| --- | --- | --- |
| Teyrata, interview by 2014 | The question about language receives an answer in English, without numbers | Closes the suspicion of an omitted numerical response from the inventory; does not provide translation |
| Knightmare, interview TibiaEvents by 2014 | The published Portuguese translation avoids confirming or eliminating theories | Can not confirm algorithm, randomness or nontextual origin |
| Chayenne, interview by 2009 | The two existing groups, of 36 and 13 digits, were reconfirmed | Same data already tested; no new English equivalence |
| Three initial repositories | The last commits listed by integration match those registered in R24 | No change of code identified by this query |

The [Teyrata interview on the wiki](https://www.tibiawiki.com.br/wiki/Tibia_Wiki:Interview_with_Teyrata) and its [republication at the Tibia Portal](https://portaltibia.com.br/pt/interview-with-teyrata/) agree on the relevant answer.Recovered review **150650** shows editing in 20/04/2015; the republishment presents 06/05/2014. These are different dates. We do not confuse the review with a capture of the interview day. The comment about no meaning belongs to the question about the interviewee's name, not the language 469. A [subsequent continuation](https://www.tibialife.com.br/nostalgia-tibiana-hellgate/) groups Teyrata with Chayenne when discussing numerical responses; looking at the original exchange prevents importing a sequence that it does not contain.

In [translation of Knightmare's interview](https://portaltibia.com.br/pt/tibiaevents-entrevista-com-knightmare/), the question brings together several alternatives: random numbers, possibility of solution, relation to question and request for tips. The answer avoids adjudicating them. We did not extract a confirmation of decryptability from the first sentence in isolation. The text is a translation authorized by the interviewer, according to the page itself; we did not label it as a statement published by CipSoft. [contemporary warning](https://forum.portaltibia.com.br/topic/29686-tibiaevents-entrevista-knightmare/) leads to the TibiaEvents domain, whose current start and index did not recover the English interview. This original remains pending.

The [Chayenne interview](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/) contains the answer known in the English section. The raw HTML repeats each group nine times, including duplicate representations of the page; this does not mean nine messages. The relationship with copies in the books has already been measured in previous rounds and has not been presented here as a new experiment.

## Search and verification performed

The [protocol](../data/round31_protocol.json) limited the investigation. There were **24 search queries**, ten openings, three clicks and three internal locations. Counting the latter two as access to the page, there were 16 operations within the 20. limit. A call rejected by invalid parameter did not generate access and was deleted from the totals. The first search is registered without preserved gross capture; we did not assign it a non-existent hash.

Eight additional GETs captured seven HTTP responses 200 and one 403. The official warning of Teyrata's interview was found only in the search index; the official body remained inaccessible. The wiki showed failure by the web tool, but the subsequent direct HTTP acquisition worked. The two states are registered, without turning the previous failure into no source.

The extraction program checked the three Teyrata representations, the limits of Knightmare's question/answer and the presence of Chayenne groups. It requires unique delimiters and preserves the digits groups; it does not concatenate dates, scripts or neighboring answers to produce a supposed message. Teyrata's lexical content coincides in the three captures, with difference only in the shape of the emoticon. **It is a reproduced interview, not three independent observations.**

Context and origin judgments are explicit human/analytical.  Hashes and tests verify the preservation and consistency of records; they do not authenticate authorial intent or demonstrate meaning. The extraction limits were chosen after inspecting the pages. The manifesto of inputs is a post-discovery fixation, not a blind assessment claim.

- [Registration of queries](../data/round31_discovery_log.json)
- [Sources and degrees of access](../data/round31_sources.json)
- [HTTP metadata](../data/round31_http.json)
- [Extraction and hashes](../data/round31_capture_inspection.json)
- [Decisions and gaps](../data/round31_source_decisions.json)
- [Reproducible result](../results/round31_source_audit.json)

Complete bodies are ignored in `data/private/round31/`. We publish metadata, hashes and brief snippets. A future query can find changed pages; its hash does not need to match that of the current capture. Public replay confers preserved records, does not redo a search on the internet.

## Hypothesis and next step

**H118:** Teyrata's interview would have an additional numerical message. The recovered exchange does not contain this message. This acquisition hypothesis was closed to the examined source without completing anything about other texts.

**H119:** The 2014 Knightmare interview would allow you to decide between encrypted text and textless numbers. The published answer doesn't decide that.  None of the two origins have been confirmed.

Community assignments remain open on a dictionary and on a translator with more eyes. We do not recover the original statements in this limited search. They do not authorize imposing a dictionary, number of eyes or matrix dimension on the decoder. The conclusion on **3478** and **Hellgate** remains that of R30; this round does not add historical measurements.

The next most valuable acquisition step is to recover the exact addresses and historical versions of the TibiaEvents/BomDiaTibia interviews, instead of repeating generic queries. A certified semantic pair or material of authorship linked to a concrete message would allow a discriminant test.  Another copy of meaningless numbers certified is not enough. The limited search for Knightmare in R23 remains incomplete, with 1.769 lexical keys; it should only be reopened with a new restriction or a method that demonstrates recovery in controls.

**T and G are still not established.** The result of this round does not prove that 469 is indecipherable or that it is decoration without message.

## Reproduction

```bash
make round31
python -m unittest discover -s tests -p 'test_round31_extract.py' -v
```

In the machine that has the original catches, the additional checks is:

```bash
python scripts/round31_inspect_captures.py
```

For a new collection of the eight URLs, with network, use a new batch name:

```bash
python scripts/round31_fetch_sources.py --batch nova_captura
```

The command preserves old files and does not replace published results. Full tree validation and its logs are contained in [round31_verification.json](../results/round31_verification.json).

**308 tests**, including seven new tests of the extraction limits. The R31 audit also passed in a temporary directory with only 18 public files, no HTML captures or clones. `make round30` reconfered the previous artifacts without repeating the search for ciphers. The log preserves the already known non-fatal warning of late closure of the CSV in the frozen auditor of the R30.
