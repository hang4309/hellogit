#!/usr/bin/env python3
"""Independent ROUND42 reconstruction; standard library only, no author imports.

This is a finite audit of named actual graphs and local boundary fixtures.
The proof of all parameters/tours is reviewed separately in the report.
"""
from __future__ import annotations

import collections
import dataclasses
import fractions
import hashlib
import json
import pathlib
import sys
import time

Q = fractions.Fraction
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
EXPECTED = {
    "research/NARAYANAN_01_ROUND21.md": "32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c",
    "research/NARAYANAN_01_ROUND25.md": "fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d",
    "research/NARAYANAN_01_ROUND27.md": "aa7c776f27742658a14d29e4fdd509fdb00581b7eba5207850fd53cd9c07795b",
    "research/NARAYANAN_01_ROUND36.md": "fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a",
    "research/NARAYANAN_01_ROUND41.md": "eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216",
    "audit/narayanan01/round42/WITNESS_ANALYSIS.md": "4219d9b748161a6c4f889e139a108196737dd7a9c387afb7f1212ba685c951b7",
    "audit/narayanan01/round42/SLOT_CAPACITY.md": "1dc26f030b7116ef181c747185e974b0c9a608b09c87a3ffbad4f91abd3c98bc",
    "audit/narayanan01/round42/DENSE_FAMILY.md": "b1a50b567b472785dc004134e49c20136b6fc26e27bcbffddf2fe4029d7c6d7e",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cycle(c):
    c = tuple(c)
    assert len(set(c)) == len(c) and len(c) >= 3
    i = c.index(min(c))
    return c[i:] + c[:i]


def reverse(c):
    return cycle(tuple(reversed(c)))


def matching(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def phi(circles):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in circles), Q(0))


@dataclasses.dataclass(frozen=True)
class Source:
    odd: tuple
    even: tuple
    pairs: tuple


@dataclasses.dataclass(frozen=True)
class Target:
    root: int
    odd: tuple
    even: tuple
    pairs: tuple


def source(odd, even, pairs):
    return Source(tuple(sorted(map(cycle, odd))), tuple(sorted(map(cycle, even))), matching(pairs))


def target(root, odd, even, pairs):
    return Target(root, tuple(sorted(map(cycle, odd))), tuple(sorted(map(cycle, even))), matching(pairs))


