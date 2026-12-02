#!/usr/bin/env python3
"""Independent round-7 joint-certificate checks, Python standard library only.

This is a finite, targeted audit, not a graph-order search or a proof assistant.
It checks symbolic identities for unbounded parameter ranges and named local
maps/columns. Old rounds 5/6 are frozen inputs; their programs are not executed.
The named complete-F calculation uses vertex-relabeling symmetry, with actual
old rows and the original Gamma eligibility rule (not q >= 1 substituted for it).
"""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess


BASE = "5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa"
DRAFT_SHA = "120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b"
TECH_SHA = "c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28"
OLD_INPUTS = {
    "research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md": "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md": "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
    "research/NARAYANAN_01_MERGE_AND_MATCHING.md": "28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316",
    "research/NARAYANAN_01_MIXED_34_HALL.md": "db6c18d4eda0cd7d9929fe6610bc5d438df2a3b5e897c54edbaabd65b3a7c4dc",
}


def require(condition, label):
    if not condition:
        raise AssertionError(label)


class Poly:
    """Exact Z[d,x], represented without any symbolic-math dependency."""
    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {k: v for k, v in value.items() if v}
        else:
            self.c = {(0, 0): value} if value else {}

    def __add__(self, other):
        out = dict(self.c)
        for key, value in Poly(other).c.items():
            out[key] = out.get(key, 0) + value
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.c.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        out = {}
        for (a, b), v in self.c.items():
            for (c, d), w in Poly(other).c.items():
                key = (a + c, b + d)
                out[key] = out.get(key, 0) + v * w
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        out = Poly(1)
        for _ in range(exponent):
            out = out * self
        return out

    def __eq__(self, other):
        return self.c == Poly(other).c

    def __str__(self):
        terms = []
        for (a, b), v in sorted(self.c.items(), key=lambda z: (-z[0][1], -z[0][0])):
            parts = [str(v)]
            if a:
                parts.append("d" if a == 1 else "d^" + str(a))
            if b:
                parts.append("x" if b == 1 else "x^" + str(b))
            terms.append("*".join(parts))
        return " + ".join(terms) if terms else "0"


def positive(poly, name):
    require(all(v >= 0 for v in poly.c.values()), name + ": nonnegative coefficients")
    require(poly.c.get((0, 0), 0) > 0, name + ": positive constant")


