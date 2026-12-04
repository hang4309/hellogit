#!/usr/bin/env python3
"""Two named actual-carrier controls; no graph-order sweep or proof by enumeration."""
from fractions import Fraction
import json


def graph(q):
    branches = ((5, 6), (7, 8), (9, 10))
    ordinary = tuple(range(11, 11 + q))
    core = set(range(11)) | set(ordinary)
    edges = {frozenset((i, i + 1)) for i in range(4)}
    for a, b in branches:
        edges.update(frozenset(e) for e in ((4, a), (a, b), (b, 0)))
    for x in ordinary:
        edges.update(frozenset((x, y)) for y in core - {x})
    satellites = []
    for i in range(4):
        c = tuple(range(11 + q + 5 * i, 11 + q + 5 * (i + 1)))
        satellites.append(c)
        edges.update(frozenset((c[j], c[(j + 1) % 5])) for j in range(5))
        edges.add(frozenset((0, c[0])))
    return edges, tuple(satellites)


def control(name, q, Q, M, E, expected):
    edges, satellites = graph(q)
    f = lambda a, b: frozenset((a, b)) in edges
    cycles = (Q,) + satellites
    all_vertices = [v for c in cycles + E for v in c] + [v for p in M for v in p]
    assert len(all_vertices) == len(set(all_vertices)) == 31 + q
    assert set(all_vertices) == set(range(31 + q))
    assert all(f(c[j], c[(j + 1) % len(c)]) for c in cycles + E for j in range(len(c)))
    assert all(f(*p) for p in M)
    phi_E = sum((Fraction(len(c), 2 * (len(c) - 1)) for c in E), Fraction())
    K = W = Fraction()
    details = []
    for C in cycles:
        A = phi_E + Fraction(len(C) + 1, 2 * len(C))
        r = sum(not f(x, y) for x in C for p in M for y in p)
        byroot = {}
        for j, v in enumerate(C):
            x, y = C[j - 1], C[(j + 1) % len(C)]
            byroot[v] = [2 * (f(x, a) * f(y, b) + f(x, b) * f(y, a)) for a, b in M]
        D = sum(sum(ds) for ds in byroot.values())
        K += max(Fraction(), Fraction(4 * len(C) - r, len(C))) / A
        W += Fraction(D, 4 * len(C)) / A
        details.append(dict(r=r, D=D, A=str(A), byroot=byroot))
    pool_count = details[0]['byroot'][0][-1]
    C_exit_count = details[0]['byroot'][7][-1]
    assert (details[0]['r'], details[0]['D'], K, W, pool_count, C_exit_count) == expected
    assert all(d['D'] == 0 for d in details[1:])
    assert K >= 1 and W >= K
    N = {v for pair in M[:-1] for v in pair}
    for support in ({0,1,2,3,4,5,6}, {0,1,2,3,4,7,8}, {0,1,2,3,4,9,10}):
        assert N | {7} != support
    print(json.dumps(dict(name=name, q=q, core_cycle=Q, matching=M, retained_even=E,
                          K=str(K), W=str(W), pool_count=pool_count, C_exit_count=C_exit_count,
                          channels=details), sort_keys=True))


control('43.28_L9', 6, (0,8,7,11,12,13,14,9,10),
        ((1,2),(3,4),(5,6),(15,16)), (),
        (26,64,Fraction(2),Fraction(16,5),4,4))
control('qualified_mixed_C', 10, (0,8,7,11,12,13,14,15,16),
        ((1,2),(3,4),(5,6),(9,17)), ((10,18,19,20),),
        (18,78,Fraction(18,11),Fraction(39,22),2,2))
