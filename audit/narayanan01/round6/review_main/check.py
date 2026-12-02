#!/usr/bin/env python3
"""Independent round-6 checks; Python standard library only.

This is not an all-graphs enumeration, a Lean proof, or a prior-round rerun.
It verifies the frozen inputs, an exact polynomial identity, exact arithmetic
using the admitted old formulas, and a few fixed new forward/inverse objects.

Run: python3 check.py --draft /path/to/residual.md --merge /path/to/merge.md
"""

from __future__ import annotations

import argparse
import hashlib
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path


EXPECTED_INPUTS = {
    "nonuniform/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md":
        "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "merge/NARAYANAN_01_MERGE_AND_MATCHING.md":
        "28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316",
}


def check(condition, message):
    if not condition:
        raise AssertionError(message)


class P:
    """Integer bivariate polynomials: keys are (power of delta, power of x)."""

    def __init__(self, terms=0):
        if isinstance(terms, int):
            terms = {(0, 0): terms}
        self.terms = {k: v for k, v in terms.items() if v}

    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = dict(self.terms)
        for k, v in other.terms.items():
            out[k] = out.get(k, 0) + v
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, P) else -P(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = {}
        for (i, j), u in self.terms.items():
            for (k, l), v in other.terms.items():
                power = (i + k, j + l)
                out[power] = out.get(power, 0) + u * v
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        out = P(1)
        for _ in range(power):
            out = out * self
        return out

    def __eq__(self, other):
        other = other if isinstance(other, P) else P(other)
        return self.terms == other.terms


def verify_inputs(draft, merge):
    for (relative, expected), path in zip(EXPECTED_INPUTS.items(), (draft, merge)):
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        check(actual == expected, "Frozen input SHA256 mismatch: " + relative)
        print("INPUT_SHA256", relative, actual)


def exact_algebra():
    d, x = P({(1, 0): 1}), P({(0, 1): 1})
    e = 5 * d + 2 + x
    a, b = e - 1 - 2 * d, e + 1 - 2 * d
    z = 8 * a * (e + 2) * b
    numerator = (
        3 * (3 * e - 4 - 8 * d) * (e + 2) * b
        + 12 * (e - 2 * d) * (e - 4 * d) * a - z
    )
    expected = (
        13 * x**3 + (89 * d + 65) * x**2
        + (171 * d**2 + 278 * d + 94) * x
        + 63 * d**3 + 213 * d**2 + 150 * d + 24
    )
    check(numerator == expected, "Equation (14) coefficient identity failed")
    check(all(v > 0 for v in numerator.terms.values()),
          "A claimed positive coefficient is not positive")
    check(numerator.terms[(0, 0)] == 24, "Positive constant changed")
    check(a == 3 * d + 1 + x and b == 3 * d + 3 + x,
          "Positive denominator factors failed")
    check(e + 2 == 5 * d + 4 + x, "Third denominator factor failed")
    check(3 * (3 * e - 4 - 8 * d) - 8 * a == e - 8 * d - 4,
          "D-only threshold identity failed")
    print("ALGEBRA eq14 coefficients (delta_power,x_power):",
          sorted(numerator.terms.items()))
    print("ALGEBRA eq14: exact identity; positive constant 24; all coefficients positive")
    print("ALGEBRA denominator factors: 3d+1+x, 5d+4+x, 3d+3+x")
    print("ALGEBRA D-only numerator: e-8d-4")

    e2 = 12 * d + 8 + x
    mono_merge = (3 * (e2 - 2 * d) * (e2 - 4 * d)
                  - 2 * (e2 + 2) * (e2 + 1 - 2 * d))
    check(mono_merge == x**2 + (10 * d + 10) * x + 16 * d + 12,
          "Technical merge-only sufficient threshold failed")
    print("ALGEBRA merge-only threshold numerator: x^2+(10d+10)x+16d+12")
    ld, lm = F(21, 20), F(27, 28)
    check(ld + lm == F(141, 70), "e=6,delta=0 arithmetic failed")
    print("ALGEBRA e=6,delta=0: L_D=21/20; L_M=27/28; sum=141/70")
    print("ALGEBRA full-family threshold: e>=17d+52 implies e-(5d+2)>=12d+50>0")
    print("ALGEBRA complete-support old threshold: e-1>=23 iff even e>=24")

    c = 10
    ratio = sum((F(c, a0 * (c + 1 - a0))
                 for a0 in range(3, c - 2, 2)), F())
    harmonic = F(c, c + 1) * sum((F(1, j) for j in range(3, c - 1)), F())
    check(ratio == harmonic == F(31, 28), "Single even spectrum ratio failed")
    check(F(2**2 * 2, 5) == F(8, 5), "Pentagon matching ratio failed")
    print("ALGEBRA exact capacity obstructions: c=10 ratio=31/28; pentagon direct=8/5")


def edge(u, v):
    return tuple(sorted((u, v)))


def canon(cycle):
    cycle = tuple(cycle)
    i = cycle.index(min(cycle))
    return cycle[i:] + cycle[:i]


def rotate(cycle, i):
    cycle = tuple(cycle)
    return cycle[i:] + cycle[:i]


def after_remove(cycle, v):
    i = cycle.index(v)
    return rotate(cycle, (i + 1) % len(cycle))[:-1]


def cycle_edges(cycle):
    return {edge(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))}