def algebra_checks():
    d = Poly({(1, 0): 1})
    x = Poly({(0, 1): 1})
    e = 8*d + 6 + x
    a = e + 2
    tri_gap = 2*(a-2*d)*(a-4*d) - (a+2)*(a+1-2*d)
    expected = x*x + (6*d+13)*x + 28*d + 38
    require(tri_gap == expected, "triangle 7/4 expansion")
    positive(tri_gap, "triangle 3/4 M gap")
    require(3*(3*a-4-8*d) - 8*(a-1-2*d) == a-4-8*d,
            "triangle D minus one numerator")
    positive(a-4-8*d, "triangle D surplus in main range")
    print("ALG triangle M > 3/4:", tri_gap)

    # Build the common numerator from the two rational lower bounds themselves.
    u = e-1-2*d
    z = 336*(e+4)*(e+3-2*d)*u
    common = 35*(6*u-e)*(e+4)*(e+3-2*d) + 360*u*(e-2*d)*(e+2-4*d) - z
    stated_unshifted = (7*(36*d+18-23*e)*(e+4)*(e+3-2*d)
                       + 360*u*(e-2*d)*(e+2-4*d))
    require(common == stated_unshifted, "D+M common denominator")
    expected = (199*x**3 + (2470*d+2941)*x*x
                + (8008*d*d+21464*d+12030)*x
                + 2112*d**3 + 21648*d*d + 29160*d + 10800)
    require(common == expected, "main cubic")
    positive(common, "main cubic")
    for name, factor in {
        "e+4": e+4, "e+3-2d": e+3-2*d,
        "e-1-2d": u, "e-2d": e-2*d,
        "e+2-4d": e+2-4*d, "6u-e": 6*u-e,
        "a-1-2d": a-1-2*d, "a+1-2d": a+1-2*d,
        "a-4d": a-4*d,
    }.items():
        positive(factor, "main domain " + name)
    print("ALG P main cubic:", common)
    print("DOMAIN main: all denominators, M degree, and D/M residual lower bounds positive")

    # All-graph low-row exclusions, without declaring a formal source eligible.
    e = 6 + x
    gap_b = ((7*e-4)*(7*e-1)
             - 6*(e-1)*(7*e-1) - e*(7*e-4))
    require(gap_b == 17*e-2, "B old-row upper-bound gap")
    positive(gap_b, "B old-row exclusion")
    positive(7*e-4, "B old-row denominator 1")
    positive(7*e-1, "B old-row denominator 2")
    positive(10*e-6, "P old-row exclusion")
    print("ALG B old row < 1: numerator of 1-q_max =", gap_b)

    # Technical bounds are independently reviewed elsewhere; check their use
    # and the displayed numerator identities here as an additional small guard.
    for h, slope, intercept, expected in (
        (5, 3, 3, 79*x*x+(246*d+212)*x+27*d*d+288*d+93),
        (4, 5, 5, 31*x*x+(178*d+144)*x+115*d*d+300*d+65),
    ):
        e = slope*d + intercept + x
        u = e-1-2*d
        num = 5*(6*u-e)*(7*e-4) + 48*h*(e-1)*u - 48*(7*e-4)*u
        require(num == expected, "technical h=" + str(h))
        for name, factor in (("numerator", num), ("u", u),
                             ("7e-4", 7*e-4), ("D residual", 6*u-e)):
            positive(factor, "technical h=" + str(h) + " " + name)
    require(12 >= 3*3+3 and 12 < 5*3, "h=5 does not imply full triangle range")
    print("DOMAIN structural: h=5 and h>=4 ranges valid; h=5 alone does not ensure full A")

    a = 12*d+7+x
    tri_two = 3*(a-2*d)*(a-4*d) - 2*(a+2)*(a+1-2*d)
    require(tri_two == x*x+(10*d+8)*x+6*d+3, "triangle M > 1 expansion")
    positive(tri_two, "triangle M > 1")
    print("ALG triangle M > 1:", tri_two)

    e = 24*d+20+x
    num_b = 3*(e-2*d)*(3*e+2-8*d) - 8*(e+2)*(e+1-2*d)
    require(num_b == e*e-26*e*d-18*e+48*d*d+20*d-16, "B rational numerator")
    require(num_b == x*x+(22*d+22)*x+28*d+24, "B shifted numerator")
    positive(num_b, "B row > 1")
    for name, factor in {
        "e+2": e+2, "e+1-2d": e+1-2*d,
        "e-2d": e-2*d, "3e+2-8d": 3*e+2-8*d,
        "triangle D comparison": e+2-4-8*d,
        "triangle M substitution": e+2-(12*d+7),
        "P main implication": e-(8*d+6),
    }.items():
        positive(factor, "B domain " + name)
    print("ALG B joint row > 1:", num_b)
    print("DOMAIN B: Theta>=2, all denominators positive, and full P/A range implied")
    d_row = F(5, 8)*(1-F(6, 6*5))
    m_row = F(15*6*8, 14*10*9)
    require(d_row == F(1, 2) and m_row == F(4, 7), "e=6 main arithmetic")
    b_row = F(3*20*62, 8*22*21)
    require(b_row-1 == F(24, 8*22*21), "e=20 B boundary")
    print("BOUNDARY Delta=0: P e=6 lower row=15/14; B e=20 lower row=" + str(b_row))


def edge(a, b):
    return tuple(sorted((a, b)))


