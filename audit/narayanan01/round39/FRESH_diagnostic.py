#!/usr/bin/env python3
"""Independent, bounded ROUND39 check on one q=28 actual graph.

Written after deriving the ROUND21 forward/inverse identities from the
hash-checked mathematical notes, and before reading author diagnostic code.
No author imports; no graph-order, root-word, or flow-network sweep.

Scope: one Hamilton column at u0 (all its actual inverse directions), one
split-column control, and one actually shared replacement column (all its
formal/actual inverses, qualifications, baseline weights, and changed rows).
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
NQ = 28
U = tuple(range(7))
BLOCKS = tuple(tuple(range(7 + NQ * i, 7 + NQ * (i + 1))) for i in range(7))
MARKED = tuple(b[0] for b in BLOCKS)
SATS = tuple(tuple(range(7 + 7 * NQ + 5 * j, 7 + 7 * NQ + 5 * (j + 1))) for j in range(4))
N = 7 * NQ + 27
F = [set() for _ in range(N)]


def add_edge(x, y):
    assert x != y
    F[x].add(y)
    F[y].add(x)


def add_cycle(c):
    for j, v in enumerate(c):
        add_edge(v, c[(j + 1) % len(c)])


add_cycle(U)
for i, b in enumerate(BLOCKS):
    for j, x in enumerate(b):
        for y in b[j + 1 :]:
            add_edge(x, y)
        for u in U:
            if x != MARKED[i] or u == i:
                add_edge(x, u)
for c in SATS:
    add_cycle(c)
    add_edge(0, c[0])


def canonical(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def families(cs):
    return tuple(sorted(canonical(c) for c in cs))


def pairs(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


@dataclass(frozen=True)
class Source:
    odd: tuple
    even: tuple
    matching: tuple


@dataclass(frozen=True)
class Target:
    root: int
    odd: tuple
    even: tuple
    matching: tuple


def check_cover(obj):
    flat = []
    if isinstance(obj, Target):
        flat.append(obj.root)
    for c in obj.odd + obj.even:
        assert canonical(c) == c
        assert len(c) == len(set(c))
        assert all(c[(j + 1) % len(c)] in F[x] for j, x in enumerate(c))
        flat.extend(c)
    assert all(len(c) >= 3 and len(c) % 2 for c in obj.odd)
    assert all(len(c) >= 4 and not len(c) % 2 for c in obj.even)
    assert all(a < b and b in F[a] for a, b in obj.matching)
    for p in obj.matching:
        flat.extend(p)
    assert sorted(flat) == list(range(N))


def pm_without(v):
    path = tuple((v + j) % 7 for j in range(1, 7))
    return pairs(zip(path[::2], path[1::2]))


def forward_at(s, channel, root, borrowed):
    c = s.odd[channel]
    j = c.index(root)
    path = c[j + 1 :] + c[:j]
    x, y = path[0], path[-1]
    a, b = borrowed
    out = set()
    for h, t in ((a, b), (b, a)):
        if h in F[y] and t in F[x]:
            new = path + (h, t)
            for directed in (new, tuple(reversed(new))):
                out.add(Target(root, s.odd[:channel] + s.odd[channel + 1 :],
                               families(s.even + (directed,)),
                               tuple(p for p in s.matching if p != borrowed)))
    return out


def all_outputs(s):
    out = set()
    counted = 0
    for k, c in enumerate(s.odd):
        for root in c:
            for borrowed in s.matching:
                local = forward_at(s, k, root, borrowed)
                counted += len(local)
                out.update(local)
    assert len(out) == counted, "distinct legal operations collapsed to one actual edge"
    return out


METRICS = {}


def metrics(s):
    if s in METRICS:
        return METRICS[s]
    m = len(s.matching)
    endpoints = tuple(v for p in s.matching for v in p)
    phi_old = sum((Q(len(c), 2 * (len(c) - 1)) for c in s.even), Q(0))
    K = Q(0)
    W = Q(0)
    channels = []
    for k, c in enumerate(s.odd):
        L = len(c)
        r = sum(y not in F[x] for x in c for y in endpoints)
        A = phi_old + Q(L + 1, 2 * L)
        w = 1 / (4 * L * A)
        degree = 0
        double_G = 0
        for j, root in enumerate(c):
            x, y = c[j - 1], c[(j + 1) % L]
            for a, b in s.matching:
                degree += 2 * ((a in F[x] and b in F[y]) + (b in F[x] and a in F[y]))
                double_G += ((a not in F[x] and b not in F[y])
                             + (b not in F[x] and a not in F[y]))
        assert degree == 4 * (L * m - r) + 2 * double_G
        positive = max(Q(m) - Q(r, L), Q(0)) / A
        K += positive
        W += degree * w
        channels.append({"cycle": c, "length": L, "r": r, "A": A, "w": w,
                         "degree": degree, "double_G": double_G, "positive_K": positive})
    assert W >= K
    result = {"K": K, "W": W, "D": sum(x["degree"] for x in channels), "channels": channels}
    METRICS[s] = result
    return result


def inverse_inventory(t):
    found = {}
    cycles = []
    for k, c in enumerate(t.even):
        identities = 0
        usable = 0
        for j in range(len(c)):
            p = tuple(sorted((c[j], c[(j + 1) % len(c)])))
            path = tuple(c[(j + a) % len(c)] for a in range(2, len(c)))
            if path[0] not in F[t.root] or path[-1] not in F[t.root]:
                continue
            usable += 1
            old = (t.root,) + path
            for rev, directed in enumerate((old, tuple(reversed(old)))):
                source = Source(families(t.odd + (directed,)),
                                t.even[:k] + t.even[k + 1 :], pairs(t.matching + (p,)))
                check_cover(source)
                channel = source.odd.index(canonical(directed))
                assert t in forward_at(source, channel, t.root, p)
                assert source not in found
                found[source] = {"consumed_cycle": c, "borrowed": p,
                                 "adjacent_index": j, "old_direction": rev,
                                 "channel": channel}
                identities += 1
        cycles.append({"cycle": c, "formal_slots": 2 * len(c),
                       "usable_adjacent_blocks": usable, "actual_directions": identities})
    return found, cycles


def induced_cycle(c):
    support = set(c)
    return all(len(F[v] & support) == 2 for v in c)


def exact_pool_group(t):
    support = set((t.root,) + tuple(v for p in t.matching for v in p))
    if len(support) < 5 or not len(support) % 2:
        return None
    if any(len(F[v] & support) != 2 for v in support):
        return None
    walk = [t.root]
    prior = t.root
    cur = min(F[t.root] & support)
    while cur != t.root:
        if cur in walk:
            return None
        walk.append(cur)
        nxt = (F[cur] & support) - {prior}
        if len(nxt) != 1:
            return None
        prior, cur = cur, next(iter(nxt))
    if set(walk) != support:
        return None
    expected = pairs(zip(walk[1::2], walk[2::2]))
    if expected != t.matching:
        return None
    if len(t.odd) + 1 < 5 or (len(t.odd) + 1) % 2 != 1:
        return None
    if any(len(c) < 5 or not induced_cycle(c) for c in t.odd):
        return None
    selected = tuple(sorted(support))
    if any(tuple(sorted(c)) < selected for c in t.odd):
        return None
    return (selected, t.odd, t.even)


def replacement(s, pools):
    roots = {t.root for t in pools}
    assert len(roots) == 1
    v = next(iter(roots))
    active = next(k for k, c in enumerate(s.odd) if v in c)
    c = s.odd[active]
    block_indices = {i for i, b in enumerate(BLOCKS) if set(c) & set(b)}
    assert len(block_indices) == 1
    i = next(iter(block_indices))
    assert set(c) & set(U) == {v}
    ordinary = set(BLOCKS[i]) - {MARKED[i]}
    candidates = [x for j, x in enumerate(c)
                  if x in ordinary and c[j - 1] in ordinary and c[(j + 1) % len(c)] in ordinary]
    assert len(candidates) >= NQ - 7
    z = min(candidates)
    a = min(p for p in s.matching if set(p) <= set(U))
    chosen = forward_at(s, active, z, a)
    assert len(chosen) == 4
    for t in chosen:
        check_cover(t)
        assert exact_pool_group(t) is None
        endpoints = {x for p in t.matching for x in p}
        assert len(F[z] & endpoints) == 6
    return chosen, {"old_pool_root": v, "replacement_root": z, "borrowed_U_pair": a,
                    "ordinary_candidates": len(candidates)}


def identifier(obj):
    return sha256(repr(obj).encode()).hexdigest()


def compact(s, desc=None):
    info = metrics(s)
    result = {"source_sha256": identifier(s), "odd_cycles": s.odd, "matching": s.matching,
              "K": info["K"], "W": info["W"], "D": info["D"],
              "channel_details": info["channels"], "qualified": info["K"] >= 1}
    if desc is not None:
        result["inverse"] = desc
    return result


def main():
    h = Q(2, 7)
    phi = sum((Q(NQ, 2 * (NQ - 1)) for _ in BLOCKS), Q(0))
    w = 1 / (4 * (NQ - 1) * phi)
    assert w == Q(1, 14 * NQ)
    tours = families(BLOCKS)
    spectators = families(SATS)
    pool = Target(0, spectators, tours, pm_without(0))
    check_cover(pool)
    assert exact_pool_group(pool) is not None
    inventory, pool_cycles = inverse_inventory(pool)
    pool_entries = []
    H = Q(0)
    signatures = Counter()
    bad = []
    for s, desc in inventory.items():
        data = metrics(s)
        assert data["K"] >= 1
        active = desc["channel"]
        channel = data["channels"][active]
        assert all(x["degree"] == 0 and x["positive_K"] == 0
                   for j, x in enumerate(data["channels"]) if j != active)
        assert channel["w"] == w
        outputs = all_outputs(s)
        assert len(outputs) == data["D"]
        H += channel["w"] / data["W"]
        signatures[(channel["r"], data["D"], str(data["K"]), str(data["W"]))] += 1
        c = s.odd[active]
        j = c.index(0)
        if MARKED[0] in (c[j - 1], c[(j + 1) % len(c)]) and set(c) & set(BLOCKS[0]):
            at_root = {t for t in outputs if t.root == 0}
            pools = {t for t in outputs if exact_pool_group(t) is not None}
            assert len(at_root) == len(pools) == 4
            assert at_root == pools
            assert len({exact_pool_group(t) for t in pools}) == 4
            assert data["K"] == data["W"] == 1
            bad.append((s, pools))
        record = compact(s, desc)
        record["full_actual_output_count"] = len(outputs)
        record["normalized_contribution_to_named_pool"] = channel["w"] / data["W"]
        pool_entries.append(record)
    assert len(inventory) == 14 * NQ - 24 == 368
    assert len(signatures) == 7
    assert len(bad) == 4
    A = Q(4, 16 * NQ - 32) + Q(2 * (NQ - 4), 16 * NQ - 56) + Q(4, 16 * NQ - 48)
    B = Q(4, 16 * NQ - 36) + Q(2 * (NQ - 6), 16 * NQ - 52) + Q(4, 16 * NQ - 44)
    C = Q(4, 16 * NQ - 36) + Q(2 * (NQ - 6), 16 * NQ - 52) + Q(4, 16 * NQ - 46)
    assert H == A + 2 * B + 4 * C == Q(246836864497, 266393782200)
    assert Q(7, 8) < H < 1
    residual = 7 * (1 - H)
    assert residual == Q(19556917703, 38056254600)
    delta = H + h - 1
    lam = delta / H
    assert 0 < lam <= h

    chosen_source, chosen_pools = min(bad, key=lambda pair: repr(pair[0]))
    replacements, recipe = replacement(chosen_source, chosen_pools)
    shared = min(replacements, key=repr)
    shared_inv, shared_cycles = inverse_inventory(shared)
    assert len(shared_inv) == 2 * NQ == 56
    assert sorted(x["actual_directions"] for x in shared_cycles) == [0] * 6 + [56]
    mixed = next(c for c in shared.even if set(c) & set(U))
    assert len(set(mixed) & set(U)) == 3
    assert all(x in F[shared.root] for x in mixed)
    assert exact_pool_group(shared) is None
    baseline = Q(0)
    increment = Q(0)
    qualified = 0
    changed = []
    shared_records = []
    for s, desc in shared_inv.items():
        data = metrics(s)
        rec = compact(s, desc)
        local_baseline = Q(0)
        local_increment = Q(0)
        pools = set()
        if data["K"] >= 1:
            qualified += 1
            edge_w = data["channels"][desc["channel"]]["w"]
            assert edge_w == w
            local_baseline = edge_w / data["W"]
            assert local_baseline <= w
            outputs = all_outputs(s)
            assert len(outputs) == data["D"]
            pools = {t for t in outputs if exact_pool_group(t) is not None}
            if pools:
                assert len(pools) == 4
                assert len({exact_pool_group(t) for t in pools}) == 4
                outside, choice = replacement(s, pools)
                if shared in outside:
                    local_increment = lam / data["D"]
                    loss = 4 * lam / data["D"]
                    assert local_increment <= h * w
                    assert loss == 4 * local_increment
                    assert Q(1) - loss + 4 * local_increment == 1
                    rec["row_loss_across_four_distinct_groups"] = loss
                    rec["deterministic_replacement_recipe"] = choice
                    rec["replacement_column_ids"] = sorted(identifier(t) for t in outside)
                    changed.append(s)
        baseline += local_baseline
        increment += local_increment
        rec["qualified_baseline_at_this_column"] = local_baseline
        rec["all_pool_edges_of_source"] = len(pools)
        rec["actual_increment_at_this_column"] = local_increment
        rec["changed_here"] = local_increment > 0
        shared_records.append(rec)
    assert len(changed) == 2
    assert chosen_source in changed
    a, b = changed
    assert a.even == b.even and a.matching == b.matching
    changed_a = set(a.odd) - set(b.odd)
    changed_b = set(b.odd) - set(a.odd)
    assert len(changed_a) == len(changed_b) == 1
    assert canonical(tuple(reversed(next(iter(changed_a))))) == next(iter(changed_b))
    assert baseline <= Q(1, 7)
    assert increment <= h / 7
    final = baseline + increment
    assert final <= (1 + h) / 7 == Q(9, 49)

    split_tours = families((BLOCKS[0][:4], BLOCKS[0][4:]) + BLOCKS[1:])
    split = Target(0, spectators, split_tours, pm_without(0))
    check_cover(split)
    assert exact_pool_group(split) is not None
    split_inv, split_cycles = inverse_inventory(split)
    split_phi = sum((Q(len(c), 2 * (len(c) - 1)) for c in split.even), Q(0))
    assert split_phi > 4
    split_gates = []
    split_qualified = 0
    for s, desc in split_inv.items():
        data = metrics(s)
        assert data["K"] < 1
        split_qualified += data["K"] >= 1
        split_gates.append(data["K"])

    edges = [(u, v) for u in range(N) for v in sorted(F[u]) if u < v]
    result = {
        "scope": "one named actual q=28 graph; one Hamilton root column; one shared outside column; one split control",
        "independence": "no author code read before derivation/writing; no imports from author files",
        "graph": {"q": NQ, "n": N, "F_edge_count": len(edges),
                  "F_edge_sha256": sha256(json.dumps(edges, separators=(",", ":")).encode()).hexdigest(),
                  "U": U, "blocks": BLOCKS, "marked": MARKED, "satellites": SATS,
                  "satellite_bridge_root": 0},
        "pool": {"root": pool.root, "target_sha256": identifier(pool), "cycle_inventory": pool_cycles,
                 "actual_inverse_directions": len(inventory), "qualified_directions": len(inventory),
                 "complete_degree_signatures": [{"r": x[0], "D": x[1], "K": x[2], "W": x[3], "count": n}
                                                for x, n in sorted(signatures.items())],
                 "normalized_load_H": H, "whole_group_residual_using_proved_tour_root_invariance": residual,
                 "bad_center_inverse_directions_at_this_named_column": len(bad), "entries": pool_entries},
        "withdrawal": {"h": h, "delta": delta, "lambda": lam,
                       "named_pool_final_load": H - delta + h},
        "shared_replacement": {"target": {"root": shared.root, "odd": shared.odd,
                                             "even": shared.even, "matching": shared.matching},
                               "target_sha256": identifier(shared), "origin_source_sha256": identifier(chosen_source),
                               "origin_recipe": recipe, "cycle_inventory": shared_cycles,
                               "root_word_on_mixed_cycle": [int(x in F[shared.root]) for x in mixed],
                               "actual_inverse_directions": len(shared_inv), "qualified_directions": qualified,
                               "modified_actual_ancestor_directions": len(changed),
                               "full_qualified_baseline": baseline, "all_modified_ancestor_increment": increment,
                               "final_load": final, "symbolic_shared_cap": Q(9, 49), "entries": shared_records},
        "split_control": {"partition": [[4, 24]] + [[28]] * 6, "Phi": split_phi,
                          "cycle_inventory": split_cycles, "actual_inverse_directions": len(split_inv),
                          "qualified_directions": split_qualified, "max_original_positive_part_K": max(split_gates)},
        "limitations": ["finite execution verifies this q=28 graph only",
                        "the all-q conclusion relies on the separately reviewed symbolic proof",
                        "no Lean, Lake, CI, graph-order sweep, word census, or network sweep was run"],
        "assertions_completed": True,
    }
    output = HERE / "FRESH_results.json"
    output.write_text(json.dumps(result, separators=(",", ":"), default=lambda x: str(x) if isinstance(x, Q) else x) + "\n")
    print(json.dumps({"q": NQ, "n": N, "Hamilton_inverse_directions": len(inventory),
                      "signatures": result["pool"]["complete_degree_signatures"],
                      "H": str(H), "group_residual": str(residual),
                      "shared_actual_directions": len(shared_inv), "shared_qualified_directions": qualified,
                      "shared_modified_directions": len(changed), "shared_baseline": str(baseline),
                      "shared_increment": str(increment), "shared_final": str(final),
                      "split_actual_directions": len(split_inv), "split_max_K": str(max(split_gates)),
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
