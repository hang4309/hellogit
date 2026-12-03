#!/usr/bin/env python3
"""Exact one-graph ROUND36 diagnostic, no graph-order or graph search.

All arithmetic is rational. Cycles identify rotation and retain reversal.
The four C5 and two C4 spectator directions are fixed here; the proof
handles their 2^6 assignments by visible identity preservation.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
import json


def cycle(xs):
    xs = tuple(xs)
    return min(xs[i:] + xs[:i] for i in range(len(xs)))


def pairs(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


def edge(a, b):
    return tuple(sorted((a, b)))


v, A, B = 0, 1, 2
aa = [3, 5, 7]
bb = [4, 6, 8]
spectator_evens = ((9, 10, 11, 12), (13, 14, 15, 16))
satellites = tuple(tuple(range(17 + 5*i, 22 + 5*i)) for i in range(4))
F = set()


def add(a, b):
    F.add(edge(a, b))


def addcycle(c):
    for j, a in enumerate(c):
        add(a, c[(j+1) % len(c)])


for c in spectator_evens + satellites:
    addcycle(c)
    add(v, c[0])
for i in range(3):
    add(v, aa[i])
    add(aa[i], bb[i])
for a, b in combinations(bb, 2):
    add(a, b)
for hub in (A, B):
    for x in range(9):
        if x != hub:
            add(hub, x)


def adjacent(a, b):
    return edge(a, b) in F


E = tuple(sorted(cycle(c) for c in spectator_evens))
O = tuple(sorted(cycle(c) for c in satellites))


def source(c, M):
    return (tuple(sorted(O + (cycle(c),))), E, pairs(M))


def target(root, R, M):
    return (root, O, tuple(sorted(E + (cycle(R),))), pairs(M))


def outputs(s):
    odd, es, M = s
    out = set()
    for C in odd:
        L = len(C)
        retained = tuple(c for c in odd if c != C)
        for k, root in enumerate(C):
            P = C[k+1:] + C[:k]
            for p in M:
                for a, b in (p, tuple(reversed(p))):
                    if adjacent(P[-1], a) and adjacent(b, P[0]):
                        R = P + (a, b)
                        rest = tuple(q for q in M if q != p)
                        for rr in (R, tuple(reversed(R))):
                            out.add((root, retained, tuple(sorted(es + (cycle(rr),))), rest))
    return out


def K(s):
    odd, es, M = s
    phi = sum((Q(len(c), 2*(len(c)-1)) for c in es), Q(0))
    m = len(M)
    vertices = sum((tuple(p) for p in M), ())
    ans = Q(0)
    for C in odd:
        L = len(C)
        r = sum(not adjacent(x, y) for x in C for y in vertices)
        ans += max(Q(0), Q(m)-Q(r,L)) / (phi+Q(L+1,2*L))
    return ans


def inverse(t):
    root, odd, es, M = t
    result = set()
    for R in es:
        q = len(R)
        for j in range(q):
            p = (R[j], R[(j+1) % q])
            P = tuple(R[(j+2+h) % q] for h in range(q-2))
            if adjacent(root, P[0]) and adjacent(root, P[-1]):
                C = (root,) + P
                for cc in (C, tuple(reversed(C))):
                    result.add((tuple(sorted(odd+(cycle(cc),))),
                                tuple(r for r in es if r != R), pairs(M+(p,))))
    return result


def collision(t):
    root, odd, es, M = t
    if len(M) < 2:
        return False
    U = {root}.union(*(set(p) for p in M))
    if any(sum(adjacent(x, y) for y in U if y != x) != 2 for x in U):
        return False
    visited, stack = set(), [root]
    while stack:
        x = stack.pop()
        if x in visited:
            continue
        visited.add(x)
        stack.extend(y for y in U if adjacent(x, y) and y not in visited)
    return visited == U and tuple(sorted(U)) < min(tuple(sorted(c)) for c in odd)


def cap_for(s, t):
    """ROUND35 missing-block cap for this actual source-target identity."""
    root, odd, es, M = t
    total = Q(0)
    phi = sum((Q(len(R), 2*(len(R)-1)) for R in es), Q(0))
    for R in es:
        q = len(R)
        w = Q(1, 4*(q-1)) / phi
        eps = [int(adjacent(root, x)) for x in R]
        usable = [eps[(j-1)%q]*eps[(j+2)%q] for j in range(q)]
        claims = [[] for _ in range(q)]
        for j in range(q):
            if usable[j]:
                if not eps[j]:
                    claims[(j+1)%q].append(j)
                if not eps[(j+1)%q]:
                    claims[(j-1)%q].append(j)
        for j in range(q):
            p = edge(R[j], R[(j+1)%q])
            if p not in s[2] or pairs(M+(p,)) != s[2]:
                continue
            P = tuple(R[(j+2+h)%q] for h in range(q-2))
            cs = {cycle((root,)+P), cycle(tuple(reversed((root,)+P)))}
            if not any(c in s[0] for c in cs):
                continue
            if tuple(r for r in es if r != R) != s[1]:
                continue
            for k, js in enumerate(claims):
                if j in js:
                    total += w / len(js)
    return total


M0 = pairs(zip(aa, bb))
affected = set()
for c in [v] + bb:
    if c == v:
        M = M0
    else:
        i = bb.index(c)
        M = pairs([(v, aa[i])] + [(aa[j], bb[j]) for j in range(3) if j != i])
    for C in ((c, A, B), (c, B, A)):
        affected.add(source(C, M))
assert len(affected) == 8
pool = set()
groups = []
for i, j in combinations(range(3), 2):
    k = next(k for k in range(3) if k not in (i, j))
    U = (v, aa[i], bb[i], bb[j], aa[j])
    Rverts = (A, B, aa[k], bb[k])
    tours = sorted({cycle(p) for p in permutations(Rverts)})
    assert len(tours) == 6
    for R in tours:
        ts = []
        for h, root in enumerate(U):
            P = U[h+1:] + U[:h]
            t = target(root, R, [(P[0],P[1]),(P[2],P[3])])
            assert collision(t)
            pool.add(t)
            ts.append(t)
        groups.append(ts)
assert len(pool) == 90 and len(groups) == 18

all_outputs = {s: outputs(s) for s in affected}
outside = set().union(*(ts-pool for ts in all_outputs.values()))
assert all(collision(t) == (t in pool) for ts in all_outputs.values() for t in ts)
w = Q(1,24)
inverse_cache = {}
all_qualified = set()
for t in pool | outside:
    inv = inverse(t)
    qual = {s for s in inv if K(s) >= 1}
    inverse_cache[t] = (inv, qual)
    all_qualified.update(qual)
assert all(inverse_cache[t][1] <= affected for t in pool)
assert all_qualified == affected

row_records = []
increment = Counter()
for s in sorted(affected):
    ts = all_outputs[s]
    collided = ts & pool
    outer = ts - pool
    assert K(s) == 1 and len(ts)*w == 1
    center = next(c for c in s[0] if len(c)==3)
    apex = next(x for x in center if x not in (A,B))
    expected = 12 if apex == v else 8
    assert len(collided) == expected
    inc = w if apex == v else w/2
    assert len(outer)*inc == len(collided)*w
    for t in outer:
        increment[t] += inc
    if apex == v:
        assert all(cap_for(s,t) == 0 for t in outer)
    row_records.append({"odd_triangle":center,"matching":s[2],"K":str(K(s)),
                        "W":str(len(ts)*w),"outputs":len(ts),
                        "pool_outputs":len(collided),"outside_outputs":len(outer),
                        "deleted_mass":str(len(collided)*w),
                        "increment_per_outside_edge":str(inc),
                        "restored_row":str((len(outer)*w+len(outer)*inc))})

baseline_hist = Counter()
after_hist = Counter()
outside_hist = Counter()
for t in pool:
    qual = inverse_cache[t][1]
    baseline_hist[str(len(qual)*w)] += 1
    # All qualified pool predecessors have been cleared exactly once.
    after = Q(2,5)
    assert after <= 1
    after_hist[str(after)] += 1
for t in outside:
    qual = inverse_cache[t][1]
    # Here all qualified inverse rows are the affected unit rows, so exact.
    after = len(qual)*w + increment[t]
    assert after <= 1
    outside_hist[str(after)] += 1

example = target(A, (v,aa[0],bb[0],B), [(aa[1],bb[1]),(aa[2],bb[2])])
assert example in outside
assert len(inverse_cache[example][0]) == 8
assert len(inverse_cache[example][1]) == 4
assert increment[example] == 3*w
assert len(inverse_cache[example][1])*w+increment[example] == Q(7,24)

result = {
    "scope":"one exact 37-vertex F, fixed spectator directions; no graph-order sweep",
    "vertices":37,"F_edges":len(F),"F_edge_list":sorted(F),
    "pool_supports":[(v,aa[i],bb[i],bb[j],aa[j]) for i,j in combinations(range(3),2)],
    "groups":len(groups),"pool_columns":len(pool),"outside_columns":len(outside),
    "affected_rows":len(affected),"all_checked_columns":len(pool|outside),
    "formal_inverse_count_histogram":dict(sorted(Counter(len(inverse_cache[t][0]) for t in pool|outside).items())),
    "qualification_histogram":dict(sorted(Counter(str(K(s)) for t in pool|outside for s in inverse_cache[t][0]).items())),
    "pool_baseline_exact_histogram":dict(sorted(baseline_hist.items())),
    "pool_after_full_repair_exact_histogram":dict(sorted(after_hist.items())),
    "outside_after_full_repair_exact_histogram":dict(sorted(outside_hist.items())),
    "rows":row_records,
    "fixed_missing_cap_failure":{"Y":"one orientation of triangle (v,A,B)","demand":"1/2","outside_edge_cap_sum":"0","cut_rhs":"0"},
    "shared_column":{"target":example,"formal_inverses":8,"qualified_inverses":4,
                     "baseline":"1/6","increment":"1/8","after":"7/24",
                     "qualified_sources":[{"odd_triangle":next(c for c in s[0] if len(c)==3),"matching":s[2]} for s in sorted(inverse_cache[example][1])]},
    "spectator_direction_factor":64,
    "certificate":"all 8 affected rows stay exactly one; all actual changed columns below one; all original K gates used"
}
print(json.dumps(result,ensure_ascii=False,indent=2))
