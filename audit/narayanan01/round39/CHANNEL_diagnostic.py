#!/usr/bin/env python3
"""Named actual-F diagnostic for the channel-compensation boundary family.

This runs one e=3, m=5 graph, not an enumeration over graph order.  The
unbounded statements are proved in CHANNEL_COMPENSATION_REVIEW.md.
"""
from fractions import Fraction as Q
from itertools import combinations, product
import json
from pathlib import Path


def canon(c):
    c = tuple(c)
    return min(c[i:] + c[:i] for i in range(len(c)))


def pair(a, b):
    return tuple(sorted((a, b)))


def source(odds, evens, matching):
    return (tuple(sorted(map(canon, odds))), tuple(sorted(map(canon, evens))),
            tuple(sorted(pair(*p) for p in matching)))


def target(root, odds, evens, matching):
    return (root, tuple(sorted(map(canon, odds))),
            tuple(sorted(map(canon, evens))), tuple(sorted(map(pair2, matching))))


def pair2(p):
    return pair(*p)


def build(e=3):
    m = 3 * e - 4
    F = set()

    def edge(a, b):
        F.add(pair(a, b))

    def cycle(c):
        for a, b in zip(c, c[1:] + c[:1]):
            edge(a, b)

    C = (0, 1, 2, 3, 4)
    v, x, a, b, y = C
    p = (5, 6)
    D = tuple(range(7, 7 + 2 * m - 2))
    matching = (p,) + tuple(zip(D[::2], D[1::2]))
    cycle(C)
    edge(v, a)
    edge(v, b)
    for u in (x, a, b):
        for endpoint in (z for pr in matching for z in pr):
            edge(u, endpoint)
    for endpoint in p:
        edge(v, endpoint)
        edge(y, endpoint)
    edge(v, D[0])
    edge(v, D[-1])
    for u, z in zip(D, D[1:]):
        edge(u, z)
    for pr in matching:
        edge(*pr)
    cursor = 2 * m + 5
    evens = []
    for _ in range(e):
        R = tuple(range(cursor, cursor + 6))
        cursor += 6
        evens.append(R)
        cycle(R)
        edge(v, R[0])
    odds = []
    for j in range(4):
        R = tuple(range(cursor, cursor + 5))
        cursor += 5
        odds.append(R)
        cycle(R)
        if j:
            edge(v, R[0])
    active = odds[0]
    for pr in matching:
        for z in active:
            edge(z, pr[0])
    edge(active[0], p[1])
    U = (v,) + D
    cycle(U)
    return F, source((C,) + tuple(odds), evens, matching), C, active, U, p, cursor


F, S0, C, ACTIVE, U, P, N_VERTEX = build()


def has(a, b):
    return pair(a, b) in F


def phi(evens):
    return sum((Q(len(R), 2 * (len(R) - 1)) for R in evens), Q())


def actual_channel(s, C0):
    odds, evens, matching = s
    out = set()
    for i, root in enumerate(C0):
        path = C0[i + 1:] + C0[:i]
        x, y = path[0], path[-1]
        for p in matching:
            a, b = p
            for left, right in ((a, b), (b, a)):
                if has(x, left) and has(y, right):
                    R = path + (right, left)
                    for cyc in (R, tuple(reversed(R))):
                        out.add(target(root, tuple(Q0 for Q0 in odds if Q0 != C0),
                                       evens + (cyc,), tuple(q for q in matching if q != p)))
    return out


ROW_CACHE = {}


def row_info(s):
    if s in ROW_CACHE:
        return ROW_CACHE[s]
    odds, evens, matching = s
    mp = set(z for p in matching for z in p)
    channels = []
    edge_weights = {}
    K = Q()
    W = Q()
    for Q0 in odds:
        L = len(Q0)
        A = phi(evens) + Q(L + 1, 2 * L)
        w = 1 / (4 * L * A)
        r = sum(not has(z, a) for z in Q0 for a in mp)
        Kj = max(Q(), Q(len(matching)) - Q(r, L)) / A
        outputs = actual_channel(s, Q0)
        Wj = len(outputs) * w
        K += Kj
        W += Wj
        channels.append({"cycle": Q0, "L": L, "A": A, "r": r, "K": Kj,
                         "D": len(outputs), "W": Wj, "w": w, "outputs": outputs})
        for t in outputs:
            assert t not in edge_weights, "Different channels must not duplicate an actual edge"
            edge_weights[t] = w
    info = {"K": K, "W": W, "channels": channels, "edges": edge_weights}
    ROW_CACHE[s] = info
    return info


def induced(c):
    support = set(c)
    expected = {pair(a, b) for a, b in zip(c, c[1:] + c[:1])}
    actual = {p for p in F if p[0] in support and p[1] in support}
    return actual == expected


