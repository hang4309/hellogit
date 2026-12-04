#!/usr/bin/env python3
"""Independent R44 named N=56 audit; reads no repository scripts or data.

The graph, actual tours, inverse identities, original K, and complete W are
reconstructed here from their definitions.  Every usable inverse direction
of the repair column and twelve withdrawal controls is recorded once in a
compact CSV, using coordinates in the actual target to reconstruct its row.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

N = 56
Q = 7 * N - 4
OUT = Path(__file__).resolve().parent
ORD = frozenset(range(11, 11 + Q))
BRANCHES = ((5, 6), (7, 8), (9, 10))
SATELLITES = tuple(tuple(range(11 + Q + 5 * k, 11 + Q + 5 * (k + 1)))
                   for k in range(4))
H_NEW = F(2, 7)


def canon(cycle):
    c = tuple(cycle)
    j = c.index(min(c))
    return c[j:] + c[:j]


def reverse(cycle):
    return canon(tuple(reversed(cycle)))


def pair(a, b):
    return tuple(sorted((a, b)))


def matching(edges):
    return tuple(sorted(pair(*e) for e in edges))


ADJ = [set() for _ in range(Q + 31)]


def add_edge(a, b):
    assert a != b
    ADJ[a].add(b)
    ADJ[b].add(a)


for a, b in zip(range(4), range(1, 5)):
    add_edge(a, b)
for a, b in BRANCHES:
    add_edge(4, a)
    add_edge(a, b)
    add_edge(b, 0)
for a in ORD:
    for b in range(a):
        if b <= 10 or b in ORD:
            add_edge(a, b)
for sat in SATELLITES:
    for a, b in zip(sat, sat[1:] + sat[:1]):
        add_edge(a, b)
    add_edge(0, sat[0])


def adjacent(a, b):
    return b in ADJ[a]


def valid_cycle(c):
    return len(c) == len(set(c)) and all(
        adjacent(c[j], c[(j + 1) % len(c)]) for j in range(len(c)))


def target(root, edges, cycles):
    return (root, matching(edges), tuple(sorted(canon(c) for c in cycles)))


def validate_target(t):
    root, edges, cycles = t
    assert len(edges) == 3 and len(cycles) == 7
    assert all(len(c) == N and valid_cycle(c) for c in cycles)
    assert all(adjacent(*e) for e in edges)
    vertices = [root] + [v for e in edges for v in e]
    vertices += [v for c in cycles for v in c]
    vertices += [v for c in SATELLITES for v in c]
    assert sorted(vertices) == list(range(Q + 31))


def source(odd, edges, evens):
    return (canon(odd), matching(edges), tuple(sorted(canon(c) for c in evens)))


def source_id(s):
    # Four fixed satellite directions are included in the actual row identity.
    payload = (tuple(sorted((s[0],) + SATELLITES)), s[1], s[2])
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest()


def validate_source(s):
    odd, edges, evens = s
    assert len(odd) == N - 1 and valid_cycle(odd)
    assert len(edges) == 4 and all(adjacent(*e) for e in edges)
    vertices = list(odd) + [v for e in edges for v in e]
    vertices += [v for c in evens for v in c]
    vertices += [v for c in SATELLITES for v in c]
    assert sorted(vertices) == list(range(Q + 31))


def complete_row(s):
    """Original R21 K and FULL W, including all five old odd channels.

    Each root/pair/pattern has two actual output directions.  Different roots
    have different singleton targets; different borrowed pairs have different
    remaining matchings; different old channels have different retained odd
    supports.  Thus this count is of distinct actual edges, not formal copies.
    """
    odd, edges, evens = s
    phi_old = sum((F(len(c), 2 * (len(c) - 1)) for c in evens), F(0))
    endpoints = tuple(v for e in edges for v in e)
    kval, wval = F(0), F(0)
    channels = []
    for c in (odd,) + SATELLITES:
        length = len(c)
        r = sum(not adjacent(x, y) for x in c for y in endpoints)
        degree = 0
        for j in range(length):
            left, right = c[j - 1], c[(j + 1) % length]
            for a, b in edges:
                degree += 2 * (adjacent(left, a) and adjacent(right, b))
                degree += 2 * (adjacent(left, b) and adjacent(right, a))
        a_norm = phi_old + F(length + 1, 2 * length)
        beta = F(1, 1) / (4 * length * a_norm)
        k_channel = F(max(0, length * len(edges) - r), 1) / (length * a_norm)
        w_channel = degree * beta
        kval += k_channel
        wval += w_channel
        channels.append((length, r, degree, a_norm, k_channel, w_channel))
    assert wval >= kval
    assert all(c[1] == 39 and c[2] == 0 and c[4] == 0 and c[5] == 0
               for c in channels[1:])
    return {"K": kval, "W": wval, "r": channels[0][1],
            "D": channels[0][2], "channels": channels}


SUPPORTS = tuple((0, 1, 2, 3, 4) + b for b in BRANCHES)


def support_matching(c, root):
    j = c.index(root)
    path = c[j + 1:] + c[:j]
    return matching(zip(path[::2], path[1::2]))


def signatures(s):
    odd, edges, _ = s
    return [(k, v) for k, c in enumerate(SUPPORTS) for v in c
            if v in odd and set(support_matching(c, v)).issubset(edges)]


def forward(s, root, borrowed):
    odd, edges, evens = s
    j = odd.index(root)
    path = odd[j + 1:] + odd[:j]
    remain = tuple(e for e in edges if e != borrowed)
    out = set()
    for a, b in (borrowed, tuple(reversed(borrowed))):
        cyc = path + (a, b)
        if valid_cycle(cyc):
            out.add(target(root, remain, evens + (canon(cyc),)))
            out.add(target(root, remain, evens + (reverse(cyc),)))
    return out


# Actual names and tours: O = {11,...,398}, p = {11,12}.
# The three branch-pair gaps contain 16,17,17 ordinary vertices.
GAPS = (tuple(range(13, 29)), tuple(range(29, 46)), tuple(range(46, 63)))
MIXED = canon(BRANCHES[0] + GAPS[0] + BRANCHES[1] + GAPS[1]
              + BRANCHES[2] + GAPS[2])
ORDINARY_CYCLES = tuple(tuple(range(63 + N * k, 63 + N * (k + 1)))
                        for k in range(6))
REPAIR = target(2, ((0, 1), (3, 4), (11, 12)), (MIXED,) + ORDINARY_CYCLES)
validate_target(REPAIR)


SELECTED = []
CONTROLS = {}
for k, b in enumerate(BRANCHES):
    j = next(j for j in range(N) if pair(MIXED[j], MIXED[(j + 1) % N]) == b)
    rest = tuple(MIXED[(j + u) % N] for u in range(2, N))
    qcycle = canon((2,) + rest)
    for direction, c in enumerate((qcycle, reverse(qcycle))):
        s = source(c, REPAIR[1] + (b,), ORDINARY_CYCLES)
        validate_source(s)
        stats = complete_row(s)
        assert signatures(s) == [(k, 2)]
        assert stats["r"] == 24 and stats["D"] == 16 * N - 112
        assert stats["K"] == stats["W"] == F(8 * N - 56, 7 * N)
        idx = s[0].index(2)
        assert s[0][idx - 1] in ORD and s[0][(idx + 1) % len(s[0])] in ORD
        assert all(not adjacent(2, x) for x in b)
        pools = forward(s, 2, (11, 12))
        exits = forward(s, 2, b)
        assert len(pools) == len(exits) == 4 and REPAIR in exits
        assert not (pools & exits)
        for t in pools:
            validate_target(t)
            assert t[1] == support_matching(SUPPORTS[k], 2)
        SELECTED.append({"branch": k, "direction": direction, "source": s,
                         "id": source_id(s), "pools": pools, "exits": exits,
                         "stats": stats})
    for index, t in enumerate(sorted(pools)):
        CONTROLS[f"pool_{'BCD'[k]}_{index}"] = t

assert len({s["id"] for s in SELECTED}) == 6
assert len(CONTROLS) == len(set(CONTROLS.values())) == 12
for s in SELECTED:
    assert len(s["pools"]) == 4 and s["pools"].issubset(CONTROLS.values())


def fstr(x):
    return str(x)


CSV_PATH = OUT / "fresh_witness_inverse_ledger.csv"
SUMMARIES = {}
INCIDENT = {}
with CSV_PATH.open("w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(("column", "cycle_index", "block_start", "old_direction",
                     "source_sha256", "qualified", "r_Q", "D_Q", "K", "W", "current_weight"))
    for name, t in (("repair", REPAIR),) + tuple(CONTROLS.items()):
        z, edges, cycles = t
        phi = sum((F(len(c), 2 * (len(c) - 1)) for c in cycles), F(0))
        baseline, s0, sk, sw = F(0), F(0), F(0), F(0)
        structural = qualified = 0
        seen = set()
        histogram = Counter()
        per_cycle = []
        row_weights = {}
        for ri, cyc in enumerate(cycles):
            w = F(1, 1) / (4 * (len(cyc) - 1) * phi)
            usable = accepted = 0
            h_cycle = F(0)
            for j in range(len(cyc)):
                if not (adjacent(z, cyc[j - 1]) and adjacent(z, cyc[(j + 2) % len(cyc)])):
                    continue
                usable += 1
                b = pair(cyc[j], cyc[(j + 1) % len(cyc)])
                rest = tuple(cyc[(j + u) % len(cyc)] for u in range(2, len(cyc)))
                qc = canon((z,) + rest)
                for direction, actual in enumerate((qc, reverse(qc))):
                    s = source(actual, edges + (b,), cycles[:ri] + cycles[ri + 1:])
                    validate_source(s)
                    sid = source_id(s)
                    assert sid not in seen, "Actual old row counted twice in one column"
                    seen.add(sid)
                    stats = complete_row(s)
                    ok = stats["K"] >= 1
                    contribution = w / stats["W"] if ok else F(0)
                    if ok:
                        accepted += 1
                        baseline += contribution
                        h_cycle += contribution
                        sw += w * (1 - 1 / stats["W"])
                    row_weights[sid] = contribution
                    key = (stats["r"], stats["D"], str(stats["K"]), str(stats["W"]), ok)
                    histogram[key] += 1
                    writer.writerow((name, ri, j, direction, sid, int(ok), stats["r"],
                                     stats["D"], stats["K"], stats["W"], contribution))
            s0 += 2 * (len(cyc) - usable) * w
            sk += (2 * usable - accepted) * w
            structural += 2 * usable
            qualified += accepted
            per_cycle.append({"index": ri, "all_ordinary": all(v in ORD for v in cyc),
                              "usable_blocks": usable, "qualified_directions": accepted,
                              "H": str(h_cycle), "w": str(w)})
        assert baseline + s0 + sk + sw == 1
        assert s0 >= 0 and sk >= 0 and sw >= 0 and baseline <= 1
        delta = max(F(0), baseline + H_NEW - 1)
        lam = delta / baseline if baseline else F(0)
        assert 0 <= lam <= H_NEW
        SUMMARIES[name] = {"H": baseline, "S0": s0, "SK": sk, "SW": sw,
                           "delta": delta, "lambda": lam,
                           "raw_slots": sum(2 * len(c) for c in cycles),
                           "usable_slots": structural, "qualified_slots": qualified,
                           "per_cycle": per_cycle,
                           "histogram": [{"r": k[0], "D": k[1], "K": k[2], "W": k[3],
                                          "qualified": k[4], "directions": count}
                                         for k, count in sorted(histogram.items())]}
        INCIDENT[name] = row_weights


EXPECTED_REPAIR_H = F(84, 109) + F(3, 392) + F(1, 67) + F(7, 80)
EXPECTED_POOL_H = F(7, 9) + F(1, 200) + F(1, 99) + F(3, 28)
assert SUMMARIES["repair"]["H"] == EXPECTED_REPAIR_H
assert SUMMARIES["repair"]["S0"] == F(12, 7 * N)
assert SUMMARIES["repair"]["SK"] == 0
assert SUMMARIES["repair"]["raw_slots"] == 784
assert SUMMARIES["repair"]["usable_slots"] == SUMMARIES["repair"]["qualified_slots"] == 760
for name in CONTROLS:
    row = SUMMARIES[name]
    assert row["H"] == EXPECTED_POOL_H
    assert row["SK"] == 0
    assert row["usable_slots"] == row["qualified_slots"] == 768
    assert row["lambda"] > F(1, 21)
    assert row["H"] - row["delta"] + H_NEW == 1
    ordinary_h = sum((F(c["H"]) for c in row["per_cycle"] if c["all_ordinary"]), F(0))
    assert ordinary_h == F(3 * N, 4 * (N - 2)) == F(7, 9)


name_by_control = {v: k for k, v in CONTROLS.items()}
total_increment = F(0)
selected_report = []
for s in SELECTED:
    sid = s["id"]
    beta_over_w = INCIDENT["repair"][sid]
    assert beta_over_w == F(1, 16 * N - 112)
    loss = F(0)
    pool_names = sorted(name_by_control[t] for t in s["pools"])
    for name in pool_names:
        assert INCIDENT[name][sid] == beta_over_w
        loss += SUMMARIES[name]["lambda"] * INCIDENT[name][sid]
    increase = loss / len(s["exits"])
    assert increase > F(1, 21 * (16 * N - 112))
    assert increase * len(s["exits"]) == loss
    total_increment += increase
    selected_report.append({"branch": "BCD"[s["branch"]], "old_direction": s["direction"],
                            "source_sha256": sid, "actual_old_cycle": s["source"][0],
                            "matching": s["source"][1], "K": str(s["stats"]["K"]),
                            "W": str(s["stats"]["W"]), "r": s["stats"]["r"],
                            "D": s["stats"]["D"], "pool_columns": pool_names,
                            "loss": str(loss), "each_of_four_exit_increments": str(increase)})

assert total_increment > F(6, 21 * (16 * N - 112))
assert SUMMARIES["repair"]["H"] + total_increment < 1
assert F(7) * (1 - F(3 * N, 4 * (N - 2))) == F(14, 9) < 2


def jsonify(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: jsonify(v) for key, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonify(v) for v in value]
    return value


code_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
csv_hash = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
report = {
    "status": "PASS", "N": N, "q": Q, "vertices": Q + 31,
    "code_sha256": code_hash, "inverse_ledger_sha256": csv_hash,
    "graph": {"common_path": list(range(5)), "branches": BRANCHES,
              "ordinary_inclusive": [min(ORD), max(ORD)], "p_OO": [11, 12],
              "satellite_cycles": SATELLITES, "satellite_bridges": [(0, c[0]) for c in SATELLITES]},
    "repair_target": REPAIR, "control_targets": CONTROLS,
    "branch_gap_sizes": [len(g) for g in GAPS], "columns": SUMMARIES,
    "six_selected_actual_directions": selected_report,
    "total_common_increment": total_increment,
    "final_repair_load": SUMMARIES["repair"]["H"] + total_increment,
    "final_repair_slack": 1 - SUMMARIES["repair"]["H"] - total_increment,
    "direct_residual_group_upper_bound": F(14, 9),
    "total_recorded_usable_direction_slots": sum(s["usable_slots"] for s in SUMMARIES.values()),
    "scope": "One N=56 repair column and twelve actual withdrawal controls; no graph-order enumeration; not the main conjecture."
}
JSON_PATH = OUT / "fresh_witness_result.json"
JSON_PATH.write_text(json.dumps(jsonify(report), ensure_ascii=False, indent=2) + "\n")
print("PASS: original K and complete five-channel W for every actual usable inverse.")
print(f"N={N}; q={Q}; vertices={Q+31}; actual columns=13")
print(f"Repair H={SUMMARIES['repair']['H']}; S0={SUMMARIES['repair']['S0']}; "
      f"SK={SUMMARIES['repair']['SK']}; SW={SUMMARIES['repair']['SW']}")
first = SUMMARIES[next(iter(CONTROLS))]
print(f"Each of 12 pool controls: H={first['H']}; S0={first['S0']}; "
      f"SK={first['SK']}; SW={first['SW']}; delta={first['delta']}; lambda={first['lambda']}")
print(f"Total common increment={total_increment}; final repair slack={report['final_repair_slack']}")
print(f"Usable direction records={report['total_recorded_usable_direction_slots']}")
print(f"Code SHA256={code_hash}")
print(f"Ledger SHA256={csv_hash}")
print(f"Result SHA256={hashlib.sha256(JSON_PATH.read_bytes()).hexdigest()}")
