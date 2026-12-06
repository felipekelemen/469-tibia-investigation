# Round 19: numerical photo and border of Chayenne

**No verifiable English translation was found.** We performed two numerical investigations linked to game sources, without assigning letters or words.The protocols and their hashes were recorded before the comparisons of this round.The clues and speech were already public: this is not a blind semantic validation.

## The public table does not explain the photo by direct projection

A [Community discussion of 2020](https://www.reddit.com/r/TibiaMMO/comments/gmgkux/a_note_regarding_mysteries_leaked_data/) associates the numerical role of the photo with a technical table called `conversion.lst`. We obtained [public table indicated](https://pastebin.com/Mn5FspPT): 4.294 lines with three integers each. Two extractions, raw text and HTML, agree; they are two representations of the same paste, not independent historical sources. The function of the columns, the version and the origin assigned to the file were not authenticated.

The conservative transcription of the photo, checked in the mirror images indicated by the s2ward repository, keeps hidden digits like `?`. The 737→469 pair was held-out to calibrate the six possible directed projections between the three columns. Other 14 pairs would be fully visible numerical validation; they would not choose the projection.

**None of the six projections accepts even 737→469.** In the table, 737 appears in the third column with 14 and 120 in the other two; 469 appears with 12 and 68. Therefore, no projection is eligible to predict the 14 pairs. The result rejects only this direct correspondence in this table.  Does not rule out other version, column composition, other file or other operations. We do not show that the role is a figure or that the Community identification is correct.

Random photo controls are **not applicable**: the set of calibrated models is empty. The frozen runner records 1.998 loop positions and empty maximums equal to zero; there were no effective comparisons of randomized tables. The `p=1` fields are placeholders without statistical interpretation. This limitation is explicit in `data/round19_scope_notes.json`; we do not use these fields as evidence and do not enlarge the family after observing the failure.

Access to the URL assigned to the original Facebook post returned a generic page. The images consulted represent the same photo, not two observations. We did not authenticate the alleged date or complete digits by the candidate table.

## A recoverable numerical border, with no English meaning

We reproduce a statement already exposed in the [kimlage study](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/main/docs/wiki/README.md): the numerical response attributed to Chayenne can be divided into two excerpts found in the books. We concatenate the two canonical parts of the inventory:

```
114514519485611451908304576512282177 | 6612527570584
```

The algorithm received only the concatenated sequence and the 68 discovery books. Enumerated the 48 possible cuts, requiring each complete side to occur within a book. It did not receive the published separation position. There is a single valid cut: **36 + 13 digits**, coincident with the separation of the interview. The result is equal using all 70 books.

The 36 digit snippet has 11 addresses in the books; the 13 has nine. The 99 address pairs are not 99 independent confirmations. The entire response does not occur in a single book. By inverting the order of the two snippets, the method also recovers the 13 + 36, border showing that the criterion does not decide which order makes sense.

| Control | Replicas | Some coverage for two stretches | Single generator cut |
| --- | ---: | ---: | ---: |
| Global response digits bijection | 999 | 0 | 0 |
| Responding digits shuffle | 999 | 0 | 0 |
| New pairs of book fragments, lengths 36 and 13 | 999 | 999 | 802 |

Copy controls preserve the relevant feature: content taken from the corpus itself, including its repetition. All contain the generator cutting by construction; in 802/999 it is unique. The observed uniqueness is compatible with simple sharing of fragments. It does not allow inferring semantic translation, grammar or intentionality. The first two controls only distinguish this relationship from two specific numerical disturbances; they do not provide a significance value for a language hypothesis.

We also checked the extremes of the occurrences in all alignments compatible with the imported codes and the optional zero omission. Only one occurrence of the left stretch (book 31, crude range [143,179)) has the two extremes at code borders in the same alignment. None of the nine right occurrences has both extremes aligned. So we do not inherit a complete sequence of codes for the response. This limits this use of the imported codes without demonstrating which would be the actual units of 469.

The copies are from the current corpus and the transcribed interview. We do not authenticate here a capture of the books prior to 2009; the historical direction of the copy remains undetermined. The question in English, comments and emoticons of the interview were not used as plaintext.

## Sources, reproduction and next tests

The archived capture review of 2008, already preserved in the 14, round did not find continuous sequences of at least 20 digits in the extracted visible text. This does not cover images or proof of absence of books at the time. The current body of the 2007 topic contains theories variants; the date of the topic does not authenticate the date of its current content. We did not get any new historical counts of the matrices or a new number/English pair.

Offline playback, no network:

```
make test
make round19
```

They are 189 automated tests in the project. Replay checks hashes and reruns the six projections, cuts and 2.997 copy controls. When available locally, it also checks the full captures and re-extracts the integers; a public checkout uses the standard numeric facts and does not re-authenticate missing pages or images. Complete captures are not redistributed in this round.

The following priorities:

1. Find date capture of the text of books prior to the interview and the renaming; separate editorial history from cryptographic structure.
2. Search for attested recombinations of the same fragments in new contexts, with previously defined border testing and copy controls. Do not treat 99 addresses as independent data or promote imported codes to demonstrated units.
3. Require independent documentation of the technical table before testing new column compositions. Do not adjust arithmetic to visible photo pairs.
4. Continue searching for independent semantic anchors. 3×3, 4×4 and 5×5, BEHOLDER/BONELORD and 3478 matrixes remain documented in previous rounds; this round does not offer new evidence for these keys.

P01, P03, P05 and P06 remain open. No experiment of this round meets the criterion of generalizing from 469 to English in semantically unpublished content.
