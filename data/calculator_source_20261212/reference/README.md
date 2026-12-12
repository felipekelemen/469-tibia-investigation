# Verification kit

Companion to the paper *The Hellgate books of Tibia's bonelord language "469" are cut-up output of the Windows 98
Calculator* (Gustavo Marthos and Claude, version 1.0, 10 December 2026).

## What is here

| File | What it is |
|---|---|
| `verify_469.py` | Recomputes the chain `1 → tan → sin → dms → ln` and reproduces the main numbers of the paper: Tables 1 and 2, the counts of Section 5.3 and the reading of Figure 2. Python 3.8 or newer, standard library only. |
| `hellgate_books.json` | The 70 distinct texts of the Hellgate library (11,263 digits). |
| `expected_output.txt` | What the script printed when we ran it. Yours should be identical: the random seed is fixed. |
| `screenshots/` | The Windows 98 Calculator experiment of 9 December 2026. |
| `LICENSE.txt` | Licence of the script. |

## Run it

```
python verify_469.py            full run, one or two minutes
python verify_469.py --quick    fewer control trials, a few seconds
```

## Check it by hand, without the script

1. Open `https://copy.sh/v86/?profile=windows98` and wait for Windows 98 to start.
2. Start → Programs → Accessories → Calculator.
3. With the Calculator window active, type `1`, `t`, `s`, `m`, `n` on the keyboard and read the display after each
   key. The letters are the Calculator's shortcuts for tan, sin, dms and ln. This is exactly what we did.
4. Search `hellgate_books.json` for `576512889521972` (from the tan value) or `3646724353452756019` (from the ln value).

The same keys can be clicked with the mouse after choosing View → Scientific, with "Deg" selected. We did not try that
route, because our automated session could not operate the menus of the emulated system.

The Calculator of Windows 11 gives the same numbers with 31 or 32 digits; the one in Windows 98 shows the 33 that are
in the books.

## About the data

- The file holds the texts as digit strings. `id` is only a label used in our own files. To cite a book, give its
  first digits; `first10` is enough for all but three pairs of books that begin alike, where more digits or the
  length are needed.
- The transcription is the one that circulates in the public repositories about 469, which all descend from the same
  community transcription. We compared it with two early revisions of the TibiaWiki page: that of 23 November 2004
  has 69 of the 70 texts and that of 23 January 2005 has all 70, every one identical digit for digit.
- The library has 71 books on its shelves and 70 distinct texts; one text appears twice.
- Tibia and its in-game texts belong to CipSoft GmbH. The digits are reproduced here only so that the result can be
  checked.

## About the screenshots

| File | Shows |
|---|---|
| `0_windows_version.jpg` | The version window of the emulated system |
| `1_tan.png`, `2_sin.png`, `3_dms.png`, `4_ln.png` | The display after each key |
| `4_ln_full_screen.jpg` | The whole emulator window after the last key. The Calculator is in Standard view; see above |
| `5_system_files_dates.jpg` | A directory listing of the emulated system, with the dates of its files |
| `control_1_over_7.png`, `control_pi_over_2.png`, `control_ln_2.png` | Three other results, all with 33 significant digits |

Limits of the experiment: it is an emulator with a Windows image provided by a third party, the program file was not
checked against a reference copy, the digits were read from these images, and no other old version of Windows was
tested. A run on Windows 98 installed from original media would close the question.

## Licence

The script is released under the MIT licence (`LICENSE.txt`). The paper and this text are released under CC BY 4.0.
The book texts are not ours to license (see above).
