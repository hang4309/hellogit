#!/usr/bin/env python3
"""Focused distinct-source test using this reviewer's independently built core.

No author implementation or result is imported. The already frozen independent
core and graph input are hash-checked before loading. Only one graph is used.
"""

import argparse
from collections import Counter
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    input_path = Path(args.input).resolve()
    data = json.loads(input_path.read_text())
    core_path = input_path.parent / data["independent_core"]
    graph_path = input_path.parent / data["graph_input"]
    assert sha(core_path) == data["independent_core_sha256"]
    assert sha(graph_path) == data["graph_input_sha256"]
    spec = importlib.util.spec_from_file_location("frozen_independent_witness_core", core_path)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    graph_input = json.loads(graph_path.read_text())
    r = core.Reconstructor(graph_input)
    R = core.canonical_cycle(data["created_even_cycle"])
    t = core.target(data["root"], r.satellites, (R,) + r.retained, data["matching"])
    r.validate_target(t)
    assert r.pool_identity(t) is None
    complete = r.full_column(t)
    marked = []
    seen_sources = set()
    pool_columns = set()
    support_counter = Counter()
    for s, inverse_R, inverse_pair, beta, current_f in complete["slots"]:
        potential = []
        old_vertices = {v for c in s[0] for v in c}
        for name, u in r.supports.items():
            for v in u:
                if v not in old_vertices:
                    continue
                i = u.index(v)
                path = u[i + 1:] + u[:i]
                need = core.matching(zip(path[::2], path[1::2]))
                if set(need).issubset(set(s[2])):
                    potential.append((name, v, need))
        if not potential:
            continue
        # Full output reconstruction, not just a matching-signature count.
        outputs = r.outputs(s)
        pools = {p: ident for p in outputs if (ident := r.pool_identity(p)) is not None}
        if not pools:
            continue
        K, W, profiles = r.profile(s)
        assert len(potential) == 1
        name, root, need = potential[0]
        assert root == 2
        assert {z["support"] for z in pools.values()} == {name}
        assert len(pools) == 4
        assert all(outputs[p]["borrowed_pair"] == (9, 10) for p in pools)
        assert inverse_pair == {"b": (5, 6), "c": (7, 8)}[name]
        assert inverse_R == R
        assert s not in seen_sources
        seen_sources.add(s)
        support_counter[name] += 1
        operated = next(p for p in profiles if 2 in p["cycle"])
        assert operated["missing_cross_edges"] == 14
        assert operated["degree"] == 568
        assert K == W == Q(71, 70)
        assert current_f == Q(1, 568)
        c = operated["cycle"]
        # This is the concrete condition needed for D to equal the degree
        # lower bound on the marked rows; it is not assumed for other rows.
        assert all(not (c[i - 1] < 9 and c[(i + 1) % len(c)] < 9) for i in range(len(c)))
        type_zero_pairs = tuple(p for p in need if not r.sees(root, p[0]) and not r.sees(root, p[1]))
        assert type_zero_pairs == (inverse_pair,)
        exits = tuple(sorted(p for p, op in outputs.items()
                             if op["root"] == 2 and op["borrowed_pair"] == inverse_pair))
        assert len(exits) == 4 and len(set(exits)) == 4 and t in exits
        assert all(r.pool_identity(p) is None for p in exits)
        withdrawals = []
        loss = Q(0)
        for p, identity in sorted(pools.items()):
            col = r.full_column(p)
            H = col["H"]
            delta = max(Q(0), H + r.h - 1)
            lam = delta / H if H else Q(0)
            f = outputs[p]["beta"] / W
            removed = lam * f
            assert lam > Q(1, 21) and lam <= r.h and removed > 0
            assert H >= Q(3 * r.N, 4 * (r.N - 2))
            pool_columns.add(p)
            loss += removed
            withdrawals.append({"actual_target_id": core.digest(p), "support": name,
                                "group_id": identity["group_id"], "H": str(H),
                                "lambda": str(lam), "current_edge_weight": str(f),
                                "true_withdrawal": str(removed)})
        increment = loss / 4
        assert increment <= r.h * beta / W
        assert 1 - loss + 4 * increment == 1
        marked.append({
            "actual_source_id": core.digest(s), "actual_source": core.row_description(s),
            "unique_support_signature": name, "inverse_block": inverse_pair,
            "original_K": str(K), "complete_W": str(W),
            "full_actual_forward_edge_count": len(outputs),
            "all_odd_channel_profiles": profiles, "withdrawals": withdrawals,
            "combined_actual_loss": str(loss), "increment_at_shared_column": str(increment),
            "outside_exits": [{"target_id": core.digest(p), "actual_target": core.target_description(p)} for p in exits],
            "one_actual_row_conservation": True,
        })
    assert len(marked) == 4 and len(seen_sources) == 4
    assert support_counter == {"b": 2, "c": 2}
    assert len(pool_columns) == 8
    increment = sum((Q(z["increment_at_shared_column"]) for z in marked), Q(0))
    final = complete["H"] + increment
    assert increment > Q(4, 21 * (16 * r.N - 72))
    assert increment <= 4 * r.h * Q(1, 14 * r.N)
    assert complete["S0"] == Q(8, 7 * r.N) == Q(1, 35)
    assert complete["SK"] == 0
    assert increment < complete["S0"] and final < 1
    # Audit every unchanged current channel and every original K/W value.
    repair_record = r.column_records[core.digest(t)]
    created_records = []
    retained_records = []
    for channel in repair_record["all_current_inverse_channels"]:
        assert Q(channel["baseline"]) > 0
        assert channel["usable_directions"] == channel["original_qualified_directions"]
        if channel["actual_even_cycle"] == R:
            assert channel["usable_directions"] == 64
            created_records.append(channel)
            for slot in channel["slots"]:
                operated = next(p for p in slot["all_odd_channel_profiles"] if 2 in p["cycle"])
                assert operated["missing_cross_edges"] == 14
                assert Q(slot["original_K"]) == Q(71, 70)
                assert Q(slot["complete_W"]) >= Q(71, 70)
        else:
            retained_records.append(channel)
            assert channel["usable_directions"] == 80
            assert Q(channel["baseline"]) == Q(10, 77)
            for slot in channel["slots"]:
                operated = next(p for p in slot["all_odd_channel_profiles"] if 2 in p["cycle"])
                assert operated["missing_cross_edges"] == 2
                assert operated["degree"] == 616
                assert Q(slot["original_K"]) == Q(slot["complete_W"]) == Q(11, 10)
    assert len(created_records) == 1 and len(retained_records) == 6
    assert len(r.column_records) == 9
    result = {
        "status": "PASS focused distinct-source reconstruction; one graph only",
        "graph": {"N": r.N, "q": graph_input["q"], "n": r.n},
        "imports": "Standard library and this reviewer's hash-verified frozen independent core; no author/reviewer implementation or results",
        "actual_repair_target_id": core.digest(t), "actual_repair_target": core.target_description(t),
        "globally_deduplicated_marked_actual_rows": marked,
        "marked_actual_row_count": len(marked), "marked_counts_by_support": dict(support_counter),
        "distinct_actual_withdrawal_columns": len(pool_columns),
        "baseline": str(complete["H"]), "true_combined_increment": str(increment),
        "final_load": str(final), "S_0": str(complete["S0"]),
        "S_K": str(complete["SK"]), "S_W": str(complete["SW"]),
        "all_complete_column_ledgers": r.column_records,
        "counts": {"actual_columns": len(r.column_records), "unique_actual_profile_rows": r.profile_calls,
                   "unique_actual_inverse_rows": len(r.rows_seen), "actual_inverse_slots": r.all_slots,
                   "forward_inverse_identity_checks": r.forward_inverse_checks,
                   "graph_orders": 1, "focused_additional_repair_columns": 1, "optional_sweeps": 0},
        "limits": ["Finite checks do not prove the all-N inequalities", "No complete theta-carrier or three-branch theorem is claimed by this reconstruction"],
    }
    raw = (json.dumps(result, indent=2) + "\n").encode()
    packed = gzip.compress(raw, compresslevel=9, mtime=0)
    assert gzip.decompress(packed) == raw
    Path(args.output).write_bytes(packed)
    summary = {k: result[k] for k in ("status", "graph", "actual_repair_target_id", "marked_actual_row_count", "marked_counts_by_support", "distinct_actual_withdrawal_columns", "baseline", "true_combined_increment", "final_load", "S_0", "S_K", "S_W", "counts")}
    summary["marked_rows"] = [{k: z[k] for k in ("actual_source_id", "unique_support_signature", "original_K", "complete_W", "full_actual_forward_edge_count", "combined_actual_loss", "increment_at_shared_column")} for z in marked]
    summary["raw_result_sha256"] = hashlib.sha256(raw).hexdigest()
    summary["raw_result_bytes"] = len(raw)
    summary["gzip_sha256"] = hashlib.sha256(packed).hexdigest()
    summary["gzip_bytes"] = len(packed)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
