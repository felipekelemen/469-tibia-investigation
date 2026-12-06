# Deep Research Audit: Chayenne, NPCs, polls and hexadecimal fragment

**Result:** the report offers a useful organization, but its proposal to use Chayenne as time holdout needs correction. The two numerical parts of the interview are already exact fragments of books. Nor is there official plaintext available for the supposed words of the small community codebook consulted.

## Chayenne: external source, reused numerical content

The [interview published by Portal Tibia in 15/05/2009](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/) was read in this audit. The English section contains the numerical response attributed to the developer and the emoticons; it does not offer translation of the answer. It is a contemporary source of the interview, not confirmation of all subsequent interpretation of the language.

Direct counting on `data/normalized_books.json`, on original digits, without padding and without crossing book borders:

| Fragment | Events | Zero-based books |
|---|---:|---|
|114514519485611451908304576512282177|11|1,8,10,19,27,31,35,37,41,63,66|
|6612527570584|9|2,5,9,22,28,46,48,51,53|
|Direct concatenation of the two parties|0|none|

The exact offsets are contained in `results/research_npc_audit.json`. The absence of concatenation does not make the parts new: each one already occurs entirely in the discovery. The interview can attest to the public use of these numbers by a developer; it is not independent evaluation of new content for a decoder who has already seen the 70 books. Nor does it allow to assume that each block separated by space corresponds to a single word.

## Knightmare, talks and polls

Knightmare's concatenated phrase does not occur in the corpus. Its tokens have different behaviors:3478 appears 24 times,67 appears 189,345 appears 40; 90871,97664 and 3466 do not appear. These counts do not demonstrate lexical equivalences, nor do they prove a different system by themselves. Short tokens may match parts of the book codes.

The [kimlage report, section 3.2](https://github.com/kimlage/tibia-469-cipher-casestudy/blob/main/docs/469_final_report.md) explains that the meanings of your codebook are community analyses and not CipSoft-confirmed. It distinguishes entries stored in its documentary reconstruction base; the internal tests cited compare outputs from your own decoder. Store an assignment in a table called ground truth does not transform it into an external semantic reference. These attributions may guide hypotheses, but not serve simultaneously to build and validate them.

[official 2020 poll](https://www.tibia.com/community/?subtopic=polls&page=show&questionaireid=1009) could not be opened by the web tool in this audit. Local transcription of s2ward contains the optionC and maintains its meaning as unknown. Explanations of other alternatives are not the translation of the alternative 469. There is no new official number/English pair derived from this query.

## Hexadecimal fragment: demonstrated and attributed

`bytes.fromhex('62792068657272657261').decode('ascii')` produces exactly `by herrera`. The fragment does not occur in 70 books. [historical discussion of Reddit](https://www.reddit.com/r/TibiaMMO/comments/qh0nvd/469_language/) was read: the original post was excluded, but comments preserve the comparison with Avar Tar's poem and hexadecimal interpretation. A later comment infers third-party intervention; it is not alone proof of a specific mechanism of DNS compromise.

The [s2ward compilation](https://github.com/s2ward/469/blob/main/00-timeline.md) reports confirmation by Herrera and points to a capture. This capture and identity of the interlocutor were not authenticated in this audit. Therefore, we record: ASCII decoding **shown**; authorship/history of the incident **attributed to the community source**, not independently proven. For the investigation 469, the modified fragment should stay out of the canonical crypts; it is not necessary to solve the entire history of the domain to avoid using it as an official clue.

## Recommended changes to the plan

1. Separate external source of attestation from unpublished external text for testing. Exact reuse, mounting for reasons and prior exposure need to be audited before calling any holdingout sample.
2. Organize by modality, source and time, without automatically assuming that all NPC/developmental numbers use code by word, or that all belong to a single system distinct from the books.
3. Keep community glosses as hypotheses with provenance and alternatives. Leave an entire source out of adjustment and look for external predictions; phrases already used to invent the table do not validate that same table.
4. Do not select a survey translation from the thematic context or use Chayenne emoticons as plaintext. Context restricts hypotheses, but does not solve ambiguity by itself.

This was a source audit and reuse, not a new translation attempt. No code has received new meaning. Metadata, counts, sources and limitations are in the associated JSON.