@dataclass(frozen=True)
class Graph:
    n: int
    edges: frozenset

    def has(self, a, b):
        return a != b and edge(a, b) in self.edges


def complete(n, missing=()):
    return Graph(n, frozenset(combinations(range(n), 2)) - frozenset(edge(*z) for z in missing))


def cycle_edges(c):
    return {edge(c[i], c[(i+1) % len(c)]) for i in range(len(c))}


def cycle_ok(g, c):
    return len(c) >= 2 and len(set(c)) == len(c) and all(
        g.has(c[i], c[(i+1) % len(c)]) for i in range(len(c)))


def canon(c):
    c = tuple(c)
    require(len(set(c)) == len(c), "cycle vertices distinct")
    if len(c) == 2:
        return tuple(sorted(c))
    i = c.index(min(c))
    return c[i:] + c[:i]


def sorted_cycles(cs):
    return tuple(sorted((canon(c) for c in cs), key=lambda c: (len(c), c)))


@dataclass(frozen=True, order=True)
class Source:
    q: tuple
    evens: tuple
    pairs: tuple


def source(q, evens=(), pairs=()):
    return Source(canon(q), sorted_cycles(evens), sorted_cycles(pairs))


@dataclass(frozen=True, order=True)
class Target:
    root: int
    cycles: tuple


def target(root, cycles):
    return Target(root, sorted_cycles(cycles))


def valid(g, s):
    cs = (s.q,) + s.evens + s.pairs
    vv = [v for c in cs for v in c]
    return (len(s.q) >= 3 and len(s.q) % 2 == 1
            and all(len(c) >= 4 and len(c) % 2 == 0 for c in s.evens)
            and all(len(c) == 2 for c in s.pairs)
            and sorted(vv) == list(range(g.n))
            and all(cycle_ok(g, c) for c in cs))


def rotate(c, start):
    return c[start:] + c[:start]


def without(c, i):
    return c[i+1:] + c[:i]


def insert_after(c, i, v):
    return c[:i+1] + (v,) + c[i+1:]


def forward_d(g, s):
    out = []
    for i, v in enumerate(s.q):
        path = without(s.q, i)
        pairs = [path[j:j+2] for j in range(0, len(path), 2)]
        out.append(target(v, s.evens+s.pairs+tuple(pairs)))
    require(len(out) == len(set(out)), "D forward has no duplicates")
    return set(out)


def inverse_d(g, t, odd, even, old_pairs=0):
    longs = [c for c in t.cycles if len(c) > 2]
    pairs = [c for c in t.cycles if len(c) == 2]
    take = (odd-1)//2
    if [len(c) for c in longs] != [even] or len(pairs) != old_pairs+take:
        return set()
    out = []
    for indices in combinations(range(len(pairs)), take):
        chosen = [pairs[i] for i in indices]
        retained = [p for i, p in enumerate(pairs) if i not in indices]
        for blocks in permutations(chosen):
            for signs in product((0, 1), repeat=take):
                path = tuple(v for b, z in zip(blocks, signs) for v in (b if z == 0 else b[::-1]))
                s = source((t.root,)+path, longs, retained)
                if valid(g, s):
                    out.append(s)
    require(len(out) == len(set(out)), "D inverse slots identify distinct sources")
    return set(out)


def forward_v(g, s):
    out = []
    for i, v in enumerate(s.q):
        p = without(s.q, i)
        if cycle_ok(g, p):
            out.append(target(v, s.evens+s.pairs+(p,)))
    require(len(out) == len(set(out)), "V forward has no duplicates")
    return set(out)


def inverse_v(g, t, even):
    cs = t.cycles
    if sorted(map(len, cs)) != [4, even]:
        return set()
    c = next(c for c in cs if len(c) == 4)
    r = next(c for c in cs if len(c) == even)
    out = []
    for i in range(4):
        s = source(insert_after(c, i, t.root), (r,))
        if valid(g, s):
            out.append(s)
    require(len(out) == len(set(out)), "V inverse preserves orientation without extra factor")
    return set(out)