def valid(cycle, edges):
    return cycle_edges(cycle) <= edges


def complete(n):
    return set(combinations(range(n), 2))


def merge_forward(q, r, edges):
    candidates = []
    for v in q:
        path = after_remove(q, v)
        for i in range(len(r)):
            c = canon(path + rotate(r, i))
            candidates.append(("M", v, c))
    for v in r:
        path = after_remove(r, v)
        for i in range(len(q)):
            c = canon(rotate(q, i) + path)
            candidates.append(("M", v, c))
    check(len(candidates) == len(set(candidates)), "Duplicate merge forward candidate")
    return {t for t in candidates if valid(t[2], edges)}


def merge_inverse(t, odd_length, edges):
    _, v, c = t
    recovered = []
    for i in range(len(c)):
        path = rotate(c, i)
        q, r = canon((v,) + path[:odd_length - 1]), canon(path[odd_length - 1:])
        if valid(q, edges) and valid(r, edges):
            recovered.append((q, r))
    for i in range(len(c)):
        path = rotate(c, i)
        q, r = canon(path[:odd_length]), canon((v,) + path[odd_length:])
        if valid(q, edges) and valid(r, edges):
            recovered.append((q, r))
    check(len(recovered) == len(set(recovered)), "Duplicate merge inverse source")
    return set(recovered)


def new_forward(q, r, edges):
    ds = {("D", v, r, tuple(sorted(set(q) - {v}))) for v in q}
    cs = set()
    for v in r:
        b = canon(after_remove(r, v))
        if valid(b, edges):
            cs.add(("C", v, q, b))
    return ds, cs, merge_forward(q, r, edges)


def new_inverse(t, edges):
    kind, v = t[:2]
    if kind == "D":
        _, _, r, (x, y) = t
        return {(canon(q), r) for q in ((v, x, y), (v, y, x)) if valid(q, edges)}
    if kind == "C":
        _, _, q, b = t
        out = set()
        for i in range(len(b)):
            r = canon(b[:i + 1] + (v,) + b[i + 1:])
            if valid(r, edges):
                out.add((q, r))
        return out
    return merge_inverse(t, 3, edges)


@dataclass(frozen=True)
class Source:
    q: tuple
    evens: tuple = ()
    pairs: tuple = ()


def old_i_inverse(t, edges):
    kind, v, c = t[:3]
    retained_pairs = (t[3],) if kind == "D" else ()
    out = []
    for i in range(len(c)):
        path = rotate(c, i)
        pair, rest = edge(*path[:2]), path[2:]
        for q in (canon((v,) + rest), canon((v,) + rest[::-1])):
            if valid(q, edges):
                pairs = tuple(sorted(retained_pairs + (pair,)))
                out.append(Source(q, (), pairs))
    check(len(out) == len(set(out)), "Duplicate old I inverse slot on fixed target")
    return set(out)


