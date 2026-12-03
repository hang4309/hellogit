#!/usr/bin/env python3
"""Independent named-q28 actual-F check; no repository script imports.

Designed directly from ROUND21 / ROUND25 and the two hashed review texts.
All cycles are actual directed cycles modulo rotation, never reversal.
Only the named q=28 graph and three named columns are examined.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
EXPECTED = {
    "audit/narayanan01/round40/GLOBAL_PORT_REVIEW.md": "00ceb2c59893d71f3bf6e886768986a5060a9f6d9032b2d0ec6835dee0d5f60e",
    "audit/narayanan01/round40/CAPACITY_REVIEW.md": "cf39a17720116db96811a0e37397c6d2f604beebc785d3dc41fb8aa636bf7f6e",
    "research/NARAYANAN_01_ROUND21.md": "32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c",
    "research/NARAYANAN_01_ROUND25.md": "fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d",
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


for name, expected in EXPECTED.items():
    assert sha(REPO / name) == expected, ("input hash changed", name)

q = 28
U = tuple(range(7))
BLOCKS = tuple(tuple(range(7 + i*q, 7 + (i+1)*q)) for i in range(7))
MARKS = frozenset(b[0] for b in BLOCKS)
PORTS_BY_BLOCK = tuple(frozenset(b[1:8]) for b in BLOCKS)
PORTS = frozenset().union(*PORTS_BY_BLOCK)
SAT = tuple(tuple(range(7 + 7*q + 5*j, 7 + 7*q + 5*(j+1))) for j in range(4))
n = 7*q + 27
F = [set() for _ in range(n)]


def edge(a, b):
    assert a != b
    F[a].add(b)
    F[b].add(a)


def cyc_edges(c):
    return tuple(zip(c, c[1:] + c[:1]))


for a, b in cyc_edges(U):
    edge(a, b)
for i, block in enumerate(BLOCKS):
    for a, b in combinations(block, 2):
        edge(a, b)
    for a in block:
        for v in U if a != block[0] else (U[i],):
            edge(a, v)
for p in PORTS:
    for block in BLOCKS:
        for a in block:
            if p != a:
                edge(p, a)
for c in SAT:
    for a, b in cyc_edges(c):
        edge(a, b)
    edge(U[0], c[0])


def canon(c):
    c = tuple(c)
    k = c.index(min(c))
    return c[k:] + c[:k]


def reverse(c):
    return canon(tuple(reversed(c)))


def family(cs):
    return tuple(sorted(canon(c) for c in cs))


def matching(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


@dataclass(frozen=True)
class Source:
    odd: tuple
    even: tuple
    pairs: tuple


@dataclass(frozen=True)
class Target:
    root: int
    odd: tuple
    even: tuple
    pairs: tuple


def payload(obj):
    return obj.__dict__


def ident(obj):
    return hashlib.sha256(json.dumps(payload(obj), sort_keys=True).encode()).hexdigest()


def valid_cycle(c):
    return len(c) == len(set(c)) and all(b in F[a] for a, b in cyc_edges(c))


def validate(obj):
    vertices = [v for c in obj.odd + obj.even + obj.pairs for v in c]
    if isinstance(obj, Target):
        vertices.append(obj.root)
    assert sorted(vertices) == list(range(n)), "not an actual full cover"
    assert all(valid_cycle(c) for c in obj.odd + obj.even)
    assert all(b in F[a] for a, b in obj.pairs)


def phi(even):
    return sum((Q(len(c), 2*(len(c)-1)) for c in even), Q(0))


def outputs_at(s, odd_index, root, borrowed):
    c = s.odd[odd_index]
    k = c.index(root)
    path = c[k+1:] + c[:k]
    remain = tuple(p for p in s.pairs if p != borrowed)
    old_other = s.odd[:odd_index] + s.odd[odd_index+1:]
    out = set()
    for a, b in (borrowed, borrowed[::-1]):
        if a in F[path[-1]] and path[0] in F[b]:
            new = canon(path + (a, b))
            for directed in (new, reverse(new)):
                out.add(Target(root, old_other, family(s.even + (directed,)), remain))
    return out


@lru_cache(maxsize=None)
def complete(s):
    validate(s)
    assert len(s.odd) >= 5 and len(s.odd) % 2 == 1
    assert len(s.pairs) >= 1
    assert all(len(c) >= 3 and len(c) % 2 for c in s.odd)
    m = len(s.pairs)
    matched = tuple(v for p in s.pairs for v in p)
    K = W = Q(0)
    channels = []
    all_edges = set()
    for j, c in enumerate(s.odd):
        L = len(c)
        A = phi(s.even) + Q(L+1, 2*L)
        weight = 1 / (4*L*A)
        r = sum(v not in F[a] for a in c for v in matched)
        term = max(Q(0), Q(m) - Q(r, L)) / A
        edges = set()
        root_degrees = []
        raw_count = 0
        for root in c:
            at_root = set()
            for pair in s.pairs:
                found = outputs_at(s, j, root, pair)
                raw_count += len(found)
                at_root.update(found)
            root_degrees.append((root, len(at_root)))
            edges.update(at_root)
        # Count actual target identities, not operation histories.
        assert len(edges) == raw_count
        assert not edges.intersection(all_edges)
        all_edges.update(edges)
        K += term
        W += len(edges) * weight
        channels.append({"cycle": c, "r": r, "degree": len(edges),
                         "A": A, "weight": weight, "K_term": term,
                         "W_term": len(edges)*weight, "root_degrees": root_degrees})
    assert W >= K
    return {"K": K, "W": W, "degree": len(all_edges), "channels": channels}


def induced_cycle(support):
    support = frozenset(support)
    if len(support) < 5 or len(support) % 2 == 0:
        return False
    if any(len(F[v].intersection(support)) != 2 for v in support):
        return False
    seen, pending = set(), [min(support)]
    while pending:
        v = pending.pop()
        if v not in seen:
            seen.add(v)
            pending.extend(F[v].intersection(support).difference(seen))
    return seen == support


def is_r25(t):
    recovered = frozenset((t.root,) + tuple(v for p in t.pairs for v in p))
    if len(t.odd) + 1 < 5 or (len(t.odd)+1) % 2 == 0:
        return False
    if not induced_cycle(recovered) or not all(induced_cycle(c) for c in t.odd):
        return False
    if tuple(sorted(recovered)) != min(tuple(sorted(c)) for c in t.odd + (tuple(recovered),)):
        return False
    # Verify the actual alternating matching of the induced path after deletion.
    remaining = set(recovered) - {t.root}
    ends = [v for v in remaining if len(F[v].intersection(remaining)) == 1]
    if len(ends) != 2:
        return False
    path, previous, current = [], None, min(ends)
    while current is not None:
        path.append(current)
        nxt = F[current].intersection(remaining) - {previous}
        previous, current = current, (next(iter(nxt)) if nxt else None)
    return matching(tuple(zip(path[::2], path[1::2]))) == t.pairs


def is_selected_pool(t):
    return (is_r25(t)
            and frozenset((t.root,) + tuple(v for p in t.pairs for v in p)) == frozenset(U)
            and len(t.even) == 7
            and {frozenset(c) for c in t.even} == {frozenset(b) for b in BLOCKS})


def selected_outputs(s):
    out = set()
    for j, c in enumerate(s.odd):
        for root in set(c).intersection(U):
            for pair in s.pairs:
                out.update(t for t in outputs_at(s, j, root, pair) if is_selected_pool(t))
    return out


def repair(s):
    candidates = [(j, c) for j, c in enumerate(s.odd) if len(set(c).intersection(U)) == 1
                  and any(set(c).difference(U).issubset(b) for b in map(set, BLOCKS))]
    assert len(candidates) == 1
    j, c = candidates[0]
    v = next(iter(set(c).intersection(U)))
    i = next(i for i, b in enumerate(BLOCKS) if set(c).difference(U).issubset(b))
    good = [z for z in PORTS_BY_BLOCK[i].intersection(c)
            if c[(c.index(z)-1) % len(c)] not in MARKS.union(U)
            and c[(c.index(z)+1) % len(c)] not in MARKS.union(U)]
    assert good
    z = min(good)
    a = min(p for p in s.pairs if set(p).issubset(U))
    out = outputs_at(s, j, z, a)
    assert len(out) == 4 and all(not is_r25(t) for t in out)
    assert all(len(F[t.root].intersection(v for p in t.pairs for v in p)) == 6 for t in out)
    return out


def inverse_slots(t):
    validate(t)
    records = []
    distinct = set()
    for j, R in enumerate(t.even):
        other = t.even[:j] + t.even[j+1:]
        for k in range(len(R)):
            borrowed = tuple(sorted((R[k], R[(k+1) % len(R)])))
            path = tuple(R[(k+d) % len(R)] for d in range(2, len(R)))
            if path[0] not in F[t.root] or path[-1] not in F[t.root]:
                continue
            cold = canon((t.root,) + path)
            for orientation, c in enumerate(sorted((cold, reverse(cold)))):
                s = Source(family(t.odd + (c,)), other, matching(t.pairs + (borrowed,)))
                assert s not in distinct, "inverse identities were counted twice"
                distinct.add(s)
                consumed = s.odd.index(c)
                assert t in outputs_at(s, consumed, t.root, borrowed)
                data = complete(s)
                qualified = data["K"] >= 1
                w = 1/(4*(len(R)-1)*phi(t.even))
                flow = w/data["W"] if qualified else Q(0)
                rec = {"channel": j, "R": R, "borrowed": borrowed,
                       "orientation": orientation, "source_id": ident(s),
                       "source": payload(s), "K": data["K"], "W": data["W"],
                       "channels": data["channels"], "qualified": qualified,
                       "w": w, "flow": flow, "deficit": w-flow}
                records.append((rec, s))
    return records


def make_bad(pair):
    c = canon((0,) + tuple(v for v in BLOCKS[0] if v not in pair))
    s = Source(family((c,) + SAT), family(BLOCKS[1:]),
               matching(((1,2),(3,4),(5,6),pair)))
    data = complete(s)
    assert data["K"] == data["W"] == 1
    active = next(ch for ch in data["channels"] if 0 in ch["cycle"])
    assert active["r"] == 10 and active["degree"] == 392
    same = set()
    j = s.odd.index(c)
    for p in s.pairs:
        same.update(outputs_at(s, j, 0, p))
    pools = selected_outputs(s)
    assert len(same) == len(pools) == 4 and same == pools
    return s, pools, repair(s), data


def channel_summary(slots, t):
    out = []
    for j, R in enumerate(t.even):
        rs = [rec for rec, _ in slots if rec["channel"] == j]
        out.append({"channel": j, "cycle": R, "root_word": [int(v in F[t.root]) for v in R],
                    "structural_slots": len(rs), "qualified_slots": sum(r["qualified"] for r in rs),
                    "baseline": sum((r["flow"] for r in rs), Q(0)),
                    "budget": Q(2*len(R), 4*(len(R)-1))/phi(t.even),
                    "K_range": [min(r["K"] for r in rs), max(r["K"] for r in rs)],
                    "W_range": [min(r["W"] for r in rs), max(r["W"] for r in rs)]})
    return out


bad, pool_columns, occupied_columns, bad_data = make_bad((8,9))
pool = min(pool_columns, key=lambda t: json.dumps(payload(t), sort_keys=True))
pool_slots = inverse_slots(pool)
assert len(pool_slots) == 368 and all(r["qualified"] for r, _ in pool_slots)
H = sum((r["flow"] for r, _ in pool_slots), Q(0))
A = Q(4,16*q-32) + Q(2*(q-4),16*q-56) + Q(4,16*q-48)
B = Q(4,16*q-36) + Q(2*(q-6),16*q-52) + Q(4,16*q-44)
C = Q(4,16*q-36) + Q(2*(q-6),16*q-52) + Q(4,16*q-46)
assert H == A+2*B+4*C == Q(246836864497,266393782200)
h, w = Q(2,7), Q(1,14*q)
lam = (H+h-1)/H
assert Q(7,8) < H <= 1 and 0 < lam <= h
assert 7*(1-H) < 2 and H*(1-lam)+h == 1
assert 4*lam*w/bad_data["W"] == sum(lam*w/bad_data["W"] for _ in occupied_columns)


def audit_replacement(t, occupied):
    slots = inverse_slots(t)
    assert len(slots) == 392
    summary = channel_summary(slots, t)
    assert all(all(row["root_word"]) for row in summary)
    mixed = [j for j, R in enumerate(t.even) if set(R).intersection(U)]
    assert len(mixed) == 1
    mixed = mixed[0]
    assert sum(a in U and b in U for a,b in cyc_edges(t.even[mixed])) == 1
    marked = []
    for rec, s in slots:
        pools = selected_outputs(s)
        if pools:
            assert len(pools) == 4 and rec["qualified"]
            assert rec["channel"] == mixed
            if t in repair(s):
                increment = lam*rec["w"]/rec["W"]
                assert increment <= h*w
                marked.append((rec, s, increment))
    assert len(marked) == 2
    assert marked[0][1].pairs == marked[1][1].pairs
    assert {reverse(c) for c in marked[0][1].odd} == set(marked[1][1].odd) or (
        sum(c not in marked[1][1].odd for c in marked[0][1].odd) == 1)
    pure_channels = [j for j in range(7) if j != mixed]
    for j in pure_channels:
        rows = [r for r,s in slots if r["channel"] == j]
        assert len(rows) == 56
        if occupied:
            assert all(r["qualified"] and r["flow"] > 0 and r["K"] >= Q(52,49) for r in rows)
            assert all(r["deficit"] >= Q(3,52)*w for r in rows)
        else:
            assert all(not r["qualified"] and r["flow"] == 0 for r in rows)
    if occupied:
        assert all(ch["baseline"] > 0 for ch in summary), "not seven occupied actual channels"
    J = min(pure_channels, key=lambda j: tuple(sorted(t.even[j])))
    pair_choices = sorted({r["borrowed"] for r,s in slots if r["channel"] == J})[:5]
    donors = [r for r,s in slots if r["channel"] == J and r["borrowed"] in pair_choices]
    assert len(donors) == len({r["source_id"] for r in donors}) == 10
    assignments = []
    marked.sort(key=lambda x: json.dumps(payload(x[1]), sort_keys=True))
    for index, (rec,s,increment) in enumerate(marked):
        own = [r for r in donors if r["orientation"] == index]
        assert len(own) == 5
        reserve = sum((r["deficit"] for r in own), Q(0))
        assert reserve >= h*w >= increment
        assignments.append({"marked_source_id": rec["source_id"], "increment": increment,
                            "donor_source_ids": [r["source_id"] for r in own], "reserve": reserve,
                            "excess_after_increment": reserve-increment})
    baseline = sum((r["flow"] for r,s in slots), Q(0))
    increase = sum((x[2] for x in marked), Q(0))
    assigned_deficits = sum((r["deficit"] for r in donors), Q(0))
    assert baseline + increase <= baseline + assigned_deficits <= 1
    assert not is_r25(t)
    return {"target": payload(t), "target_id": ident(t), "channels": summary,
            "structural_slots": len(slots), "qualified_slots": sum(r["qualified"] for r,s in slots),
            "baseline": baseline, "increase": increase, "final_load": baseline+increase,
            "assigned_deficits": assigned_deficits, "donors": donors,
            "assignments": assignments, "all_actual_slots": [r for r,s in slots]}


occupied_target = min(occupied_columns, key=lambda t: json.dumps(payload(t), sort_keys=True))
occupied_result = audit_replacement(occupied_target, True)
nonport_bad, nonport_pools, nonport_exits, nonport_data = make_bad((8,15))
nonport_target = min(nonport_exits, key=lambda t: json.dumps(payload(t), sort_keys=True))
nonport_result = audit_replacement(nonport_target, False)

# Structural checks independent of row formulas, on this same named graph.
assert all(all(b in F[a] for a,b in combinations(sorted(F[y]),2)) for y in MARKS)
core = set(U).union(*map(set,BLOCKS))
assert all(core.difference({p}).issubset(F[p]) for p in PORTS)
assert induced_cycle(U) and all(induced_cycle(c) for c in SAT)
assert tuple(U) < min(tuple(sorted(c)) for c in SAT)
assert 5*Q(3,52) - h == Q(1,364)

result = {
    "status": "PASS", "scope": "one named q28 graph, one complete pure pool, one occupied and one nonport replacement column",
    "q": q, "n": n, "F_edges": sum(map(len,F))//2,
    "reviewed_inputs": EXPECTED, "script_sha256": sha(__file__),
    "bad_source": {"source": payload(bad), "source_id": ident(bad), "complete": bad_data,
                   "pool_output_count": len(pool_columns), "same_root_outside_count": 0,
                   "repair_output_count": len(occupied_columns), "whole_row_withdrawal": 4*lam*w,
                   "whole_row_restoration": 4*lam*w},
    "pool": {"target": payload(pool), "slots": len(pool_slots), "H": H,
             "group_residual": 7*(1-H), "h": h, "lambda": lam,
             "all_actual_slots": [r for r,s in pool_slots]},
    "occupied": occupied_result,
    "nonport": nonport_result,
    "input_hashes_after": {name: sha(REPO/name) for name in EXPECTED},
    "enumeration_limit": "No graph-order sweep, no tour-family sweep; complete inverse rows only for three named actual columns."
}
assert result["input_hashes_after"] == EXPECTED


def serial(obj):
    if isinstance(obj,Q):
        return str(obj)
    raise TypeError(type(obj).__name__)


(HERE / "FRESH_GLOBAL_results.json").write_text(json.dumps(result, default=serial, indent=2)+"\n")
observed = {k: result[k] for k in ("status","scope","q","n","F_edges","script_sha256")}
observed["bad_source"] = {"K": bad_data["K"], "W": bad_data["W"], "degree": bad_data["degree"],
                          "same_root_outside": 0, "whole_row_loss": 4*lam*w}
observed["pool"] = {k:v for k,v in result["pool"].items() if k not in ("target","all_actual_slots")}
for name in ("occupied","nonport"):
    rr = result[name]
    observed[name] = {k:rr[k] for k in ("target_id","structural_slots","qualified_slots","baseline","increase","final_load","assigned_deficits","channels","assignments")}
print(json.dumps(observed, default=serial, indent=2))