def forward_c(g, s):
    out = []
    for j, r in enumerate(s.evens):
        other = s.evens[:j]+s.evens[j+1:]
        for i, v in enumerate(r):
            p = without(r, i)
            if cycle_ok(g, p):
                out.append(target(v, (s.q,)+other+s.pairs+(p,)))
    require(len(out) == len(set(out)), "C forward has no duplicates")
    return set(out)


def inverse_c(g, t, odd, even):
    if len(t.cycles) != 2:
        return set()
    out = []
    for j, q in enumerate(t.cycles):
        r = t.cycles[1-j]
        if len(q) != odd or len(r) != even-1:
            continue
        for i in range(len(r)):
            s = source(q, (insert_after(r, i, t.root),))
            if valid(g, s):
                out.append(s)
    require(len(out) == len(set(out)), "C inverse includes all distinct retained-ring identities")
    return set(out)


def forward_merge(g, s):
    require(len(s.evens) == 1, "one old even ring in merge")
    q, r = s.q, s.evens[0]
    out = []
    for i, v in enumerate(q):
        p = without(q, i)
        for j in range(len(r)):
            c = p+rotate(r, j)
            if cycle_ok(g, c):
                out.append(target(v, (c,)+s.pairs))
    for i, v in enumerate(r):
        p = without(r, i)
        for j in range(len(q)):
            c = rotate(q, j)+p
            if cycle_ok(g, c):
                out.append(target(v, (c,)+s.pairs))
    require(len(out) == len(set(out)), "merge forward candidates give distinct actual targets")
    return set(out)


def inverse_merge(g, t, odd, even, pair_count=0):
    longs = [c for c in t.cycles if len(c) > 2]
    pairs = [c for c in t.cycles if len(c) == 2]
    if len(longs) != 1 or len(longs[0]) != odd+even-1 or len(pairs) != pair_count:
        return set()
    c = longs[0]
    out = []
    for j in range(len(c)):
        z = rotate(c, j)
        cases = (
            source((t.root,)+z[:odd-1], (z[odd-1:],), pairs),
            source(z[:odd], ((t.root,)+z[odd:],), pairs),
        )
        for s in cases:
            if valid(g, s):
                out.append(s)
    require(len(out) == len(set(out)), "merge inverse blocks have no duplicate source")
    return set(out)


def budget(a, b):
    return 2*a*b+a+b+3*(a == 3)+3*(b == 3)


def phi(cs):
    return sum((F(len(c), 2*(len(c)-1)) for c in cs), F(0))