def old_tc_inverse(t, edges):
    _, v, a, b = t
    split, contraction, pair = [], [], []
    for first, second in ((a, b), (b, a)):
        for i in range(len(first)):
            for j in range(len(second)):
                q = canon((v,) + rotate(first, i) + rotate(second, j))
                if valid(q, edges):
                    split.append(Source(q))
    for i in range(len(a)):
        r = canon(a[:i + 1] + (v,) + a[i + 1:])
        if valid(r, edges):
            contraction.append(Source(b, (r,)))
    for x in a:
        other = tuple(sorted(set(a) - {x}))
        pairs = tuple(sorted((edge(v, x), other)))
        if all(p in edges for p in pairs):
            pair.append(Source(b, (), pairs))
    for name, values in (("S", split), ("C", contraction), ("P", pair)):
        check(len(values) == len(set(values)), "Duplicate fixed old " + name + " inverse")
    return set(split), set(contraction), set(pair)


def denominator(a, b):
    return 2 * a * b + a + b + 3 * (a == 3) + 3 * (b == 3)


def complete_old_row(odd_length, even_lengths=(), pairs=0):
    """Exact arithmetic of admitted old formulas in a complete support only."""
    a = F(odd_length + 1, 2 * odd_length)
    a += sum((F(p, 2 * (p - 1)) for p in even_lengths), F())
    i = F(pairs, 1) / a
    s = sum((F(odd_length, denominator(k, odd_length - 1 - k))
             for k in range(3, odd_length - 3, 2)), F())
    c = sum((F(p, denominator(odd_length, p - 1)) for p in even_lengths), F())
    p = F(4 * pairs * (pairs - 1), denominator(odd_length, 3))
    return i + s + c + p


def check_fixed_source(name, q, r, edges, expected_counts=None):
    q, r = canon(q), canon(r)
    ds, cs, ms = new_forward(q, r, edges)
    counts = (len(ds), len(cs), len(ms))
    if expected_counts is not None:
        check(counts == expected_counts, name + " forward counts changed")
    inverse_ranges = []
    for channel, targets in enumerate((ds, cs, ms)):
        indegrees = []
        for t in targets:
            inverse = new_inverse(t, edges)
            check((q, r) in inverse, name + " lost its original source")
            indegrees.append(len(inverse))
            upper = (2, len(r) - 1, 2 * (len(r) + 2))[channel]
            check(0 < len(inverse) <= upper, name + " inverse bound failed")
            if channel == 0:
                check(len(inverse) == 2, name + " D inverse degree not exactly two")
            for q0, r0 in inverse:
                check(t in new_forward(q0, r0, edges)[channel],
                      name + " inverse failed forward replay")
        inverse_ranges.append((min(indegrees), max(indegrees)) if indegrees else None)
    g = sum(edge(u, v) not in edges for u in q for v in r)
    bound = max(0, 6 * len(r) - 4 * g)
    check(len(ms) >= bound, name + " merge missing-edge bound failed")
    print("FIXED", name, "forward(D,C,M)=", counts,
          "inverse ranges=", inverse_ranges, "g=", g, "merge_lower=", bound)
    return ds, cs, ms


