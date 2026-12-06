# Second round: Hellgate matrices modulo 29

This experience addresses a domain in which **both** the given matrices are invertible. The 29 modulo was not deduced from lore: it is a concrete hypothesis, pre-specified before observing the outputs of this round. The fixed alphabet is `ABCDEFGHIJKLMNOPQRSTUVWXYZ .?`, with 0–28. indexes

## Model and grid

The score does not erase score to approximate the output of English words. We train tetragrams on the 29 symbols in the first 80% of *Alice*, frozen external reference. We transform characters that do not belong to the alphabet into space, collapse consecutive spaces, preserve points and interrogations. We use additive smoothing 0,01. So inappropriate scoring sequences are penalized by their own external probability; they do not earn scores because they are omitted. The final 20% are positive control, not model training.

The fixed grid has **320 candidates**:

- earlier and later matrices;
- column or line vector convention;
- direct or reverse operation 29 modulo;
- five layers: individual digits; raw digits pairs with 0/1 offsets; restored two-digit codes; intermediate symbols;
- input bases 0/1, subtracted before modular reduction;
- 0–3 offsets symbols per book.

The intermediate labels are converted by A=0...Z=25 and the `*`=28 mask; this convention does not transform labels into true letters. Code values larger than 28 are explicitly reduced modulo 29. Each book starts a new phase; there are no blocks crossing books. Incomplete tails are discarded in sorting, without inserting padding. The score is average of the log 10 of tetragrams, weighted by number of windows, without windows between books.

## Selection and controls

Only the 68 discovery books choose the candidate. The selected one is scored in the books 20 and 54, the held-out component of 61 codes. There is no literal sharing of 16 digits with discovery, but smaller and transformed repetitions can remain. The two books held-out are correlated, and the intermediate layer has been imported from research that has already seen the entire corpus. There is no semantically independent prospective test here.

Each of 39 replicas shuffles blocks of eight values **by book and per layer**, preserving internal order, lengths and frequencies. The same complete grid is optimized again in discovery; then the held-out score is compared with the held-out score of this selection. The layers are controlled separately, not a joint generating simulation of digits and codes. The null preserves many local motifs, but not all long fragments or exact bigram counts. The minimum resolution of empirical p is 0,025.

## Implementation and positive controls

The inversion uses the adjunct and inverse of the determinant modulo 29. A 257 snippet held-out English characters is encrypted and deciphered with the two matrices in both guidelines. 1–3 tails characters can be explicitly preserved without cipher in the roundtrip helper; this is a declared test convention, not a key or rule discovered for the books. Tracking in the result records how many blocks were encrypted and how many characters were not.

Four tests verify exact recovery with irregular scores and lengths, absence of implicit padding in screening, sensitivity of the external English score and grid/normalization enumeration. The structured result contains all 39 replicas, winning candidates and complete held-out outputs.

```
python scripts/hill29_experiments.py --nulls 39
python -m unittest discover -s tests -p test_hill29.py -v
```

No score or p of this screening constitutes a certified translation. The grid failure does does not rule out all mod 29, ciphers other alphabet orders, extra layers or any arbitrary algorithm.

## Result executed

The selection chose the later matrix, row, forward operation, layer `digits1`, base 0 and offset 1. Score in discovery **-7.002258**, in holdout **-7.015629**. The empirical p is **0.475**: no convincing advantage over block control. The held-out English control has score **-3.671481**, versus **-6.679836** shuffled. All four positive roundtrips were exact; four automated tests passed.

Reserved outputs from the selected candidate:

```
20: HEHSC KTDTUUNKUSJZOR.MBPJESXOFYTUDTRJEGXNPFKKBPY.GEPXOKUU LL
54: NKUSJZOR.MBPJESXOFYTUDTRJEGXNPFKKBPY.GEPXOKUU LLPIDXNXKK
```

None of these outputs are consistent English. Result **NO_VERIFIED_TRANSLATION**, limited to the declared grid and scorer.
