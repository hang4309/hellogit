#!/usr/bin/env python3
"""Exact single-input N=52 R50 witness control; no graph/order sweep or max flow.

Every pool and repair column is literal, with complete R21 inverses, original
K admission and complete W. Cycle rotation is identified; reversal is distinct.
Only Python's standard library is used. The analytical unbounded argument is
in witness.md; this program is finite corroboration, never an extrapolation.
"""
from __future__ import annotations

import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
OUT = BASE / "control_N52"
N = 52


def enc(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, (tuple, list)):
        return [enc(y) for y in x]
    if isinstance(x, dict):
        return {str(k): enc(v) for k, v in x.items()}
    return x


def digest(x):
    return hashlib.sha256(json.dumps(enc(x), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def cycle(xs):
    xs = tuple(xs)
    j = xs.index(min(xs))
    return xs[j:] + xs[:j]


def rev(xs):
    return cycle(tuple(reversed(xs)))


def pair(a, b):
    return tuple(sorted((a, b)))


def matching(es):
    return tuple(sorted(pair(*e) for e in es))


def main():
    assert not OUT.exists(), "Never overwrite a prior execution; preserve its receipt."
    OUT.mkdir()
    start = datetime.now(timezone.utc).isoformat()
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    q = 5 * N - 6
    ordinary = list(range(11, 11 + q))
    pure = [cycle(ordinary[i*N:(i+1)*N]) for i in range(4)]
    z = ordinary[4*N:]
    assert len(z) == N - 6
    Q = cycle([10, z[0], z[1], 1, z[2], z[3], 2, z[4], z[5],
               3, z[6], z[7], 4] + z[8:])
    M = matching([(0, 8), (7, 9), (5, 6)])
    sats = [cycle(range(11+q+5*i, 11+q+5*i+5)) for i in range(4)]
    verts = set(range(11 + q + 20))
    core_edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
                  (4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
                  (5,8),(7,9),(6,10),(5,7),(6,8)]
    adj = {v: set() for v in verts}

    def add(a, b):
        assert a != b
        adj[a].add(b)
        adj[b].add(a)

    for e in core_edges:
        add(*e)
    for i, a in enumerate(ordinary):
        for b in ordinary[i+1:]:
            add(a, b)
        for b in range(11):
            add(a, b)
    for S in sats:
        for i, a in enumerate(S):
            add(a, S[(i+1) % len(S)])
        add(0, S[0])

    def is_cycle(C):
        return len(set(C)) == len(C) and all(C[(j+1)%len(C)] in adj[x] for j, x in enumerate(C))

    def is_full(parts):
        flat = [x for p in parts for x in p]
        return set(flat) == verts and len(flat) == len(verts)

    def phi(E):
        return sum((F(len(C), 2*(len(C)-1)) for C in E), F(0))

    def source_key(Qs, E, mat):
        return (tuple(sorted(cycle(C) for C in Qs)), tuple(sorted(cycle(C) for C in E)), matching(mat))

    def target_key(v, E, mat):
        return (v, tuple(sorted(cycle(C) for C in E)), matching(mat), tuple(sats))

    def source_info(key):
        if key in row_cache:
            return row_cache[key]
        Qs, E, mat = key
        assert len(mat) == 3 and len(Qs) == 5
        assert is_full(list(Qs)+list(E)+list(mat))
        assert all(is_cycle(C) for C in Qs+E)
        endpts = [x for e in mat for x in e]
        channels, K, W = [], F(0), F(0)
        for C in Qs:
            L = len(C)
            missing = [(x, sum(a not in adj[x] for a in endpts)) for x in C]
            r = sum(v for _, v in missing)
            A = phi(E) + F(L+1, 2*L)
            beta = 1 / (4*L*A)
            # Retain both literal attachment booleans at EVERY release/pair.
            releases = []
            D = 0
            for j, root in enumerate(C):
                left, right = C[(j-1)%L], C[(j+1)%L]
                patterns = []
                for a, b in mat:
                    legal = [a in adj[left] and b in adj[right],
                             b in adj[left] and a in adj[right]]
                    patterns.append({"pair": (a,b), "legal_patterns": legal})
                    D += 2 * sum(legal)
                releases.append({"root": root, "neighbors": (left,right), "patterns": patterns})
            kval = max(F(0), F(3)-F(r,L)) / A
            wval = beta*D
            K += kval
            W += wval
            channels.append({"cycle": C, "L": L, "missing_by_vertex": missing,
                             "r": r, "A": A, "beta": beta, "D": D,
                             "K_term": kval, "W_term": wval, "releases": releases})
        assert W >= K
        sid = digest(key)
        ans = {"id": sid, "key": key, "K": K, "W": W, "qualified": K >= 1,
               "channels": channels}
        row_cache[key] = ans
        return ans

    def outputs(borrow):
        j = Q.index(10)
        path = Q[j+1:] + Q[:j]
        out = []
        for p in (tuple(borrow), tuple(reversed(borrow))):
            R = cycle(path + p)
            assert is_cycle(R)
            for C in (R, rev(R)):
                t = target_key(10, pure+[C], [e for e in M if e != pair(*borrow)])
                assert is_full([[10]]+list(t[1])+list(t[2])+sats)
                assert t not in out
                out.append(t)
        assert len(set(out)) == 4
        return out

    row_cache = {}
    old_key = source_key([Q]+sats, pure, M)
    old = source_info(old_key)
    old_rev = source_info(source_key([rev(Q)]+sats, pure, M))
    assert old["K"] == old["W"] == F(6*N-52, 5*N)
    assert old_rev["K"] == old_rev["W"] == old["K"]
    main_channel = next(c for c in old["channels"] if 10 in c["cycle"])
    assert main_channel["r"] == 23 and main_channel["D"] == 12*N-104
    assert sorted(c["r"] for c in old["channels"] if 10 not in c["cycle"]) == [29]*4
    assert all(c["D"] == c["K_term"] == c["W_term"] == 0 for c in old["channels"] if 10 not in c["cycle"])
    beta = main_channel["beta"]
    f = beta / old["W"]

    T = outputs((5,6))
    V = outputs((0,8))
    A = outputs((7,9))
    assert len(set(T+V+A)) == 12

    def pool_check(t, support):
        v, E, mat, S = t
        U = {v} | {a for e in mat for a in e}
        assert U == set(support)
        assert all(len(adj[x] & U) == 2 for x in U)
        # The induced path after deletion has its unique consecutive matching.
        rem = U - {v}
        ends = [x for x in rem if len(adj[x] & rem) == 1]
        assert len(ends) == 2
        path, last = [min(ends)], None
        while len(path) < len(rem):
            nxt = (adj[path[-1]] & rem) - ({last} if last is not None else set())
            assert len(nxt) == 1
            last = path[-1]
            path.append(next(iter(nxt)))
        assert matching(zip(path[::2], path[1::2])) == mat
        assert tuple(sorted(U)) < min(tuple(sorted(C)) for C in S)
        assert is_full([list(U)]+list(E)+list(S))

    for t in T:
        pool_check(t, (0,8,7,9,10))
    for t in V:
        pool_check(t, (5,6,10,9,7))
    for t in A:
        U = {t[0]} | {a for e in t[2] for a in e}
        assert U == {10,0,8,5,6}
        assert not all(len(adj[x] & U) == 2 for x in U)

    slots = []
    columns = []
    target_ids = {}
    for kind, targets, h in (("T10",T,F(1)), ("V10",V,F(1,2)), ("exit79",A,F(0))):
        for ordinal, t in enumerate(targets):
            tid = kind + "_" + str(ordinal)
            target_ids[t] = tid
            v, E, mat, retained = t
            H = S0 = SK = SW = F(0)
            circles = []
            source_seen = set()
            for ridx, R in enumerate(E):
                L = len(R)-1
                w = 1 / (4*L*phi(E))
                rH = rS0 = rSK = rSW = F(0)
                for j, a in enumerate(R):
                    b = R[(j+1)%len(R)]
                    path = tuple(R[(j+2+k)%len(R)] for k in range(len(R)-2))
                    legal = path[0] in adj[v] and path[-1] in adj[v]
                    for direction in range(2):
                        slot = {"target":tid,"circle":ridx,"start":j,"block":(a,b),
                                "outside":(path[-1],path[0]),"direction":direction,
                                "literal_legal":legal,"raw_weight":w}
                        if not legal:
                            rS0 += w
                            slot.update({"qualified":False,"failure":"literal"})
                        else:
                            q0 = cycle((v,)+path)
                            qc = q0 if direction == 0 else rev(q0)
                            key = source_key([qc]+list(retained), [C for k,C in enumerate(E) if k != ridx], list(mat)+[(a,b)])
                            info = source_info(key)
                            assert info["id"] not in source_seen
                            source_seen.add(info["id"])
                            slot.update({"source":info["id"],"qualified":info["qualified"],
                                         "K":info["K"],"W":info["W"]})
                            if not info["qualified"]:
                                rSK += w
                                slot.update({"failure":"original_K"})
                            else:
                                fw = w / info["W"]
                                rH += fw
                                rSW += w-fw
                                slot.update({"normalized_weight":fw})
                        slots.append(slot)
                H += rH
                S0 += rS0
                SK += rSK
                SW += rSW
                circles.append({"circle":R,"pure_ordinary":all(x in ordinary for x in R),
                                "raw_weight":w,"H":rH,"S0":rS0,"SK":rSK,"SW":rSW})
            assert H+S0+SK+SW == 1 and 0 <= H <= 1
            lam = max(F(0),H+h-1)/H if H else F(0)
            assert 0 <= lam <= h
            col = {"id":tid,"kind":kind,"target":t,"h":h,"H":H,"S0":S0,"SK":SK,"SW":SW,
                   "lambda":lam,"circles":circles}
            if kind in ("T10","V10"):
                assert H > 0 and lam > 0
                pure_load = sum((c["H"] for c in circles if c["pure_ordinary"]), F(0))
                assert pure_load == F(4*N,6*N-10)
                assert H >= pure_load > F(1,2)
                col["pure_four_load"] = pure_load
            columns.append(col)

    byid = {c["id"]:c for c in columns}
    loss_T = sum((byid[target_ids[t]]["lambda"]*f for t in T),F(0))
    loss_V = sum((byid[target_ids[t]]["lambda"]*f for t in V),F(0))
    loss = loss_T+loss_V
    increment_per_edge = loss/4
    assert loss_T == 4*f and loss_V > 0
    assert increment_per_edge <= F(3,2)*f <= F(3,2)*beta
    assert 1-loss+4*increment_per_edge == 1
    for col in columns:
        if col["kind"] == "exit79":
            # Exactly two reconstructed old directions for this one block79.
            selected_slots = [s for s in slots if s["target"] == col["id"] and s.get("source") in (old["id"],old_rev["id"])]
            assert len(selected_slots) == 2
            col["coupled_direction_count"] = 2
            col["increment"] = 2*increment_per_edge
            col["final_load"] = col["H"]+col["increment"]
            assert col["increment"] <= 3*beta <= 4*beta <= col["S0"]
            assert col["final_load"] <= 1

    def write_json(path, obj):
        path.write_text(json.dumps(enc(obj),ensure_ascii=False,indent=2,sort_keys=True)+"\n")

    def write_gz(path, rows):
        with path.open("wb") as raw:
            with gzip.GzipFile(fileobj=raw,mode="wb",mtime=0,filename="") as gz:
                for row in rows:
                    gz.write((json.dumps(enc(row),sort_keys=True,separators=(",",":"))+"\n").encode())

    write_json(OUT/"graph.json",{"N":N,"q":q,"vertices":len(verts),"core_edges":core_edges,
                                "ordinary":ordinary,"satellites":sats,"bridge_anchors":[S[0] for S in sats]})
    write_json(OUT/"witness.json",{"Q":Q,"M":M,"E":pure,"satellites":sats,
                                  "old_source_id":old["id"],"reverse_source_id":old_rev["id"],
                                  "old_K":old["K"],"old_W":old["W"],"r":main_channel["r"],
                                  "D":main_channel["D"],"beta":beta,"f":f,
                                  "T_loss":loss_T,"V_loss":loss_V,"total_loss_once":loss,
                                  "per_exit_increment":increment_per_edge,
                                  "final_row_mass":1-loss+4*increment_per_edge})
    write_json(OUT/"columns.json",columns)
    write_gz(OUT/"inverse_slots.jsonl.gz",slots)
    write_gz(OUT/"source_rows.jsonl.gz",sorted(row_cache.values(),key=lambda x:x["id"]))
    summary = {"N":N,"q":q,"n":len(verts),"columns":len(columns),
               "inverse_slots":len(slots),"distinct_reconstructed_sources":len(row_cache),
               "main_r":main_channel["r"],"main_D":main_channel["D"],
               "old_K":old["K"],"old_W":old["W"],"beta":beta,"f":f,
               "T_loss":loss_T,"V_loss":loss_V,"total_loss_once":loss,
               "per_exit_increment":increment_per_edge,
               "column_ledger":[{k:c[k] for k in ("id","H","h","lambda","S0","SK","SW")}|({"increment":c["increment"],"final_load":c["final_load"]} if c["kind"]=="exit79" else {}) for c in columns]}
    write_json(OUT/"summary.json",summary)
    receipt = {"started_utc":start,"ended_utc":datetime.now(timezone.utc).isoformat(),
               "source_sha256":source_hash,"single_input_N":N,"exit_status":0,
               "files":[{"path":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size} for p in sorted(OUT.iterdir())]}
    write_json(OUT/"receipt.json",receipt)
    print(json.dumps(enc(summary),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