@lru_cache(maxsize=None)
def old_row(g, s):
    """Actual four-channel old row, plus the separate original Gamma rule."""
    require(valid(g, s), "old source valid")
    row = {}
    q, m, length = s.q, len(s.pairs), len(s.q)
    aa = phi(s.evens)+F(length+1, 2*length)
    channel = set()
    for i, v in enumerate(q):
        p = without(q, i)
        for j, pair in enumerate(s.pairs):
            other = s.pairs[:j]+s.pairs[j+1:]
            for pp in (p, p[::-1]):
                for bb in (pair, pair[::-1]):
                    c = pp+bb
                    if cycle_ok(g, c):
                        t = target(v, s.evens+other+(c,))
                        require(t not in channel, "old I distinct actual outputs")
                        channel.add(t)
    for t in channel:
        row[t] = F(1, 4*length)/aa
    ss = F(0)
    for i, v in enumerate(q):
        p = without(q, i)
        for cut in range(3, length-3, 2):
            a, b = p[:cut], p[cut:]
            if cycle_ok(g, a) and cycle_ok(g, b):
                t = target(v, s.evens+s.pairs+(a, b))
                require(t not in row, "old S actual edge identity")
                row[t] = F(1, budget(len(a), len(b)))
                ss += row[t]
    cc = F(0)
    for j, r in enumerate(s.evens):
        other = s.evens[:j]+s.evens[j+1:]
        for i, v in enumerate(r):
            p = without(r, i)
            if cycle_ok(g, p):
                t = target(v, (q,)+other+s.pairs+(p,))
                require(t not in row, "old C actual edge identity")
                row[t] = F(1, budget(length, len(p)))
                cc += row[t]
    for i, j in combinations(range(m), 2):
        vv = s.pairs[i]+s.pairs[j]
        other = tuple(p for k, p in enumerate(s.pairs) if k not in (i, j))
        for v in vv:
            rest = tuple(u for u in vv if u != v)
            for c in (rest, rest[::-1]):
                if cycle_ok(g, c):
                    t = target(v, (q,)+s.evens+other+(c,))
                    require(t not in row, "old P actual edge identity")
                    row[t] = F(1, budget(length, 3))
    mv = tuple(v for p in s.pairs for v in p)
    r_missing = sum(not g.has(v, w) for v in q for w in mv)
    u_missing = sum(not g.has(v, w) for v, w in combinations(mv, 2))
    gamma = (max(F(0), F(m)-F(r_missing, length))/aa + ss + cc
             + F(max(0, 4*m*(m-1)-4*u_missing), budget(length, 3)))
    actual = sum(row.values(), F(0))
    require(actual >= gamma, "actual old row bounds original Gamma")
    return tuple(sorted(row.items())), actual, gamma


def old_inverse(g, t):
    odds = [c for c in t.cycles if len(c) % 2]
    evens = [c for c in t.cycles if len(c) >= 4 and len(c) % 2 == 0]
    pairs = [c for c in t.cycles if len(c) == 2]
    out = set()

    def add(s):
        if valid(g, s):
            out.add(s)

    if not odds:
        for j, c in enumerate(evens):
            other = evens[:j]+evens[j+1:]
            for i in range(len(c)):
                z = rotate(c, i)
                p, pair = z[2:], z[:2]
                for oriented in (p, p[::-1]):
                    add(source((t.root,)+oriented, other, pairs+[pair]))
    elif len(odds) == 2:
        for a, b in (odds, odds[::-1]):
            for i in range(len(a)):
                for j in range(len(b)):
                    add(source((t.root,)+rotate(a, i)+rotate(b, j), evens, pairs))
        for j, retained in enumerate(odds):
            contracted = odds[1-j]
            for i in range(len(contracted)):
                add(source(retained, evens+[insert_after(contracted, i, t.root)], pairs))
            if len(contracted) == 3:
                for v in contracted:
                    rest = tuple(u for u in contracted if u != v)
                    add(source(retained, evens, pairs+[(t.root, v), rest]))
    return out


def old_column(g, t):
    load = F(0)
    raw = F(0)
    count = 0
    all_sources = old_inverse(g, t)
    patterns = {}
    for s in sorted(all_sources):
        items, q, gamma = old_row(g, s)
        weights = dict(items)
        require(t in weights, "old inverse slot really reaches this target")
        raw += weights[t]
        eligible = gamma >= 1  # fixed old certificate; do not change to q >= 1
        if eligible:
            count += 1
            load += weights[t]/q  # actual entire row, not Gamma or a lower bound
        pat = (len(s.q), tuple(map(len, s.evens)), len(s.pairs), eligible, q)
        patterns[pat] = patterns.get(pat, 0)+1
    require(raw <= 1 and load <= 1, "named old column capacity")
    return load, count, len(all_sources), patterns


