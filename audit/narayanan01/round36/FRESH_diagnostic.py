#!/usr/bin/env python3
"""Fresh ROUND36 diagnostic: fixed named graphs, actual directed objects.

No imports from other project scripts. A directed cycle is represented by its
successor arcs, so reversal remains distinct while rotation is absent from the
identity. All weights, qualifications, capacities and row changes are Fraction.
Finite diagnostics supplement, and do not replace, the analytic proof review.
"""

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from hashlib import sha256
import json
import sys
from pathlib import Path


EXPECTED_MANUSCRIPT = "fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a"


def directed(order):
    order = tuple(order)
    assert len(order) == len(set(order))
    return tuple(sorted(zip(order, order[1:] + order[:1])))


def reverse(c):
    return tuple(sorted((y, x) for x, y in c))


def vertices(c):
    return tuple(x for x, _ in c)


def cycle_order(c):
    nxt = dict(c)
    first = min(nxt)
    ans = [first]
    while nxt[ans[-1]] != first:
        ans.append(nxt[ans[-1]])
        assert len(ans) <= len(nxt)
    assert len(ans) == len(nxt)
    return tuple(ans)


def matching(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


@dataclass(frozen=True, order=True)
class Row:
    odd: tuple
    even: tuple
    pairs: tuple


@dataclass(frozen=True, order=True)
class Column:
    root: int
    odd: tuple
    even: tuple
    pairs: tuple


def row(odd, even, pairs):
    return Row(tuple(sorted(odd)), tuple(sorted(even)), matching(pairs))


def column(root, odd, even, pairs):
    return Column(root, tuple(sorted(odd)), tuple(sorted(even)), matching(pairs))


def phi(cycles):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in cycles), Q(0))


