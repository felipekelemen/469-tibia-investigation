# Provenance: when each step was reached, and what these records can prove

Companion to the paper *The Hellgate books of Tibia's bonelord language "469" are cut-up output of the Windows 98
Calculator* (Gustavo Marthos and Claude). All times are UTC.

## Summary

| Time (UTC) | Step | Where the time comes from |
|---|---|---|
| 2026-12-06 21:56:03 | Forum post with a SHA-256 hash and no method (tibia.com thread 5004019; 22:56:03 forum time, CET) | public page |
| 2026-12-08 04:57:59 | First entry of our analysis session | session log |
| 2026-12-08 05:07:25 | The cross-match against the whole OEIS returns A019899 (tan 1°), 15-digit run | session log, entry 370; the output file was created at 05:07:24 |
| 2026-12-08 05:09:51 | Pieces of tan 1° located in the books | session log, entry 414 |
| 2026-12-08 05:17:23 | `sin` of the previous value identified; the book 0174648349 read as pieces of A and B | session log, entry 614 |
| 2026-12-08 05:20:28 | `dms` and `ln` identified; the chain is complete | session log, entry 694 |
| 2026-12-08 06:32:20 | Report of the independent re-implementation written | file time |
| 2026-12-08 07:15:02 | "33 significant digits, rounded" established | session log |
| 2026-12-09 04:55:18 | First use of the Windows 98 emulator | session log |
| 2026-12-09 05:02:57 | Screenshots of the Calculator saved | file time |
| 2026-12-10 14:07:36 | Reddit post by u/001745506493 publishes the chain (captured by a public archive at 14:07:59) | public page |

From the completion of the chain in our records to the Reddit post: 56 hours and 47 minutes.

## What these records are, and what they are not

- They are an AI session log and files on the first author's computer. The log is written by the Claude Code
  application as the session runs; each entry carries its own timestamp.
- **They were not timestamped by any third party.** Local file times and a local log can be altered, so they do not
  prove priority to someone who has no reason to trust us.
- Nothing from this work was published, deposited or hashed in public before the Reddit post. On 8 December the first
  author decided to keep testing before publishing.
- Priority of publication therefore belongs to the Reddit post. What we state is that our derivation did not depend on
  it, and this file documents that as far as our own records can.
- The session log itself is not published, because it contains private material unrelated to this work. The excerpts
  below are the program outputs recorded in it at the times listed, copied without changes. They are in Portuguese,
  the working language of the session.

## Excerpts from the session log

### Entry 370, 2026-12-08T05:07:25.067Z: output of the OEIS cross-match

```
OEIS: 402,464 sequencias, 60,323,780 digitos concatenados (2s para ler)
cruzamento em 55s

[real] casamentos >=10 digitos: 9; histograma por comprimento: [(10, 7), (11, 1), (15, 1)]
    15  A019899  576512889521972
    11  A019899  88952197278
    10  A187293  2857751121
    10  A134692  5121648343
    10  A077419  4145452295
    10  A066570  1601345158
    10  A035952  1801894521
    10  A025056  8943144545
    10  A019899  5857651288

[espelho] casamentos >=10 digitos: 6; histograma por comprimento: [(10, 6)]
    10  A398554  1915719591
    10  A338730  5343106138
    10  A310676  4981081191
```

"cruzamento" = cross-match; "casamentos" = matches; "espelho" and "isca" are the two control runs (corpus reversed,
and decoy corpora).

### Entry 414, 2026-12-08T05:09:51.725Z: pieces of tan 1° found in the books

```
tan(1 grau) = 0.0174550649282175857651288952197278243141015888398752769047114271021048

[A] trechos de tan(1 grau) presentes no corpus (maximais, >=5 digitos):
   digitos  5-10 (len  6): 550649   ocorrencias=11 em 11 livros
   digitos 11-15 (len  5): 28217   ocorrencias=15 em 14 livros
   digitos 15-23 (len  9): 758576512   ocorrencias=3 em 3 livros
   digitos 16-25 (len 10): 5857651288   ocorrencias=1 em 1 livros
   digitos 18-32 (len 15): 576512889521972   ocorrencias=2 em 2 livros
   digitos 24-34 (len 11): 88952197278   ocorrencias=4 em 4 liv
```

### Entry 614, 2026-12-08T05:17:23.582Z: A and B, and the book 0174648349 read as their pieces

```
A = 0.0174550649282175857651288952197278243141015888
B = 0.0003046483494343508167090421595611452801439411

livro 21 (63 dig, 45 cobertos):
[A1:0174][B7:64834943435][A11:28217]78304[A18:576512889521972]51[B18:0816]58[A5:550649]911800364

livro 11 (281 dig, 105 cobertos):
[B25:042159561]51353478019[A23:2889521]6019936467[A3
```

### Entry 694, 2026-12-08T05:20:28.226Z: the keys after tan, scored by the pieces found in the books

```
semente 1.0
  tan    -> 0.0174550649282175857651288952197278243141   pontos=26 [(4, '550649'), (14, '758576512'), (15, '5857651288'), (17, '576512889521972'), (23, '88952197278')]
  sin    -> 0.0003046483494343508167090421595611452801439   pontos=22 [(1, '304648'), (3, '464834943435'), (9, '94343508'), (11, '3435081'), (21, '904215956'), (22, '042159561'), (28, '561145')]
  dms    -> 0.0001096734057963662940152551774420123008518   pontos=12 [(2, '096734'), (3, '967340579'), (8, '05796366'), (18, '401525517')]

melhores continuacoes (1 e 2 teclas):
   31  ln             911800364672435345275601996847708914  [(1, '91180036467243'), (7, '3646724353452756019'), (20, '7560199684770')]
   26  deg asin       174550649282175857651288952197278243  [(4, '550649'), (14, '758576512'), (15, '5857651288'), (17, '576512889521972'), (23, '88952197278')]
   22  frac deg       30464834943435081670
```

