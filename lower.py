"""Verify the stored exclusion processes with exact integer and rational arithmetic."""

from collections import Counter
from fractions import Fraction
from pathlib import Path


def check(test):
    if not test:
        raise ArithmeticError("certificate failure")


def verify(file, target):
    header, *lines = file.read_text(encoding="ascii").splitlines()
    length, density, denominator = header.split()
    n, p, scale = int(length), Fraction(density), int(denominator)
    check((n, p) == target and scale > 0)

    totals, cells, pairs = Counter(), Counter(), Counter()
    for line in lines:
        left, right, *values, mass = map(int, line.split())
        check(left in (0, 1) and right in (0, 1) and mass > 0)
        check(len(values) == n and all(x in (0, 1) for x in values))
        check(values[0] <= left and values[-1] <= right)
        totals[left, right] += mass
        for i, x in enumerate(values):
            if x:
                cells[left, right, i] += mass
                for j in range(i + 1, n):
                    if values[j]:
                        pairs[j-i] += mass

    for a in range(2):
        for b in range(2):
            check(totals[a, b] == scale)
            check(cells[a, b, 0] == 2*p*a*scale)
            check(cells[a, b, n-1] == 2*p*b*scale)
        for i in range(1, n-1):
            check(cells[a, 0, i] + cells[a, 1, i] == 2*p*scale)
            check(cells[0, a, i] + cells[1, a, i] == 2*p*scale)
    check(pairs[1] == 0)
    for k in range(2, n):
        check(pairs[k] == 4*(n-k)*p*p*scale)
    print(f"Verified density {p}, {n} sites and {len(lines)} weighted rows.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    verify(root / "small.txt", (2, Fraction(1, 4)))
    verify(root / "table.txt", (108, Fraction(41, 125)))
    verify(root / "large.txt", (352, Fraction(6569, 20000)))
