#!/usr/bin/env python3
"""Independent ROUND40 actual-F check. No author code is imported or read.

The definitions are implemented from the frozen R21/R25 statements. Every
row degree is enumerated from actual adjacency, all roots, all matching
pairs, both stitch patterns, and both output directions. Rotation alone is
identified. This is one q=28 graph, not a graph-order enumeration.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
# Explicit hashes, verified again before this executable uses any definitions.
HANDOFF = {
    "audit/narayanan01/round40/INTERFACE_REVIEW.md": "6ddad3e5b59cf75f46d109c78a91b3cf2135f9c583225aeb3ee7442e418b73e3",
    "audit/narayanan01/round40/INTERFACE_REGION_EXTENSION.md": "2f714e3b272ac4fe8f79b2f9fce70bb6f54d20aa420b74bdfb71209ca9505647",
    "research/NARAYANAN_01_ROUND21.md": "32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c",
    "research/NARAYANAN_01_ROUND25.md": "fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d",
    "research/NARAYANAN_01_ROUND36.md": "fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a",
    "research/NARAYANAN_01_ROUND39.md": "3efe0b177df997dec6a586fbeeb52b00d830e922a98775a6b51729697d1aaf04",
}
for rel, expected in HANDOFF.items():
    actual = sha256((REPO / rel).read_bytes()).hexdigest()
    assert actual == expected, (rel, expected, actual)

q = 28
U = tuple(range(7))
BLOCKS = tuple(tuple(range(7 + q*i, 7 + q*(i+1))) for i in range(7))
MARKS = frozenset(b[0] for b in BLOCKS)
SATELLITES = tuple(tuple(range(203 + 5*i, 208 + 5*i)) for i in range(4))
ORDINARY = frozenset(x for b in BLOCKS for x in b) - MARKS
N = 223
ADJ = [set() for _ in range(N)]


def add(a, b):
    assert a != b
    ADJ[a].add(b)
    ADJ[b].add(a)


def cycle_edges(c):
    for i, x in enumerate(c):
        add(x, c[(i+1) % len(c)])


cycle_edges(U)
for i, b in enumerate(BLOCKS):
    for j, x in enumerate(b):
        for y in b[j+1:]:
            add(x, y)
        for u in ((i,) if x == b[0] else U):
            add(x, u)
for c in SATELLITES:
    cycle_edges(c)
    add(0, c[0])
before_interface = sum(map(len, ADJ)) // 2
for x in (8, 9):
    for y in BLOCKS[1]:
        add(x, y)
for x in (36, 37):
    for y in BLOCKS[0]:
        add(x, y)
assert sum(map(len, ADJ)) // 2 - before_interface == 4*q-4


def canon(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def directions(c):
    return (canon(c), canon(tuple(reversed(c))))


def family(cs):
    return tuple(sorted(canon(c) for c in cs))


def matching(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


def dv(v):
    path = tuple((v+j) % 7 for j in range(1, 7))
    return matching((path[0:2], path[2:4], path[4:6]))


def phi(even):
    return sum((Q(len(c), 2*(len(c)-1)) for c in even), Q())


@dataclass(frozen=True)
class Row:
    odd: tuple
    even: tuple
    pairs: tuple


@dataclass(frozen=True)
class Target:
    root: int
    odd: tuple
    even: tuple
    pairs: tuple


def row(c, even, pairs):
    return Row(family((c,) + SATELLITES), family(even), matching(pairs))


def target(root, even, pairs):
    return Target(root, family(SATELLITES), family(even), matching(pairs))


def validate(obj):
    occupied = []
    if isinstance(obj, Target):
        occupied.append(obj.root)
    for c in obj.odd + obj.even:
        assert len(c) >= 3 and len(set(c)) == len(c)
        assert all(c[(j+1) % len(c)] in ADJ[x] for j, x in enumerate(c))
        occupied.extend(c)
    for a, b in obj.pairs:
        assert b in ADJ[a]
        occupied.extend((a, b))
    assert len(occupied) == N and set(occupied) == set(range(N))
    assert all(len(c) % 2 for c in obj.odd)
    assert all(len(c) >= 4 and len(c) % 2 == 0 for c in obj.even)


def moves(s, channel=None, released=None, borrowed=None):
    """Actual I outputs, de-duplicated using the entire target identity."""
    out = set()
    for i, c in enumerate(s.odd):
        if channel is not None and i != channel:
            continue
        for j, z in enumerate(c):
            if released is not None and z != released:
                continue
            path = c[j+1:] + c[:j]
            for p in s.pairs:
                if borrowed is not None and p != borrowed:
                    continue
                for a, b in (p, tuple(reversed(p))):
                    if a not in ADJ[path[-1]] or path[0] not in ADJ[b]:
                        continue
                    for new_c in directions(path + (a, b)):
                        out.add(Target(z, s.odd[:i]+s.odd[i+1:],
                                       family(s.even+(new_c,)),
                                       tuple(t for t in s.pairs if t != p)))
    return out


@lru_cache(None)
def profile(s):
    validate(s)
    ends = tuple(x for p in s.pairs for x in p)
    r, d, k_parts, weights = [], [], [], []
    for i, c in enumerate(s.odd):
        missing = sum(y not in ADJ[x] for x in c for y in ends)
        denom = phi(s.even) + Q(len(c)+1, 2*len(c))
        r.append(missing)
        # Count actual identities, not a missing-edge degree formula.
        d.append(len(moves(s, channel=i)))
        k_parts.append(max(Q(), Q(len(s.pairs))-Q(missing, len(c))) / denom)
        weights.append(1 / (4*len(c)*denom))
    K = sum(k_parts, Q())
    W = sum((x*y for x, y in zip(d, weights)), Q())
    assert W >= K
    assert all(k_parts[i] == 0 and d[i] == 0 for i in range(1, 5))
    return {"r": tuple(r), "D": tuple(d), "K_parts": tuple(k_parts),
            "w": tuple(weights), "K": K, "W": W}


@lru_cache(None)
def incoming(t):
    """Every actual R21 inverse direction in every even-cycle channel."""
    validate(t)
    result = []
    seen = set()
    for idx, c in enumerate(t.even):
        a = len(c)
        for j in range(a):
            p = tuple(sorted((c[j], c[(j+1) % a])))
            path = tuple(c[(j+2+k) % a] for k in range(a-2))
            if path[0] not in ADJ[t.root] or path[-1] not in ADJ[t.root]:
                continue
            for old in directions((t.root,) + path):
                s = row(old, t.even[:idx]+t.even[idx+1:], t.pairs+(p,))
                assert s not in seen
                seen.add(s)
                pr = profile(s)
                w = Q(1, 4*(a-1)) / phi(t.even)
                assert w == pr["w"][0]
                assert t in moves(s, channel=0, released=t.root, borrowed=p)
                f = w / pr["W"] if pr["K"] >= 1 else Q()
                assert f <= w
                result.append((c, p, s, f))
    return tuple(result)


def load(t):
    return sum((f for _, _, _, f in incoming(t)), Q())


def is_pool(t):
    """Original induced-support/lexicographic selector recovery."""
    support = frozenset((t.root,) + tuple(x for p in t.pairs for x in p))
    if len(support) < 5 or len(support) % 2 == 0:
        return False
    if any(len(ADJ[x] & support) != 2 for x in support):
        return False
    reached, frontier = set(), {t.root}
    while frontier:
        reached |= frontier
        frontier = (set().union(*(ADJ[x] & support for x in frontier))) - reached
    if reached != support:
        return False
    return tuple(sorted(support)) < min(tuple(sorted(c)) for c in t.odd)


def chosen_exits(s):
    c = s.odd[0]
    vs = [x for x in c if x in U]
    assert len(vs) == 1
    v = vs[0]
    possible = [x for j, x in enumerate(c) if x in ORDINARY
                and c[j-1] in ORDINARY and c[(j+1) % len(c)] in ORDINARY]
    assert possible
    z, p = min(possible), min(dv(v))
    outs = moves(s, channel=0, released=z, borrowed=p)
    assert len(outs) == 4 and all(not is_pool(t) for t in outs)
    return z, p, outs


def as_data(x):
    if isinstance(x, Q):
        return str(x)
    if isinstance(x, (Row, Target)):
        return {k: as_data(v) for k, v in x.__dict__.items()}
    if isinstance(x, dict):
        return {str(k): as_data(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [as_data(v) for v in x]
    return x


def inventory(t):
    channels = []
    for c in t.even:
        inc = [(p, s, f) for r, p, s, f in incoming(t) if r == c]
        records = []
        for p, s, f in inc:
            pr = profile(s)
            records.append({"borrowed": p, "old_directed_cycle": s.odd[0],
                            "matching": s.pairs, **pr, "flow": f})
        channels.append({"actual_directed_cycle": c,
                         "usable_inverse_directions": len(inc),
                         "qualified_inverse_directions": sum(f > 0 for _, _, f in inc),
                         "baseline": sum((f for _, _, f in inc), Q()),
                         "records": records})
    return {"target": t, "Phi": phi(t.even), "baseline": load(t), "channels": channels}


def channel_summary(inv):
    return [{k: v for k, v in c.items() if k != "records"} for c in inv["channels"]]


# Named pure cover. In B1 the interfaces surround exactly one adjacent pair.
pure = family((BLOCKS[0], (36, 38, 39, 37, 35)+tuple(range(40, 63))) + BLOCKS[2:])
pool = target(0, pure, dv(0))
assert is_pool(pool)
pool_inv = inventory(pool)
H = load(pool)
assert H == Q(246836864497, 266393782200)
assert len(incoming(pool)) == 368 and all(f > 0 for _, _, _, f in incoming(pool))
assert 7*(1-H) == Q(19556917703, 38056254600)
assert 7*(1-H) < Q(7, 8) < 2

# Derive the retained skeleton by support, without depending on family order.
selected = row((0,)+tuple(range(10,35))+(7,),
               tuple(c for c in pure if set(c) != set(BLOCKS[0])), dv(0)+((8,9),))
sp = profile(selected)
assert (sp["r"][0], sp["D"][0], sp["K"], sp["W"]) == (10, 392, Q(1), Q(1))
same_root = moves(selected, released=0)
assert len(same_root) == 4 and all(is_pool(t) for t in same_root)
z, borrowed, exits = chosen_exits(selected)
assert (z, borrowed) == (11, (1,2))
named_mixed = canon((0,10,1,2)+tuple(range(12,35))+(7,))
outside = target(11, selected.even+(named_mixed,), ((3,4),(5,6),(8,9)))
assert outside in exits and not is_pool(outside)
outside_inv = inventory(outside)
positive = [c for c in outside_inv["channels"] if c["baseline"] > 0]
assert len(positive) == 2
assert sorted((c["usable_inverse_directions"], c["qualified_inverse_directions"], c["baseline"])
              for c in positive) == [(2,2,Q(1,204)), (56,4,Q(1,98))]
assert load(outside) == Q(151,9996)
assert all(x in ADJ[outside.root] for x in named_mixed)

# Every qualified incoming edge is classified; no unchanged competitor is dropped.
h = Q(2,7)
increases = []
qual_records = []
for c, p, s, f in incoming(outside):
    if not f:
        continue
    all_outputs = moves(s)
    pools = {t for t in all_outputs if is_pool(t)}
    assert len(pools) <= 4
    inc = Q()
    row_loss = Q()
    pool_data = []
    if pools:
        _, _, selected_outputs = chosen_exits(s)
        if outside in selected_outputs:
            for pt in sorted(pools, key=lambda t: repr(t)):
                ht = load(pt)
                lam = max(Q(), ht+h-1)/ht if ht else Q()
                assert 0 <= lam <= h
                # At this source's pool outputs the consumed cycle remains C.
                edge_flow = profile(s)["w"][0] / profile(s)["W"]
                row_loss += lam*edge_flow
                pool_data.append({"target": pt, "H": ht, "lambda": lam,
                                  "old_edge_flow": edge_flow})
            inc = row_loss / 4
            assert inc <= h*profile(s)["w"][0]
            increases.append(inc)
    qual_records.append({"actual_consumed_cycle": c, "borrowed": p,
                         "row": s, "profile": profile(s), "baseline_flow": f,
                         "number_of_pool_outputs": len(pools),
                         "pool_inventory": pool_data, "combined_loss": row_loss,
                         "increment_here": inc})
assert len(increases) == 2 and len(qual_records) == 6
Delta = sum(increases, Q())
assert Delta == Q(56555591497,48380025441412)
assert load(outside)+Delta == Q(20078350852697,1233690648756006)
assert load(outside)+Delta < Q(72,161) < 1
assert sum(r["baseline_flow"] for r in qual_records if not r["increment_here"]) == Q(1,196)+Q(1,204)

# Two genuine mixed covers on the same actual graph. Every original-qualified
# ancestor gets an actual ordinary-three-run exit check and complete W.
b0path = (8,)+tuple(x for x in BLOCKS[0] if x not in (8,9))+(9,)
b1path = (36,)+tuple(x for x in BLOCKS[1] if x not in (36,37))+(37,)
cover6 = family((b0path+b1path,) + BLOCKS[2:])
small = (8,10,11,36)
left0 = tuple(x for x in BLOCKS[0] if x not in small)
left1 = tuple(x for x in BLOCKS[1] if x not in small)
large = (9,)+tuple(x for x in left0 if x != 9)+(37,)+tuple(x for x in left1 if x != 37)
cover7 = family((small, large)+BLOCKS[2:])
mixed_controls = []
for name, cover in (("one_actual_C56",cover6), ("actual_C4_plus_C52",cover7)):
    pt = target(0, cover, dv(0))
    assert is_pool(pt)
    inv = inventory(pt)
    checked = []
    for c, p, s, f in incoming(pt):
        if not f:
            continue
        pr = profile(s)
        dmarks = len(set(s.odd[0]) & MARKS)
        assert pr["r"][0] >= 4+5*dmarks
        assert pr["r"][0] < len(s.odd[0])
        rz, bp, outs = chosen_exits(s)
        all_pools = {t for t in moves(s) if is_pool(t)}
        assert len(all_pools) <= 4
        assert all(profile(s)["w"][0] == Q(1,4*(len(c)-1))/phi(t.even)
                   for t in outs)
        checked.append({"old_cycle":s.odd[0], "borrowed_from_pool":p,
                        "K":pr["K"], "W":pr["W"], "r":pr["r"][0],
                        "marks":dmarks, "chosen_root":rz, "chosen_pair":bp,
                        "legal_outside_targets":4, "all_pool_outputs":len(all_pools)})
    mixed_controls.append({"name":name, "inventory":inv,
                           "qualified_actual_directions_checked":len(checked),
                           "good_root_checks":checked})
assert [x["qualified_actual_directions_checked"] for x in mixed_controls] == [270,20]

# A low-K split control probes the e>=8 exclusion on this same graph.
split_b0 = (BLOCKS[0][:4], BLOCKS[0][4:])
split = target(0, family(split_b0+tuple(c for c in pure if set(c) != set(BLOCKS[0]))), dv(0))
split_inv = inventory(split)
assert len(split.even) == 8 and phi(split.even) > 4
assert load(split) == 0 and all(profile(s)["K"] < 1 for _,_,s,_ in incoming(split))

# Exact scalar certificate only: this is NOT an r=3,4,5 finite graph execution.
region_bounds = {r: (1+h)*Q(4*r,21+r) for r in range(2,7)}
assert region_bounds == {2:Q(72,161),3:Q(9,14),4:Q(144,175),5:Q(90,91),6:Q(8,7)}
assert all(region_bounds[r] < 1 for r in range(2,6))

result = {"scope":"one q=28 paired-interface graph; independent actual adjacency and legal I identities",
          "hash_gates":HANDOFF, "q":q,"n":N,"edges":sum(map(len,ADJ))//2,
          "added_interface_edges":sum(map(len,ADJ))//2-before_interface,
          "pure_pool":pool_inv,"group_direct_residual":7*(1-H),
          "selected_row":selected,"selected_profile":sp,
          "selected_same_root_outputs":len(same_root),
          "selected_good_root":z,"selected_borrowed_pair":borrowed,
          "replacement":outside_inv,"qualified_replacement_rows":qual_records,
          "total_simultaneous_increment":Delta,"final_replacement_load":load(outside)+Delta,
          "mixed_controls":mixed_controls,"split_control":split_inv,
          "analytic_region_bound_r2_through_r6":region_bounds,
          "r5_finite_graph_executed":False,
          "profile_count":profile.cache_info().currsize,
          "author_code_read_or_imported":False}
data_path = HERE / "FRESH_INTERFACE_RESULT.json"
data_path.write_text(json.dumps(as_data(result),indent=2)+"\n")
summary = {"status":"all executable assertions satisfied on stated finite scope",
           "q":q,"n":N,"edges":result["edges"],"added_interface_edges":result["added_interface_edges"],
           "pure_pool_usable_and_qualified":len(incoming(pool)),"pure_pool_H":H,
           "group_direct_residual":7*(1-H),"selected_row_r_D_K_W":[sp["r"][0],sp["D"][0],sp["K"],sp["W"]],
           "selected_same_root_outputs":len(same_root),"selected_good_root_and_pair":[z,borrowed],
           "replacement_channels":channel_summary(outside_inv),
           "replacement_qualified_rows":len(qual_records),"increased_actual_directions":len(increases),
           "unchanged_qualified_directions":len(qual_records)-len(increases),
           "complete_replacement_baseline":load(outside),"total_increment":Delta,
           "final_replacement_load":load(outside)+Delta,
           "mixed_control_qualified_counts":[x["qualified_actual_directions_checked"] for x in mixed_controls],
           "split_control_usable_directions":len(incoming(split)),"split_control_qualified_load":load(split),
           "region_bounds_analytic_only":region_bounds,"r5_finite_graph_executed":False,
           "actual_rows_fully_profiled":profile.cache_info().currsize,
           "result_sha256":sha256(data_path.read_bytes()).hexdigest()}
print(json.dumps(as_data(summary),indent=2))