def local_maps():
    g = complete(11)
    p = source(range(5), (tuple(range(5, 11)),))
    families = (
        ("D", forward_d, lambda gg, t: inverse_d(gg, t, 5, 6), 5, 8),
        ("V", forward_v, lambda gg, t: inverse_v(gg, t, 6), 5, 4),
        ("M", forward_merge, lambda gg, t: inverse_merge(gg, t, 5, 6), 60, 20),
        ("C", forward_c, lambda gg, t: inverse_c(gg, t, 5, 6), 6, 10),
    )
    reps = {}
    for name, forward, inverse, degree, inv_degree in families:
        outs = forward(g, p)
        require(len(outs) == degree, "complete P forward " + name)
        for t in outs:
            parents = inverse(g, t)
            require(len(parents) == inv_degree and p in parents, "complete P inverse " + name)
            for s in parents:
                require(t in forward(g, s), "P inverse-forward round trip " + name)
        reps[name] = min(outs)
        print("MAP P e=6 " + name + ": forward=" + str(degree) + "; actual inverse=" + str(inv_degree))

    twin = target(0, (tuple(range(1, 6)), tuple(range(6, 11))))
    twin_sources = inverse_c(g, twin, 5, 6)
    identity_counts = sorted(sum(set(s.q) == set(c) for s in twin_sources) for c in twin.cycles)
    require(identity_counts == [5, 5], "two five-cycle identities both counted")
    cut = complete(11, ((0, 1),))
    require(len(inverse_c(cut, twin, 5, 6)) == 8, "twin C filters actual illegal insertion slots")
    g13 = complete(13)
    unequal = target(0, (tuple(range(1, 6)), tuple(range(6, 13))))
    parents = inverse_c(g13, unequal, 5, 8)
    require(len(parents) == 7, "e=8 C unique retained five-cycle")
    require(all(unequal in forward_c(g13, s) for s in parents), "e=8 C round trips")
    print("IDENTITY C: e=6 gives 5+5=10; one missing root edge gives 8; e=8 gives 7")

    missing = complete(11, ((0, 5),))
    require(len(forward_merge(missing, p)) == 56, "P missing cross edge removes four candidates")
    for t in forward_merge(missing, p):
        require(p in inverse_merge(missing, t, 5, 6), "P sparse merge recovery")
    b = source(range(3), (tuple(range(3, 9)),), ((9, 10),))
    b_out = forward_merge(g, b)
    require(len(b_out) == 36, "B complete forward degree")
    for t in b_out:
        parents = inverse_merge(g, t, 3, 6, 1)
        require(len(parents) == 16 and b in parents, "B inverse 2(e+2)")
        require(all(t in forward_merge(g, s) for s in parents), "B inverse-forward round trips")
    require(len(forward_merge(complete(11, ((0, 3),)), b)) == 32,
            "B missing cross edge removes four candidates")
    future = inverse_d(g, reps["D"], 3, 6, 1)
    require(len(future) == 4, "future B direct-release needs four inverse slots")
    require(all(reps["D"] in forward_d(g, s) for s in future), "future B D identities")
    print("MAP B e=6: forward=36; inverse=16; one missing cross edge gives forward=32")
    print("MAP missing P cross edge: forward=56=60-4; future B direct-release inverse=4")

    p_spectra = {tuple(sorted(map(len, t.cycles))) for t in reps.values()}
    b_spectrum = tuple(sorted(map(len, min(b_out).cycles)))
    require(len(p_spectra) == 4 and b_spectrum not in p_spectra, "actual P/B spectra disjoint")
    tri = source(range(3), (tuple(range(3, 11)),))
    require(b_spectrum == tuple(sorted(map(len, min(forward_d(g, tri)).cycles))),
            "B shares actual A D spectrum")
    require(tuple(sorted(map(len, reps["M"].cycles))) ==
            tuple(sorted(map(len, min(forward_merge(g, tri)).cycles))), "P M shares actual A M spectrum")
    require(5 < 5+2, "e=6 MAIN k=5 cannot meet Delta>=5 and k>=Delta+2")
    print("SPECTRA P={(2,2,6),(4,6),(10),(5,5)}; B=A-D=(2,8); P-M=A-M=(10)")
    return g, p, tri, b, reps


