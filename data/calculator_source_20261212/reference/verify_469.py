#!/usr/bin/env python3
"""verify_469.py

Reproduces the main numbers of the paper

    "The Hellgate books of Tibia's bonelord language '469' are cut-up output
     of the Windows 98 Calculator"  (G. Marthos and Claude, December 2026)

It needs nothing but the Python standard library (3.8 or newer) and the file
hellgate_books.json that sits next to it.

    python verify_469.py            full run, about one or two minutes
    python verify_469.py --quick    fewer control trials, a few seconds

What it does
  1. Computes 1 -> tan -> sin -> dms -> ln (angles in degrees) to 80 digits and
     rounds each value to 33 significant digits, which is what the Windows 98
     Calculator displays.
  2. Measures how much of the 70 Hellgate books is covered by pieces of those
     four digit strings.
  3. Runs two chance controls with a fixed random seed.
  4. Counts the endings that tell a 33-digit display from the alternatives.
  5. Checks the piece-by-piece reading of the book that begins 0174648349.
"""
import json
import random
import sys
from decimal import Decimal, getcontext, ROUND_HALF_UP
from pathlib import Path

getcontext().prec = 80
QUICK = "--quick" in sys.argv
HERE = Path(__file__).resolve().parent

# What the Windows 98 Calculator showed in our experiment (see screenshots/).
OBSERVED_DISPLAY = {
    "A": "0.0174550649282175857651288952197278",
    "B": "3.04648349434350816709042159561145e-4",
    "C": "1.09673405796366294015255177442012e-4",
    "D": "-9.11800364672435345275601996847709",
}


# ---------------------------------------------------------------- arithmetic
def arctan_inv(n):
    """arctan(1/n) by its Taylor series."""
    x = Decimal(1) / n
    total, term, k = x, x, 1
    eps = Decimal(10) ** -(getcontext().prec + 2)
    while True:
        term = -term / (n * n)
        k += 2
        step = term / k
        if abs(step) < eps:
            return total
        total += step


PI = 16 * arctan_inv(5) - 4 * arctan_inv(239)          # Machin's formula


def sin_cos(x):
    """sin and cos of x (radians) by Taylor series; x is small here."""
    eps = Decimal(10) ** -(getcontext().prec + 2)
    s, c = Decimal(0), Decimal(0)
    term, k = Decimal(1), 0
    while abs(term) > eps:
        if k % 2 == 0:
            c += term if k % 4 == 0 else -term
        else:
            s += term if k % 4 == 1 else -term
        k += 1
        term = term * x / k
    return s, c


def tan_deg(x):
    s, c = sin_cos(x * PI / 180)
    return s / c


def sin_deg(x):
    return sin_cos(x * PI / 180)[0]


def dms(x):
    """Decimal degrees -> degrees.minutes-seconds, as the calculator key does."""
    d = x.to_integral_value(rounding="ROUND_FLOOR")
    minutes_full = (x - d) * 60
    m = minutes_full.to_integral_value(rounding="ROUND_FLOOR")
    s = (minutes_full - m) * 60
    return d + m / 100 + s / 10000


def significant(x, n):
    """The first n significant digits of |x|, the last one rounded."""
    q = abs(x)
    mantissa = q.scaleb(-q.adjusted()).quantize(Decimal(1).scaleb(-(n - 1)), rounding=ROUND_HALF_UP)
    return str(mantissa).replace(".", "")


# ---------------------------------------------------------------- the chain
A = tan_deg(Decimal(1))
B = sin_deg(A)
C = dms(B)
D = C.ln()

# The digits as they would be copied from the display.  A is shown in fixed
# notation (0.0174...), so the zero after the decimal point is part of it; B
# and C are shown in exponent notation and D has no leading zero.
SRC = {
    "A": "0" + significant(A, 33),
    "B": significant(B, 33),
    "C": significant(C, 33),
    "D": significant(D, 33),
}
KEY = {"A": "tan", "B": "sin", "C": "dms", "D": "ln"}


