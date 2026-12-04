#!/usr/bin/env python3
"""Read-only copied graph and original R21 inverse machinery.

Copied pure definitions from R53 drafter control; that script is not imported
or executed, and its pool allocation/repair routines are not copied.
Source SHA256: 8aed923985ed5ceaac05ddd50cfc70e53c69fee0b2adc425bf814d1686e216cf
R54 named control only, not independent review or an unbounded proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
E = 28
CORE = tuple(range(12))
O = tuple(range(100, 100 + E - 3))
SAT = tuple(tuple(range(1000 + 5*j, 1005 + 5*j)) for j in range(4))
VERTICES = set(CORE + O + sum(SAT, ()))


def pair(a, b):
    return tuple(sorted((a, b)))


EDGES = set(map(lambda z: pair(*z), (
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),
    (4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),
    (11,0),(11,5),(11,10)
)))
for C in SAT:
    EDGES.update(pair(a, b) for a, b in zip(C, C[1:] + C[:1]))
    EDGES.add(pair(0, C[0]))


def adj(a, b):
    if a == b:
        return False
    if (a in O and b in CORE + O) or (b in O and a in CORE + O):
        return True
    return pair(a, b) in EDGES


def cycle(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def rev(c):
    return cycle(tuple(reversed(c)))


def family(cs):
    return tuple(sorted(cycle(c) for c in cs))


def matching(es):
    return tuple(sorted(pair(*p) for p in es))


def source(odds, evens, M):
    return family(odds), family(evens), matching(M)


def target(root, odds, evens, M):
    return root, family(odds), family(evens), matching(M)


def check_cover(odds, evens, M, root=None):
    vv = [v for C in odds + evens for v in C] + [v for p in M for v in p]
    if root is not None:
        vv.append(root)
    assert len(vv) == len(set(vv)) and set(vv) == VERTICES
    assert all(len(C) >= 3 and len(C) % 2 for C in odds)
    assert all(len(C) >= 4 and not len(C) % 2 for C in evens)
    assert all(adj(a, b) for C in odds + evens for a, b in zip(C, C[1:] + C[:1]))
    assert all(adj(*p) for p in M)


def phi(cs):
    return sum((F(len(C), 2*(len(C)-1)) for C in cs), F(0))


@lru_cache(None)
def metrics(s):
    odds, evens, M = s
    check_cover(*s)
    K = W = F(0)
    channels = []
    for C in odds:
        L = len(C)
        r = sum(not adj(a, b) for a in C for p in M for b in p)
        A = phi(evens) + F(L+1, 2*L)
        beta = 1/(4*L*A)
        legal = J = 0
        for i, v in enumerate(C):
            left, right = C[i-1], C[(i+1) % L]
            for a, b in M:
                for x, y in ((a, b), (b, a)):
                    yes1, yes2 = adj(left, x), adj(right, y)
                    legal += bool(yes1 and yes2)
                    J += bool(not yes1 and not yes2)
        D = 2*legal
        assert D == 4*(len(M)*L-r) + 2*J
        k = max(F(0), len(M)-F(r, L))/A
        w = D*beta
        assert w >= k
        K += k
        W += w
        channels.append(dict(cycle=C, length=L, r=r, J=J, degree=D,
                             beta=str(beta), K=str(k), W=str(w)))
    return K, W, tuple(channels)


def outputs(s, C, root, p):
    odds, evens, M = s
    i = C.index(root)
    path = C[i+1:] + C[:i]
    found = set()
    for a, b in (p, p[::-1]):
        if adj(path[-1], a) and adj(b, path[0]):
            R = cycle(path + (a, b))
            for rr in (R, rev(R)):
                t = target(root, tuple(c for c in odds if c != C),
                           evens + (rr,), tuple(q for q in M if q != p))
                check_cover(t[1], t[2], t[3], t[0])
                assert t not in found
                found.add(t)
    return found


@lru_cache(None)
def r25_support(t):
    root, odds, evens, M = t
    U = {root} | {v for p in M for v in p}
    if len(U) < 5 or any(sum(adj(v, w) for w in U if w != v) != 2 for v in U):
        return None
    seen = {root}
    while True:
        more = {w for v in seen for w in U if adj(v, w)}
        if more <= seen:
            break
        seen |= more
    if seen != U:
        return None
    rest = U - {root}
    ends = [v for v in rest if sum(adj(v, w) for w in rest if w != v) == 1]
    if len(ends) != 2:
        return None
    path = [min(ends)]
    while len(path) < len(rest):
        nxt = [w for w in rest-set(path) if adj(path[-1], w)]
        if len(nxt) != 1:
            return None
        path.append(nxt[0])
    if matching(zip(path[::2], path[1::2])) != M:
        return None
    U = tuple(sorted(U))
    if U != min([U] + [tuple(sorted(C)) for C in odds]):
        return None
    return U


def inverse_rows(t):
    root, odds, evens, M = t
    A = phi(evens)
    seen = set()
    for R in evens:
        beta = 1/(4*(len(R)-1)*A)
        for j in range(len(R)):
            block = pair(R[j], R[(j+1) % len(R)])
            path = R[j+2:] + R[:j] if j < len(R)-1 else R[1:-1]
            assert len(path) == len(R)-2
            if not (adj(root, path[0]) and adj(root, path[-1])):
                yield R, block, beta, None
                continue
            C = cycle((root,) + path)
            for oldC in (C, rev(C)):
                s = source(odds + (oldC,), tuple(c for c in evens if c != R), M + (block,))
                assert s not in seen
                seen.add(s)
                yield R, block, beta, s


@lru_cache(None)
def old_H(t):
    H = F(0)
    for R, block, beta, s in inverse_rows(t):
        if s is not None:
            K, W, _ = metrics(s)
            if K >= 1:
                H += beta/W
    assert H <= 1
    return H