class Graph:
    def __init__(self, n, ell):
        self.n = n
        self.ell = ell
        self.adj = [set() for _ in range(n)]
        self.marks = set()
        self.ordinary = set()
        self.satellites = ()
        self.profile_cache = {}
        self.column_cache = {}
        self.profile_count = 0

    def edge(self, a, b):
        assert a != b
        self.adj[a].add(b)
        self.adj[b].add(a)

    def has(self, a, b):
        return b in self.adj[a]

    def clique(self, vertices):
        vertices = list(vertices)
        for i, a in enumerate(vertices):
            for b in vertices[i + 1:]:
                self.edge(a, b)

    def circle(self, c):
        c = tuple(c)
        for a, b in zip(c, c[1:] + c[:1]):
            self.edge(a, b)

    def finish(self):
        self.bits = [sum(1 << x for x in a) for a in self.adj]

    def actual_circle(self, c):
        return all(self.has(a, b) for a, b in zip(c, c[1:] + c[:1]))

    def induced_circle(self, c):
        s = set(c)
        return self.actual_circle(c) and all(len(self.adj[v] & s) == 2 for v in c)

    def valid(self, obj):
        used = [x for c in obj.odd + obj.even for x in c]
        used += [x for p in obj.pairs for x in p]
        if isinstance(obj, Target):
            used.append(obj.root)
        assert sorted(used) == list(range(self.n)), "not one actual full cover"
        assert all(len(c) % 2 == 1 and self.actual_circle(c) for c in obj.odd)
        assert all(len(c) >= 4 and len(c) % 2 == 0 and self.actual_circle(c) for c in obj.even)
        assert all(self.has(*p) for p in obj.pairs)

    def connected(self):
        seen = {0}
        queue = [0]
        for x in queue:
            for y in self.adj[x] - seen:
                seen.add(y)
                queue.append(y)
        return len(seen) == self.n

    def selector_test(self, t):
        """Original induced path + actual alternating matching + support selector."""
        if len(t.pairs) < 2 or not self.connected():
            return False
        endpoints = {x for p in t.pairs for x in p}
        if t.root in endpoints:
            return False
        degrees = {x: self.adj[x] & endpoints for x in endpoints}
        ends = sorted(x for x in endpoints if len(degrees[x]) == 1)
        if len(ends) != 2 or any(len(d) not in (1, 2) for d in degrees.values()):
            return False
        path, previous, current = [], None, ends[0]
        while current is not None:
            path.append(current)
            nxt = degrees[current] - ({previous} if previous is not None else set())
            previous, current = current, (next(iter(nxt)) if nxt else None)
            if current in path:
                return False
        if len(path) != len(endpoints):
            return False
        if matching(zip(path[::2], path[1::2])) != t.pairs:
            return False
        if self.adj[t.root] & endpoints != set(ends):
            return False
        if any(len(c) < 5 or not self.induced_circle(c) for c in t.odd):
            return False
        recovered = tuple(sorted(endpoints | {t.root}))
        return all(recovered < tuple(sorted(c)) for c in t.odd)

    def channel(self, c, pairs):
        """Compute missing G cross-edges and ALL I operations of one channel."""
        key = (min(c, reverse(c)), pairs)
        if key in self.profile_cache:
            return self.profile_cache[key]
        self.profile_count += 1
        mask = sum(1 << x for p in pairs for x in p)
        r = sum(2 * len(pairs) - (self.bits[x] & mask).bit_count() for x in c)
        degree = 0
        for j in range(len(c)):
            left, right = c[j - 1], c[(j + 1) % len(c)]
            for a, b in pairs:
                degree += 2 * (self.has(left, a) and self.has(right, b))
                degree += 2 * (self.has(left, b) and self.has(right, a))
        self.profile_cache[key] = (r, degree)
        return r, degree

    def profile(self, s):
        k, w, info = Q(0), Q(0), []
        ephi, m = phi(s.even), len(s.pairs)
        for c in s.odd:
            length = len(c)
            a = ephi + Q(length + 1, 2 * length)
            r, degree = self.channel(c, s.pairs)
            ki = max(Q(0), Q(length * m - r, length) / a)
            wi = Q(degree, 4 * length) / a
            k += ki
            w += wi
            info.append({"support": c, "L": length, "r": r, "degree": degree, "K": ki, "W": wi})
        assert w >= k
        return k, w, info

    def outputs(self, s, only_root=None, only_pair=None):
        out = set()
        raw_count = 0
        for c in s.odd:
            rest_odd = tuple(x for x in s.odd if x != c)
            for j, root in enumerate(c):
                if only_root is not None and root != only_root:
                    continue
                path = c[j + 1:] + c[:j]
                for p in s.pairs:
                    if only_pair is not None and p != tuple(sorted(only_pair)):
                        continue
                    rest_pairs = tuple(x for x in s.pairs if x != p)
                    for ordered in (p, p[::-1]):
                        tour = path + ordered
                        if self.actual_circle(tour):
                            for directed in (tour, tuple(reversed(tour))):
                                out.add(target(root, rest_odd, s.even + (directed,), rest_pairs))
                                raw_count += 1
        assert raw_count == len(out), "actual row was counted twice"
        return out

    def inventory(self, t, collect=False):
        if not collect and t in self.column_cache:
            return self.column_cache[t]
        self.valid(t)
        ep = phi(t.even)
        h = s0 = sk = sw = Q(0)
        channels, records, seen = [], [], set()
        for rcycle in t.even:
            length = len(rcycle)
            weight = Q(1, 4 * (length - 1)) / ep
            word = [int(self.has(t.root, x)) for x in rcycle]
            usable = 0
            qualified = 0
            load = Q(0)
            histogram = collections.Counter()
            for j in range(length):
                if not (word[j - 1] and word[(j + 2) % length]):
                    s0 += 2 * weight
                    continue
                usable += 2
                p = tuple(sorted((rcycle[j], rcycle[(j + 1) % length])))
                remaining = tuple(rcycle[(j + offset) % length] for offset in range(2, length))
                c0 = cycle((t.root,) + remaining)
                for c in (c0, reverse(c0)):
                    s = source(t.odd + (c,), tuple(x for x in t.even if x != rcycle), t.pairs + (p,))
                    assert s not in seen, "one old row appeared under two inverse labels"
                    seen.add(s)
                    k, w, details = self.profile(s)
                    operated = next(x for x in details if set(x["support"]) == set(c))
                    histogram[(operated["r"], operated["degree"], k >= 1)] += 1
                    # Check the published exact missing-count identity by direct edge counts.
                    dmask = sum(1 << x for pair in t.pairs for x in pair)
                    a = 2 * len(t.pairs) - (self.bits[t.root] & dmask).bit_count()
                    ds = {x: 2 * len(t.pairs) - (self.bits[x] & dmask).bit_count() for x in rcycle}
                    chi = sum(not self.has(x, y) for x in p for y in rcycle if y not in p)
                    predicted = a + sum(not self.has(t.root, x) for x in p) + sum(ds.values()) - sum(ds[x] for x in p) + chi
                    assert operated["r"] == predicted
                    if k >= 1:
                        qualified += 1
                        incoming = weight / w
                        load += incoming
                        sw += weight - incoming
                    else:
                        incoming = Q(0)
                        sk += weight
                    if collect:
                        records.append((rcycle, p, s, k, w, incoming))
            h += load
            channels.append({"cycle": rcycle, "length": length, "root_word_zeros": word.count(0), "usable_blocks": usable // 2,
                             "usable_directions": usable, "qualified_directions": qualified, "load": load,
                             "histogram": [{"r": k[0], "degree": k[1], "qualified": k[2], "count": count}
                                           for k, count in sorted(histogram.items())]})
        assert h + s0 + sk + sw == 1
        result = {"H": h, "S0": s0, "SK": sk, "SW": sw, "channels": channels,
                  "unique_structural_ancestors": len(seen)}
        self.column_cache[t] = result
        return (result, records) if collect else result