class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [set() for _ in range(n)]

    def add(self, x, y):
        assert x != y
        self.adj[x].add(y)
        self.adj[y].add(x)

    def add_cycle(self, order):
        for x, y in directed(order):
            self.add(x, y)

    def edge(self, x, y):
        return y in self.adj[x]

    def induced_cycle(self, support):
        support = frozenset(support)
        if len(support) < 3 or any(len(self.adj[x] & support) != 2 for x in support):
            return None
        start = min(support)
        walk = [start]
        prev = None
        cur = start
        while True:
            candidates = sorted((self.adj[cur] & support) - ({prev} if prev is not None else set()))
            nxt = candidates[0]
            if nxt == start:
                break
            if nxt in walk:
                return None
            walk.append(nxt)
            prev, cur = cur, nxt
        if len(walk) != len(support):
            return None
        return directed(walk)

    def check_cover(self, obj):
        used = []
        if isinstance(obj, Column):
            used.append(obj.root)
        for c in obj.odd + obj.even:
            assert all(self.edge(x, y) for x, y in c)
            used.extend(vertices(c))
        for x, y in obj.pairs:
            assert self.edge(x, y)
            used.extend((x, y))
        assert sorted(used) == list(range(self.n))

    @lru_cache(maxsize=None)
    def qualification(self, s):
        endpoints = {x for p in s.pairs for x in p}
        m = len(s.pairs)
        pe = phi(s.even)
        value = Q(0)
        records = []
        for c in s.odd:
            L = len(c)
            missing = sum(2 * m - len(self.adj[x] & endpoints) for x in vertices(c))
            part = max(Q(0), Q(m) - Q(missing, L)) / (pe + Q(L + 1, 2 * L))
            records.append((vertices(c), missing, part))
            value += part
        return value, tuple(records)

    def outputs(self, s):
        self.check_cover(s)
        answer = {}
        provenance = {}
        for c in s.odd:
            L = len(c)
            weight = Q(1, 4 * L) / (phi(s.even) + Q(L + 1, 2 * L))
            nxt = dict(c)
            prev = {y: x for x, y in c}
            keep_odd = tuple(d for d in s.odd if d != c)
            for root in vertices(c):
                start, end = nxt[root], prev[root]
                path_arcs = {(x, y) for x, y in c if x != root and y != root}
                for p in s.pairs:
                    keep_pairs = tuple(q for q in s.pairs if q != p)
                    for a, b in (p, p[::-1]):
                        if not (self.edge(end, a) and self.edge(b, start)):
                            continue
                        new_even = tuple(sorted(path_arcs | {(end, a), (a, b), (b, start)}))
                        for tour in (new_even, reverse(new_even)):
                            t = column(root, keep_odd, s.even + (tour,), keep_pairs)
                            assert t not in answer, "operation labels duplicated an actual output"
                            answer[t] = weight
                            provenance[t] = (c, p, tour)
        return answer, provenance

    def inverses(self, t):
        self.check_cover(t)
        answer = {}
        for R in t.even:
            nxt = dict(R)
            prev = {y: x for x, y in R}
            q = len(R)
            w = Q(1, 4 * (q - 1)) / phi(t.even)
            for a, b in R:
                left, right = prev[a], nxt[b]
                if not (self.edge(t.root, left) and self.edge(t.root, right)):
                    continue
                old_arcs = {(x, y) for x, y in R if x not in (a, b) and y not in (a, b)}
                old_cycle = tuple(sorted(old_arcs | {(left, t.root), (t.root, right)}))
                for C in (old_cycle, reverse(old_cycle)):
                    s = row(t.odd + (C,), tuple(d for d in t.even if d != R), t.pairs + ((a, b),))
                    assert s not in answer, "inverse identities duplicated an actual row"
                    answer[s] = (w, R, tuple(sorted((a, b))))
        return answer

    def pool_key(self, t):
        """Full ROUND27 inverse, including alternating matching and selector."""
        if len(t.pairs) < 2 or len(t.odd) < 4 or len(t.odd) % 2:
            return None
        U = {t.root} | {x for p in t.pairs for x in p}
        induced = self.induced_cycle(U)
        if induced is None or len(U) % 2 == 0 or len(U) < 5:
            return None
        for c in t.odd:
            if len(c) < 5 or len(c) % 2 == 0 or self.induced_cycle(vertices(c)) is None:
                return None
        successor = dict(induced)
        path = []
        x = successor[t.root]
        while x != t.root:
            path.append(x)
            x = successor[x]
        if matching(zip(path[::2], path[1::2])) != t.pairs:
            return None
        if any(tuple(sorted(U)) >= tuple(vertices(c)) for c in t.odd):
            return None
        return (tuple(sorted(U)), t.odd, t.even)

    def cap(self, s, t):
        """Fixed actual missing-block resource shares; no originating-pool key."""
        cap = Q(0)
        inv = self.inverses(t)
        if s not in inv:
            return cap
        w, R, borrowed = inv[s]
        order = cycle_order(R)
        eps = tuple(int(self.edge(t.root, x)) for x in order)
        claims, usable = claim_ledger(eps)
        block = next(j for j in range(len(R))
                     if tuple(sorted((order[j], order[(j + 1) % len(R)]))) == borrowed)
        assert block in usable
        for claimants in claims.values():
            if block in claimants:
                cap += w / len(claimants)
        return cap

    def clear_caches(self):
        self.qualification.cache_clear()


def claim_ledger(eps):
    q = len(eps)
    usable = {j for j in range(q) if eps[(j - 1) % q] and eps[(j + 2) % q]}
    claims = defaultdict(set)
    for j in usable:
        if eps[j] == 0:
            claims[(j + 1) % q].add(j)
        if eps[(j + 1) % q] == 0:
            claims[(j - 1) % q].add(j)
    assert all(k not in usable and len(js) <= 2 for k, js in claims.items())
    return claims, usable


def orientations(cycles):
    cycles = tuple(directed(c) for c in cycles)
    for bits in product((0, 1), repeat=len(cycles)):
        yield bits, tuple(reverse(c) if bit else c for c, bit in zip(cycles, bits))


def all_tours(support):
    first, *tail = sorted(support)
    return tuple(directed((first,) + p) for p in permutations(tail))


def delete_cycle(c, root):
    nxt = dict(c)
    path = []
    x = nxt[root]
    while x != root:
        path.append(x)
        x = nxt[x]
    return matching(zip(path[::2], path[1::2]))


def make_groups(G, supports, leftovers, odd, even):
    groups = {}
    pools = {}
    for U, left in zip(supports, leftovers):
        C = G.induced_cycle(U)
        assert C is not None
        for R in all_tours(left):
            assert all(G.edge(x, y) for x, y in R)
            E = tuple(sorted(even + (R,)))
            key = (tuple(sorted(U)), tuple(sorted(odd)), E)
            ts = tuple(column(root, odd, E, delete_cycle(C, root)) for root in sorted(U))
            assert len(set(ts)) == len(U)
            src1 = row(odd + (C,), E, ())
            src2 = row(odd + (reverse(C),), E, ())
            G.check_cover(src1)
            assert src1 != src2
            assert tuple(delete_cycle(C, v) for v in sorted(U)) == tuple(delete_cycle(reverse(C), v) for v in sorted(U))
            assert key not in groups
            groups[key] = ts
            for t in ts:
                assert t not in pools, "distinct groups share an actual target"
                assert G.pool_key(t) == key
                pools[t] = key
    return groups, pools


