#!/usr/bin/env python3
"""Exact exhaustive certificate for n=101 and n=108.

F3(a,b)=floor((a^3+b^3)/3), with a>b>=0.
F5(c,d)=floor((c^3+d^3)/5), with c>=d>=0.

For a representation of n, both summands are at most n, giving finite
bounds a^3+b^3 < 3(n+1) and c^3+d^3 < 5(n+1). The script enumerates
every pair under those bounds, then checks that no complementary values sum
to 101 or 108. It also shows both numbers become representable if a>b is
relaxed to a>=b.
"""

def icbrt(n: int) -> int:
    lo, hi = 0, 1
    while hi**3 <= n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def first_values(n: int, allow_equal: bool = False) -> list[tuple[int, int, int]]:
    bound = icbrt(3 * (n + 1) - 1)
    out = []
    for a in range(bound + 1):
        stop = a + 1 if allow_equal else a
        for b in range(stop):
            value = (a**3 + b**3) // 3
            if value <= n:
                out.append((value, a, b))
    return out


def second_values(n: int) -> list[tuple[int, int, int]]:
    bound = icbrt(5 * (n + 1) - 1)
    out = []
    for c in range(bound + 1):
        for d in range(c + 1):
            value = (c**3 + d**3) // 5
            if value <= n:
                out.append((value, c, d))
    return out


def check(n: int) -> None:
    aa = first_values(n, allow_equal=False)
    cc = second_values(n)
    aset = sorted({v for v, _, _ in aa})
    cset = sorted({v for v, _, _ in cc})
    complements = [(v, n-v) for v in aset]
    hits = [(a, b, c, d) for a, x, y in aa for c, u, v in cc if a+c == n]
    print(f"n={n}")
    print(f"  first-term values (a>b): {aset}")
    print(f"  second-term values (c>=d): {cset}")
    print(f"  required complements n-A: {[b for _, b in complements]}")
    print(f"  strict representations: {hits}")
    assert not hits

    relaxed = first_values(n, allow_equal=True)
    relaxed_hits = [(a, x, y, c, u, v) for a, x, y in relaxed for c, u, v in cc if a+c == n]
    print(f"  representations when a>=b: {relaxed_hits[:5]}")
    assert relaxed_hits


if __name__ == "__main__":
    check(101)
    check(108)
    print("PASS: both strict-inequality counterexamples are exhaustive.")
