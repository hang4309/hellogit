#!/usr/bin/env python3
"""Independent focused checks from actual F, without importing author code.

Two named fixtures: one K8 saturation context with nonstandard actual tours,
and one multi-cycle column that exposes sparse reserves and a shared cap.
These finite checks do not establish an infinite theorem or the conjecture.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json


def cycle(c):
    c = tuple(c)
    return min(c[i:] + c[:i] for i in range(len(c)))


def reverse(c):
    return cycle(c[::-1])


def cs(c):
    return tuple(sorted(map(cycle, c)))


def ps(p):
    return tuple(sorted(tuple(sorted(x)) for x in p))


def source(o, e, m):
    return cs(o), cs(e), ps(m)


def target(v, o, e, m):
    return v, cs(o), cs(e), ps(m)


def phi(e):
    return sum((Q(len(c), 2 * (len(c)-1)) for c in e), Q(0))


class ActualF:
    def __init__(self, n):
        self.n = n
        self.a = [set() for _ in range(n)]

    def link(self, u, v):
        assert u != v
        self.a[u].add(v)
        self.a[v].add(u)

    def add_cycle(self, c):
        for i in range(len(c)):
            self.link(c[i], c[(i+1) % len(c)])

    def edge_list(self):
        return [(u, v) for u in range(self.n) for v in sorted(self.a[u]) if u < v]

    def valid_cover(self, x, is_target=False):
        if is_target:
            v, o, e, m = x
            vertices = [v]
        else:
            o, e, m = x
            vertices = []
        for c in o + e:
            assert all(c[(i+1) % len(c)] in self.a[c[i]] for i in range(len(c)))
            vertices.extend(c)
        for u, v in m:
            assert v in self.a[u]
            vertices.extend((u, v))
        assert sorted(vertices) == list(range(self.n))

    @lru_cache(None)
    def qualification(self, s):
        o, e, m = s
        endpoint = [v for p in m for v in p]
        parts = []
        for c in o:
            missing = sum(v not in self.a[u] for u in c for v in endpoint)
            k = max(Q(0), len(m)-Q(missing, len(c))) / (phi(e)+Q(len(c)+1, 2*len(c)))
            parts.append((len(c), missing, k))
        return sum((p[2] for p in parts), Q(0)), tuple(parts)

    @lru_cache(None)
    def forward(self, s):
        self.valid_cover(s)
        o, e, m = s
        out, by_channel, by_root = {}, [], {}
        for ci, c in enumerate(o):
            w = Q(1, 4*len(c)) / (phi(e)+Q(len(c)+1, 2*len(c)))
            channel_count = 0
            for j, v in enumerate(c):
                path = c[j+1:] + c[:j]
                count = 0
                for p in m:
                    for left, right in (p, p[::-1]):
                        if left not in self.a[path[0]] or right not in self.a[path[-1]]:
                            continue
                        new = cycle((left,) + path + (right,))
                        for r in (new, reverse(new)):
                            t = target(v, o[:ci]+o[ci+1:], e+(r,), tuple(a for a in m if a != p))
                            assert t not in out, "A distinct move duplicated an actual edge"
                            out[t] = w
                            count += 1
                by_root[(c, v)] = count
                channel_count += count
            by_channel.append(channel_count)
        mass = sum(out.values(), Q(0))
        assert mass >= self.qualification(s)[0]
        return out, mass, tuple(by_channel), by_root

    def ancestors(self, t):
        self.valid_cover(t, True)
        v, o, e, m = t
        ans = {}
        for ri, r in enumerate(e):
            w = Q(1, 4*(len(r)-1)) / phi(e)
            for j in range(len(r)):
                p = (r[j], r[(j+1) % len(r)])
                path = tuple(r[(j+2+k) % len(r)] for k in range(len(r)-2))
                if path[0] not in self.a[v] or path[-1] not in self.a[v]:
                    continue
                c = cycle((v,)+path)
                for oriented in (c, reverse(c)):
                    s = source(o+(oriented,), e[:ri]+e[ri+1:], m+(p,))
                    assert s not in ans, "Two inverse descriptions duplicated a source"
                    ans[s] = (r, j, w, oriented)
        return ans

    def induced(self, c):
        support = set(c)
        return all(self.a[u] & support == {c[(i-1) % len(c)], c[(i+1) % len(c)]}
                   for i, u in enumerate(c))

    def pool_group(self, t):
        v, o, e, m = t
        if len(m) < 2 or len(o) < 4 or len(o) % 2:
            return None
        if not all(len(c) >= 5 and len(c) % 2 and self.induced(c) for c in o):
            return None
        support = {v} | {a for p in m for a in p}
        if any(len(self.a[a] & support) != 2 for a in support):
            return None
        # Recover the actual connected cycle, not merely its degree sequence.
        order, prev, cur = [v], v, min(self.a[v] & support)
        while cur != v:
            if cur in order:
                return None
            order.append(cur)
            nex = (self.a[cur] & support) - {prev}
            if len(nex) != 1:
                return None
            prev, cur = cur, next(iter(nex))
        if set(order) != support:
            return None
        if ps(order[i:i+2] for i in range(1, len(order), 2)) != m:
            return None
        key = tuple(sorted(support))
        if key != min([key] + [tuple(sorted(c)) for c in o]):
            return None
        unorient = min(cycle(order), reverse(cycle(order)))
        return unorient, o, e


def path_matching(c, v):
    j = c.index(v)
    p = c[j+1:] + c[:j]
    return ps(p[k:k+2] for k in range(0, len(p), 2))


def long_fixture():
    u = tuple(range(7))
    blocks = tuple(tuple(range(7+8*i, 15+8*i)) for i in range(6))
    satellites = tuple(tuple(range(55+5*i, 60+5*i)) for i in range(4))
    f = ActualF(75)
    f.add_cycle(u)
    for b in blocks:
        for x in b:
            for y in b:
                if x < y:
                    f.link(x, y)
            for y in u:
                f.link(x, y)
    for c in satellites:
        f.add_cycle(c)
        f.link(0, c[0])
    # An independently chosen, nontrivial actual tour in every block.
    perm = (0, 3, 1, 6, 2, 7, 5, 4)
    even = cs(tuple(b[j] for j in (perm if i % 2 == 0 else perm[::-1]))
              for i, b in enumerate(blocks))
    odd = cs(c if i % 2 == 0 else c[::-1] for i, c in enumerate(satellites))
    v = 3  # The satellite bridge endpoint 0 is in this root's matching.
    pool = target(v, odd, even, path_matching(u, v))
    assert f.pool_group(pool)
    ancestors = f.ancestors(pool)
    assert len(ancestors) == 96
    h, w = Q(2, 7), Q(1, 96)
    increments = defaultdict(lambda: Q(0))
    incoming = defaultdict(set)
    row_records = []
    collision_groups = set()
    for s, meta in ancestors.items():
        k, details = f.qualification(s)
        out, mass, counts, roots = f.forward(s)
        assert k == mass == 1 and len(out) == 96
        assert sorted(counts) == [0, 0, 0, 0, 96]
        assert out[pool] == w
        collisions = [t for t in out if f.pool_group(t) is not None]
        assert len(collisions) == 4
        groups = {f.pool_group(t) for t in collisions}
        assert len(groups) == 4
        collision_groups.update(groups)
        q = min(p for p in s[2] if all(a in u and a not in f.a[v] for a in p))
        wanted_m = ps(p for p in s[2] if p != q)
        choices = sorted(t for t in out if t[0] == v and t[3] == wanted_m)
        assert len(choices) == 4
        first = choices[0]
        new_r = next(r for r in first[2] if set(q) <= set(r))
        second = target(v, first[1], tuple(reverse(r) if r == new_r else r for r in first[2]), first[3])
        selected = (first, second)
        assert first != second and second in choices
        assert all(f.pool_group(t) is None for t in selected)
        for t in selected:
            increments[t] += 2*h*w
            incoming[t].add(s)
        assert mass - sum((h*out[t] for t in collisions), Q(0)) + 4*h*w == 1
        consumed = meta[3]
        row_records.append({"K": str(k), "W": str(mass), "degree": len(out),
                            "root_degrees": sorted(roots[(consumed, a)] for a in consumed),
                            "collision_edges": len(collisions)})
    assert len(increments) == 96
    mixed_hists, final_loads, actual_qualified = Counter(), Counter(), 0
    for t, delta in increments.items():
        assert len(incoming[t]) == 2 and delta == 4*h*w
        inv = f.ancestors(t)
        histogram = Counter(str(f.qualification(s)[0]) for s in inv)
        assert histogram == Counter({"1": 2, "5/6": 6, "7/12": 80})
        qual = {s for s in inv if f.qualification(s)[0] >= 1}
        assert qual == incoming[t]
        baseline = Q(0)
        for s in qual:
            out, mass, _, _ = f.forward(s)
            baseline += out[t]/mass
        assert baseline == 2*w
        assert baseline + delta == Q(11, 336)
        assert (1-8*w) + delta < 1
        final_loads[str(baseline+delta)] += 1
        mixed_hists[json.dumps(dict(sorted(histogram.items())), sort_keys=True)] += 1
        actual_qualified += len(qual)
    # A proper partition in a different block, with all actual directions kept.
    e_split = cs(tuple(r for r in even if set(r) != set(blocks[4])) +
                 (blocks[4][::2], blocks[4][1::2]))
    split = target(v, odd, e_split, path_matching(u, v))
    assert f.pool_group(split)
    split_hist = Counter(str(f.qualification(s)[0]) for s in f.ancestors(split))
    assert split_hist == Counter({"7/11": 16, "9/11": 80})
    assert all(f.qualification(s)[0] < 1 for s in f.ancestors(split))
    return {"vertices": f.n, "edge_list_sha256": sha256(json.dumps(f.edge_list(), separators=(",", ":")).encode()).hexdigest(),
            "root": v, "even_tours": even, "odd_directions": odd,
            "pool_qualified_rows": len(ancestors), "pool_load": "1", "new_demand_per_column": str(h),
            "direct_uniform_total": str(1+h), "all_source_rows_checked": row_records,
            "distinct_collision_groups_seen": len(collision_groups),
            "distinct_changed_actual_columns": len(increments), "actual_qualified_mixed_ancestors": actual_qualified,
            "mixed_K_histograms": dict(mixed_hists), "mixed_final_loads": dict(final_loads),
            "split_K_histogram": dict(sorted(split_hist.items()))}


def local_column_fixture():
    # One graph and one actual column combine three sparse mechanisms with
    # the dense chorded C6 word 110110 that has shared invalid-block claims.
    u = tuple(range(5))
    words = ((1,1,1,0), (1,0,0,1,0,0), (1,0,0,0,0,1,0,0), (1,1,0,1,1,0))
    rcycles, start = [], 5
    for word in words:
        rcycles.append(tuple(range(start, start+len(word))))
        start += len(word)
    satellites = tuple(tuple(range(start+5*i, start+5*(i+1))) for i in range(4))
    f = ActualF(start+20)
    f.add_cycle(u)
    for r, word in zip(rcycles, words):
        f.add_cycle(r)
        for x, bit in zip(r, word):
            if bit:
                f.link(0, x)
            for y in u[1:]:
                f.link(x, y)
    for c in satellites:
        f.add_cycle(c)
        for x in c:
            for y in range(start):
                f.link(x, y)
    t = target(0, satellites, rcycles, path_matching(u, 0))
    assert f.pool_group(t)
    inv = f.ancestors(t)
    assert len(inv) == 18
    records, marked_h, marked_t, marked_l, total_safe, total_raw = [], Q(0), Q(0), Q(0), Q(0), Q(0)
    shared_witnesses = []
    for r, word in zip(rcycles, words):
        q = len(r)
        usable = [j for j in range(q) if word[(j-1) % q] and word[(j+2) % q]]
        w = Q(1, 4*(q-1)) / phi(t[2])
        claims = defaultdict(list)
        for j in usable:
            if not word[j]:
                claims[(j+1) % q].append(j)
            if not word[(j+1) % q]:
                claims[(j-1) % q].append(j)
        assert all(len(set(c)) == len(c) <= 2 for c in claims.values())
        assert all(k not in usable for k in claims)
        resource_use = Q(0)
        for invalid, claimants in claims.items():
            use = sum((2*w/len(claimants) for _ in claimants), Q(0))
            assert use == 2*w
            resource_use += use
            if len(claimants) == 2:
                naive = len(claimants)*2*w
                assert naive > 2*w
                shared_witnesses.append({"word": word, "invalid_block": invalid,
                                         "claimants": claimants, "shared_resource": str(2*w),
                                         "correct_per_orientation_cap": str(w/2),
                                         "incorrect_unshared_use": str(naive)})
        load, classifications, channels_seen, gates = Q(0), Counter(), set(), []
        for s, (rr, j, ww, old_cycle) in inv.items():
            if rr != r:
                continue
            k, parts = f.qualification(s)
            out, mass, channel_counts, _ = f.forward(s)
            assert k >= 1 and t in out and ww == w
            assert sum(c > 0 for c in channel_counts) >= 4
            load += w/mass
            gates.append({"K": str(k), "W": str(mass), "K_parts": [str(p[2]) for p in parts]})
            channels_seen.add(tuple(channel_counts))
            if len(old_cycle) == 3 and (not word[j] or not word[(j+1) % q]):
                marked_t += w/mass
                classifications["T"] += 1
            elif len(old_cycle) >= 5 and f.induced(old_cycle):
                marked_l += w/mass
                classifications["L"] += 1
            else:
                marked_h += w/mass
                classifications["H"] += 1
        assert load <= 2*len(usable)*w
        safe = 2*len(usable)*w + resource_use
        assert safe <= 2*q*w
        total_raw += 2*len(usable)*w
        total_safe += safe
        records.append({"q": q, "word": word, "usable_blocks": usable,
                        "sparse_for_h_2_over_5": len(usable) <= Q(3,5)*q,
                        "normalized_load": str(load), "formal_baseline": str(2*len(usable)*w),
                        "resource_use": str(resource_use), "formal_budget": str(2*q*w),
                        "classes": dict(classifications), "qualified_row_K_W": gates,
                        "complete_channel_counts": sorted(channels_seen)})
    assert shared_witnesses
    assert marked_h + 2*marked_t + 3*marked_l <= 1
    assert total_safe <= 1
    return {"vertices": f.n, "edges": f.edge_list(),
            "root": 0, "actual_inverse_sources": len(inv), "cycles": records,
            "marked_H": str(marked_h), "marked_T": str(marked_t), "marked_L": str(marked_l),
            "H_plus_2T_plus_3L": str(marked_h+2*marked_t+3*marked_l),
            "all_cycles_formal_baseline": str(total_raw), "all_cycles_baseline_plus_shared_caps": str(total_safe),
            "deliberately_unshared_allocation_detected": shared_witnesses,
            "dense_local_word_110110_is_excluded_from_sparse_theorem": True}


if __name__ == "__main__":
    result = {"scope": "Independent finite actual-F checks, not graph-order enumeration or an infinite proof.",
              "long_nonstandard_tour_fixture": long_fixture(),
              "combined_sparse_and_shared_cap_fixture": local_column_fixture(),
              "Lean_Lake_CI": "not run"}
    print(json.dumps(result, indent=2))