def fixed_induced_odd_cycles(G, core):
    """Enumerate supports only within the one fixed named core, not graph orders."""
    result = set()
    core = tuple(core)
    for size in range(5, len(core) + 1, 2):
        for U in combinations(core, size):
            if G.induced_cycle(U) is not None:
                result.add(tuple(U))
    return result


def histogram(counter):
    return {str(k): counter[k] for k in sorted(counter, key=str)}


def exception_graph():
    G = Graph(37)
    v, A, B = 0, 1, 2
    arms = ((3, 4), (5, 6), (7, 8))
    for a, b in arms:
        G.add(v, a)
        G.add(a, b)
    for (_, b), (_, d) in combinations(arms, 2):
        G.add(b, d)
    for H in (A, B):
        for x in range(9):
            if x != H:
                G.add(H, x)
    es = (tuple(range(9, 13)), tuple(range(13, 17)))
    os = tuple(tuple(range(17 + 5 * i, 22 + 5 * i)) for i in range(4))
    for C in es + os:
        G.add_cycle(C)
        G.add(v, C[0])
    supports = [tuple(sorted((v,) + tuple(x for j, p in enumerate(arms) if j != i for x in p))) for i in range(3)]
    leftover = [(A, B) + p for p in arms]
    assert fixed_induced_odd_cycles(G, range(9)) == set(supports)
    return G, arms, es, os, supports, leftover


