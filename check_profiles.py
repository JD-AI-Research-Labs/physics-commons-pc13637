"""Exact interval verification from 20-site blocks. Standard library only."""
from fractions import Fraction as F
from pathlib import Path


DENS = (335, 340, 350, 360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470)
ALPH = (45, 65, 105, 150, 190, 225, 245, 270, 305, 345, 370, 390, 405, 435, 467)


def check(valid):
    if not valid:
        raise ArithmeticError("profile check failed")


def profile(row, data):
    i, j, *terms = map(int, row.split())
    check((i, j) not in data and terms and len(terms) % 2 == 0)
    n = 20
    counts = [[0, 0], [0, 0]]
    sites = [[0]*n for _ in range(3)]
    pairs = [0]*n
    for word, mass in zip(terms[::2], terms[1::2]):
        check(0 <= word < 2**(n+2) and mass > 0)
        bits = [(word >> k) & 1 for k in range(n+2)]
        a, b = bits[n:]
        w = bits[:n]
        for x, l, r in [(w, a, b), (w[::-1], b, a)]:
            check(x[0] <= l and x[-1] <= r)
            counts[l][r] += mass
            for k, bit in enumerate(x):
                sites[0][k] += mass*bit
                sites[1][k] += mass*bit*l
                sites[2][k] += mass*bit*r
                if bit:
                    for h in range(1, n-k):
                        pairs[h] += mass*x[k+h]

    total = 4*counts[0][0]
    check(total > 0 and all(4*z == total for pair in counts for z in pair))
    p = F(i+j, 2000)
    y = F(i*j, 10**6)
    check(all(z == p*total for z in sites[0]))
    check(all(2*z == p*total for z in sites[1][1:] + sites[2][:-1]))
    for h in range(2, n):
        check(pairs[h] == (n-h)*y*total)
    data[i, j] = F(pairs[1], n*total)


def verify():
    first, *rows = Path(__file__).with_name("profiles.txt").read_text(
        encoding="ascii").splitlines()
    check(int(first) == 20 and len(rows) == 2*len(DENS)-1)
    data = {}
    for row in rows:
        profile(row, data)

    for i, j, a, b in zip(DENS, DENS[1:], ALPH, ALPH[1:]):
        x, y, s, t = (F(z, 1000) for z in (i, j, a, b))
        u, v, w = data[i, i], data[i, j], data[j, j]
        check(0 < x < y < F(1, 2) and 0 < s < t < F(1, 2))
        check(x*x*s >= u and y*y*t >= w)
        check(x*x*t + 2*x*y*s >= u + 2*v)
        check(y*y*s + 2*x*y*t >= w + 2*v)
        check((t-s)*y*(1-y) < 2*(1-t)*(y-x))

    p0 = F(328594, 10**6)
    for i, a in zip(DENS, ALPH):
        x, s = F(i, 1000), F(a, 1000)
        check(s < min(x, 1 - (p0*(1-x)/((1-p0)*x))**2))
    print("Verified", len(rows), "profiles and", len(DENS)-1, "intervals.")


if __name__ == "__main__":
    verify()