def dv(ell, root):
    path = tuple((root + i) % ell for i in range(1, ell))
    return matching(zip(path[::2], path[1::2]))


def add_satellites(g, start):
    circles = []
    for j in range(4):
        c = tuple(range(start + 5 * j, start + 5 * j + 5))
        circles.append(c)
        g.circle(c)
        g.edge(0, c[0])
    g.satellites = tuple(circles)


def dense_graph(q, dense=True):
    g = Graph(7 * q + 27, 7)
    blocks = [tuple(range(7 + i * q, 7 + (i + 1) * q)) for i in range(7)]
    g.marks = {b[0] for b in blocks}
    g.ordinary = set().union(*(set(b[1:]) for b in blocks))
    ports = set().union(*(set(b[1:8]) for b in blocks))
    g.circle(tuple(range(7)))
    for b in blocks:
        g.clique(b)
    for x in ports:
        for y in set().union(*map(set, blocks)) - {x}:
            g.edge(x, y)
    for x in g.ordinary:
        for u in range(7):
            g.edge(x, u)
    for i, b in enumerate(blocks):
        g.edge(b[0], i)
    if dense:
        g.clique(g.ordinary)
    add_satellites(g, 7 + 7 * q)
    g.finish()
    return g, blocks, ports


def make_cover(blocks, mixed=False):
    small = tuple(blocks[0][8:14])
    headers = tuple(x for b in blocks for x in (b[1], b[0], b[2], b[14]))
    reserved = set(small + headers)
    ordinary = sorted(x for b in blocks for x in b[1:] if x not in reserved)
    if mixed:
        # A reviewer-selected tour/cover: every C38 spans two original blocks.
        c38 = []
        available = set(ordinary)
        for i in range(1, 5):
            left = [x for x in blocks[i][8:] if x in available][:19]
            right = [x for x in blocks[i + 1][8:] if x in available][:19]
            assert len(left) == len(right) == 19
            tour = tuple(x for pair in zip(left, right) for x in pair)
            c38.append(tour)
            available.difference_update(tour)
        giant = headers + tuple(sorted(available, reverse=True))
    else:
        c38 = [tuple(ordinary[38 * i:38 * (i + 1)]) for i in range(4)]
        giant = headers + tuple(ordinary[152:])
    return tuple(map(cycle, (small, *c38, giant)))