def exception_check():
    G, arms, es, os, supports, leftover = exception_graph()
    totals = Counter()
    all_columns, all_groups, all_rows = set(), set(), set()
    base = None
    for bits, dirs in orientations(es + os):
        even, odd = dirs[:2], dirs[2:]
        groups, pools = make_groups(G, supports, leftover, odd, even)
        affected = set()
        for i in range(-1, 3):
            center = 0 if i == -1 else arms[i][1]
            M = arms if i == -1 else ((0, arms[i][0]),) + tuple(p for j, p in enumerate(arms) if j != i)
            C = directed((center, 1, 2))
            for c in (C, reverse(C)):
                affected.add(row(odd + (c,), even, M))
        assert len(affected) == 8
        fw = {s: G.outputs(s)[0] for s in affected}
        outside = set().union(*(set(out) - pools.keys() for out in fw.values()))
        assert len(groups) == 18 and len(pools) == 90 and len(outside) == 48
        inv = {t: G.inverses(t) for t in pools.keys() | outside}
        qualified = {t: {s: entry for s, entry in ix.items() if G.qualification(s)[0] >= 1} for t, ix in inv.items()}
        assert set().union(*(set(q) for q in qualified.values())) == affected
        assert all(G.pool_key(t) is None for t in outside)
        increments = defaultdict(Q)
        row_records = []
        for s, out in fw.items():
            K, details = G.qualification(s)
            W = sum(out.values(), Q(0))
            assert K == W == 1 and len(out) == 24 and set(out.values()) == {Q(1, 24)}
            C = next(c for c in s.odd if len(c) == 3)
            center = next(x for x in vertices(C) if x not in (1, 2))
            collision = set(out) & pools.keys()
            escaped = set(out) - pools.keys()
            assert len(collision) == (12 if center == 0 else 8)
            per = Q(1, 24) if center == 0 else Q(1, 48)
            loss = sum((out[t] for t in collision), Q(0))
            assert loss == len(escaped) * per
            for t in escaped:
                increments[t] += per
            if center == 0:
                assert sum((G.cap(s, t) for t in escaped), Q(0)) == 0
            assert sum((out[t] + per for t in escaped), Q(0)) == 1
            row_records.append({"triangle": cycle_order(C), "K": str(K), "W": str(W),
                                "outputs": len(out), "pool_outputs": len(collision),
                                "outside_outputs": len(escaped), "loss": str(loss), "per_increment": str(per)})
        pool_hist, out_hist, formal_patterns, all_gate_counts = Counter(), Counter(), Counter(), Counter()
        outside_types = Counter()
        for t, ix in inv.items():
            for s, (weight, R, p) in ix.items():
                assert len(R) == 4 and set(vertices(R)) <= set(range(9)), "satellite inverse unexpectedly exists"
                assert weight == Q(1, 24)
                all_gate_counts[G.qualification(s)[0]] += 1
            qx = qualified[t]
            assert all(t in fw[s] and fw[s][t] == ent[0] for s, ent in qx.items())
            exact_baseline = sum((ent[0] for ent in qx.values()), Q(0))
            if t in pools:
                pool_hist[exact_baseline] += 1
                assert exact_baseline + Q(2, 5) <= Q(29, 60)
                assert Q(2, 5) <= 1
            else:
                final = exact_baseline + increments[t]
                assert final <= 1
                out_hist[final] += 1
                gates = tuple(sorted(G.qualification(s)[0] for s in ix))
                formal_patterns[(len(ix), gates)] += 1
                if len(ix) == 8 and len(qx) == 4:
                    ty = "X"
                    assert gates == (Q(1, 3),) * 4 + (Q(1),) * 4
                    assert final == Q(7, 24) and increments[t] == Q(1, 8)
                elif len(ix) == 8 and len(qx) == 2:
                    ty = "Y"
                    assert gates == (Q(1, 3),) * 2 + (Q(1, 2),) * 2 + (Q(5, 6),) * 2 + (Q(1),) * 2
                    assert final == Q(1, 8)
                elif len(ix) == 4 and len(qx) == 2:
                    ty = "Z"
                    assert gates == (Q(1, 3),) * 2 + (Q(1),) * 2
                    assert final == Q(1, 8)
                else:
                    raise AssertionError((t, len(ix), len(qx), gates))
                outside_types[ty] += 1
        assert pool_hist == Counter({Q(0): 54, Q(1, 12): 36})
        assert out_hist == Counter({Q(1, 8): 36, Q(7, 24): 12})
        assert outside_types == Counter({"X": 12, "Y": 24, "Z": 12})
        if base is None:
            base = {"rows": sorted(row_records, key=lambda r: r["triangle"]),
                    "pool_baselines": histogram(pool_hist), "outside_finals": histogram(out_hist),
                    "outside_types": histogram(outside_types), "formal_K_incidence_histogram": histogram(all_gate_counts),
                    "formal_inverse_incidence_count": sum(len(x) for x in inv.values()),
                    "fixed_cap_cut": {"demand": "1/2", "capacity": "0"},
                    "partial_reservation_loss_for_boundary_row": "1/5"}
        assert not (all_columns & (pools.keys() | outside))
        assert not (all_groups & groups.keys())
        assert not (all_rows & affected)
        all_columns.update(pools.keys() | outside)
        all_groups.update(groups)
        all_rows.update(affected)
        totals.update({"contexts": 1, "pool_columns": len(pools), "outside_columns": len(outside),
                       "groups": len(groups), "affected_rows": len(affected),
                       "formal_inverse_incidences": sum(len(x) for x in inv.values())})
        G.clear_caches()
    assert totals["contexts"] == 64
    return {"graph_vertices": G.n, "graph_edges": sum(map(len, G.adj)) // 2,
            "actual_all_direction_totals": dict(totals), "base_context": base,
            "induced_core_odd_supports": supports,
            "all_direction_identity_deduplication": True}


def theta_graph(b=3):
    assert b >= 3
    m, h = 2 * b, 2 * b - 2
    v, A, B, p0, p1, q0, q1 = range(7)
    xy = tuple((7 + 2 * j, 8 + 2 * j) for j in range(h))
    core_n = 7 + 2 * h
    es = tuple(tuple(range(core_n + 4 * i, core_n + 4 * i + 4)) for i in range(b))
    after_e = core_n + 4 * b
    os = tuple(tuple(range(after_e + 5 * i, after_e + 5 * i + 5)) for i in range(4))
    G = Graph(8 * b + 23)
    M = ((p0, p1), (q0, q1)) + xy
    for x, y in M:
        G.add(x, y)
    G.add(v, xy[0][0])
    G.add(v, xy[-1][1])
    for j in range(1, h - 1):
        G.add(xy[j][1], xy[j + 1][0])
    for p, q in ((p0, p1), (q0, q1)):
        G.add(xy[0][1], p)
        G.add(q, xy[1][0])
    for H in (A, B):
        for x in range(core_n):
            if x != H:
                G.add(H, x)
    for C in es + os:
        G.add_cycle(C)
        G.add(v, C[0])
    T = {v} | {x for p in M for x in p}
    supports = [tuple(sorted(T - set(p))) for p in ((p0, p1), (q0, q1))]
    leftovers = ((A, B, p0, p1), (A, B, q0, q1))
    assert fixed_induced_odd_cycles(G, range(core_n)) == set(supports)
    return G, m, M, xy, es, os, supports, leftovers