def digits_only(display):
    mantissa = display.split("e")[0].lstrip("-")
    return mantissa.replace(".", "")[1:] if mantissa.startswith("0.") else mantissa.replace(".", "")


print("=" * 78)
print("1. The chain 1 -> tan -> sin -> dms -> ln, degrees, 33 significant digits")
print("=" * 78)
print(f"   A = tan(1 deg)   = {str(+A)[:48]}...")
print(f"   B = sin(A deg)   = {B:.50E}")
print(f"   C = dms(B)       = {C:.50E}      (C / B = {C / B:.6f})")
print(f"   D = ln(C)        = {str(+D)[:48]}...")
for k in "ABCD":
    same = SRC[k] == digits_only(OBSERVED_DISPLAY[k])
    print(f"   {k} ({KEY[k]:3s}) digits: {SRC[k]}   equal to the Windows 98 display: {same}")
    assert same

# ---------------------------------------------------------------- the books
BOOKS = json.loads((HERE / "hellgate_books.json").read_text(encoding="utf-8"))
TEXTS = [b["digits"] for b in BOOKS]
TOTAL = sum(len(t) for t in TEXTS)
print()
print(f"   corpus: {len(TEXTS)} distinct books, {TOTAL} digits")


def windows(strings, n):
    return {s[i:i + n] for s in strings for i in range(len(s) - n + 1)}


def coverage(texts, sources, n):
    """Share of the digits that lie inside a piece of n or more digits shared
    with one of the sources."""
    w = windows(sources, n)
    covered = 0
    for t in texts:
        mark = bytearray(len(t))
        for i in range(len(t) - n + 1):
            if t[i:i + n] in w:
                mark[i:i + n] = b"\x01" * n
        covered += sum(mark)
    return 100.0 * covered / sum(len(t) for t in texts)


def longest_run(source, texts):
    for n in range(len(source), 0, -1):
        for i in range(len(source) - n + 1):
            piece = source[i:i + n]
            if any(piece in t for t in texts):
                return piece, i + 1
    return "", 0


print()
print("=" * 78)
print("2. Coverage of the books by pieces of the four numbers")
print("=" * 78)
sources = list(SRC.values())
for n in (4, 5, 6, 8):
    print(f"   pieces of {n}+ digits: {coverage(TEXTS, sources, n):5.2f}% of the {TOTAL} digits")
for k in "ABCD":
    print(f"   {k} ({KEY[k]:3s}) alone, pieces of 4+: {coverage(TEXTS, [SRC[k]], 4):5.2f}%")
for k in "ABCD":
    piece, pos = longest_run(SRC[k], TEXTS)
    print(f"   longest run of {k} ({KEY[k]:3s}) found in a book: {len(piece):2d} digits, {piece} (from digit {pos})")

# ---------------------------------------------------------------- controls
print()
print("=" * 78)
print("3. Chance controls (fixed seed 469)")
print("=" * 78)
rng = random.Random(469)
N1 = 300 if QUICK else 10000
real = {n: coverage(TEXTS, sources, n) for n in (4, 6, 8)}
stats = {n: [] for n in (4, 6, 8)}
for _ in range(N1):
    while True:                                   # a relabelling with no fixed point
        perm = list("0123456789")
        rng.shuffle(perm)
        if all(perm[i] != str(i) for i in range(10)):
            break
    table = str.maketrans("0123456789", "".join(perm))
    relabelled = [t.translate(table) for t in TEXTS]
    for n in (4, 6, 8):
        stats[n].append(coverage(relabelled, sources, n))
print(f"   (a) the ten digits of the books renamed by a random permutation that moves")
print(f"       every digit; this keeps all repetition inside the corpus. {N1} trials.")
for n in (4, 6, 8):
    v = stats[n]
    print(f"       pieces of {n}+: real {real[n]:5.2f}%   renamed: mean {sum(v) / len(v):5.2f}%, max {max(v):5.2f}%,"
          f" trials reaching the real value: {sum(x >= real[n] for x in v)}")