def actual_columns(g, p, tri, b, reps):
    # In complete F, every target of a specified cycle spectrum is related by
    # a vertex permutation; the directed source family is likewise transitive.
    # Consequently these representative-column values give the actual full
    # triangle row, not a substitute coarse lower bound.
    tri_data = {}
    for name, forward, inverse, fdeg, ideg in (
        ("D", forward_d, lambda gg, t: inverse_d(gg, t, 3, 8), 3, 2),
        ("C", forward_c, lambda gg, t: inverse_c(gg, t, 3, 8), 8, 7),
        ("M", forward_merge, lambda gg, t: inverse_merge(gg, t, 3, 8), 48, 20),
    ):
        outs = forward(g, tri)
        require(len(outs) == fdeg, "triangle named forward " + name)
        t = min(outs)
        require(len(inverse(g, t)) == ideg, "triangle named inverse " + name)
        load, eligible, total, patterns = old_column(g, t)
        tri_data[name] = (1-load, fdeg, ideg, t)
        print("OLD A-" + name + ": eligible=" + str(eligible) + "/" + str(total) + "; normalized load=" + str(load))
    theta = sum((rho*F(fdeg, ideg) for rho, fdeg, ideg, _ in tri_data.values()), F(0))
    require(theta > F(7, 4), "actual named triangle row exceeds claimed bound")
    require(theta > 2, "complete e=6 named triangle stronger actual surplus")
    print("ACTUAL triangle A_8 whole row Theta=" + str(theta) + "; normalize by this value")

    psi = F(0)
    expected_old = {"D": F(41, 229), "V": F(0), "M": F(205, 459), "C": F(0)}
    fdegs = {"D": 5, "V": 5, "M": 60, "C": 6}
    idegs = {"D": 8, "V": 4, "M": 20, "C": 10}
    for name, t in sorted(reps.items()):
        load, admitted, total, patterns = old_column(g, t)
        require(load == expected_old[name], "actual full-old-row load P " + name)
        rho = 1-load
        triangle_load = rho/theta if name == "M" else F(0)
        sigma = rho-triangle_load
        require(sigma >= 0, "actual sigma nonnegative")
        if name == "M":
            require(len(inverse_merge(g, t, 3, 8)) == 20, "all A M inverse slots paid")
            require(sigma >= F(3, 7)*rho, "sigma M at least 3 rho / 7")
        contribution = fdegs[name]*sigma/idegs[name]
        psi += contribution
        require(load+triangle_load+idegs[name]*sigma/idegs[name] == 1,
                "old + actual normalized A + all P column is one")
        print("COLUMN P-" + name + ": old=" + str(load) + "; A=" + str(triangle_load)
              + "; sigma=" + str(sigma) + "; total=1; old eligible=" + str(admitted) + "/" + str(total))
    require(psi > 1, "actual named P admitted")
    b_target = min(forward_merge(g, b))
    old_b, admitted, total, _ = old_column(g, b_target)
    require(old_b == F(33, 128), "B target actual old row includes I/S/P")
    rho_b = 1-old_b
    a_load_b = rho_b/theta
    sigma_b = rho_b-a_load_b
    require(sigma_b >= rho_b/2, "B target actual triangle surplus releases half rho")
    require(len(inverse_d(g, b_target, 3, 8)) == 2, "B target actually occupied by triangle D")
    require(old_b+a_load_b+16*sigma_b/16 == 1, "actual B combined column")
    xi = F(36, 16)*sigma_b
    require(xi > 1, "named B e=6 admitted by actual Xi even before sufficient e=20 bound")
    print("COLUMN B=A-D: old=" + str(old_b) + "; A=" + str(a_load_b)
          + "; sigma=" + str(sigma_b) + "; total=1; old eligible=" + str(admitted) + "/" + str(total))
    print("ACTUAL named whole rows: Psi=" + str(psi) + "; Xi=" + str(xi))

    _, old_p, gamma_p = old_row(g, p)
    _, old_b_row, gamma_b = old_row(g, b)
    require(old_p == F(1, 10) and gamma_p == old_p, "P e=6 old row and twin identity")
    require(old_b_row == F(729, 779) and gamma_b == old_b_row, "B actual old row excluded")
    print("ELIGIBILITY complete named P old q=1/10; B old q=729/779; both excluded from O")

    # This specifically distinguishes old-source eligibility from normalization.
    # The original Gamma certificate excludes this source, although the optional
    # independently authorized actual-degree extension would be allowed to add it.
    witness_g = complete(15, ((1, 13), (8, 14), (3, 13), (5, 14)))
    witness_s = source(range(9), (tuple(range(9, 13)),), ((13, 14),))
    _, actual, gamma = old_row(witness_g, witness_s)
    require(actual > 1 > gamma, "qualification cannot silently be replaced by q bound")
    print("ELIGIBILITY guard: q=" + str(actual) + ">1 but Gamma=" + str(gamma)
          + "<1; excluded from the chosen original-Gamma O")