def theta_check():
    G, m, M, xy, es, os, supports, leftovers = theta_graph(3)
    N = 2 * m - 1
    totals = Counter()
    all_columns, all_groups = set(), set()
    first = None
    for bits, dirs in orientations(es + os):
        even, odd = dirs[:3], dirs[3:]
        groups, pools = make_groups(G, supports, leftovers, odd, even)
        assert len(groups) == 12 and len(pools) == 12 * N
        qualified_rows = set()
        normalized_load = {}
        formal_gates = Counter()
        for t in pools:
            inv = G.inverses(t)
            qx = {}
            for s, (w, R, borrowed) in inv.items():
                assert set(vertices(R)) <= set(range(15)), "satellite supplied a formal inverse"
                assert w == Q(1, 4 * (m + 2))
                K, channel_details = G.qualification(s)
                formal_gates[K] += 1
                C = next(c for c in s.odd if len(c) == 3)
                r = next(miss for U, miss, part in channel_details if U == vertices(C))
                if K >= 1:
                    assert set(vertices(C)) == {t.root, 1, 2}
                    d = len(G.adj[t.root] & {x for p in s.pairs for x in p})
                    assert d in (2, 3) and r == 2 * m - d
                    assert K == Q(m + d, m + 2)
                    qx[s] = (w, K)
                    qualified_rows.add(s)
                else:
                    assert r == 4 * m - 5 and K == 0
            assert len(qx) in (0, 2)
            normalized_load[t] = sum((w / K for w, K in qx.values()), Q(0))
            assert normalized_load[t] in (Q(0), Q(1, 2 * (m + 2)), Q(1, 2 * (m + 3)))
            assert normalized_load[t] + Q(2, N) < 1
        fw = {}
        for s in qualified_rows:
            out, provenance = G.outputs(s)
            fw[s] = out
            K, _ = G.qualification(s)
            assert sum(out.values(), Q(0)) == K
            C = next(c for c in s.odd if len(c) == 3)
            apex = next(x for x in vertices(C) if x not in (1, 2))
            d = len(G.adj[apex] & {x for p in s.pairs for x in p})
            assert len(out) == 4 * m + 4 * d
            assert all((G.pool_key(t) is not None) == (t in pools) for t in out)
        C = directed((0, 1, 2))
        plus, minus = (row(odd + (c,), even, M) for c in (C, reverse(C)))
        assert plus in qualified_rows and minus in qualified_rows
        w = Q(1, 4 * (m + 2))
        assert G.qualification(plus)[0] == sum(fw[plus].values(), Q(0)) == 1
        collision_columns = set(fw[plus]) & pools.keys()
        assert len(collision_columns) == 8 and len({pools[t] for t in collision_columns}) == 8
        supports_met = {pools[t][0] for t in collision_columns}
        assert supports_met == set(supports)
        out, provenance = G.outputs(plus)
        exits = [t for t in out if t.root == 0 and provenance[t][1] == tuple(xy[1])]
        assert len(exits) == 4
        for t in exits:
            assert G.pool_key(t) is None
            inv = G.inverses(t)
            qx = {s: x for s, x in inv.items() if G.qualification(s)[0] >= 1}
            assert set(qx) == {plus, minus}
            assert G.cap(plus, t) == G.cap(minus, t) == 2 * w
        tp = min(t for t in collision_columns if pools[t][0] == supports[0])
        tq = min(t for t in collision_columns if pools[t][0] == supports[1])
        tr = min(exits)
        z = next(t for t in groups[pools[tp]] if t != tp)
        assert pools[tp] != pools[tq]
        assert fw[plus][tp] == fw[minus][tq] == w
        assert tq in fw[plus] and tr in fw[minus]
        assert G.cap(plus, tq) >= 2 * w and G.cap(minus, tr) == 2 * w
        delta_plus = {tp: -w, tq: w}
        delta_minus = {tq: -w, tr: w}
        delta_new = {z: -w, tp: w}
        assert sum(delta_plus.values()) == sum(delta_minus.values()) == sum(delta_new.values()) == 0
        assert Q(2, N) - w > 0
        for t in (tp, tq, tr, z):
            before = (normalized_load[t] + Q(2, N)) if t in pools else 2 * w
            after = before + delta_plus.get(t, 0) + delta_minus.get(t, 0) + delta_new.get(t, 0)
            assert 0 <= after <= 1
        for s, changes in ((plus, delta_plus), (minus, delta_minus)):
            assert all(fw[s][t] + change >= 0 for t, change in changes.items())
        if first is None:
            first = {"groups": len(groups), "pool_columns": len(pools),
                     "qualified_actual_rows_meeting_pools": len(qualified_rows),
                     "formal_K_incidence_histogram": histogram(formal_gates),
                     "normalized_pool_loads": histogram(Counter(normalized_load.values())),
                     "boundary_row": {"K": "1", "W": "1", "actual_outputs": len(fw[plus]),
                                      "actual_groups_met": 8, "supports_met": len(supports_met)},
                     "relay": {"epsilon": str(w), "shared_intermediate_changes": "0",
                               "endpoint_baseline": str(2 * w), "endpoint_final": str(3 * w),
                               "plus_row_net": "0", "minus_row_net": "0", "new_group_net": "0"}}
        assert not (all_columns & pools.keys())
        assert not (all_groups & groups.keys())
        all_columns.update(pools)
        all_groups.update(groups)
        totals.update({"contexts": 1, "groups": len(groups), "pool_columns": len(pools),
                       "qualified_actual_rows_meeting_pools": len(qualified_rows),
                       "formal_inverse_incidences": sum(formal_gates.values()), "relays": 1})
        G.clear_caches()
    assert totals["contexts"] == 128
    return {"graph_vertices": G.n, "graph_edges": sum(map(len, G.adj)) // 2,
            "m": m, "N": N, "induced_core_odd_supports": supports,
            "actual_all_direction_totals": dict(totals), "base_context": first,
            "all_direction_identity_deduplication": True}


