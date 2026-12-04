#!/usr/bin/env python3
"""Independent literal R21/R25 audit of the named R51 N=60 witness.

Written from the R21, R25, R27 and R36 definitions, not adapted from prior
control programs. No main-proof files are imported. All rational arithmetic
is exact. Full physical inverse-slot and complete-source ledgers are saved.
"""

from __future__ import annotations

import gzip
import hashlib
import json
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path


OUT = Path(__file__).resolve().parent
N = 60
X = 11


def edge(a, b):
    return tuple(sorted((a, b)))


def cycle(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def reverse(c):
    return cycle(tuple(reversed(c)))


def family(cs):
    return tuple(sorted(cycle(c) for c in cs))


def matching(es):
    return tuple(sorted(edge(*e) for e in es))


def rational(a):
    return str(a)


def object_hash(a):
    return hashlib.sha256(json.dumps(a, separators=(",", ":")).encode()).hexdigest()


def dump(name, data):
    (OUT / name).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


q = 5 * N - 7
core = tuple(range(12))
ordinary = tuple(range(12, 12 + q))
satellites = tuple(tuple(range(12 + q + 5 * j, 17 + q + 5 * j)) for j in range(4))
vertices = set(range(q + 32))
F = set()


def add(a, b):
    assert a != b
    F.add(edge(a, b))


core_edges = [(0, 1), (1, 2), (2, 3), (3, 4),
              (4, 5), (5, 6), (6, 0), (4, 7), (7, 8), (8, 0),
              (4, 9), (9, 10), (10, 0), (5, 8), (7, 9),
              (6, 10), (5, 7), (6, 8)]
assert len(core_edges) == 18 and edge(0, 4) not in map(lambda z: edge(*z), core_edges)
for a, b in core_edges + [(X, 0), (X, 5), (X, 10)]:
    add(a, b)
for i, a in enumerate(ordinary):
    for b in core + ordinary[i + 1:]:
        add(a, b)
for C in satellites:
    for a, b in zip(C, C[1:] + C[:1]):
        add(a, b)
    add(0, C[0])


def adj(a, b):
    return edge(a, b) in F


def is_cycle(C):
    return len(set(C)) == len(C) and all(adj(a, b) for a, b in zip(C, C[1:] + C[:1]))


def induced_cycle(C):
    U = set(C)
    return is_cycle(C) and all(sum(adj(a, b) for b in U if a != b) == 2 for a in U)


def source(odds, evens, M):
    return family(odds), family(evens), matching(M)


def target(root, odds, evens, M):
    return root, family(odds), family(evens), matching(M)


def cover_check(odds, evens, M, root=None):
    flat = [v for C in odds + evens for v in C] + [v for e in M for v in e]
    if root is not None:
        flat.append(root)
    assert len(flat) == len(set(flat)) and set(flat) == vertices
    assert all(is_cycle(C) and len(C) >= 3 and len(C) % 2 for C in odds)
    assert all(is_cycle(C) and len(C) >= 4 and len(C) % 2 == 0 for C in evens)
    assert all(adj(*e) for e in M)


def phi(E):
    return sum((Q(len(C), 2 * (len(C) - 1)) for C in E), Q(0))


metrics_cache = {}
source_records = {}


def row_metrics(s):
    if s in metrics_cache:
        return metrics_cache[s]
    odds, evens, M = s
    cover_check(odds, evens, M)
    assert len(odds) == 5 and len(M) == 3
    p = phi(evens)
    channels = []
    K = W = Q(0)
    for C in odds:
        L = len(C)
        r = sum(not adj(v, a) for v in C for e in M for a in e)
        A = p + Q(L + 1, 2 * L)
        beta = 1 / (4 * L * A)
        legal_patterns = double_absent = 0
        for j, v in enumerate(C):
            left, right = C[j - 1], C[(j + 1) % L]
            for a, b in M:
                for u, w in ((a, b), (b, a)):
                    p1, p2 = adj(left, u), adj(right, w)
                    legal_patterns += p1 and p2
                    double_absent += not p1 and not p2
        D = 2 * legal_patterns
        assert D == 4 * (len(M) * L - r) + 2 * double_absent
        ki = max(Q(0), len(M) - Q(r, L)) / A
        wi = D * beta
        assert wi >= ki
        K += ki
        W += wi
        channels.append({"cycle": C, "L": L, "r": r, "actual_degree": D,
                         "double_absent_patterns": double_absent,
                         "beta": rational(beta), "K": rational(ki), "W": rational(wi)})
    assert W >= K
    m = {"K": K, "W": W, "channels": channels,
         "degree": sum(c["actual_degree"] for c in channels)}
    metrics_cache[s] = m
    source_records[object_hash(s)] = {"source": s, "K": rational(K), "W": rational(W),
                                      "degree": m["degree"], "channels": channels}
    return m


def outputs(s, C, root, pair):
    odds, evens, M = s
    assert C in odds and root in C and pair in M
    j = C.index(root)
    path = C[j + 1:] + C[:j]
    left, right = path[-1], path[0]
    found = set()
    for a, b in (pair, pair[::-1]):
        if adj(left, a) and adj(b, right):
            R = cycle(path + (a, b))
            for oriented in (R, reverse(R)):
                t = target(root, tuple(D for D in odds if D != C), evens + (oriented,),
                           tuple(e for e in M if e != pair))
                cover_check(t[1], t[2], t[3], t[0])
                assert t not in found
                found.add(t)
    return found


def r25_support(t):
    root, odds, evens, M = t
    if len(M) < 2 or not all(len(C) >= 5 and induced_cycle(C) for C in odds):
        return None
    U = {root} | {v for e in M for v in e}
    if not all(sum(adj(a, b) for b in U if b != a) == 2 for a in U):
        return None
    visited = {root}
    todo = [root]
    while todo:
        a = todo.pop()
        for b in U - visited:
            if adj(a, b):
                visited.add(b)
                todo.append(b)
    if visited != U:
        return None
    V = U - {root}
    ends = [a for a in V if sum(adj(a, b) for b in V if b != a) == 1]
    if len(ends) != 2 or not all(adj(root, a) for a in ends):
        return None
    path = [min(ends)]
    while len(path) < len(V):
        nxt = [b for b in V - set(path) if adj(path[-1], b)]
        if len(nxt) != 1:
            return None
        path.append(nxt[0])
    if matching(zip(path[::2], path[1::2])) != M:
        return None
    U = tuple(sorted(U))
    if U != min([U] + [tuple(sorted(C)) for C in odds]):
        return None
    return U


pure = tuple(cycle(ordinary[j * N:(j + 1) * N]) for j in range(4))
z = ordinary[4 * N:]
main = cycle((10, X, z[0], z[1], 1, z[2], z[3], 2, z[4], z[5], 3,
              z[6], z[7], 4) + z[8:])
M = matching(((0, 8), (7, 9), (5, 6)))
s = source((main,) + satellites, pure, M)
srev = source((reverse(main),) + satellites, pure, M)
cover_check(*s)
assert len(main) == N - 1 and q % 2 == 1
sm = row_metrics(s)
assert row_metrics(srev)["K"] == sm["K"] and row_metrics(srev)["W"] == sm["W"]
mc = next(c for c in sm["channels"] if len(c["cycle"]) == N - 1)
assert mc["r"] == 27 and sm["degree"] == 12 * N - 120
assert sm["K"] == sm["W"] == Q(6 * N - 60, 5 * N)
assert all(c["actual_degree"] == 0 and Q(c["K"]) == 0 for c in sm["channels"] if c is not mc)
beta = Q(mc["beta"])
old_weight = beta / sm["W"]

PT = outputs(s, main, 10, edge(5, 6))
PV = outputs(s, main, 10, edge(0, 8))
A = outputs(s, main, X, edge(7, 9))
blocked = outputs(s, main, 10, edge(7, 9))
assert len(PT) == len(PV) == len(A) == 2 and not blocked
assert not (PT & PV or PT & A or PV & A)
for C in (main, reverse(main)):
    ss = s if C == main else srev
    assert outputs(ss, C, 10, edge(5, 6)) == PT
    assert outputs(ss, C, 10, edge(0, 8)) == PV
    assert outputs(ss, C, X, edge(7, 9)) == A
assert all(r25_support(t) == (0, 7, 8, 9, 10) for t in PT)
assert all(r25_support(t) == (5, 6, 7, 9, 10) for t in PV)
assert all(r25_support(t) is None for t in A)

# Inspect every legal output of the selected complete old row. There are no
# omitted R25 collisions on another release or another old odd channel.
selected_outputs = set()
selected_collisions = set()
for C in s[0]:
    for root in C:
        for pair in M:
            O = outputs(s, C, root, pair)
            assert not (O & selected_outputs)
            selected_outputs |= O
            selected_collisions |= {t for t in O if r25_support(t) is not None}
assert len(selected_outputs) == sm["degree"]
assert selected_collisions == PT | PV

named_targets = []
for kind, ts, h in (("T10", PT, Q(1)), ("V10", PV, Q(1, 2)), ("exit_x", A, Q(0))):
    for j, t in enumerate(sorted(ts)):
        named_targets.append((f"{kind}_{j}", t, h))

slots = []
columns = []
fullH = {}

for name, t, h in named_targets:
    root, odds, evens, retainedM = t
    H = S0 = SK = SW = Q(0)
    seen_inverse_rows = set()
    circles = []
    for R in evens:
        n = len(R)
        w = 1 / (4 * (n - 1) * phi(evens))
        hR = s0R = skR = swR = Q(0)
        usable = qualified = selected = 0
        invalid_starts = []
        for j in range(n):
            pair = edge(R[j], R[(j + 1) % n])
            path = tuple(R[(j + k) % n] for k in range(2, n))
            legal = adj(root, path[0]) and adj(root, path[-1])
            if legal:
                usable += 1
            else:
                invalid_starts.append(j)
            C = cycle((root,) + path)
            for direction, CC in enumerate((C, reverse(C))):
                rec = {"target": name, "circle": R, "block_start": j, "block": pair,
                       "old_direction": direction, "literal_legal": bool(legal), "w": rational(w)}
                if not legal:
                    s0R += w
                else:
                    inv = source(odds + (CC,), tuple(E for E in evens if E != R), retainedM + (pair,))
                    sid = object_hash(inv)
                    assert sid not in seen_inverse_rows
                    seen_inverse_rows.add(sid)
                    mm = row_metrics(inv)
                    channel = next(c for c in mm["channels"] if c["cycle"] == CC)
                    assert Q(channel["beta"]) == w
                    admitted = mm["K"] >= 1
                    is_selected = inv in (s, srev)
                    rec.update({"source_id": sid, "K": rational(mm["K"]), "W": rational(mm["W"]),
                                "qualified": admitted, "selected_original_row": is_selected})
                    if admitted:
                        qualified += 1
                        selected += is_selected
                        f = w / mm["W"]
                        hR += f
                        swR += w - f
                        rec["old_weight"] = rational(f)
                    else:
                        skR += w
                slots.append(rec)
        assert hR + s0R + skR + swR == 2 * n * w
        if set(R).issubset(set(ordinary)):
            assert qualified == 2 * N
            assert hR == Q(2 * N, 12 * N - 20)
        circles.append({"circle": R, "length": n, "w": rational(w), "usable_blocks": usable,
                        "qualified_directions": qualified, "selected_directions": selected,
                        "invalid_block_starts": invalid_starts,
                        "H": rational(hR), "S0": rational(s0R), "SK": rational(skR), "SW": rational(swR)})
        H += hR
        S0 += s0R
        SK += skR
        SW += swR
    assert H + S0 + SK + SW == 1
    assert H >= Q(4 * N, 6 * N - 10)
    fullH[t] = H
    rho = max(Q(0), H + h - 1) / H if H else Q(0)
    assert Q(0) <= rho <= h
    if h:
        assert rho > 0
    columns.append({"name": name, "target": t, "h": rational(h), "H": rational(H),
                    "rho": rational(rho), "S0": rational(S0), "SK": rational(SK),
                    "SW": rational(SW), "circles": circles})

rhoT = {t: Q(1) for t in PT}
rhoV = {t: max(Q(0), fullH[t] - Q(1, 2)) / fullH[t] for t in PV}
ellT = old_weight * sum(rhoT.values())
ellV = old_weight * sum(rhoV.values())
ell = ellT + ellV
assert ellT > 0 and ellV > 0
assert Q(5 * (N + 1), 2 * N) * old_weight <= ell <= 3 * old_weight
assert 1 - ell + 2 * ell / 2 == 1
for col in columns:
    t = (col["target"][0], col["target"][1], col["target"][2], col["target"][3])
    if col["name"].startswith("exit"):
        # The two actual selected old directions each restore ell/2 here.
        delta = ell
        R = next(R for R in t[2] if 7 in R)
        assert 9 in R
        assert any(edge(R[j], R[(j + 1) % len(R)]) == edge(7, 9) for j in range(len(R)))
        j7 = R.index(7)
        witness_starts = {(j7 + 1) % len(R), (j7 - 2) % len(R)}
        assert len(witness_starts) == 2 and not adj(X, 7)
        circle_record = next(C for C in col["circles"] if C["circle"] == R)
        assert witness_starts <= set(circle_record["invalid_block_starts"])
        assert sum(C["selected_directions"] for C in col["circles"]) == 2
        w = Q(circle_record["w"])
        assert delta <= 3 * w < 4 * w <= Q(col["S0"])
        assert fullH[t] + delta <= 1
        col.update({"selected_increment": rational(delta), "final_H_selected_only": rational(fullH[t] + delta),
                    "missing_7_starts": sorted(witness_starts), "missing_7_direction_slots": 4,
                    "unused_full_slack": rational(1 - fullH[t] - delta)})

summary = {
    "scope": "Named N=60 local reroot control only; no whole modified-graph repair theorem.",
    "N": N, "q": q, "n": len(vertices), "x": X,
    "old_core_edges": sorted(edge(*e) for e in core_edges), "new_x_core_neighbors": [0, 5, 10],
    "source_id": object_hash(s), "reverse_source_id": object_hash(srev),
    "main_Q": main, "matching": M, "r_Q": mc["r"], "degree": sm["degree"],
    "K": rational(sm["K"]), "W": rational(sm["W"]), "beta": rational(beta),
    "normalized_selected_edge": rational(old_weight),
    "actual_T10_pool_edges": len(PT), "actual_V10_pool_edges": len(PV),
    "root10_borrow79_edges": len(blocked), "actual_reroot_x_borrow79_edges": len(A),
    "all_actual_selected_row_outputs": len(selected_outputs),
    "all_actual_selected_row_R25_outputs": len(selected_collisions),
    "ell_T10": rational(ellT), "ell_V10": rational(ellV), "one_row_loss": rational(ell),
    "one_row_increment_per_exit": rational(ell / 2), "two_row_increment_per_exit": rational(ell),
    "all_inverse_slots": len(slots),
    "literal_inverse_slots": sum(r["literal_legal"] for r in slots),
    "qualified_inverse_slots": sum(r.get("qualified", False) for r in slots),
    "distinct_complete_inverse_sources": len(source_records),
    "qualified_distinct_sources": sum(Q(r["K"]) >= 1 for r in source_records.values()),
    "columns": [{k: v for k, v in c.items() if k not in ("target", "circles")} for c in columns],
    "source_metric_distribution": dict(Counter(
        f'K={r["K"]};W={r["W"]};D={r["degree"]}' for r in source_records.values())),
}
dump("summary.json", summary)
dump("columns.json", columns)
for name, data in (("inverse_slots.json.gz", slots), ("complete_sources.json.gz", source_records)):
    payload = (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()
    (OUT / name).write_bytes(gzip.compress(payload, mtime=0))
print(json.dumps(summary, indent=2, sort_keys=True))