def marked_c6(g, repair, inventory_records):
    found = []
    for rcycle, pair, s, k, w, incoming in inventory_records:
        if len(rcycle) != 6 or not all(x < g.ell for x in pair) or k < 1:
            continue
        c = next(c for c in s.odd if repair.root in c)
        if len(c) != 5 or set(c) & g.marks:
            continue
        u = next(x for x in c if x < g.ell)
        j = c.index(u)
        excluded = {u, c[j - 1], c[(j + 1) % len(c)]}
        root = min(set(c) - excluded)
        if root != repair.root:
            continue
        if repair not in g.outputs(s, only_root=root, only_pair=min(dv(g.ell, u))):
            continue
        found.append((s, incoming))
    return found


def row_transfer(g, s, target_t):
    all_outputs = g.outputs(s)
    _, w, details = g.profile(s)
    assert len(all_outputs) == sum(x["degree"] for x in details)
    pool = sorted((t for t in all_outputs if g.selector_test(t)), key=repr)
    assert len(pool) <= 4
    loss = Q(0)
    ledger = []
    for t in pool:
        h = g.inventory(t)["H"]
        lam = max(Q(0), h + Q(2, g.ell) - 1) / h if h else Q(0)
        operated = next(c for c in s.odd if t.root in c)
        beta = Q(1, 4 * len(operated)) / phi(t.even)
        f = beta / w
        loss += lam * f
        ledger.append({"target": t, "H": h, "lambda": lam, "f": f})
    assert target_t in all_outputs and not g.selector_test(target_t)
    return {"actual_complete_degree": len(all_outputs), "pool_outputs": len(pool), "loss": loss, "increment": loss / 4, "withdrawal_columns": ledger}