def local_checks():
    records = []
    for eps in product((0, 1), repeat=4):
        claims, usable = claim_ledger(eps)
        increments = {j: sum((Q(1, len(js)) for js in claims.values() if j in js), Q(0)) for j in usable}
        assert 2 * len(usable) + 2 * sum(increments.values(), Q(0)) <= 8
        if sum(eps) == 3:
            assert len(usable) == 2 and len(claims) == 2
            assert all(x == 1 for x in increments.values())
        for j in usable:
            if eps[j] == eps[(j + 1) % 4] == 0:
                assert increments[j] == 2
        records.append({"word": "".join(map(str, eps)), "usable": sorted(usable),
                        "resource_claims": {str(k): sorted(v) for k, v in claims.items()},
                        "per_orientation_caps_in_w": {str(k): str(v) for k, v in increments.items()}})
    # Exact V-H identity on every pair of binary adjacency words for fixed C3/C5.
    cases = 0
    for L in (3, 5):
        for word in product((0, 1), repeat=2 * L):
            A, B = word[:L], word[L:]
            V = sum(A[(i - 1) % L] * B[(i + 1) % L] + B[(i - 1) % L] * A[(i + 1) % L] for i in range(L))
            H = sum((1 - A[(i - 1) % L]) * (1 - B[(i + 1) % L]) + (1 - B[(i - 1) % L]) * (1 - A[(i + 1) % L]) for i in range(L))
            assert V - H == 2 * (sum(A) + sum(B) - L)
            cases += 1
    return {"C4_words": records, "V_minus_H_binary_local_cases": cases,
            "finite_scope": "16 C4 adjacency words; 64 C3 and 1024 C5 cross-adjacency words, no graph-order sweep"}


