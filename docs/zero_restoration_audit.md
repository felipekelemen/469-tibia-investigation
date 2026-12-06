# Audit of restored zeros and ambiguity of original digits

**The imported layer is mechanically consistent, but still does not specify a self-sufficient decoder of an unpublished raw sequence.** The experimental pipeline receives the codes already tokenized and restored. In this audit we do not use English to choose a segmentation, nor do we produce translation.

## Two different questions

1. **With the fixed imported code sequence**, in which occurrences its initial zero was omitted? The previous audit had found nine books with two or more possible omission positions for the same stream.
2. **Without fixing the codes**, how many targeting paths are compatible with the raw digits and the permissive rule of zeros? Here the 70 books have multiple paths. This does not contradict the result of nine books: it is a larger space of models.

The codes and positions provided reproduce exactly the original 70 texts. This checks the roundtrip conditioned to the imported input; it does not identify which original rule or which segmentation should be applied to a new text containing only digits.

## Code omissions

In the imported streams there are 634 occurrences of 00–09:195 codes omitted zeros and 439 preserved. The counts below use a choice of alignment registered in `normalized_books.json`; in the nine ambiguous cases we did not assign authorship to this choice.

|Code|Events|Zero omitted|Zero preserved.|Observed action|
|---|---:|---:|---:|---|
|00|120|4|116|mixed|
|01|86|21|65|mixed|
|02|8|0|8|always preserved|
|03|65|23|42|mixed|
|04|93|20|73|mixed|
|05|53|12|41|mixed|
|06|58|37|21|mixed|
|07|50|50|0|always omitted|
|08|58|20|38|mixed|
|09|43|8|35|mixed|

Only 02 and 07 have a deterministic action in this transcription; this does not prove a universal rule in new data. The variety of actions in the other codes may come from context, borders, other imported tokenization or alignment. We do not declare that 195 zeros have been deliberately removed by the creators for a cryptographic purpose.

## Enumeration of all rules that depend only on the code

A policy in this class decides, for each of the ten codes 00–09, always omit or always preserve its first zero. They are 2^10=1.024 policies. To avoid interpreting an ambiguous annotation as a fact, we directly verify the serialized string against the raw digits, without consulting annotated omission positions.

We kept the 68 discovery books and the two held-out out of the setting. No policy reproduces all the 68 discovery streams; therefore no one reproduces all the 70 with these same imported codes.

As an approximate baseline, we choose the policy that maximizes the number of exact books in discovery, disengages by the smallest absolute error of lengths and then by the numerical mask. It omits 06/07/08, hit 10/68 discovery books and 1/2 held-out. It is not a validated serializer and does not explain the remaining streams. We do not choose policy by looking at the held-out.

**Essential scope:** This exclusion maintains the sequence of 5.729 fixed codes.  If it can change freely, the policy of omitting zero from all code 0 d trivially represents any digit string by individual tokens 0 d. It produces another stream, shows neither published reconstruction nor a translation. The non-rules out enumeration contextual serializers, border rules, additional keys or algorithms.

## Dynamic counting without provided codes

For each position, the permissive model allows:

- consume two digits when the pair is in the inventory imported from 99 codes;
- consume a `d` digit as `0d` code, removing its initial zero.

Dynamic programming counts all paths with arbitrary integers, without sampling, adjusting English or imposing 5.729 tokens. It also obtains witnesses with minimum and maximum tokens and checks their roundtrips. We do not cross book borders.

All 70 texts have more than one path. The smallest number per book is **14.930.352**; the largest is approximately **2,00387×10^61**, fully registered in JSON. Adding the books, the smallest paths have 5.652 tokens; the imported sequence has 5.729; the largest have 11.263, a token 0 dpor digit. This illustrates the flexibility of the model, does not identify the true segmentation.

We count **border/mission paths**, not necessarily distinct code sequences. For example, raw `001` with inventory `00,01` admits:

```text
[00,01]     escrito como 0|01
[00,01]     escrito como 00|1
[00,00,01]  escrito como 0|0|1
```

There are three paths and two code sequences. Nor are English plaintext counts, messages or keys. The result does not prove no message: a correct contextual/linguistic algorithm could reduce the interpretation space. This algorithm still needs to be specified and validated in new digits without providing the correct intermediate response.

## Verification and consequence for the mission

Three positive checks are embedded in the script: raw `12345678` has 34 steps segmentations 1/2 with valid pairs (Fibonacci 9), minimum 4 and maximum 8 tokens; empty entry has an empty path; the case `001` distinguishes sequence paths. Each witness of all books has exact roundtrip. All imported codes have length between minimum and maximum calculated.

Reproduction:

```sh
python scripts/zero_restoration_audit.py
```

`results/zero_restoration_audit.json` contains hashes, code counts, 68/2, division policies, gross forecasts of the reserveds and counts/witnesses per book. The audit is structural, without new search for key or translation. The status is `RAW_DECODER_NOT_IDENTIFIED_NO_VERIFIED_TRANSLATION`: qualifying replacement with true provided tokens is a useful step, but does not meet the goal of translating unpublished raw sequences of 469.