def collision(t):
    root, odds, evens, matching = t
    if any(len(Q0) < 5 or not induced(Q0) for Q0 in odds):
        return False
    vertices = {root} | {z for p in matching for z in p}
    if len(vertices) < 5 or len(vertices) % 2 != 1:
        return False
    neigh = {z: [u for u in vertices if u != z and has(u, z)] for z in vertices}
    if any(len(a) != 2 for a in neigh.values()):
        return False
    seen = set()
    stack = [root]
    while stack:
        z = stack.pop()
        if z not in seen:
            seen.add(z)
            stack.extend(neigh[z])
    if seen != vertices:
        return False
    # The existing target matching must be the consecutive matching of U-root.
    if any(not has(*p) for p in matching):
        return False
    # In an even induced path a perfect matching is unique.
    return tuple(sorted(vertices)) < min(tuple(sorted(Q0)) for Q0 in odds)


def inverses(t):
    root, odds, evens, matching = t
    inv = set()
    for R in evens:
        q = len(R)
        for j in range(q):
            p = pair(R[j], R[(j + 1) % q])
            path = tuple(R[(j + 2 + d) % q] for d in range(q - 2))
            if has(root, path[0]) and has(root, path[-1]):
                C0 = (root,) + path
                for cy in (C0, tuple(reversed(C0))):
                    inv.add(source(odds + (cy,), tuple(Q0 for Q0 in evens if Q0 != R),
                                   matching + (p,)))
    return inv


def normalized_load(t):
    inv = inverses(t)
    qualified = []
    for s in inv:
        info = row_info(s)
        assert t in info["edges"]
        if info["K"] >= 1:
            qualified.append((s, info["edges"][t] / info["W"]))
    return sum((f for _, f in qualified), Q()), qualified, len(inv)


def group_for(t):
    root, odds, evens, matching = t
    Uset = {root} | {z for p in matching for z in p}
    assert Uset == set(U)
    cols = []
    for i, v in enumerate(U):
        path = U[i + 1:] + U[:i]
        Dv = tuple(zip(path[::2], path[1::2]))
        cols.append(target(v, odds, evens, Dv))
    return cols


def clean_record(ch):
    return {k: v for k, v in ch.items() if k != "outputs"}


info0 = row_info(S0)
cc = next(ch for ch in info0["channels"] if set(ch["cycle"]) == set(C))
jc = next(ch for ch in info0["channels"] if set(ch["cycle"]) == set(ACTIVE))
pool = sorted(t for t in info0["edges"] if collision(t))
assert N_VERTEX == 53
assert (info0["K"], info0["W"]) == (Q(1), Q(1))
assert (cc["r"], cc["D"], cc["K"]) == (14, 44, Q(11, 12))
assert (jc["r"], jc["D"], jc["K"]) == (24, 4, Q(1, 12))
assert len(pool) == 4 and all(t[0] == 0 for t in pool)
assert all(t[0] != 0 or set(t[3]) == set(S0[2]) - {P} for t in cc["outputs"])
assert all(all(has(0, z) for z in R) for t in pool for R in t[2] if set(R) == (set(C) - {0}) | set(P))
assert all(not collision(t) for t in jc["outputs"])
h = Q(2, 9)
loss = h * sum(info0["edges"][t] / info0["W"] for t in pool)
other_capacity = 2 * jc["W"]
assert loss == Q(1, 54)
assert other_capacity == Q(1, 6)

selected = set()
for reverse_C, reverse_Q in product((False, True), repeat=2):
    selected.add(source(tuple(tuple(reversed(Q0)) if
                              ((set(Q0) == set(C) and reverse_C) or
                               (set(Q0) == set(ACTIVE) and reverse_Q)) else Q0
                              for Q0 in S0[0]), S0[1], S0[2]))

increments = {}
for s in selected:
    si = row_info(s)
    coll = [t for t in si["edges"] if collision(t)]
    active_channel = next(ch for ch in si["channels"] if set(ch["cycle"]) == set(ACTIVE))
    ell = h * sum(si["edges"][t] / si["W"] for t in coll)
    for t in active_channel["outputs"]:
        increments.setdefault(t, []).append((s, ell / len(active_channel["outputs"])))

outside_audit = []
for t, entries in sorted(increments.items()):
    baseline, qualified, formal = normalized_load(t)
    increment = sum((amount for _, amount in entries), Q())
    assert not collision(t)
    assert baseline + increment <= 1
    assert len(entries) == 2
    outside_audit.append({"target": t, "formal_inverse_directions": formal,
                          "qualified_inverse_directions": len(qualified),
                          "baseline": baseline, "increased_actual_rows": len(entries),
                          "increment": increment, "final": baseline + increment})

