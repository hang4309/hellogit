#!/usr/bin/env python3
"""Named actual-F checks for the ROUND38 one-missing-join-per-K8 family.

The infinite proof is PERTURBED_K8_REVIEW.md. This program constructs the
77-vertex t=1 graph, with either one or all six K8 blocks defective, and
enumerates actual inverse identities and complete legal I rows. It is not a
graph-order search. All fractions are exact. No analytic K or D formula is
used to decide original qualification or to normalize a row.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json


def canon(C):
    C = tuple(C)
    j = C.index(min(C))
    return C[j:] + C[:j]


def rev(C):
    return canon(tuple(reversed(C)))


def cycles(Cs):
    return tuple(sorted(canon(C) for C in Cs))


def pairs(M):
    return tuple(sorted(tuple(sorted(p)) for p in M))


def source(O, E, M):
    return (cycles(O), cycles(E), pairs(M))


def target(v, O, E, M):
    return (v, cycles(O), cycles(E), pairs(M))


def phi(E):
    return sum((Q(len(R), 2 * (len(R) - 1)) for R in E), Q(0))


class ActualGraph:
    def __init__(self, t, defective):
        self.t, self.B, self.m = t, 5 * t + 1, 4 * t + 1
        self.N, self.S = 2 * self.m - 1, 5 * self.m + 4
        self.r = defective
        self.U = tuple(range(self.N))
        self.blocks = tuple(tuple(range(self.N + 8 * i, self.N + 8 * (i + 1)))
                            for i in range(self.B))
        base = self.N + 8 * self.B
        self.sats = tuple(tuple(range(base + 5 * i, base + 5 * (i + 1)))
                          for i in range(4))
        self.n = base + 20
        self.adj = [set() for _ in range(self.n)]
        self.deleted = {(0, self.blocks[i][0]) for i in range(defective)}
        self.block_index = {v: i for i, R in enumerate(self.blocks) for v in R}
        self.add_cycle(self.U)
        for R in self.blocks:
            for i, a in enumerate(R):
                for b in R[i + 1:]:
                    self.edge(a, b)
                for u in self.U:
                    if (u, a) not in self.deleted:
                        self.edge(u, a)
        for C in self.sats:
            self.add_cycle(C)
            self.edge(0, C[0])
        self.O, self.E = cycles(self.sats), cycles(self.blocks)
        self.h = Q(2, self.N)
        self.w = Q(1, 16 * self.B)

    def edge(self, a, b):
        self.adj[a].add(b)
        self.adj[b].add(a)

    def add_cycle(self, C):
        for a, b in zip(C, C[1:] + C[:1]):
            self.edge(a, b)

    def matching(self, v):
        P = self.U[v + 1:] + self.U[:v]
        return pairs(P[j:j + 2] for j in range(0, len(P), 2))

    @lru_cache(None)
    def kval(self, s):
        O, E, M = s
        endpoints = tuple(a for p in M for a in p)
        details = []
        for C in O:
            L = len(C)
            G_count = sum(b not in self.adj[a] for a in C for b in endpoints)
            A = phi(E) + Q(L + 1, 2 * L)
            K = max(Q(0), len(M) - Q(G_count, L)) / A
            details.append((C, G_count, K))
        return sum((x[2] for x in details), Q(0)), tuple(details)

    @lru_cache(None)
    def outputs(self, s):
        O, E, M = s
        out, per_channel = {}, []
        for ci, C in enumerate(O):
            L = len(C)
            w = 1 / (4 * L * (phi(E) + Q(L + 1, 2 * L)))
            count = 0
            for j, v in enumerate(C):
                P = C[j + 1:] + C[:j]
                for pi, p in enumerate(M):
                    for ab in (p, tuple(reversed(p))):
                        if ab[0] not in self.adj[P[-1]] or ab[1] not in self.adj[P[0]]:
                            continue
                        R = canon(P + ab)
                        for RR in (R, rev(R)):
                            tt = target(v, O[:ci] + O[ci + 1:], E + (RR,),
                                        M[:pi] + M[pi + 1:])
                            assert tt not in out, "Duplicate actual legal I edge"
                            out[tt] = w
                            count += 1
            per_channel.append((C, count))
        return out, tuple(per_channel)

    def inverses(self, tt):
        v, O, E, M = tt
        rows = {}
        for ri, R in enumerate(E):
            a = len(R)
            for j in range(a):
                p = (R[j], R[(j + 1) % a])
                P = tuple(R[(j + k) % a] for k in range(2, a))
                if P[0] not in self.adj[v] or P[-1] not in self.adj[v]:
                    continue
                C = canon((v,) + P)
                for CC in (C, rev(C)):
                    s = source(O + (CC,), E[:ri] + E[ri + 1:], M + (p,))
                    assert s not in rows, "Duplicate actual inverse identity"
                    rows[s] = (R, tuple(sorted(p)), CC, Q(1, 4 * (a - 1) * phi(E)))
        return rows

    def induced(self, C):
        V = set(C)
        return all(self.adj[a] & V == {C[(j - 1) % len(C)], C[(j + 1) % len(C)]}
                   for j, a in enumerate(C))

    @lru_cache(None)
    def pool_flag(self, tt):
        v, O, E, M = tt
        if len(M) < 2 or len(O) < 4 or len(O) % 2:
            return False
        if not all(len(C) >= 5 and len(C) % 2 and self.induced(C) for C in O):
            return False
        V = set(a for p in M for a in p)
        support = V | {v}
        if not all(len(self.adj[a] & support) == 2 for a in support):
            return False
        ends = [a for a in V if len(self.adj[a] & V) == 1]
        if len(ends) != 2 or set(ends) != self.adj[v] & V:
            return False
        P, previous = [min(ends)], None
        while len(P) < len(V):
            options = (self.adj[P[-1]] & V) - {previous}
            if len(options) != 1:
                return False
            nxt = next(iter(options))
            previous = P[-1]
            if nxt in P:
                return False
            P.append(nxt)
        if pairs(P[j:j + 2] for j in range(0, len(P), 2)) != M:
            return False
        return tuple(sorted(support)) == min([tuple(sorted(support))]
                                           + [tuple(sorted(C)) for C in O])

    def expected_H(self, v):
        S, r = self.S, self.r
        if v == 0:
            return 1 - Q(5, S) - Q(r * (S - 2), S * (S - 1))
        if v in (2, self.N - 2):
            return 1 - Q(5, S) + Q(3 * r, S * (S - 1))
        return 1 - Q(5, S) + Q(r * (5 * S - 3), S * (S - 1) * (2 * S - 1))

    def expected_A(self, v):
        if v == 0:
            return Q(4 * (self.B - self.r), self.S)
        return self.expected_H(v) - Q(self.r, self.S - 1)

    def coefficient(self, v):
        H, A = self.expected_H(v), self.expected_A(v)
        delta = max(Q(0), H + self.h - 1)
        assert delta <= self.h * A
        return delta / A if A else Q(0)

    def good_edge(self, s, tt, meta):
        v, _, _, Mtarget = tt
        R, p, C, w = meta
        word = [int(a in self.adj[v]) for a in R]
        usable = sum(word[(j - 1) % len(R)] * word[(j + 2) % len(R)]
                     for j in range(len(R)))
        if usable <= (1 - self.h) * len(R):
            return False
        endpoints = set(a for q in s[2] for a in q)
        j = C.index(v)
        return all(endpoints <= self.adj[x] for x in (C[j - 1], C[(j + 1) % len(C)]))

    @lru_cache(None)
    def affected_info(self, s):
        O, E, M = s
        old = [C for C in O if len(C) == 7]
        if len(O) != 5 or len(old) != 1:
            return None
        C = old[0]
        us = set(C) & set(self.U)
        if len(us) != 1:
            return None
        v = next(iter(us))
        block_vertices = set(C) - {v}
        indices = {self.block_index.get(a) for a in block_vertices}
        if len(indices) != 1 or None in indices:
            return None
        bi = next(iter(indices))
        p = tuple(sorted(set(self.blocks[bi]) - block_vertices))
        if len(p) != 2 or M != pairs(self.matching(v) + (p,)):
            return None
        if len(E) != self.B - 1:
            return None
        remaining = {frozenset(R) for R in E}
        if remaining != {frozenset(R) for j, R in enumerate(self.blocks) if j != bi}:
            return None
        # All its collision outputs are dense except when v=0 and bi is defective.
        if v == 0 and bi < self.r:
            return None
        j = C.index(v)
        endpoints = set(a for q in M for a in q)
        if not all(endpoints <= self.adj[x] for x in (C[j - 1], C[(j + 1) % 7])):
            return None
        return v, C, bi, p

    @lru_cache(None)
    def exits(self, s):
        info = self.affected_info(s)
        if info is None:
            return frozenset()
        v, C, bi, p = info
        O, E, M = s
        j = C.index(v)
        P = C[j + 1:] + C[:j]
        choices = [q for q in M if len(set(q) & self.adj[v]) == 1]
        assert len(choices) == 2
        result = set()
        for q in choices:
            for ab in (q, tuple(reversed(q))):
                assert ab[0] in self.adj[P[-1]] and ab[1] in self.adj[P[0]]
                R = canon(P + ab)
                for RR in (R, rev(R)):
                    tt = target(v, tuple(X for X in O if X != C), E + (RR,),
                                tuple(x for x in M if x != q))
                    result.add(tt)
                    assert not self.pool_flag(tt)
                    assert len(self.adj[v] & {a for x in tt[3] for a in x}) == 3
        assert len(result) == 8
        return frozenset(result)

    def verify_inverse_formula(self, tt, s, meta, K, W, out):
        v, _, Etarget, _ = tt
        R, p, C, weight = meta
        a, T = len(R), (len(R) - 3) * self.m + 4
        Qden = (a - 1) * phi(Etarget)
        Mends = {x for q in s[2] for x in q}
        cross_faults = [(x, y) for x, y in self.deleted
                        if (x in C and y in Mends) or (y in C and x in Mends)]
        e = len(cross_faults)
        assert e in (0, 1)
        correction = 0
        if e and v != 0:
            z = cross_faults[0][1]
            k = C.index(v)
            opposite = {C[(k - 2) % len(C)], C[(k + 2) % len(C)]}
            partner = next(q[0] if q[1] == 0 else q[1] for q in self.matching(v) if 0 in q)
            correction = int(z in opposite and partner not in self.adj[v])
        expected_D = 4 * (T - e) + 2 * correction
        assert K == Q(T - e, 1) / Qden
        assert len(out) == expected_D
        assert W == (T - e + Q(correction, 2)) / Qden
        details = self.kval(s)[1]
        operated = next(x for x in details if x[0] == C)
        assert operated[1] == 2 * self.m - 4 + e
        assert all(x[2] == 0 for x in details if x[0] != C)
        return f"K={K};W={W};D={len(out)};G={operated[1]}"


def inspect_pool(F, v, E=None):
    E = F.E if E is None else E
    tt = target(v, F.O, E, F.matching(v))
    assert F.pool_flag(tt)
    hist, H, A = Counter(), Q(0), Q(0)
    sample = {}
    inverses = F.inverses(tt)
    for s, meta in inverses.items():
        K, detail = F.kval(s)
        out, channels = F.outputs(s)
        W = sum(out.values(), Q(0))
        assert tt in out and out[tt] == meta[3]
        signature = F.verify_inverse_formula(tt, s, meta, K, W, out)
        hist[signature] += 1
        if K >= 1:
            assert sorted(x[1] for x in channels) == [0, 0, 0, 0, len(out)]
            collision_targets = [x for x in out if F.pool_flag(x)]
            assert len(collision_targets) == 4
            assert all(x[0] == v for x in collision_targets)
            H += out[tt] / W
            if F.good_edge(s, tt, meta):
                A += out[tt] / W
                sample.setdefault(signature, s)
            else:
                sample.setdefault("frozen;" + signature, s)
    split = any(len(R) == 4 for R in E)
    if split:
        assert H == 0
    else:
        assert H == F.expected_H(v)
        assert A == F.expected_A(v)
    delta = max(Q(0), H + F.h - 1)
    assert delta <= F.h * A
    lam = delta / A if A else Q(0)
    assert 0 <= lam <= F.h
    result = {
        "root": v,
        "even_lengths": [len(R) for R in E],
        "Phi": str(phi(E)),
        "actual_inverse_count": len(inverses),
        "all_actual_K_W_D_G_histogram": dict(sorted(hist.items())),
        "complete_row_normalized_load_H": str(H),
        "good_dense_load_A": str(A),
        "frozen_load": str(H - A),
        "h": str(F.h),
        "minimal_withdrawal_delta": str(delta),
        "coefficient_lambda": str(lam),
        "final_pool_load": str(H + F.h - delta),
    }
    return result, sample


def inspect_shared_exit(F, s):
    v, C, bi, p = F.affected_info(s)
    out, _ = F.outputs(s)
    W = sum(out.values(), Q(0))
    collision = [tt for tt in out if F.pool_flag(tt)]
    escape = F.exits(s)
    assert len(collision) == 4 and len(escape) == 8
    lam = F.coefficient(v)
    loss = sum((lam * out[tt] / W for tt in collision), Q(0))
    current = {tt: w / W for tt, w in out.items()}
    for tt in collision:
        current[tt] *= 1 - lam
    for tt in escape:
        current[tt] += loss / 8
    assert sum(current.values(), Q(0)) == 1
    assert loss / 8 <= F.w / 2
    records = []
    for tt in sorted(escape):
        base, inc = Q(0), Q(0)
        hist, increased = Counter(), []
        for ancestor, meta in F.inverses(tt).items():
            K, _ = F.kval(ancestor)
            hist[str(K)] += 1
            if K < 1:
                continue
            oo, _ = F.outputs(ancestor)
            WW = sum(oo.values(), Q(0))
            base += oo[tt] / WW
            if tt in F.exits(ancestor):
                info = F.affected_info(ancestor)
                actual_loss = sum((F.coefficient(info[0]) * w / WW
                                   for ttt, w in oo.items() if F.pool_flag(ttt)), Q(0))
                inc += actual_loss / 8
                increased.append(ancestor)
        assert len(increased) == 2
        assert {x[0] for x in increased} == {s[0], cycles(rev(X) if X == C else X for X in s[0])}
        assert inc == 2 * loss / 8
        assert base <= 1 - 4 * F.w
        assert inc <= F.h * F.w
        assert base + inc <= 1
        records.append({
            "target": tt,
            "all_actual_inverse_K_histogram": dict(sorted(hist.items())),
            "all_qualified_normalized_baseline": str(base),
            "increased_actual_old_rows": len(increased),
            "aggregate_increment": str(inc),
            "final_load": str(base + inc),
            "formal_baseline_bound": str(1 - 4 * F.w),
        })
    return {
        "old_root": v,
        "old_cycle": C,
        "original_K": str(F.kval(s)[0]),
        "complete_original_W": str(W),
        "four_pool_edges": len(collision),
        "eight_outside_edges": len(escape),
        "withdrawn_once_per_actual_row": str(loss),
        "increment_per_outside_edge": str(loss / 8),
        "normalized_final_row_total": str(sum(current.values(), Q(0))),
        "shared_exit_columns": records,
    }


def run_case(r):
    F = ActualGraph(1, r)
    records, samples = [], {}
    for v in F.U:
        record, sample = inspect_pool(F, v)
        records.append(record)
        if v in (0, 1, 2):
            for signature, s in sample.items():
                if not signature.startswith("frozen;"):
                    samples.setdefault((v, signature), s)
    direct_residual = sum((1 - Q(x["complete_row_normalized_load_H"]) for x in records), Q(0))
    expected = 2 - Q(13, F.S) + Q(r * (61 * F.S - 44),
                                  5 * F.S * (F.S - 1) * (2 * F.S - 1))
    assert direct_residual == expected < 2
    # A nontrivial actual tour is separately checked; the S_7 relabeling proof
    # in the review covers all 5040 directed tours, not this finite sample.
    changed = cycles((tuple(F.blocks[0][j] for j in (0, 3, 1, 6, 2, 7, 4, 5)),) + F.blocks[1:])
    nontrivial, _ = inspect_pool(F, 1, changed)
    split_checks = []
    for bi in sorted({0, F.B - 1}):
        E = cycles(F.blocks[:bi] + (F.blocks[bi][:4], F.blocks[bi][4:]) + F.blocks[bi + 1:])
        for v in (0, 1, 2):
            result, _ = inspect_pool(F, v, E)
            result["split_block"] = bi
            split_checks.append(result)
    shared = [inspect_shared_exit(F, s) for s in samples.values()]
    edges = [(a, b) for a in range(F.n) for b in sorted(F.adj[a]) if a < b]
    return {
        "parameters": {"t": F.t, "B": F.B, "m": F.m, "N": F.N,
                       "S": F.S, "defective_blocks": r, "vertices": F.n},
        "deleted_F_edges": sorted(F.deleted),
        "F_edge_count": len(edges),
        "F_edge_list_sha256": sha256(json.dumps(edges, separators=(",", ":")).encode()).hexdigest(),
        "F_edge_list": edges,
        "all_nine_root_column_records": records,
        "whole_group_direct_residual": str(direct_residual),
        "group_demand": "2",
        "strict_group_deficiency": str(2 - direct_residual),
        "nontrivial_actual_directed_tour": nontrivial,
        "all_split_pool_checks": split_checks,
        "complete_changed_rows_and_shared_exit_columns": shared,
    }


if __name__ == "__main__":
    report = {
        "scope": "Two named 77-vertex graphs; finite diagnostics, not an infinite proof or graph-order sweep.",
        "construction": "One missing u0-z_i join in each of r K8 blocks; r=1 and r=B=6.",
        "qualification_and_normalization": "Original K uses actual G cross-edge counts; W sums every actual legal I output before normalization.",
        "cases": [run_case(1), run_case(6)],
        "Lean_Lake_CI": "not run",
    }
    print(json.dumps(report, indent=2))
