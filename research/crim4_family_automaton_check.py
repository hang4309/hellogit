#!/usr/bin/env python3
"""Finite transcription check for the public 17-state CRIM P/N automaton.

This checks the family-transition calculations recorded in
CRIM4_AUTOMATON_FAMILY_REDUCTION.md. The infinite proof is the symbolic
transition argument plus the cited automaton theorem; this script is only a
reproducibility/typo guard over a finite parameter box.
"""
from __future__ import annotations

import argparse

# State order: 0,...,16. Each row gives (transition on E, transition on N).
TRANSITIONS = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2), (9, 10),
    (8, 3), (5, 5), (11, 12), (1, 13), (9, 14), (15, 9),
    (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = frozenset({0, 1, 2, 4, 10, 14, 16})


def run(word: str) -> int:
    state = 0
    for letter in word:
        state = TRANSITIONS[state][0 if letter == "E" else 1]
    return state


def is_p(word: str) -> bool:
    return run(word) in ACCEPTING


def en(n: int) -> str:
    return "EN" * n


def check(max_total: int) -> tuple[int, int, int, int, int]:
    checked = {"ZL": 0, "ZR": 0, "D": 0, "T": 0, "P": 0}

    # Z_L: P iff the outer lengths u,w have opposite parity (all totals).
    for total in range(max_total + 1):
        for u in range(1, total + 1):
            for v in range(total - u + 1):
                w = total - u - v
                word = en(u) + "N" + en(v) + "EEN" + en(w)
                assert is_p(word) == (u % 2 != w % 2), ("Z_L", u, v, w, run(word))
                checked["ZL"] += 1

    # Z_R: P iff the outer lengths u,w have the same parity (all totals).
    for total in range(max_total + 1):
        for u in range(total + 1):
            for v in range(total - u + 1):
                w = total - u - v
                word = en(u) + "EEN" + en(v) + "N" + en(w)
                assert is_p(word) == (u % 2 == w % 2), ("Z_R", u, v, w, run(word))
                checked["ZR"] += 1

    # D: P iff the outer lengths a,c have the same parity (all totals).
    for total in range(max_total + 1):
        for a in range(total + 1):
            for b in range(total - a + 1):
                c = total - a - b
                word = en(a) + "EEN" + en(b) + "EEN" + en(c)
                assert is_p(word) == (a % 2 == c % 2), ("D", a, b, c, run(word))
                checked["D"] += 1

    # T: P iff a,b have opposite parity (equivalently a+b is odd).
    for total in range(max_total + 1):
        for a in range(total + 1):
            b = total - a
            word = en(a) + "EEEN" + en(b)
            assert is_p(word) == (a % 2 != b % 2), ("T", a, b, run(word))
            checked["T"] += 1

    # P: no one-domino P(a,b) position is losing.
    for total in range(max_total + 1):
        for a in range(total + 1):
            b = total - a
            word = en(a) + "EEN" + en(b)
            assert not is_p(word), ("P", a, b, run(word))
            checked["P"] += 1

    return tuple(checked[k] for k in ("ZL", "ZR", "D", "T", "P"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-total", type=int, default=40)
    args = parser.parse_args()
    counts = check(args.max_total)
    names = ("Z_L", "Z_R", "D", "T", "P")
    print("17-state CRIM automaton family transcription PASS")
    for name, count in zip(names, counts):
        print(f"{name}: {count} parameter tuples checked")
    print("Finite transcription check only; see the accompanying symbolic proof note.")


if __name__ == "__main__":
    main()
