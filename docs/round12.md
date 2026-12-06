# Twelfth round: same digits, but not the same codes

**No translation has been found.** The 137 digits of Kharos have exactly the same histogram of Hellgate's ID22 book, also catalogued in the Isle of the Kings. However, there is no way to write Kharos by exchanging exactly the 70 imported codes from that book, even allowing the omissions to change from zeros. Two independent algorithms agree on incompatibility.

## Track, source and boundaries

The review of [The Hellgate's Averages](https://www.tibiasecrets.com/article166), by Bacca Chewie, motivated to check the relationship between the two books. We recalculated the original data without accepting the semantic conclusion of the publication. Equality of means alone does not demonstrate equality of histograms; in this pair, the strongest equality actually occurs:

|Digit|0|1|2|3|4|5|6|7|8|9|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Counting in each book|6|24|15|4|9|18|15|17|17|12|

Both have 137 digits and sum 645. Among the 70 texts, ID22 is the only one with this histogram of Kharos. The [indexed transcript of the book 6512889672](https://tibia.fandom.com/wiki/6512889672_%28Book%29) coincides with the 137 digits and assigns locations in Hellgate and Isle of the Kings. It is a transcription concordance, without authenticating capture in the client, chronology or source independent lineage.

This is a clue known in literature, now reproduced in this investigation. It is not discovered of a new text or a key. Equality preserves only the frequencies of digits and admits many permutations incompatible with the imported intermediate layer.

## Frozen hypotheses

The book ID22 has 70 codes provided, eight occurrences with initial zero and three omissions. Its alignment with digits is unique. Before executing the new parses, we fixed two hypotheses on `data/conserved_code_protocol.json`:

1. **Conservation of codes and written forms:** each token of the origin is reused exactly once, with the same digits and omissions; changes the order.
2. **Coding only:** Each source code is reused exactly once; each 0 d code can preserve or omit its zero.

In the second hypothesis, the length of 137 digits requires exactly three omissions in any order of 70 codes, but their positions are not given to the parser. New codes, exchanges between homophones, internal reversals, deletions or additional inserts are not allowed. We do not assume that the given code is an English letter.

All the game data, including the histogram ratio, were already exposed before freezing. Kharos enters the parser only as raw, without a target sequence of English codes or punctuation. The number and inventory of the codes come from the hypothesis of conservation of the **origin**.

## Algorithms and independent verification

The first method uses exact dynamic programming. Its state contains the raw position and how many copies of each item of the origin can still be used. Transitions consume only permitted written forms that match the next segment of the target. All compatible alignments of the origin are considered, with equal inventory deduplication.

One million states is the limit set. Reaching it returns **inconclusive**, never incompatible. For outputs, we save up to different 256 streams; incomplete enumeration prevents claiming uniqueness. We count omission/segmentation paths, which can share the same sequence of codes.

The independent method does not use this recurrence: it lists the positions of the tokens of a digit between the 70 tokens of the target. They are `C(70,3) = 54.740` possibilities. Each determines a parse raw; we compare its inventory with that of origin. The independence is of implementation of the mechanical test, not semantic validation or external source of plaintext.

## Positive: ability to regain true conservation

We generate 30 permutations of ID22, tokens with preserved written forms, and 30 after redistributing their three omissions between the eight eligible occurrences. Each construction has a true known sequence. They are mechanical controls derived from a single origin, not 60 English messages or independent samples of the game.

The feasibility gate requires accepting all relevant positives with full count. The separate recovery gate requires a complete, unique and accurate output at least 27/30. Accepting a possibility is not enough to recover the true sequence.

|Positive condition|Template|Full Viables|Exact single recoveries|
|---|---|---:|---:|
|Change written tokens|Store Codes and Forms|30/30|28/30|
|Change written tokens|Store Codes|30/30|28/30|
|Redistribute omissions and exchange|Store Codes|30/30|28/30|

The three pertinent gates pass. As a diagnosis, keeping written forms does not accept any of the 30 controls with redistributed omissions; this model was not required to accept them. The two ambiguous cases in each relevant condition are not counted as semantic errors or meaningless texts.  Gate qualifies only this provided origin/inventory scenario.

## Kharos: rejection of both hypotheses

|Template|Result|States examined|Full count|
|---|---|---:|---|
|Store Codes and Forms|Incompatible|2|Yes|
|Store codes, free omissions|Incompatible|177|Yes|
|Independent number of omissions|0 solutions in 54.740 standard|—|Yes|

There is a simple contradiction to the first model: the beginning of Kharos is `5159...`. The only written form of the origin that can start this text is `51`. After it, no available written form can start `59...`. The most permissive model needs the full search; it also does not find parse.

There was no subsequent relaxation, readjusted key, or choice for apparent words. The display gate of a fixed V4 reading was not triggered: **There is no English code sequence or output for Kharos in this round**.

The result rules out only the exact permutation of the **codes imported from ID22** under these rules. Does not rule out digit permutation, code cuts, other codes for the same symbol, other tokenization, other message or other cipher. Nor does it show that the imported layer is false.

## Order controls and other corpus anagrams

99 digits and 99 blocks of eight over Kharos were executed, preserving their length and histogram. Both models reject them all. Thus, the target's inviability does not distinguish it from these controls and is not evidence of language absence. Positive tests establish that the code accepts true conservations when provided.

Among the 70 books there are five groups of two with equal raw histograms: `2/23`, `3/4`, `11/36`, `58/59` and `60/64`. We tested the two directions of each pair without giving the imported target sequence to the parser. No pair has the same histogram of the imported codes.

Nine of the ten directions are incompatible with both models. In the direction 58→59, both find a unique stream of **139 codes**, while the imported reconstruction of 59 has **138**. The alternative stream also produces another sequence of labels of the layer 14. This does not allow you to decide what the author's stream is; it shows that uniqueness under a strong hypothesis does not authenticate the hypothesis or automatically transfer the published layer. We have not produced an English reading of this case.

## External material: Your True Colour

The source search also identified a gap in our inventory: the question 10 of the official article [Your True Colour](https://www.tibia.com/news/?fbegind=9&fbeginm=1&fbeginy=2012&fendd=8&fendm=2&fendy=2012&flist=01011111&id=1975&subtopic=newsarchive), by 8/2/2012, contains `78567 34334 989 135 65142`. The search in the official domain returns the question and its four alternatives; the direct opening of the page by the web tool returned 403. The numerical transcription is also in an indexed mirror of the Tibia Portal. We recorded this difference of access.

No five or more digits of this sequence of 21 digits appears in the books; there is a 4-gram shared between your 18 windows. This does not establish transformed independence or other encryption system. The sequence was already public and examined upstream, so it is not a semantic blind holdout. The alternatives of the quiz are possible reactions; they do not provide an explicitly attested translation for the issue.

The book `74032 45331` remains a candidate for secondary transcription: the index confirms its title, but the page remained in 403 and its body was not independently inspected. We did not promote this content the new canonical evidence or translation. The record is in `data/source_review_round12.json`.

## Decision and reproduction

Register as negative the mechanism to store the inventory of ID22 codes to read Kharos. Do not add free exchanges, deletions or anagrams until a read appears. Digit equality remains useful to test a future explicitly proposed transposition rule or serialization; it does not choose this rule alone.

Semantic priorities continue to be an attested external equivalence or an independent code formation rule. Historical collection of matrices remains open; we did not get another capture in this round. None of the four main pending deliverables has come to completion.

```sh
make round12
make test
```

The verifier reproduces all positive 60, the 198 controls, the actual ten pairs and the 54.740 enumeration standards. It also tests the independent implementation in four positive controls to prevent a false routine that always returns zero solutions. Unit tests include confrontation with small exhaustive enumeration, ambiguous omissions and boundary treatment. Complete results: `results/conserved_code_experiment.json`.
