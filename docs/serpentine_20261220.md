# Serpentine Tower and 469 — checking the proposed readings

**The supplied post describes real repetitions, but its list cannot reproduce the 71 Hellgate books as catalogued.** The proposed “secret door” fails in its named book. No verified English reading or Tower action follows from these examples.

This retrospective audit uses the [pasted claims](../data/serpentine_20261220/claims.json) attributed in the excerpt to Leo no Aioria of Calmera. Reddit search returned 403 and indexed searches did not locate a matching original. The excerpt contains neither a complete digit file nor a deterministic procedure. Conclusions apply to the pasted version and the frozen corpus. Another edition, omitted preprocessing or a transcription error would need documentation.

## Which books match?

The [shelf listing](../data/metadata_reference/arturo/docs/archive/Hellgate_Library.txt) gives 71 entries, 70 distinct texts and 11,408 digits with the duplicate. The post totals 10,658. Only 19 sorted positions match by length. Even allowing arbitrary renumbering, the sum of the smaller frequency at each length is **31**. At least 40 entries require more than a change of numbering. A length match alone cannot certify identity.

The first 13 lengths each identify a single candidate. Book 14 has four. We checked 25 [TibiaWiki Hellgate](https://www.tibiawiki.com.br/wiki/Bibliotecas_de_Hellgate) listings covering 24 distinct texts including the first 13. Each full digit sequence agrees with the frozen data after removing whitespace. These community sources can share ancestry. The [Isle of the Kings copy](https://www.tibiawiki.com.br/wiki/6512889672_(Book)) is also Hellgate ID 22.

| Claim in the excerpt | Direct check |
|---|---|
| Books 38 and 39 duplicate a 146-digit text | The two [shelf 56](https://www.tibiawiki.com.br/wiki/85506499670_(Book)) and [shelf 73](https://www.tibiawiki.com.br/wiki/8550649967_(Book)) entries have the same **145** digits. The only [146-digit text](https://www.tibiawiki.com.br/wiki/1185764219_(Book)) occurs once. |
| Book 38 introduces “secret door” with `7464834943` | Absent from the 146-digit text. Already at zero-based offset 2 of [Book 4](https://www.tibiawiki.com.br/wiki/0174648349_(Book)). There it crosses the published calculator cut `0174\|64834943435`, taking the final two digits of the first piece and the first eight of the next. |
| Books 21, 28 and 30 have `396734`, `89521972` and `9457` respectively | No text of the corresponding claimed length contains its marker. |
| Books 26 and 27 are an exact permutation | Two 140-digit candidates have equal digit counts. That permits a digit permutation. The post supplies no crosswalk or block moves to check. |
| Books 43 and 44 swap two halves | None of the three possible pairs of 151-digit texts is a cyclic shift at **any** cut, including unequal halves. Two have equal digit counts. |
| Books 56 and 57 are a cyclic permutation | Their stated lengths, 167 and 168, already contradict a lossless rotation. |

The excerpt says “secret door” in 11 entries. The marker occurs in six distinct texts across four assembly families, seven shelf entries with the duplicate. **At most two of the eleven** can retain the marker and the stated length. Even discarding all lengths allows seven. This rules out a required fixed marker for every mention under a one-to-one assignment. Paraphrases and alternate expressions would require their own rules.

## Test the boundaries before trusting a gloss

We compared nine literal English proxies with digit strings in the uniquely sized first 13 books, omitting each example that suggested its mapping. The stricter comparison removes books in the example's family or sharing any exact 12-digit span with it. The wording and proxies were already visible. These diagnostics check internal consistency only.

- `43485` and “night” agree in presence throughout this set. So do `434856` and “voices”. Across all 70 distinct texts, **48 of 50** occurrences of the shorter string continue with 6. Both remaining occurrences end a book. The last 52 digits of [Book 3](https://www.tibiawiki.com.br/wiki/5765219727_(Book)) start a [143-digit text](https://www.tibiawiki.com.br/wiki/7278943151_(Book)) followed by 6. The entire [210-digit text](https://www.tibiawiki.com.br/wiki/0421595615_(Book)) starts a [281-digit text](https://www.tibiawiki.com.br/wiki/04215956151_(Book)) followed by 6. A cut through the longer string explains both apparent exceptions.
- [Book 7](https://www.tibiawiki.com.br/wiki/6284770908_(Book)) and [Book 11](https://www.tibiawiki.com.br/wiki/5727857261_(Book)) each say both words. Their only hits start at the **same position** in each book, respectively 14 and 110. Those words cannot take two disjoint literal blocks as proposed. A joint concept remains possible. This boundary problem is common. Of 62 five-digit strings seen both internally and at book ends, 31 have only one interior continuation.
- `889521` and “watch” co-occur in five other families after filtering. Book 8 says “watch” without those digits. The [calculator audit](calculator_source_20261212.md) supplies a competing source for the sequence, the tangent string at offset 23. For `014015255` and “in the book”, the sole further joint hit disappears after excluding copies. Full agreements and counterexamples are in [gloss_checks](../results/serpentine_20261220.json).

## A concrete passage worth preserving

[Book 10](https://www.tibiawiki.com.br/wiki/9457651288_(Book)) alone among the 70 admits a whole-text split `X YY ZZ X` with nonempty blocks. The unique widths are 4, 9 and 45. [s2ward already illustrated the repetitions](https://github.com/s2ward/469/blob/4b1c4d3d2b07ed373f4cca44ac1270638614cef5/04-align.txt#L145-L151). The new check connects those blocks to the post's two readings.

```text
X = 9457
Y = 651288950
Z = 036215128895219611436458561145190450911800315
W = 8604215
```

[Book 9](https://www.tibiawiki.com.br/wiki/6797577144_(Book)) contains the stated `451586042158` once. Its unique longest substring with four non-overlapping copies is W, starting at 28, 53, 61 and 73. The [174-digit book](https://www.tibiawiki.com.br/wiki/3834350812_(Book)), a length absent from the post, contains **XYZW** at `[76:141)`. These are exact relationships between copied passages. The repetition pattern survives any of the six permutations of three distinct labels. It cannot select “Listen”, “the number” or any other wording. The wiki's competing gloss for the 174-digit text also fails a direct whole-number decimal-to-hex-to-ASCII check. The minimal integer uses 73 bytes, versus 78 letters even before spaces. Other unspecified transformations remain unassessed.

## What the Tower sources establish

The [archived CipSoft feature of 7 March 2011](https://web.archive.org/web/20110314184335/http://www.tibia.com:80/news/?subtopic=latestnews&id=1612) explicitly attributes the theories to players. Flying Pala says “Someone had told me” about needing 469 and reports no useful result. [Portal Tibia](https://portaltibia.com.br/pt/artigo-oficial-serpentine-tower-mitos-e-teorias/) and [TibiaQA](https://www.tibiaqa.com/723/is-the-serpentine-tower-a-quest) repeat this account. The [librarian](https://www.tibiawiki.com.br/wiki/A_Wrinkled_Bonelord) mentions blinking and [02-56 A](https://www.tibiawiki.com.br/wiki/Researchpaper_02-56_A_(Book)) describes seeing in the dark. Neither supplies a number-to-door instruction. [Meadek's analysis](https://tibiasecrets.com/article141) also treats the interpretation as speculative.

[s2ward's sum](https://github.com/s2ward/469/blob/4b1c4d3d2b07ed373f4cca44ac1270638614cef5/00-timeline.md#L171-L186) deserves a qualification to [kimlage's concern about arbitrary omission](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/4d726a8de7af1f2216bd48d9b86165e0c50616b6/analysis/lore_audit_20260618/source_report_pt.md#L857-L890). The eight [research papers](https://www.tibiawiki.com.br/wiki/Bibliotecas_de_Ankrahmun#Serpentine_Tower_I) total 561 after adding the two decimal fields of each ID. Exactly one of 256 subsets gives 469. It omits [88-04 F](https://www.tibiawiki.com.br/wiki/Researchpaper_88-04_F_(Book)), the only report with the spell name crossed out and explicit destruction of the research. That provides a textual reason to single it out. Excluding all *stopped* projects also removes [35-22 D](https://www.tibiawiki.com.br/wiki/Researchpaper_35-22_D_(Book)) and yields 412.

The target and sum were known beforehand. Reaching 469 requires removing exactly 92. Even the two smallest contributions add to 106, so dropping two or more reports cannot work. One of eight single omissions works. Keeping 88 fixed and reassigning the second field gives two hits in eight because 04 appears twice. These counts supply no discovery probability. The sum provides no operation, location or meaning for the proposed door.

## Decision and replay

[R9](round9.md) checked shelf metadata. [R40–42](round42.md) assessed different translation claims. [R50](round50.md), [masked gaps](hellgate_assembly_v1.md) and the [fragment-order review](hellgate_fragment_order_20261214.md) did not test the pasted bilingual correspondences. This audit checks the new claims without reopening those experiments. The most discriminating new evidence would be an original indexed digit file plus explicit, non-overlapping cuts for Books 7 and 11, or a documented Tower interaction that responds differently to a specified number and a matched alternative. Any rule allowing overlapping meanings needs to specify when they apply.

Run from the repository root with Python 3.10 or later.

```sh
python3 scripts/audit_serpentine_20261220.py
```

The [source record](../data/serpentine_20261220/evidence.json) preserves links, revisions, hashes, numeric excerpts and access limits. The default command compares the recomputed output byte for byte. With the original local HTML captures, add `--captures` to check extraction. A clean minimal copy regenerated the identical [result](../results/serpentine_20261220.json). No live gameplay, external contact or publication was involved.
