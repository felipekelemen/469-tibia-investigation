# First battery: Hellgate arrays

The matrices are those provided by the user. Their historical date and origin need to be demonstrated separately; these tests do not authenticate the matrices.

## Shown mathematical result

| Matrix | Whole Determinant | mod 10 | mod 26 | mod 27 | mod 29 | mod 256 |
|---|---:|---|---|---|---|---|
| Earlier | −7 | invertible | invertible | invertible | invertible | invertible |
| Later | −18 | singular | singular | singular | invertible | singular |

An entire matrix is invertible m module exactly when gcd(det,m)=1. Therefore, the later matrix **is not a reversible standard Hill key** in the full domains mod 10, 26, 27 or 256. This is does not rule out a function restricted to a subset, a different module or a composition with additional layers. The old one satisfies this necessary condition, which by itself does not show cryptographic use.

Constructive example in A=0, modulo 26: the later transforms both AAAA ([0,0,0,0]) and NNAA ([13,13,0,0]) into AAAA. Therefore, at least these two distinct blocks are indistinguishable without external information.

## BEHOLDER, BONELORD and 3478

BEHOLDER was encoded with the old and BONELORD with the later, in blocks of four letters, modulo 26, A=0 and A=1, vectors column and line. The complete numerical vectors are in `results/matrix.json`. The two names do not produce the same cryptogram at the column convention for either base.  This rejects only this specific equivalence, not a historical relationship or equivalence under a different algorithm.

Treating 3478 as the four-digit vector [3,4,7,8], direct images were computed in all five modules and inverses when they exist. A block of four Hill symbols continues to contain four symbols. It cannot produce eight-letter BEHOLDER or BONELORD without an additional expansion rule. Treating 3478 as an integer or concept identifier requires another model and is not refuted by the test.

## Limited corpus search

The `sources/s2ward/books.json` file is identified by SHA-256 in the result. Predefined combinations were examined 144: matrix, orientation, direct/inverse direction (only if valid mod 26), groups of one or two digits, all of the digits and block alignment offsets, input bases 0 and 1. Outputs use A=0, Z=25. Input values ≥26 are explicitly reduced modulo 26. No fillout: incomplete suffixes are discarded and the amount of digits taken is recorded. Blocks do not cross books.

The score is the fraction of positions that coincide with the common English 26 trigrams fixed in the code. It is not a coherent English detector. Each of the 39 controls independently shuffles the digits **within each book**, preserving exact length and frequency. The entire search is repeated and the maximum is used: this controls the selection between the 144 variants for this null.

The maximum observed was 0,00445355, against maximum controls between 0,00240429 and 0,00384686; empirical p = 1/40 = 0,025, the minimum resolution of this test. This evidences structure destroyed by shuffle, **not a translation**. Long repetitions in the corpus can repeat the few favorable trigrams and are a concurrent explanation. Controls do not preserve these fragments and books cannot be considered independent observations.

Additional controls change the interpretation of this first sign:

| Null (39 replicas each; selection of the maximum repeated) | p empirical |
|---|---:|
| Individual shading of digits per book | 0,025 |
| Global bijective change of 0–9 labels | 0,275 |
| 16 block shuffle digits per book | 0,375 |

Global permutation preserves exactly all the equalitys, repetitions and overlaps of the corpus, as well as the spectrum of frequencies; it changes which label has each frequency. Block control preserves exact counts of the digits and internal motifs to the blocks; it includes in the permutation possible short final block, so it does not preserve all boundaries/alignments or complete modules. Seeds: 3478 and 160469, respectively. In both, the observed advantage is no longer rare. There is no evidence in this essay that the numerical values of the matrices/digits produce English; the signal against scrambled individual digits is compatible with the existing repetitive structure.

Prior to the best candidate, former transposed/direct, a digit, base 1:

```
HVPREEIKREOSJNTIABZAEAUFYKISVACTIJPGSBSRDQFNUMWMCRAQIJWIAYDPOXDEBXHIYNAMCRTNOMVNLULQHYJJFOKYNTXTSCBPFGFRBEKUHKWKSZWSDBUGWWCBVHLJIIUOIQIIWVWNUPMS
```

No output was promoted translation. This essay explores the entire corpus: **does not claim semantic validation in holdout**. A new hypothesis adjusted to these outputs needs to be built on discovery data and evaluated in independent fragments, with more demanding English criteria and controls that preserve the structure of repeated modules. Counting of executed candidates is not evidence of semantic progress.

## Reproduction and testing

```
python scripts/matrix_experiments.py
python -m unittest discover -s tests -p test_matrix.py -v
```

Four tests passed: reference vector Hill ACT→POH, inverse in composite modules with roundtrip, rejection of singular matrix and absence of implicit padding.  They are tests of the algorithm and its conventions; they do not validate any linguistic interpretation. The family does not include all permutations, polyalphabetic keys, token grammars or any arbitrary algorithm.
