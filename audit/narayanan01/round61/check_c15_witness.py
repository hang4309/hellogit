#!/usr/bin/env python3
"""Literal R61 C15 positive-loss witness arithmetic only.

This is deliberately NOT the full R61 source-union checker. It rebuilds
the displayed 15-cycle, matching, 21-edge fixed-core F graph, r/J/legal
counts, and exact K/W/f arithmetic. It does not generate R50/R51 pool
allocations or certify complete-row loss (including V10).
"""
from fractions import Fraction as Q
import json

CORE = tuple(range(12))
F_EDGES = {
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6),
    (4,7),(7,8),(0,8),(4,9),(9,10),(0,10),
    (5,8),(7,9),(6,10),(5,7),(6,8),
    (0,11),(5,11),(10,11),
}
F_EDGES = {tuple(sorted(e)) for e in F_EDGES}
assert len(F_EDGES) == 21

Q_cycle = (1,"o0",2,"o1",3,"o3",4,"o5","o6",10,"o7","o8",11,"o9","o10")
M = ((0,8),(5,6),(7,9))
e = 16
A = Q(6,5)

def F(a,b):
    if a == b:
        return False
    if isinstance(a,int) and isinstance(b,int):
        return tuple(sorted((a,b))) in F_EDGES
    return True

assert len(Q_cycle) == 15 and len(set(Q_cycle)) == 15
assert all(F(Q_cycle[i],Q_cycle[(i+1)%15]) for i in range(15))
Q_core = {v for v in Q_cycle if isinstance(v,int)}
M_vertices = {v for pair in M for v in pair}
assert Q_core == {1,2,3,4,10,11}
assert M_vertices == {0,5,6,7,8,9}
assert Q_core.isdisjoint(M_vertices)
assert Q_core | M_vertices == set(CORE)

r = sum(not F(q,z) for q in Q_cycle for pair in M for z in pair)
J = legal = 0
for i in range(15):
    a,b = Q_cycle[i-1], Q_cycle[(i+1)%15]
    for u,v in M:
        for x,y in ((u,v),(v,u)):
            ex,ey = F(a,x),F(b,y)
            J += int(not ex and not ey)
            legal += int(ex and ey)
D_I = 2*legal
K = (Q(3)-Q(r,15))/A
W = Q(D_I,4*(e-1))/A
beta = 1/(4*(e-1)*A)
f = beta/W

assert (r,J,legal,D_I) == (27,14,50,100)
assert K == 1
assert W == Q(25,18)
assert beta == Q(1,72)
assert f == Q(1,100)

def frac(x):
    return f"{x.numerator}/{x.denominator}"

result = {
    "scope": "literal C15 witness arithmetic only; not the complete R61 flow checker",
    "assertions": "all passed",
    "fixed_core_F_edges": len(F_EDGES),
    "Q_length": len(Q_cycle),
    "Q_cycle_edges_all_in_F": True,
    "Q_core": sorted(Q_core),
    "matching": [list(p) for p in M],
    "r": r,
    "J": J,
    "legal_oriented_patterns_before_direction": legal,
    "D_I": D_I,
    "A": frac(A),
    "K": frac(K),
    "W": frac(W),
    "beta_Q": frac(beta),
    "f": frac(f),
    "four_T10_outputs_lower_bound": frac(4*f),
    "complete_row_loss": "NOT COMPUTED: same-matching V10 pools and full allocation ledger remain open",
}
print(json.dumps(result, indent=2, sort_keys=True))