def component_checks():
    q, r = tuple(range(5)), tuple(range(5, 11))
    g = Graph(11, frozenset(cycle_edges(q) | cycle_edges(r)))
    p = source(q, (r,))
    require(not forward_v(g, p) and not forward_merge(g, p) and not forward_c(g, p),
            "independent chordless C5 has no V/M; named C6 has no C")
    outs = forward_d(g, p)
    require(len(outs) == 5, "component P has five D outputs")
    for t in outs:
        require(len(inverse_d(g, t, 5, 6)) == 2, "component D inverse is two orientations")
        require(old_column(g, t)[0] == 0, "component roots have no old occupancy")
    require(F(5, 2) > 1, "component exact P row")
    q3, r6, pair = tuple(range(3)), tuple(range(3, 9)), (9, 10)
    gb = Graph(11, frozenset(cycle_edges(q3) | cycle_edges(r6) | {pair}))
    b = source(q3, (r6,), (pair,))
    require(not forward_merge(gb, b), "independent C3 makes B new relation empty")
    print("COMPONENT C5 disjoint C6: P D row=5/2, V=M=C=0, old D load=0")
    print("COMPONENT independent C3: B merge relation has degree 0; no new B occupancy")


def frozen_inputs(args):
    # Verify handed-off bytes before decoding or inspecting their contents.
    for label, path, expected in (("draft", args.draft, DRAFT_SHA),
                                  ("technical", args.technical, TECH_SHA)):
        payload = Path(path).read_bytes()
        actual = sha256(payload).hexdigest()
        require(actual == expected, label + " frozen SHA-256 mismatch")
        print("SHA256 " + label + " " + actual)
        text = payload.decode("utf-8")
        require("实际" in text and "Hall" in text, label + " expected mathematical document")
    root = Path(args.repository_root)
    subprocess.run(["git", "-C", str(root), "cat-file", "-e", BASE+"^{commit}"],
                   check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    for path, expected in OLD_INPUTS.items():
        require(sha256((root/path).read_bytes()).hexdigest() == expected, "old input changed: " + path)
        committed = subprocess.run(["git", "-C", str(root), "show", BASE+":"+path],
                                   check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
        require(sha256(committed).hexdigest() == expected, "baseline old input mismatch: " + path)
    print("OLD INPUTS " + BASE + ": 4 exact files unchanged; no old checker executed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True)
    parser.add_argument("--technical", required=True)
    parser.add_argument("--repository-root", required=True)
    args = parser.parse_args()
    frozen_inputs(args)
    algebra_checks()
    local = local_maps()
    actual_columns(*local)
    component_checks()
    print("PASS scoped joint certificate: exact algebra, named maps, actual rows, and shared columns")
    print("SCOPE internal fresh-context same-model review; no all-graphs search, old reruns, Lean, CI, or global-conjecture claim")


if __name__ == "__main__":
    main()