def fixed_objects():
    q, r = (0, 1, 2), (3, 4, 5, 6, 7, 8)
    edges = complete(9)
    ds, cs, ms = check_fixed_source("K9", q, r, edges, (3, 6, 36))
    check_fixed_source("K9-minus-one-cross-edge", q, r,
                       edges - {(0, 3)}, (3, 6, 32))
    r8 = tuple(range(3, 11))
    check_fixed_source("K11-minus-three-cross-edges", q, r8,
                       complete(11) - {(0, 3), (1, 4), (2, 5)})
    sparse = cycle_edges(q) | cycle_edges(r)
    sparse_ds, _, _ = check_fixed_source("C3-disjoint-C6", q, r, sparse, (3, 0, 0))
    check(all(not old_i_inverse(t, sparse) for t in sparse_ds),
          "Sparse D output unexpectedly has an old I predecessor")
    print("FIXED C3-disjoint-C6: old I predecessors=0 on each D output; D row=3/2")

    td, tc, tm = min(ds), min(cs), min(ms)
    check(len(old_i_inverse(td, edges)) == 12, "K9 old D target I inverse count failed")
    check(len(old_i_inverse(tm, edges)) == 16, "K9 old M target I inverse count failed")
    s_old, c_old, p_old = old_tc_inverse(tc, edges)
    new_c = new_inverse(tc, edges)
    check((len(s_old), len(c_old), len(p_old), len(new_c)) == (30, 3, 3, 5),
          "K9 T35 provenance partition failed")
    print("FIXED K9 old I inverse counts: T_D=12; T_M=16")
    print("FIXED K9 T35 inverse slots: old S=30; old C=3; old P=3; new C=5; total=41")

    q_split = complete_old_row(9)
    q_contract = complete_old_row(5, (4,))
    q_pair = complete_old_row(5, (), 2)
    q_merge_old = complete_old_row(7, (), 1)
    q_new_old = complete_old_row(3, (6,))
    check((q_split, q_contract, q_pair, q_merge_old, q_new_old) ==
          (F(18, 41), F(4, 41), F(434, 123), F(119, 60), F(6, 41)),
          "K9 exact actual old rows failed")
    check(q_split < 1 and q_contract < 1 and q_new_old < 1 and q_pair > 1,
          "K9 source qualification accounting failed")
    print("ARITHMETIC K9 actual old rows: S9=18/41; S54=4/41; S5+2C2=434/123;")
    print("ARITHMETIC K9 actual old rows: S7+C2=119/60; S36=6/41")
    print("ARITHMETIC K9 T35 eligible old origins: only the 3 P origins (U5 qualification retained)")
    rho_d = 1 - 1 / q_pair
    rho_m = 1 - 1 / q_merge_old
    rho_c = 1 - 3 * F(1, 41) / q_pair
    wd, wc, wm = F(3, 2) * rho_d, F(6, 5) * rho_c, F(36, 16) * rho_m
    check((rho_d, rho_c, rho_m) == (F(311, 434), F(425, 434), F(59, 119)),
          "K9 normalized actual residuals failed")
    check(wd + wc + wm > 1, "K9 actual new row unexpectedly below one")
    print("ARITHMETIC K9 normalized residuals(D,C,M)=", (rho_d, rho_c, rho_m))
    print("ARITHMETIC K9 actual new channel rows(D,C,M)=", (wd, wc, wm))
    print("ARITHMETIC K9 actual Theta=", wd + wc + wm)

    q5, r6 = tuple(range(5)), tuple(range(5, 11))
    e11 = complete(11)
    merge5 = merge_forward(q5, r6, e11)
    check(len(merge5) == 60, "Fixed pentagon merge forward count failed")
    for t in merge5:
        inv = merge_inverse(t, 5, e11)
        check(len(inv) == 20, "Fixed pentagon merge inverse count failed")
        check((canon(q5), canon(r6)) in inv, "Fixed pentagon original source lost")
        for q0, r0 in inv:
            check(t in merge_forward(q0, r0, e11), "Fixed pentagon inverse replay failed")
    print("FIXED Q5+R6 in K11: merge forward=60; each tested inverse=20; all replay")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifact-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--draft", type=Path, help="Frozen main manuscript; overrides --artifact-root")
    parser.add_argument("--merge", type=Path, help="Frozen technical manuscript; overrides --artifact-root")
    args = parser.parse_args()
    draft = args.draft or args.artifact_root / "nonuniform/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md"
    merge = args.merge or args.artifact_root / "merge/NARAYANAN_01_MERGE_AND_MATCHING.md"
    verify_inputs(draft, merge)
    exact_algebra()
    fixed_objects()
    print("RESULT: all stated checks completed successfully.")
    print("SCOPE: exact algebra and fixed objects only; no graph-universe table, Lean, or CI.")


if __name__ == "__main__":
    main()
