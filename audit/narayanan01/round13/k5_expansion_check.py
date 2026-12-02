#!/usr/bin/env python3
"""Exact fixed-K5 deleted-column expansion check; no ambient graph enumeration."""
from itertools import permutations, combinations
from collections import Counter

def canon_cycle(seq):
    seq = tuple(seq)
    return min(seq[i:] + seq[:i] for i in range(len(seq)))

def directed_cycles(items):
    items = tuple(sorted(items))
    first = items[0]
    return [ (first,) + p for p in permutations(items[1:]) ]

def matchings4(items):
    a, b, c, d = items
    return [
        frozenset((frozenset((a,b)), frozenset((c,d)))),
        frozenset((frozenset((a,c)), frozenset((b,d)))),
        frozenset((frozenset((a,d)), frozenset((b,c)))),
    ]

vertices = tuple(range(5))
P = [ (0,) + p for p in permutations((1,2,3,4)) ]
B = []
for tri in combinations(vertices, 3):
    rem = tuple(x for x in vertices if x not in tri)
    for cyc in directed_cycles(tri):
        B.append((cyc, frozenset((frozenset(rem),))))

D = [(v, M) for v in vertices
     for M in matchings4(tuple(x for x in vertices if x != v))]
V = [(v, cyc) for v in vertices
     for cyc in directed_cycles(tuple(x for x in vertices if x != v))]

rows = [("P", p) for p in P] + [("B", b) for b in B]
cols = [("D", d) for d in D] + [("V", v) for v in V]
adj = {r: set() for r in rows}

for p in P:
    for root in vertices:
        i = p.index(root)
        path = tuple(p[(i+j) % 5] for j in range(1,5))
        M = frozenset((frozenset(path[:2]), frozenset(path[2:])))
        adj[("P",p)].add(("D",(root,M)))
        adj[("P",p)].add(("V",(root,canon_cycle(path))))

for cyc, matching in B:
    pair = next(iter(matching))
    for root in cyc:
        x, y = [z for z in cyc if z != root]
        M = frozenset((frozenset((x,y)), frozenset(pair)))
        adj[("B",(cyc,matching))].add(("D",(root,M)))
        a, b = tuple(pair)
        for raw in ((x,y,a,b), (x,y,b,a)):
            c = canon_cycle(raw)
            adj[("B",(cyc,matching))].add(("V",(root,c)))
            adj[("B",(cyc,matching))].add(("V",(root,canon_cycle(tuple(reversed(c))))))

assert (len(rows), len(cols)) == (44,45)
assert Counter(len(adj[r]) for r in rows) == {10:24, 15:20}
assert Counter(sum(c in adj[r] for r in rows) for c in cols) == {12:45}

def min_cut_capacity(n, edges, source, sink):
    """Dinic max-flow; capacities are small nonnegative integers."""
    g = [[] for _ in range(n)]
    def add(u, v, cap):
        g[u].append([v, cap, len(g[v])])
        g[v].append([u, 0, len(g[u])-1])
    for u,v,c in edges:
        add(u,v,c)
    flow = 0
    while True:
        level = [-1]*n
        level[source] = 0
        q = [source]
        for u in q:
            for v,cap,rev in g[u]:
                if cap and level[v] < 0:
                    level[v] = level[u]+1
                    q.append(v)
        if level[sink] < 0:
            return flow
        it = [0]*n
        def dfs(u, f):
            if u == sink:
                return f
            while it[u] < len(g[u]):
                e = g[u][it[u]]
                v,cap,rev = e
                if cap and level[v] == level[u]+1:
                    z = dfs(v, min(f,cap))
                    if z:
                        e[1] -= z
                        g[v][rev][1] += z
                        return z
                it[u] += 1
            return 0
        while True:
            z = dfs(source, 10**6)
            if not z:
                break
            flow += z

def forced_surplus(R, C, forced, A):
    # min_X (|N(X)|-|X|), over X containing forced.
    # The cut capacity is |R|-|X|+|N(X)|.
    nr, nc = len(R), len(C)
    s, t = 0, 1+nr+nc
    edges = []
    posr = {r:1+i for i,r in enumerate(R)}
    posc = {c:1+nr+i for i,c in enumerate(C)}
    INF = 10**6
    for r in R:
        edges.append((s, posr[r], INF if r == forced else 1))
        for c in A[r]:
            if c in posc:
                edges.append((posr[r], posc[c], INF))
    for c in C:
        edges.append((posc[c], t, 1))
    cut = min_cut_capacity(t+1, edges, s, t)
    return cut - nr

minimum = 10**6
witness = None
checks = 0
for deleted in cols:
    R = [r for r in rows if deleted not in adj[r]]
    C = [c for c in cols if c != deleted]
    assert len(R) == 32 and len(C) == 44
    for forced in R:
        surplus = forced_surplus(R, C, forced, adj)
        checks += 1
        if surplus < minimum:
            minimum, witness = surplus, (deleted, forced)

assert checks == 1440
assert minimum == 9, (minimum, witness)
print(f"PASS: {checks} forced min-cuts; min |N(X)|-|X| = {minimum}")
print("All 45 deleted-column cases leave a 32x44 relation with +9 expansion.")
print("This checks only the fixed K5 local relation, not ambient graph families.")