N2 = 200 if QUICK else 2000
v = []
for _ in range(N2):
    fake = ["".join(rng.choice("0123456789") for _ in range(len(s))) for s in sources]
    v.append(coverage(TEXTS, fake, 4))
print(f"   (b) four random digit strings of the same lengths instead of A-D. {N2} trials.")
print(f"       pieces of 4+: real {real[4]:5.2f}%   random: mean {sum(v) / len(v):5.2f}%, max {max(v):5.2f}%")

# ---------------------------------------------------------------- 33 digits
print()
print("=" * 78)
print("4. Endings: a 33-digit rounded display against the alternatives")
print("=" * 78)


def count(s):
    return sum(t.count(s) for t in TEXTS)


true_D = significant(D, 40)
rows = [
    ("A, last 7 of the 33-digit display", SRC["A"][-7:]),
    ("A, the 11-digit run that reaches its last digit", SRC["A"][-11:]),
    ("B, last 6 of the 33-digit display", SRC["B"][-6:]),
    ("D, last 6 of the 33-digit display (rounded up)", SRC["D"][-6:]),
    ("D, the same place without rounding", true_D[27:34]),
    ("A rounded to 32 significant digits, last 6", significant(A, 32)[-6:]),
    ("B rounded to 32 significant digits, last 5", significant(B, 32)[-5:]),
    ("D rounded to 32 significant digits, last 5", significant(D, 32)[-5:]),
    ("A with a 34th significant digit, last 8", significant(A, 45)[:34][-8:]),
    ("B, its last 6 joined to its 27th digit", SRC["B"][-7:]),
    ("C, last 6 of the 33-digit display", SRC["C"][-6:]),
    ("A as the Windows 11 Calculator shows it, last 6", significant(A, 31)[-6:]),
    ("B with a zero in front", "0" + SRC["B"][:6]),
]
for label, s in rows:
    print(f"   {label:50s} {s:12s} occurs {count(s):3d} times")
print("   Reading: A and D reach their 33rd digit in the books; for B it is probable (its last")
print("   six digits are frequent but never joined to the digit before them); the end of C is")
print("   not attested. The Windows 11 ending of A occurs where a piece of A that stops at")
print("   its 31st digit is followed by a piece that begins with 3.")

# ---------------------------------------------------------------- one book
print()
print("=" * 78)
print("5. The book that begins 0174648349, piece by piece")
print("=" * 78)
book = next(t for t in TEXTS if t.startswith("0174648349"))
PIECES = [("A", 1, 4), ("B", 4, 14), ("A", 11, 15), ("A", 33, 34), ("B", 1, 3), ("A", 18, 32), ("stray", "5"),
          ("stray", "1"), ("B", 15, 18), ("A", 16, 17), ("A", 5, 10), ("D", 1, 9)]
rebuilt, used = "", {"A": [], "B": [], "D": []}
for p in PIECES:
    if p[0] == "stray":
        rebuilt += p[1]
        print(f"   stray digit    {p[1]}")
    else:
        k, a, b = p
        piece = SRC[k][a - 1:b]
        rebuilt += piece
        used[k] += list(range(a, b + 1))
        print(f"   {k} ({KEY[k]:3s}) digits {a:2d} to {b:2d}   {piece}")
print(f"   the pieces put together equal the book ({len(book)} digits): {rebuilt == book}")
print(f"   every one of the 34 digits of A is used exactly once: {sorted(used['A']) == list(range(1, 35))}")
print(f"   digits 1 to 18 of B are used exactly once: {sorted(used['B']) == list(range(1, 19))}")
other = next(t for t in TEXTS if t.startswith("4352821778"))
overlap = next(n for n in range(len(other), 0, -1) if book.endswith(other[:n]))
merged = book + other[overlap:]
print(f"   the book that begins 4352821778 overlaps its last {overlap} digits and adds {other[overlap:]}:")
print(f"   the joined text has {len(merged)} digits and ends with D digits 1 to 14 "
      f"({SRC['D'][:14]}) plus one stray digit: {merged.endswith(SRC['D'][:14] + '1')}")
assert rebuilt == book
