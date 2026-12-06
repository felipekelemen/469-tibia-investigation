# Code table geometry — second round

Question: Does a simple two-digit arithmetic function, including operations with Hellgate matrices, explain exactly the imported intermediate map? 53 predefined functions were tested: sum, product, XOR,AND,OR,absolute difference, sum of squares, product+sum, unordered pair, 4×4 queries by residual 4 modulo and bilinear forms of four-bit binary vectors of digits under the old/posterior matrices and their transpositions. Bilinear forms use low/high bit orders and 10,14,26,29,100. modules

For each function, we group the 99 codes by their value. If a group contains different labels, **no** deterministic replacement table that receives only this value can reproduce the entire map. The minimum error is calculated by choosing the most frequent label of each group. We do not infer that the label names are true letters.

None of the 53 functions explains all 99 codes:

| Function | Minimum number of incompatible codes |
|---|---:|
| Unordered pair of digits |1|
| Sum of squares |7|
| Product+sum |19|
| Product |27|
| Best function derived from skulls in this grid |59|

The structure of almost symmetry is already visible on the map:19→I and 91→N are an explicit exception;39 is absent, so we cannot assign it value by symmetry. Unordered pair defines 55 distinct values, a high-capacity table, and not a short translation algorithm. It hits 98/99 entries by adjusting the entire table, but covers only 88 entries in leave-one-code-out test, of which 86 correct. This is not book holdout, much less English validation.

999 permutations of labels preserve their multiplicities and repeat the selection of the maximum among all functions. The maximum observed 0,989899 exceeds the average of zero maximums 0,602795 and its maximum 0,676768, p=0,001. This demonstrates geometry in the imported **table**, no meaning or authorship. The functions of skulls fail to reproduce it exactly in the declared conventions; they do not exclude other representations, functions or layers.

Reproduction: `python scripts/map_geometry.py`. Three tests verify incompatible collisions, positive control of deterministic table and bilinear values in base vectors that distinguish matrix orientation.
