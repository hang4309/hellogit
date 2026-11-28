#!/usr/bin/env python3
"""Independent small-instance string recursion for CRIM staircase checks.

Unlike the C bit-mask dynamic program, this version memoizes canonical strings
and computes options by literal string deletion. It is deliberately limited
to n <= 8; it is a cross-implementation check, not an infinite proof.
"""
from functools import lru_cache
import sys


def canon(word: str) -> str:
    return word.lstrip("N").rstrip("E")


@lru_cache(maxsize=None)
def grundy(word: str) -> int:
    if not word:
        return 0
    options = {
        grundy(canon(word[:i] + word[i + 1:]))
        for i in range(len(word))
    }
    mex = 0
    while mex in options:
        mex += 1
    return mex


def staircase(n: int) -> str:
    return "EN" * n


def expected_staircase(n: int) -> int:
    return 0 if n % 2 == 0 else (1 if n in (1, 3, 5) else 2)


def expected_one_hole(n: int, top: int) -> int:
    if top == 1:
        return 0
    if n <= 5:
        return 3
    return 3 if top <= (n + 1) // 2 else 1


def main() -> int:
    max_n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    if not 1 <= max_n <= 8:
        raise SystemExit("independent string check is intentionally capped at n<=8")

    checked = 0
    for n in range(1, max_n + 1):
        w = staircase(n)
        got = grundy(w)
        want = expected_staircase(n)
        assert got == want, (n, got, want)
        if n % 2 == 1:
            for top in range(1, n + 1):
                # Row order is top-to-bottom; boundary letters list rows bottom-up.
                n_from_bottom = n - top + 1
                pos = 2 * n_from_bottom - 1
                one_hole = canon(w[:pos] + w[pos + 1:])
                got = grundy(one_hole)
                want = expected_one_hole(n, top)
                assert got == want, (n, top, one_hole, got, want)
                checked += 1
    print(f"independent string recursion PASS; one-hole positions checked={checked}; "
          f"memoized states={grundy.cache_info().currsize}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