"semente" = seed; "pontos" = score; "melhores continuacoes" = best continuations.

## Files from those hours

Creation and modification times as recorded by the file system (NTFS), and the SHA-256 of each file as it is today.
Three of the output files are copied unchanged into `original_outputs/`.

| File (path inside our working folder) | Created | Modified | Bytes | SHA-256 |
|---|---|---|---|---|
| `analise/01_corpus.py` | 2026-12-08 05:02:49 | 2026-12-08 05:02:49 | 3703 | `3a9390d54ef8fdb206fa16abbb3491566ccdb41d540b6aa83b53dde6cdec0d9a` |
| `analise/04_oeis.py` | 2026-12-08 05:06:26 | 2026-12-08 05:06:26 | 2276 | `7ba4a811822d3ca18feee1faca511ada253f482f687875d80e3993c81ae000e3` |
| `analise/saida/04_oeis.txt` | 2026-12-08 05:07:24 | 2026-12-08 05:07:24 | 1249 | `3f86735282aeed70906544c8e23c2f313bd05b651b6b507661bf379b5314d4d8` |
| `analise/saida/05_calculadora.txt` | 2026-12-08 05:09:51 | 2026-12-08 05:09:51 | 4002 | `0590f0189759b3f96181597391e5b83db8ce8c0b84fabdb7b125b5ecca10bb7a` |
| `analise/06_ladrilho.py` | 2026-12-08 05:11:42 | 2026-12-08 05:12:12 | 6355 | `c1e3224c3638ed17e2455e1c9ac680e5825ed2415f74ca4b44ba0581a78b1c0f` |
| `analise/saida/06_ladrilho.txt` | 2026-12-08 05:12:03 | 2026-12-08 05:12:29 | 4732 | `603fcde126d2adcb0d2844425a5e4f39b9e00677d05ec450672fac9f4e734c90` |
| `analise/10_cadeia.py` | 2026-12-08 05:20:26 | 2026-12-08 05:20:26 | 4657 | `8eb1fd427ee99505acda717ab7777675c67af7e7ca5bf455e1f61fbbce5e5ed8` |
| `analise/saida/11_cadeia.txt` | 2026-12-08 05:20:50 | 2026-12-08 05:20:50 | 1611 | `64af1b64a3f5d77f2aad9621e5e92585a629261f622dd020e5fefc81fe0ab86b` |
| `analise/saida/08_cobertura.txt` | 2026-12-08 05:19:04 | 2026-12-08 05:19:04 | 888764 | `7a7df2696edda632090077d6fa96d864b2433294d1cc4444813438be11027626` |
| `analise/saida/12_sementes.txt` | 2026-12-08 05:21:16 | 2026-12-08 05:21:16 | 3373 | `c79a65f23f0d436278419caa831b5ae6e5b19adf0d76c95d35f4c0332e9d9702` |
| `pesquisa/verificacao_independente.md` | 2026-12-08 06:32:20 | 2026-12-08 06:32:20 | 26595 | `6f8164b826b03ce0c78298b89e70a3fd12932aa35a85d2fcc9787681e8590da5` |
| `pesquisa/anterioridade.md` | 2026-12-08 06:04:39 | 2026-12-08 06:04:39 | 23449 | `832be2764fbcb894d0ee1f7c77b6377c84c96ff1bf08eb8fff07ca5d8fa6b1cb` |
| `pesquisa/evidencia_calc_win98/1_A_tan.png` | 2026-12-09 05:02:57 | 2026-12-09 05:02:57 | 11257 | `b15175c839c22cf90d89a5dc638133b7c45677d69bc7ed5ab2602c07f29fa602` |
| `pesquisa/evidencia_calc_win98/2_B_sin.png` | 2026-12-09 05:02:57 | 2026-12-09 05:02:57 | 11780 | `cdd956c2480c613110b45259ddd54723ea6e79348954c71335700765fd4a5074` |
| `pesquisa/evidencia_calc_win98/3_C_dms.png` | 2026-12-09 05:02:57 | 2026-12-09 05:02:57 | 11760 | `958540acf9e20fd5506a6e5861f2cc97ad9e17b43ee079f97d984088e803ea69` |
| `pesquisa/evidencia_calc_win98/4_D_ln.png` | 2026-12-09 05:02:57 | 2026-12-09 05:02:57 | 11311 | `41c3c313fce325b4ffee64bfbde6096623ecdc818929c30098343b99a6ce7131` |
| `pesquisa/evidencia_calc_win98/4_D_ln_tela_inteira.jpg` | 2026-12-09 05:02:57 | 2026-12-09 05:02:57 | 67793 | `45fa828ac8300c32c5963984620f9bb2daf7a593d8c3d8aecd4a76a6fa624e31` |
| `pesquisa/evidencia_calc_win98/LEIA.md` | 2026-12-09 05:12:38 | 2026-12-09 05:12:38 | 5764 | `0eb496dfebe51673681a0d293acde7d16b46bffffb3f383e23567f85fd095ef1` |
