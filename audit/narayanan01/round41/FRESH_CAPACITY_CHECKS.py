#!/usr/bin/env python3
"""Independent ROUND41 capacity checks; no project/helper imports.

Finite scope: cyclic binary words and five named q=28 actual covers.
This script is not a graph-order enumeration or an infinite proof.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import itertools
import json
import time

START = time.monotonic()
ROOT = Path(__file__).resolve().parents[3]
INPUTS = {
    "audit/narayanan01/round41/GLOBAL_STRUCTURE.md": "860e02b6ecba736140c9992e8dee9f596968ed682bbd2a046719cb2da3f5045e",
    "audit/narayanan01/round41/INTERFACE67.md": "036351baa3f2a3ba3d32aa9ca93bb2dd756872a8254b3e319503fb4a4e263650",
}
for name, expected in INPUTS.items():
    actual = sha256((ROOT / name).read_bytes()).hexdigest()
    assert actual == expected, (name, actual)


def canonical(c):
    c = tuple(c)
    k = c.index(min(c))
    return c[k:] + c[:k]


def reverse(c):
    return canonical(tuple(reversed(c)))


def pair(a, b):
    return tuple(sorted((a, b)))


def matching(ms):
    return tuple(sorted(pair(*p) for p in ms))


def phi(es):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in es), Q(0))


def target(z, es, ms):
    return (z, tuple(sorted(canonical(c) for c in es)), matching(ms))


class Graph:
    def __init__(self, mode, q=28):
        self.mode, self.q = mode, q
        self.n = 7 * q + 27
        self.adj = [set() for _ in range(self.n)]
        self.blocks = [tuple(range(7 + i * q, 7 + (i + 1) * q)) for i in range(7)]
        self.core = set(itertools.chain.from_iterable(self.blocks))
        self.marks = {b[0] for b in self.blocks}
        pcount = 7 if mode == "global" else 2
        joined = 6 if mode == "r6" else 7
        self.ports = {v for b in self.blocks[:joined] for v in b[1:1 + pcount]}
        self.regions = [self.blocks[:joined]] + ([[self.blocks[6]]] if joined == 6 else [])
        for i in range(7):
            self.add(i, (i + 1) % 7)
        for i, b in enumerate(self.blocks):
            for a, c in itertools.combinations(b, 2):
                self.add(a, c)
            self.add(b[0], i)
            for a in b[1:]:
                for u in range(7):
                    self.add(a, u)
        joined_core = set(itertools.chain.from_iterable(self.blocks[:joined]))
        for p in self.ports:
            for a in joined_core - {p}:
                self.add(p, a)
        self.satellites = []
        for j in range(4):
            c = tuple(range(7 + 7 * q + 5 * j, 12 + 7 * q + 5 * j))
            self.satellites.append(c)
            for i in range(5):
                self.add(c[i], c[(i + 1) % 5])
            self.add(0, c[0])
        self.profile_cache = {}

    def add(self, a, b):
        self.adj[a].add(b)
        self.adj[b].add(a)

    def edge(self, a, b):
        return b in self.adj[a]

    def legal_cycle(self, c):
        return len(set(c)) == len(c) and all(self.edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))

    def dv(self, v):
        path = [(v + i) % 7 for i in range(1, 7)]
        return matching(zip(path[::2], path[1::2]))

    def remainder_cover(self, removed):
        es = []
        for region in self.regions:
            vertices = set(itertools.chain.from_iterable(region)) - set(removed)
            chunks = [sorted(set(b) & vertices - self.ports) for b in region]
            chunks = [c for c in chunks if c]
            available = sorted(vertices & self.ports)
            if len(region) == 1:
                c = sorted(vertices)
            else:
                assert len(available) >= len(chunks)
                c = []
                for i, chunk in enumerate(chunks):
                    c += chunk + [available[i]]
                c += available[len(chunks):]
            assert len(c) >= 4 and len(c) % 2 == 0 and self.legal_cycle(c)
            es.append(canonical(c))
        return tuple(es)

    def profile(self, c, es, ms):
        key = (min(canonical(c), reverse(c)), tuple(sorted(map(canonical, es))), matching(ms))
        if key in self.profile_cache:
            return self.profile_cache[key]
        p = phi(es)
        k = w = Q(0)
        degree = []
        miss = []
        endpoints = tuple(itertools.chain.from_iterable(ms))
        for odd in [c] + self.satellites:
            n = len(odd)
            r = sum(not self.edge(a, b) for a in odd for b in endpoints)
            a = p + Q(n + 1, 2 * n)
            d = 0
            for j in range(n):
                left, right = odd[j - 1], odd[(j + 1) % n]
                for x, y in ms:
                    d += 2 * (self.edge(left, x) and self.edge(right, y))
                    d += 2 * (self.edge(left, y) and self.edge(right, x))
            k += Q(max(0, len(ms) * n - r), n) / a
            w += Q(d, 4 * n) / a
            degree.append(d)
            miss.append(r)
        assert all(d == 0 for d in degree[1:])
        assert all(r >= 39 for r in miss[1:])
        assert w >= k
        ans = (k, w, degree, miss)
        self.profile_cache[key] = ans
        return ans

    def outputs(self, c, es, ms, z, borrowed):
        j = c.index(z)
        path = c[j + 1:] + c[:j]
        keep = [p for p in ms if p != borrowed]
        ans = set()
        for a in (borrowed, borrowed[::-1]):
            r = tuple(path) + tuple(a)
            if self.legal_cycle(r):
                ans.add(target(z, tuple(es) + (r,), keep))
                ans.add(target(z, tuple(es) + (reverse(r),), keep))
        return ans

    def pool_data(self, c, ms):
        uv = set(c) & set(range(7))
        if len(uv) != 1:
            return None
        v = next(iter(uv))
        nonu = [p for p in ms if all(x >= 7 for x in p)]
        if len(nonu) != 1 or matching([p for p in ms if p != nonu[0]]) != self.dv(v):
            return None
        return v, nonu[0]

    def exits(self, c, es, ms):
        data = self.pool_data(c, ms)
        assert data is not None
        v, p = data
        def neighbors(z):
            j = c.index(z)
            return c[j - 1], c[(j + 1) % len(c)]
        marks = sorted(set(c) & self.marks)
        nonports = sorted((set(c) & self.core) - self.ports)
        ordinary = (set(c) & self.core) - self.marks
        if self.mode == "r6":
            good = sorted(z for z in ordinary if set(neighbors(z)) <= ordinary)
            away_marks = [z for z in marks if v not in neighbors(z)]
            if good:
                z = good[0]
            elif away_marks:
                z = away_marks[0]
            elif marks:
                z = marks[0]
            else:
                z = min(set(neighbors(v)) & self.core)
        elif nonports:
            z = marks[0] if marks else nonports[0]
        else:
            z = v
        if z == v:
            chosen = [a for a in self.dv(v) if not any(self.edge(v, x) for x in a)]
            assert len(chosen) == 1
        elif v in neighbors(z):
            chosen = [a for a in self.dv(v) if any(self.edge(v, x) for x in a)]
            assert len(chosen) == 2
        else:
            chosen = [min(self.dv(v))]
        result = set()
        for a in chosen:
            result |= self.outputs(c, es, ms, z, a)
        assert len(result) == 4
        for out in result:
            root, even, mt = out
            assert sum(map(len, even)) == 7 * self.q
            assert {root} | set(itertools.chain.from_iterable(mt)) != set(range(7))
            assert len(set(itertools.chain.from_iterable(even))) == 7 * self.q
            assert phi(even) == phi(es) + Q(len(c) + 1, 2 * len(c))
        return result

    def inventory(self, t):
        z, evens, mt = t
        ph = phi(evens)
        baseline = Q(0)
        marked = set()
        sources = set()
        rows = []
        for h, r in enumerate(evens):
            n = len(r)
            w = Q(1, 4 * (n - 1)) / ph
            es = evens[:h] + evens[h + 1:]
            zeros = {i for i, a in enumerate(r) if not self.edge(z, a)}
            bad = {i for i in range(n) if not self.edge(z, r[i - 1]) or not self.edge(z, r[(i + 2) % n])}
            assert bad == {(i + 1) % n for i in zeros} | {(i - 2) % n for i in zeros}
            usable = qualified = 0
            load = Q(0)
            for i in range(n):
                if i in bad:
                    continue
                b = pair(r[i], r[(i + 1) % n])
                path = tuple(r[(i + j) % n] for j in range(2, n))
                c = canonical((z,) + path)
                ms = matching(tuple(mt) + (b,))
                assert self.legal_cycle(c)
                usable += 2
                k, mass, _, _ = self.profile(c, es, ms)
                for direction in (c, reverse(c)):
                    identity = (direction, es, ms)
                    assert identity not in sources
                    sources.add(identity)
                if k < 1:
                    continue
                qualified += 2
                load += 2 * w / mass
                if self.pool_data(c, ms) is not None:
                    pools = self.outputs(c, es, ms, *self.pool_data(c, ms))
                    assert 0 < len(pools) <= 4
                    if t in self.exits(c, es, ms):
                        marked.update((c, reverse(c)))
            assert 2 * n * w - load >= 2 * len(bad) * w >= 2 * len(zeros) * w
            baseline += load
            rows.append({"length": n, "zeros": len(zeros), "invalid_blocks": len(bad),
                         "usable_directions": usable, "qualified_directions": qualified,
                         "baseline": str(load), "weight": str(w),
                         "u_vertices": sorted(set(r) & set(range(7)))})
        assert baseline <= 1
        bound = 2 if z < 7 else 4
        assert len(marked) <= bound
        active = next(row for row in rows if row["u_vertices"])
        cap = len(marked) * Q(2, 7) * Q(active["weight"])
        assert baseline + cap <= 1
        if z < 7:
            assert len(active["u_vertices"]) == 2
            assert active["invalid_blocks"] == (3 if active["length"] == 4 else 4)
        elif self.mode != "r6":
            stock = 6 * self.q - (44 if self.mode == "global" else 14)
            assert sum(row["zeros"] for row in rows) >= stock
            reserve = Q(stock, 2 * (7 * self.q - 1)) / ph
            assert 1 - baseline >= reserve
            assert reserve > Q(2, 21) / ph
        else:
            assert any(row["zeros"] == row["length"] for row in rows)
            assert 1 - baseline >= Q(1, 2) / ph
        return {"root": z, "phi": str(ph), "channels": rows, "full_baseline": str(baseline),
                "potential_marked_directions": len(marked), "all_marked_increment_cap": str(cap),
                "baseline_plus_cap": str(baseline + cap), "row_profiles": len(self.profile_cache)}


words = 0
for n in range(4, 19, 2):
    for mask in range(1 << n):
        zero = {i for i in range(n) if not (mask >> i) & 1}
        forbidden = {i for i in range(n) if (i - 1) % n in zero or (i + 2) % n in zero}
        shifts = {(i + 1) % n for i in zero} | {(i - 2) % n for i in zero}
        assert forbidden == shifts and len(forbidden) >= len(zero)
        words += 1
    zero = {0, 1}
    assert len({(i + 1) % n for i in zero} | {(i - 2) % n for i in zero}) == (3 if n == 4 else 4)

# Exact identities at selected parameters are checks; the accompanying report
# proves the all-q inequalities by subtracting the q=28 boundary expression.
for q in (28, 30, 36, 100):
    g = Q(6 * q - 44, 2 * (7 * q - 1)) - Q(2, 21)
    i = Q(6 * q - 14, 2 * (7 * q - 1)) - Q(2, 21)
    assert g == Q(49 * q - 460, 21 * (7 * q - 1))
    assert g - Q(304, 1365) == Q(151 * (q - 28), 195 * (7 * q - 1))
    assert i == Q(49 * q - 145, 21 * (7 * q - 1))
    assert i - Q(409, 1365) == Q(46 * (q - 28), 195 * (7 * q - 1))
assert 1 - Q(17, 42) / 4 == Q(151, 168)
assert 1 - Q(304, 1365) / 4 == Q(1289, 1365)
assert 1 - Q(409, 1365) / 4 == Q(5051, 5460)

results = []
for mode, kind in (("global", "nonport_c3"), ("global", "port_c3"),
                   ("global", "all_mixed_one_circle"), ("r6", "port_c3"),
                   ("r7", "port_c3")):
    g = Graph(mode)
    if kind == "nonport_c3":
        ordinary_nonports = sorted(set(g.blocks[0]) - g.ports - g.marks)
        ports = sorted(set(g.blocks[0]) & g.ports)
        r = tuple(ordinary_nonports[:2] + ports[:2])
        rest = g.remainder_cover(r)
    elif kind == "port_c3":
        ports = sorted(g.ports)[:4] if mode == "global" else [g.blocks[i][1] for i in range(4)]
        r = tuple(ports)
        rest = g.remainder_cover(r)
    else:
        r, = g.remainder_cover(())
        rest = ()
    assert g.legal_cycle(r)
    p = pair(r[-2], r[-1])
    c = canonical((0,) + tuple(r[:-2]))
    assert g.legal_cycle(c)
    ms = matching(g.dv(0) + (p,))
    k, mass, degree, miss = g.profile(c, rest, ms)
    assert k >= 1
    poolouts = g.outputs(c, rest, ms, 0, p)
    assert len(poolouts) == 4
    exits = g.exits(c, rest, ms)
    actual = min(exits)
    inventory = g.inventory(actual)
    if mode == "global" and kind == "nonport_c3":
        active = next(x for x in inventory["channels"] if x["u_vertices"])
        assert active["length"] == 4 and active["zeros"] == 0
        assert inventory["potential_marked_directions"] == 4
    results.append({"graph": mode, "q": g.q, "n": g.n, "fixture": kind,
                    "old_circle": list(c), "old_matching": ms, "pool_even_lengths": [len(r)] + list(map(len, rest)),
                    "K": str(k), "W": str(mass), "degrees": degree, "missing_cross_edges": miss,
                    "four_exits": len(exits), "target": actual, "inventory": inventory})

print(json.dumps({"status": "PASS", "input_sha256": INPUTS, "cyclic_binary_words": words,
                  "fixtures": results, "elapsed_seconds": round(time.monotonic() - START, 3)}, indent=2))