group_audit = []
for t in group_for(pool[0]):
    load, qualified, formal = normalized_load(t)
    group_audit.append({"root": t[0], "formal": formal, "qualified": len(qualified), "load": load})
direct_residual = sum((1 - row["load"] for row in group_audit), Q())

result = {
    "scope": "One named e=3,m=5 actual-F graph; no graph-order sweep; author diagnostic, not fresh verification",
    "vertices": N_VERTEX, "F_edges": sorted(F), "old_source": S0,
    "channels": [clean_record(ch) for ch in info0["channels"]],
    "K": info0["K"], "W": info0["W"], "collision_outputs": pool,
    "collision_count": len(pool), "same_root_noncollision_outputs": 0,
    "uniform_h": h, "complete_row_loss_from_all_four_pools": loss,
    "actual_other_channel_capacity": other_capacity,
    "selected_actual_rows_for_shared_output_check": len(selected),
    "outside_columns": outside_audit, "whole_group": group_audit,
    "whole_group_direct_residual": direct_residual,
    "boundary": "This example proves nonvacuity of the other-channel theorem; no direct-deficit or Hall-failure claim.",
}


def build_m3_boundary(L=7):
    """One named long-C exception to the chosen other-channel cap schedule."""
    assert L >= 7 and L % 2 == 1
    FF = set()

    def edge(a, b):
        FF.add(pair(a, b))

    def cycle(c):
        for a, b in zip(c, c[1:] + c[:1]):
            edge(a, b)

    C0 = tuple(range(L))
    for a, b in combinations(C0, 2):
        edge(a, b)
    p = (L, L + 1)
    D = tuple(range(L + 2, L + 6))
    matching = (p, (D[0], D[1]), (D[2], D[3]))
    edge(*p)
    for a, b in zip(D, D[1:]):
        edge(a, b)
    for c in C0:
        for z in p + (D[0], D[-1]):
            edge(c, z)
    R = tuple(range(L + 6, L + 12))
    cycle(R)
    edge(0, R[0])
    odds = []
    for j in range(4):
        Q0 = tuple(range(L + 12 + 5 * j, L + 17 + 5 * j))
        cycle(Q0)
        odds.append(Q0)
        if j:
            edge(0, Q0[0])
    for pr in matching:
        for z in odds[0]:
            edge(z, pr[0])
    edge(odds[0][0], p[1])
    return FF, source((C0,) + tuple(odds), (R,), matching), C0, odds[0]


F, S3, C3, Q3 = build_m3_boundary()
ROW_CACHE.clear()
info3 = row_info(S3)
cc3 = next(ch for ch in info3["channels"] if set(ch["cycle"]) == set(C3))
jc3 = next(ch for ch in info3["channels"] if set(ch["cycle"]) == set(Q3))
coll3 = [t for t in info3["edges"] if collision(t)]
loss3 = Q(2, 5) * sum(info3["edges"][t] / info3["W"] for t in coll3)
capacity3 = 2 * jc3["W"]
assert info3["K"] == info3["W"] == Q(251, 246)
assert cc3["A"] == Q(41, 35)
assert cc3["D"] == len(coll3) == 28
assert jc3["D"] == 4 and jc3["W"] == Q(1, 6)
assert loss3 == Q(84, 251) > capacity3 == Q(1, 3)
assert loss3 - capacity3 == Q(1, 753)
result["m3_chosen_cap_schedule_boundary"] = {
    "scope": "One named L=7,m=3 graph; failure of the full-uniform-withdrawal other-channel cap schedule only",
    "vertices": 39, "old_source": S3, "F_edges": sorted(F),
    "channels": [clean_record(ch) for ch in info3["channels"]],
    "K": info3["K"], "W": info3["W"], "collision_count": len(coll3),
    "collision_roots": sorted({t[0] for t in coll3}),
    "complete_row_loss": loss3, "chosen_other_channel_capacity": capacity3,
    "chosen_cap_shortfall": loss3 - capacity3,
    "boundary": "No claim of necessary withdrawal, deficient whole-group direct residual, or unrestricted Hall failure.",
}


def encode(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


out = Path(__file__).with_name("CHANNEL_results.json")
out.write_text(json.dumps(result, default=encode, indent=2) + "\n")
print(json.dumps({"vertices": N_VERTEX, "K": info0["K"], "W": info0["W"],
                  "C_degree": cc["D"], "other_degree": jc["D"],
                  "collision_outputs": len(pool), "row_loss": loss,
                  "other_capacity": other_capacity, "outside_columns": len(outside_audit),
                  "largest_outside_final": max(row["final"] for row in outside_audit),
                  "whole_group_direct_residual": direct_residual,
                  "m3_schedule_loss": loss3, "m3_schedule_capacity": capacity3,
                  "m3_schedule_shortfall": loss3 - capacity3}, default=encode))