def dense_fixture(q=128, mixed=False):
    g, blocks, ports = dense_graph(q)
    e = make_cover(blocks, mixed)
    assert g.connected()
    assert all(g.induced_circle(c) for c in (tuple(range(7)), *g.satellites))
    assert all(all(g.has(x, y) for y in g.adj[z] - {x}) for z in g.marks for x in g.adj[z])
    assert all(len(g.adj[x] & g.ordinary) == len(g.ordinary) - 1 for x in g.ordinary)
    group = [target(v, g.satellites, e, dv(7, v)) for v in range(7)]
    for t in group:
        assert g.selector_test(t)
    load = [g.inventory(t)["H"] for t in group]
    residual = sum((1 - h for h in load), Q(0))
    assert all(h >= Q(4, 5) for h in load) and residual < 2
    # Explicit full-cover rows for BOTH actual new source directions.
    new_rows = {source((u, *g.satellites), e, ()) for u in (tuple(range(7)), tuple(reversed(range(7))))}
    assert len(new_rows) == 2
    for s in new_rows:
        g.valid(s)
    small = next(c for c in e if len(c) == 6)
    p = tuple(sorted(small[:2]))
    c = cycle((0,) + small[2:])
    s = source((c, *g.satellites), tuple(x for x in e if x != small), (*dv(7, 0), p))
    g.valid(s)
    k, w, details = g.profile(s)
    assert k == w and k > 1
    assert next(d for d in details if set(d["support"]) == set(c))["degree"] == 64
    assert all(d["degree"] == 0 and d["K"] == 0 for d in details if d["support"] in g.satellites)
    root = min(set(c) - {0, c[-1], c[1]})
    outs = sorted(g.outputs(s, only_root=root, only_pair=min(dv(7, 0))), key=repr)
    assert len(outs) == 4 and all(not g.selector_test(t) for t in outs)
    repair = next((t for t in outs if cycle((0, 17, 1, 2, 19, 20)) in t.even), outs[0])
    inv, records = g.inventory(repair, collect=True)
    marked = marked_c6(g, repair, records)
    assert len(marked) == 2 and len({s for s, _ in marked}) == 2
    transfers = [row_transfer(g, old, repair) for old, _ in marked]
    delta = sum((x["increment"] for x in transfers), Q(0))
    assert all(x["pool_outputs"] == 4 for x in transfers)
    assert delta >= Q(3, 896) > inv["S0"]
    assert inv["H"] + delta < 1
    c6 = next(x for x in inv["channels"] if x["length"] == 6)
    assert c6["usable_directions"] == 12 and c6["qualified_directions"] == 2
    assert c6["load"] == Q(1, 32)
    c38 = [x for x in inv["channels"] if x["length"] == 38]
    assert all(x["usable_directions"] == x["qualified_directions"] == 76 and x["load"] == Q(19, 148) for x in c38)
    wp = Q(1, 20) / phi(repair.even)
    wd = Q(1, 148) / phi(repair.even)
    donor = wd - Q(1, 592)
    assert 10 * wp > delta and 22 * donor > delta
    actual_extra = sum(not (x in ports or y in ports or (x - 7) // q == (y - 7) // q)
                       for x in g.ordinary for y in g.adj[x] & g.ordinary if x < y)
    assert actual_extra == 21 * (q - 8) ** 2
    skeleton = {x for cc in repair.even for x in cc}
    zero_now = sum(not g.has(root, x) for x in skeleton)
    assert zero_now == 6
    zero_before = sum((x in g.marks and not g.has(root, x)) or
                      (x in g.ordinary and x not in ports and (x - 7) // q != (root - 7) // q)
                      for x in skeleton)
    if not mixed:
        assert residual == Q(9455847169061820952690463, 8460119348104526103566880)
        assert inv["H"] == Q(5937670877852057, 8866932536964320)
        assert inv["S0"] == Q(555, 215066)
        assert delta == Q(1217288088273563070509, 259699972852269376470688)
        assert zero_before == 726
        assert g.has(789, 173) and (789 - 7) // q != (173 - 7) // q
    return {"name": "reviewer_mixed_c38_reverse_tail" if mixed else "frozen_named_witness_reconstruction",
            "q": q, "n": g.n, "added_actual_ordinary_cross_edges": actual_extra, "cover": e,
            "pool_loads": load, "whole_group_direct_residual": residual, "new_actual_source_directions": len(new_rows),
            "old_source": s, "original_K": k, "complete_W": w, "repair": repair, "repair_inventory": inv,
            "marked_actual_rows": len(marked), "row_transfers": transfers, "true_total_increment": delta,
            "final_column_load": inv["H"] + delta, "zero_count_before": zero_before, "zero_count_after": zero_now,
            "ten_K_slot_reserve": 10 * wp, "twenty_two_occupied_slot_reserve": 22 * donor,
            "all_inverse_channels_positive": all(x["load"] > 0 for x in inv["channels"]),
            "independent_channel_profiles": g.profile_count}


def chordal_boundary(marked):
    ell = 5
    nh = 6 if marked else 4
    ny = 2 if marked else 0
    core = tuple(range(ell, ell + nh + ny))
    g = Graph(ell + nh + ny + 20, ell)
    h = tuple(range(ell, ell + nh))
    g.ordinary = set(h)
    g.marks = set(core) - set(h)
    g.circle(tuple(range(ell)))
    for i, x in enumerate(h):
        for y in h[i + 1:]:
            if {x, y} != {h[0], h[3]}:
                g.edge(x, y)
        for u in range(ell):
            g.edge(x, u)
    if marked:
        y0, y1 = sorted(g.marks)
        for z, neighbors in ((y0, h[:2]), (y1, h[2:4])):
            g.edge(z, 0)
            for x in neighbors:
                g.edge(z, x)
        r = cycle((y0, h[0], h[4], h[2], y1, h[3], h[5], h[1]))
        p = (h[0], h[4])
    else:
        r = cycle((h[0], h[1], h[3], h[2]))
        p = (h[1], h[3])
    add_satellites(g, ell + nh + ny)
    g.finish()
    pool = target(0, g.satellites, (r,), dv(ell, 0))
    assert g.selector_test(pool)
    _, records = g.inventory(pool, collect=True)
    s = next(s for _, block, s, k, _, _ in records if block == tuple(sorted(p)) and k >= 1)
    k, w, detail = g.profile(s)
    c = next(c for c in s.odd if 0 in c)
    if marked:
        root = min(g.marks & set(c))
        j = c.index(root)
        assert 0 in (c[j - 1], c[(j + 1) % len(c)]), "fixture must exercise mark adjacent to U root"
        pairs = [pair for pair in dv(ell, 0) if any(g.has(0, x) for x in pair)]
        outs = set().union(*(g.outputs(s, only_root=root, only_pair=p) for p in pairs))
        cap_directions = 4
    else:
        root = 0
        pair = min(dv(ell, 0))
        assert sum(g.has(root, x) for x in pair) == 1, "ell=5 has no type-0 pair"
        outs = g.outputs(s, only_root=root, only_pair=pair)
        cap_directions = 2
    assert len(outs) == 4
    output_audit = []
    for t in sorted(outs, key=repr):
        assert not g.selector_test(t)
        inv, inverse_rows = g.inventory(t, collect=True)
        operated = next(r for r in t.even if any(u < ell for u in r))
        word = tuple(int(g.has(root, x)) for x in operated)
        ublocks = sum(operated[j] < ell and operated[(j + 1) % len(operated)] < ell for j in range(len(operated)))
        candidates = set()
        for rc, pair, old, kval, _, _ in inverse_rows:
            if kval >= 1 and all(x < ell for x in pair):
                if any(g.selector_test(out) for out in g.outputs(old)):
                    candidates.add(old)
        assert len(candidates) <= cap_directions
        weight = Q(1, 4 * (len(operated) - 1)) / phi(t.even)
        assert inv["S0"] >= 4 * weight
        assert inv["S0"] > cap_directions * Q(2, ell) * weight
        if not marked:
            assert word.count(0) == 1 and ublocks == 1
        output_audit.append({"target": t, "root_word": word, "actual_UU_blocks": ublocks,
                             "qualified_pool_incident_inverse_rows": len(candidates), "inventory": inv})
    return {"name": "ell5_mark_neighbor_of_U" if marked else "ell5_type1_single_zero",
            "n": g.n, "H_nonedge": (h[0], h[3]), "source": s, "original_K": k, "complete_W": w,
            "complete_channels": detail, "four_distinct_legal_outside_outputs": len(outs), "outputs": output_audit}


def encode(x):
    if isinstance(x, Q):
        return {"exact": str(x), "decimal": float(x)}
    if dataclasses.is_dataclass(x):
        return dataclasses.asdict(x)
    raise TypeError(type(x).__name__)


def main():
    start = time.monotonic()
    inputs = {name: sha(REPO / name) for name in EXPECTED}
    assert inputs == EXPECTED, "input hash gate failed"
    results = []
    for marked in (False, True):
        result = chordal_boundary(marked)
        results.append(result)
        print("PASS", result["name"], "K=", result["original_K"], "W=", result["complete_W"], flush=True)
    for mixed in (False, True):
        result = dense_fixture(mixed=mixed)
        results.append(result)
        print("PASS", result["name"], "direct_residual=", result["whole_group_direct_residual"],
              "S0=", result["repair_inventory"]["S0"], "true_Delta=", result["true_total_increment"],
              "final_load=", result["final_column_load"], flush=True)
    out = {"role": "fresh independent verifier; not author", "stdlib_only": True, "input_sha256": inputs,
           "script_sha256": sha(pathlib.Path(__file__)), "fixtures": results,
           "scope": "Two named q128 covers and two ell5 boundary fixtures; no graph-size sweep and no all-cover enumeration.",
           "finite_checks_are_not_an_infinite_proof": True}
    path = HERE / "FRESH_GLOBAL_results.json"
    path.write_text(json.dumps(out, default=encode, indent=2) + "\n")
    print("RESULT", sha(path), "seconds=", round(time.monotonic() - start, 3), flush=True)


if __name__ == "__main__":
    main()