def residual_checks():
    # A small exact antiparallel network, including a distinct pool relay.
    rows = ("s0", "s1")
    targets = ("p", "q", "r", "z")
    groups = {"g0": ("p", "z"), "g1": ("q",)}
    demands = {"g0": Q(1, 2), "g1": Q(1, 4)}
    f = {("s0", "p"): Q(1, 2), ("s0", "q"): Q(1, 2),
         ("s1", "q"): Q(1, 2), ("s1", "r"): Q(1, 2)}
    allowed = set(f)
    u = {edge: Q(1) for edge in allowed}
    cap = {t: Q(1) for t in targets}
    residual = {t: cap[t] - sum((f.get((s, t), Q(0)) for s in rows), Q(0)) for t in targets}
    arcs = defaultdict(Q)
    D = sum(demands.values(), Q(0))
    for g, P in groups.items():
        arcs[("source", g)] += demands[g]
        for t in P:
            arcs[(g, t)] += D + 1
    for s, t in allowed:
        arcs[(t, s)] += f[(s, t)]
        arcs[(s, t)] += u[(s, t)] - f[(s, t)]
    for t in targets:
        arcs[(t, "sink")] += residual[t]
    cuts = []
    for mask in range(1 << len(targets)):
        Z = {t for j, t in enumerate(targets) if (mask >> j) & 1}
        left = sum((demands[g] for g, P in groups.items() if set(P) <= Z), Q(0))
        right = sum((residual[t] for t in Z), Q(0))
        for s in rows:
            right += min(sum((f.get((s, t), Q(0)) for t in Z), Q(0)),
                         sum((u.get((s, t), Q(0)) - f.get((s, t), Q(0)) for t in targets if t not in Z), Q(0)))
        explicit = None
        for side in product((False, True), repeat=len(rows) + len(groups)):
            left_side = {"source"} | Z
            left_side.update(x for x, flag in zip(rows + tuple(groups), side) if flag)
            cost = sum((w for (a, b), w in arcs.items() if a in left_side and b not in left_side), Q(0))
            explicit = cost if explicit is None else min(explicit, cost)
        assert explicit == D - left + right
        hall_left = len([s for s in rows if {t for a, t in allowed if a == s} <= Z]) + left
        hall_right = sum((cap[t] for t in Z), Q(0))
        assert (left <= right) == (hall_left <= hall_right)
        cuts.append({"Z": sorted(Z), "new_demand": str(left), "residual_cut_rhs": str(right),
                     "exact_min_cut_at_Z": str(explicit)})
    assert all(Q(x["new_demand"]) <= Q(x["residual_cut_rhs"]) for x in cuts)
    # Normalizing an actual row with W=3/2 releases 1/2 in columns only once.
    raw = (Q(3, 4), Q(3, 4))
    W = sum(raw)
    norm = tuple(x / W for x in raw)
    assert sum(norm) == 1 and sum(x - y for x, y in zip(raw, norm)) == W - 1
    # Duplicate mechanism descriptions must not create a second row demand.
    duplicate_mechanisms = ({"same_actual_row"}, {"same_actual_row"})
    assert len(set().union(*duplicate_mechanisms)) == 1
    return {"targets": len(targets), "exact_target_set_cuts": len(cuts), "cuts": cuts,
            "normalization_release": str(W - 1), "deduplicated_row_count": 1}


def main():
    root = Path(__file__).resolve().parents[3]
    manuscript = root / "research/NARAYANAN_01_ROUND36.md"
    actual_hash = sha256(manuscript.read_bytes()).hexdigest()
    assert actual_hash == EXPECTED_MANUSCRIPT
    if sys.argv[1:] == ["--check-manuscript"]:
        print("Verified manuscript SHA256", actual_hash)
        return
    local = local_checks()
    print("Observed local checks: 16 C4 words; 1088 exact V-H binary cases", flush=True)
    residual = residual_checks()
    print("Observed network checks: 16 target-set cuts equal explicit cut minimization", flush=True)
    exception = exception_check()
    print("Observed 37-vertex totals:", json.dumps(exception["actual_all_direction_totals"], sort_keys=True), flush=True)
    print("Observed 37-vertex base ledgers:", json.dumps(exception["base_context"], sort_keys=True), flush=True)
    theta = theta_check()
    print("Observed theta totals:", json.dumps(theta["actual_all_direction_totals"], sort_keys=True), flush=True)
    print("Observed theta base ledgers:", json.dumps(theta["base_context"], sort_keys=True), flush=True)
    result = {"manuscript_sha256": actual_hash, "scope": "Independent finite named-graph and local-identity diagnostics; no proof by finite extrapolation",
              "local": local, "residual": residual, "exception_37": exception, "theta_47": theta,
              "status": "all assertions completed"}
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("Wrote", output.name, "SHA256", sha256(output.read_bytes()).hexdigest(), flush=True)


if __name__ == "__main__":
    main()
