#!/usr/bin/env python3
"""Independent, stdlib-only R21/R25 actual-object reconstruction for ROUND43.

This is verification code, not author code. Rotation is identified and reversal
is retained. The graph and named source are supplied in the companion input.
No author/reviewer code or author numerical result is read or imported.
"""

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path


def canonical_cycle(vertices):
    vertices = tuple(vertices)
    assert len(vertices) >= 3 and len(set(vertices)) == len(vertices)
    start = vertices.index(min(vertices))
    return vertices[start:] + vertices[:start]


def reverse_cycle(vertices):
    return canonical_cycle(tuple(reversed(vertices)))


def cycle_family(cycles):
    return tuple(sorted(canonical_cycle(c) for c in cycles))


def matching(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def row(odd, even, pairs):
    return cycle_family(odd), cycle_family(even), matching(pairs)


def target(root, odd, even, pairs):
    return root, cycle_family(odd), cycle_family(even), matching(pairs)


def digest(obj):
    return hashlib.sha256(json.dumps(obj, separators=(",", ":")).encode()).hexdigest()


def frac(value):
    return str(value)


def row_description(s):
    return {"odd_cycles": s[0], "even_cycles": s[1], "matching": s[2]}


def target_description(t):
    return {"root": t[0], "retained_odd_cycles": t[1], "even_cycles": t[2], "matching": t[3]}


class Reconstructor:
    def __init__(self, data):
        self.data = data
        self.n = data["n"]
        self.N = data["N"]
        self.h = Q(data["h"])
        self.adj = [set() for _ in range(self.n)]
        self.adj_bits = None
        self.profile_calls = 0
        self.column_records = {}
        self.column_values = {}
        self.rows_seen = set()
        self.all_slots = 0
        self.forward_inverse_checks = 0
        for a, b in data["theta_edges"]:
            self.edge(a, b)
        lo, hi = data["ordinary_inclusive"]
        self.ordinary = tuple(range(lo, hi + 1))
        assert len(self.ordinary) == data["q"]
        for a in self.ordinary:
            for b in range(9):
                self.edge(a, b)
            for b in self.ordinary:
                if a < b:
                    self.edge(a, b)
        self.satellites = cycle_family(data["satellite_cycles"])
        for c in self.satellites:
            for a, b in zip(c, c[1:] + c[:1]):
                self.edge(a, b)
            self.edge(data["satellite_bridge_root"], c[data["satellite_bridge_endpoint_index"]])
        self.adj_bits = tuple(sum(1 << y for y in neighbors) for neighbors in self.adj)
        self.supports = {name: canonical_cycle(c) for name, c in data["supports"].items()}
        self.support_names = {frozenset(c): name for name, c in self.supports.items()}
        self.retained = cycle_family(tuple(range(a, b + 1)) for a, b in data["retained_ordinary_cycles_inclusive"])
        self.old_c = canonical_cycle(data["shared_old_cycle"])
        self.shared_rows = (
            row((self.old_c,) + self.satellites, self.retained, data["shared_matching"]),
            row((reverse_cycle(self.old_c),) + self.satellites, self.retained, data["shared_matching"]),
        )
        assert self.shared_rows[0] != self.shared_rows[1]
        for s in self.shared_rows:
            self.validate_row(s)

    def edge(self, a, b):
        assert a != b and 0 <= a < self.n and 0 <= b < self.n
        self.adj[a].add(b)
        self.adj[b].add(a)

    def sees(self, a, b):
        return b in self.adj[a]

    def valid_cycle(self, c):
        return len(set(c)) == len(c) and all(self.sees(a, b) for a, b in zip(c, c[1:] + c[:1]))

    def cover(self, odd, even, pairs, singleton=()):
        vertices = list(singleton)
        for c in odd:
            assert len(c) % 2 == 1 and len(c) >= 3 and self.valid_cycle(c)
            vertices.extend(c)
        for c in even:
            assert len(c) % 2 == 0 and len(c) >= 4 and self.valid_cycle(c)
            vertices.extend(c)
        for a, b in pairs:
            assert self.sees(a, b)
            vertices.extend((a, b))
        assert len(vertices) == self.n and len(set(vertices)) == self.n
        assert set(vertices) == set(range(self.n))

    def validate_row(self, s):
        assert len(s[0]) >= 5 and len(s[0]) % 2 == 1 and len(s[2]) >= 1
        self.cover(*s)

    def validate_target(self, t):
        assert len(t[1]) >= 4 and len(t[1]) % 2 == 0
        self.cover(t[1], t[2], t[3], (t[0],))

    @staticmethod
    def phi(even):
        return sum((Q(len(c), 2 * (len(c) - 1)) for c in even), Q(0))

    @lru_cache(maxsize=None)
    def profile(self, s):
        """All original positive parts and all forward odd channels, separately."""
        self.profile_calls += 1
        self.validate_row(s)
        odd, even, pairs = s
        m = len(pairs)
        ends = tuple(v for p in pairs for v in p)
        end_bits = sum(1 << v for v in ends)
        phi = self.phi(even)
        K = Q(0)
        W = Q(0)
        channels = []
        for c in odd:
            L = len(c)
            r = sum(len(ends) - (self.adj_bits[v] & end_bits).bit_count() for v in c)
            A = phi + Q(L + 1, 2 * L)
            beta = Q(1, 4 * L * A)
            operations = 0
            degree_by_root = []
            for i, root in enumerate(c):
                pred, succ = c[i - 1], c[(i + 1) % L]
                local = 0
                for a, b in pairs:
                    local += 2 * int(self.sees(pred, a) and self.sees(b, succ))
                    local += 2 * int(self.sees(pred, b) and self.sees(a, succ))
                operations += local
                degree_by_root.append([root, local])
            kval = max(Q(0), Q(m) - Q(r, L)) / A
            wval = operations * beta
            K += kval
            W += wval
            channels.append({
                "cycle": c, "length": L, "missing_cross_edges": r,
                "A": frac(A), "beta": frac(beta), "degree": operations,
                "degree_by_root": degree_by_root, "K_term": frac(kval), "W_term": frac(wval),
            })
        assert W >= K
        if K >= 1:
            assert W >= 1
        return K, W, tuple(channels)

    def cycle_outputs(self, c, root, pair):
        """The original two cross patterns and both directed outputs."""
        i = c.index(root)
        path = c[i + 1:] + c[:i]
        result = set()
        patterns = 0
        for a, b in (pair, tuple(reversed(pair))):
            if self.sees(path[-1], a) and self.sees(b, path[0]):
                patterns += 1
                z = canonical_cycle(path + (a, b))
                result.add(z)
                result.add(reverse_cycle(z))
        # On a simple odd circle of length >=3, these actual directed tours
        # are distinct: the borrowed pair is distinguished from the old path.
        assert len(result) == 2 * patterns
        return result

    def outputs(self, s):
        """Actual deduplicated full forward row; used for the two shared rows."""
        odd, even, pairs = s
        result = {}
        for c in odd:
            A = self.phi(even) + Q(len(c) + 1, 2 * len(c))
            beta = Q(1, 4 * len(c) * A)
            kept_odd = tuple(x for x in odd if x != c)
            for root in c:
                for p in pairs:
                    for new in self.cycle_outputs(c, root, p):
                        t = target(root, kept_odd, even + (new,), tuple(x for x in pairs if x != p))
                        assert t not in result, "Two operation descriptions collapsed to one actual edge"
                        self.validate_target(t)
                        result[t] = {"old_cycle": c, "root": root, "borrowed_pair": p, "created_cycle": new, "beta": beta}
        _, W, channels = self.profile(s)
        assert sum((v["beta"] for v in result.values()), Q(0)) == W
        assert len(result) == sum(v["degree"] for v in channels)
        return result

    def induced_cycle_order(self, support):
        support = frozenset(support)
        if len(support) < 5 or len(support) % 2 == 0:
            return None
        neighbors = {v: sorted(self.adj[v] & support) for v in support}
        if any(len(z) != 2 for z in neighbors.values()):
            return None
        start = min(support)
        walked = [start, neighbors[start][0]]
        while True:
            nxt = next(v for v in neighbors[walked[-1]] if v != walked[-2])
            if nxt == start:
                break
            if nxt in walked:
                return None
            walked.append(nxt)
        if len(walked) != len(support):
            return None
        return canonical_cycle(walked)

    def pool_identity(self, t):
        """Original R25 inverse: support, induced cycle, path matching, selector."""
        z, odd, even, pairs = t
        support = frozenset((z,) + tuple(v for p in pairs for v in p))
        u = self.induced_cycle_order(support)
        if u is None:
            return None
        if any(self.induced_cycle_order(c) is None for c in odd):
            return None
        if any(tuple(sorted(support)) >= tuple(sorted(c)) for c in odd):
            return None
        i = u.index(z)
        path = u[i + 1:] + u[:i]
        wanted = matching(zip(path[::2], path[1::2]))
        if pairs != wanted:
            return None
        name = self.support_names.get(support)
        assert name is not None, "Unexpected additional actual R25 support"
        # These data identify one unlabelled group, with its two U directions.
        group = (tuple(sorted(support)), odd, even)
        return {"support": name, "group_id": digest(group), "group": group}

    def build_pool(self, name):
        u = self.supports[name]
        remaining = tuple(sorted(set(range(9)) - set(u)))
        assert len(remaining) == 2
        r0 = canonical_cycle(remaining + self.old_c[1:])
        even = cycle_family((r0,) + self.retained)
        result = []
        for i, z in enumerate(u):
            path = u[i + 1:] + u[:i]
            t = target(z, self.satellites, even, zip(path[::2], path[1::2]))
            self.validate_target(t)
            ident = self.pool_identity(t)
            assert ident and ident["support"] == name
            result.append(t)
        assert len({self.pool_identity(t)["group_id"] for t in result}) == 1
        return result

    def full_column(self, t):
        if t in self.column_values:
            return self.column_values[t]
        self.validate_target(t)
        phi = self.phi(t[2])
        H = Q(0)
        S0 = Q(0)
        SK = Q(0)
        SW = Q(0)
        all_sources = set()
        internal_slots = []
        channel_records = []
        for R in t[2]:
            l = len(R)
            w = Q(1, 4 * (l - 1) * phi)
            b = 0
            qualified = 0
            baseline = Q(0)
            blocks = []
            slots = []
            for j in range(l):
                p = matching(((R[j], R[(j + 1) % l]),))[0]
                path = tuple(R[(j + 2 + a) % l] for a in range(l - 2))
                usable = self.sees(t[0], path[0]) and self.sees(t[0], path[-1])
                blocks.append({"start": j, "pair": p, "usable": usable})
                if not usable:
                    S0 += 2 * w
                    continue
                b += 1
                c = canonical_cycle((t[0],) + path)
                for direction, old in (("forward", c), ("reverse", reverse_cycle(c))):
                    s = row(t[1] + (old,), tuple(z for z in t[2] if z != R), t[3] + (p,))
                    assert s not in all_sources, "Duplicate actual inverse row in one target"
                    all_sources.add(s)
                    self.rows_seen.add(s)
                    self.all_slots += 1
                    K, W, profile = self.profile(s)
                    assert R in self.cycle_outputs(old, t[0], p)
                    self.forward_inverse_checks += 1
                    eligible = K >= 1
                    f = w / W if eligible else Q(0)
                    if eligible:
                        qualified += 1
                        baseline += f
                        SW += w - f
                    else:
                        SK += w
                    # Complete row profiles, including all four satellites,
                    # are retained, rather than only the operated channel.
                    item = {
                        "source_id": digest(s), "old_direction": direction,
                        "restored_odd_cycle": old, "borrowed_pair": p,
                        "original_K": frac(K), "complete_W": frac(W),
                        "qualified": eligible, "current_edge_weight": frac(f),
                        "all_odd_channel_profiles": profile,
                    }
                    slots.append(item)
                    internal_slots.append((s, R, p, w, f))
            assert 2 * b == len(slots)
            H += baseline
            channel_records.append({
                "actual_even_cycle": R, "cycle_id": digest(R),
                "length": l, "root_word": [int(self.sees(t[0], v)) for v in R],
                "w_R": frac(w), "formal_direction_slots": 2 * l,
                "usable_blocks": b, "usable_directions": 2 * b,
                "original_qualified_directions": qualified,
                "baseline": frac(baseline), "blocks": blocks, "slots": slots,
            })
        assert H + S0 + SK + SW == 1
        assert 0 <= H <= 1 and min(S0, SK, SW) >= 0
        record = {
            "target_id": digest(t), "actual_target": target_description(t),
            "Phi": frac(phi), "H": frac(H), "S_0": frac(S0),
            "S_K": frac(SK), "S_W": frac(SW),
            "all_current_inverse_channels": channel_records,
            "unique_actual_inverse_rows": len(all_sources),
            "identity_H_plus_reserves_equals_one": True,
        }
        self.column_records[digest(t)] = record
        value = {"H": H, "S0": S0, "SK": SK, "SW": SW, "slots": internal_slots}
        self.column_values[t] = value
        return value

    def run(self):
        groups = {name: self.build_pool(name) for name in sorted(self.supports)}
        assert set(groups["b"]).isdisjoint(groups["c"])
        group_records = {}
        for name, pool in groups.items():
            residual = sum((1 - self.full_column(t)["H"] for t in pool), Q(0))
            assert residual < 2
            group_records[name] = {
                "group_id": self.pool_identity(pool[0])["group_id"],
                "actual_target_ids": [digest(t) for t in pool],
                "whole_group_direct_residual": frac(residual),
                "residual_strictly_below_two": True,
            }
        outputs_by_row = {s: self.outputs(s) for s in self.shared_rows}
        shared_records = []
        expected_exits = None
        for s, outputs in outputs_by_row.items():
            K, W, channels = self.profile(s)
            pool_outputs = {t: p for t in outputs if (p := self.pool_identity(t)) is not None}
            support_counts = Counter(p["support"] for p in pool_outputs.values())
            assert support_counts == {"b": 4, "c": 4}
            assert len(pool_outputs) == 8
            exits = tuple(sorted(t for t, op in outputs.items()
                                 if op["root"] == 0 and op["borrowed_pair"] in ((1, 2), (3, 4))))
            assert len(exits) == 8 and len(set(exits)) == 8
            assert all(self.pool_identity(t) is None for t in exits)
            if expected_exits is None:
                expected_exits = exits
            assert expected_exits == exits
            losses = []
            loss = Q(0)
            for t, identity in sorted(pool_outputs.items()):
                H = self.full_column(t)["H"]
                delta = max(Q(0), H + self.h - 1)
                lam = delta / H if H else Q(0)
                f = outputs[t]["beta"] / W
                amount = lam * f
                assert 0 < lam <= self.h and lam > Q(1, 21)
                assert amount > 0
                loss += amount
                losses.append({"target_id": digest(t), "support": identity["support"],
                               "group_id": identity["group_id"], "H": frac(H),
                               "lambda": frac(lam), "old_current_edge": frac(f),
                               "true_withdrawal": frac(amount)})
            increment = loss / len(exits)
            assert 8 * increment == loss
            assert Q(1) - loss + 8 * increment == 1
            assert increment <= self.h * Q(1, 14 * self.N) / W
            shared_records.append({
                "actual_source_id": digest(s), "actual_source": row_description(s),
                "original_K": frac(K), "complete_W": frac(W),
                "all_odd_channel_profiles": channels,
                "full_actual_forward_edge_count": len(outputs),
                "pool_output_counts": dict(support_counts), "true_withdrawals": losses,
                "combined_eight_column_loss": frac(loss),
                "outside_exit_ids": [digest(t) for t in exits],
                "outside_exit_recovered_supports": [sorted({t[0]} | {v for p in t[3] for v in p}) for t in exits],
                "increment_on_each_outside_exit": frac(increment),
                "one_actual_row_conservation": True,
            })
        # The named repair is one actual output borrowing (3,4), selected
        # canonically from the independently generated legal output set.
        first = outputs_by_row[self.shared_rows[0]]
        repair = min(t for t in expected_exits if first[t]["borrowed_pair"] == tuple(self.data["named_repair_borrowed_pair"]))
        col = self.full_column(repair)
        # Classify ALL inverse rows against BOTH possible source supports,
        # then reconstruct the full actual output set of every marked row.
        # This is an exact necessary matching/old-circle test, not a cap.
        marked = []
        for s, R, p, w, f in col["slots"]:
            potential = []
            old_vertices = {v for c in s[0] for v in c}
            for name, u in self.supports.items():
                for v in u:
                    if v not in old_vertices:
                        continue
                    i = u.index(v)
                    path = u[i + 1:] + u[:i]
                    need = matching(zip(path[::2], path[1::2]))
                    if set(need).issubset(set(s[2])):
                        potential.append((name, v))
            if not potential:
                continue
            outs = outputs_by_row.get(s)
            if outs is None:
                outs = self.outputs(s)
            actual_pools = [t for t in outs if self.pool_identity(t) is not None]
            if actual_pools:
                assert s in self.shared_rows and p == (3, 4)
                assert len(actual_pools) == 8
                record = next(z for z in shared_records if z["actual_source_id"] == digest(s))
                marked.append({"actual_source_id": digest(s), "borrowed_pair": p,
                               "support_signatures": potential,
                               "actual_pool_target_ids": sorted(digest(t) for t in actual_pools),
                               "increment": record["increment_on_each_outside_exit"]})
        assert len(marked) == 2 and len({z["actual_source_id"] for z in marked}) == 2
        increase = sum((Q(z["increment"]) for z in marked), Q(0))
        assert increase > Q(2, 21 * (16 * self.N - 36))
        assert increase <= 2 * self.h * Q(1, 14 * self.N)
        assert col["S0"] == Q(4, 7 * self.N)
        assert col["SK"] == 0
        assert col["H"] + increase < 1
        assert increase < col["S0"]
        repair_record = {
            "target_id": digest(repair), "actual_target": target_description(repair),
            "complete_baseline": frac(col["H"]), "marked_actual_rows": marked,
            "globally_deduplicated_marked_direction_count": len(marked),
            "true_combined_increment": frac(increase), "final_load": frac(col["H"] + increase),
            "S_0": frac(col["S0"]), "S_K": frac(col["SK"]), "S_W": frac(col["SW"]),
            "complete_baseline_retained": True,
        }
        # Check analytic witness bounds on every reconstructed column and row.
        for t, values in self.column_values.items():
            rec = self.column_records[digest(t)]
            assert len(rec["all_current_inverse_channels"]) == 7
            assert all(Q(c["baseline"]) > 0 for c in rec["all_current_inverse_channels"])
            assert all(c["usable_directions"] == c["original_qualified_directions"] for c in rec["all_current_inverse_channels"])
            if self.pool_identity(t):
                assert values["H"] >= Q(3 * self.N, 4 * (self.N - 2))
            for _, _, _, _, _ in values["slots"]:
                pass
        edges = [(a, b) for a in range(self.n) for b in sorted(self.adj[a]) if a < b]
        return {
            "status": "PASS finite named-instance checks; analytic proof reviewed separately",
            "graph": {"N": self.N, "q": self.data["q"], "n": self.n, "edges": len(edges),
                      "edge_list_sha256": digest(edges), "one_graph_order_only": True},
            "object_convention": "Long cycles modulo rotation only; reversal is a distinct actual cycle; cycle families unlabelled; 2-cycles unoriented",
            "groups": group_records, "shared_actual_rows": shared_records, "repair": repair_record,
            "counts": {"unique_actual_profile_rows": self.profile_calls,
                       "unique_actual_inverse_rows": len(self.rows_seen),
                       "actual_columns_reconstructed": len(self.column_records),
                       "actual_inverse_slots": self.all_slots,
                       "forward_inverse_identity_checks": self.forward_inverse_checks,
                       "additional_orientation_or_tour_controls": 0},
            "complete_column_ledgers": self.column_records,
            "limits": ["One named graph is not an all-N proof", "This verifier does not prove the entire theta-carrier common-flow theorem",
                       "No full legal-I deficient Hall cut is claimed", "No Lean, Lake, CI, network, issue, or git action"],
        }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    data = json.loads(Path(args.input).read_text())
    result = Reconstructor(data).run()
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    summary = {k: result[k] for k in ("status", "graph", "groups", "counts")}
    summary["shared_rows"] = [{k: z[k] for k in ("actual_source_id", "original_K", "complete_W", "full_actual_forward_edge_count", "pool_output_counts", "combined_eight_column_loss", "increment_on_each_outside_exit")} for z in result["shared_actual_rows"]]
    summary["repair"] = {k: result["repair"][k] for k in ("target_id", "complete_baseline", "globally_deduplicated_marked_direction_count", "true_combined_increment", "final_load", "S_0", "S_K", "S_W")}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
