#!/usr/bin/env python3
"""R53 reviewer checks: fresh inputs, literal named graphs, exact arithmetic.

No author checker is imported. No graph-order or parameter sweep is performed.
All executed constructions below are the fixed cases already named in the
issues, plus one e=18 inverse testing a literal statement of ROUND26.
"""
from collections import Counter
from fractions import Fraction as Fq
from itertools import combinations, permutations
from pathlib import Path
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE_HEAD = "9e84591563543285c5bdbc82bc2cc1e2b24a1411"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def payload(o):
    if isinstance(o, list):
        return o
    if "result" in o:
        return payload(o["result"])
    if o.get("status") == "fulfilled":
        return payload(o["value"])
    if "issue" in o:
        return o["issue"]
    if "comments" in o and isinstance(o["comments"], list):
        return o["comments"]
    if isinstance(o.get("content"), str):
        try:
            return json.loads(o["content"])
        except json.JSONDecodeError:
            return o["content"]
    if isinstance(o.get("structuredContent"), dict):
        return payload(o["structuredContent"])
    return o


def read_payload(p):
    return payload(json.loads(p.read_text()))


def verify_manifest(path):
    rows = []
    for line in path.read_text().splitlines():
        expected, name = line.split("  ", 1)
        actual = sha(ROOT / name)
        rows.append({"path": name, "expected": expected, "actual": actual})
        assert actual == expected, name
    return {"path": str(path.relative_to(ROOT)), "verified": len(rows), "mismatches": []}


def intake():
    old = ROOT / "audit/narayanan01/round52/intake"
    last = ROOT / "audit/narayanan01/round52/remote_ci_review/intake_refresh"
    result = []
    for n in range(20, 28):
        new = read_payload(HERE / f"github_reads/issue_{n}.json")
        before = read_payload(old / f"issue_{n}.json")
        final = read_payload(last / f"issue_{n}.json")
        comments = read_payload(HERE / f"github_reads/comments_{n}.json")
        old_comments = read_payload(old / f"comments_{n}.json")
        last_comments = read_payload(last / f"comments_{n}.json")
        fields = ("body", "title", "state", "updated_at", "comments")
        first_same = all(new[k] == before[k] for k in fields)
        final_same = all(new[k] == final[k] for k in fields)
        assert first_same and final_same
        assert new["comments"] == 0 and comments == old_comments == last_comments == []
        result.append({"number": n, "state": new["state"], "updated_at": new["updated_at"],
                       "body_sha256": hashlib.sha256(new["body"].encode()).hexdigest(),
                       "body_and_embedded_addenda_unchanged_vs_R52_initial": first_same,
                       "body_and_embedded_addenda_unchanged_vs_R52_final": final_same,
                       "complete_comment_arrays_unchanged": True, "comments": 0})
    listing = read_payload(HERE / "github_reads/all_repo_issues_page1.json")
    assert isinstance(listing, list) and len(listing) < 100
    numbers = sorted(x["number"] for x in listing if "pull_request" not in x)
    original_listing = read_payload(old / "new_issues.json")["issues"]
    prior_numbers = sorted(x["issue_number"] for x in original_listing)
    assert numbers == prior_numbers
    return {"issues": result, "REST_collection_returned": len(listing),
            "REST_page_size": 100, "repository_issue_numbers": numbers,
            "highest_issue": max(numbers), "new_numbers_vs_R52": [],
            "comments_tool_contract": "fetch_issue_comments fetches across all pages"}


def edge(a, b):
    return min(a, b), max(a, b)


def edges(c):
    return {edge(c[i-1], c[i]) for i in range(len(c))}


def directed(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def connected(V, E):
    V = set(V)
    reached = {min(V)}
    while True:
        nxt = reached | {v for v in V if any(edge(v, x) in E for x in reached)}
        if nxt == reached:
            return reached == V
        reached = nxt


def induced_odd_cycle(V, E):
    V = set(V)
    return len(V) >= 5 and len(V) % 2 == 1 and connected(V, E) and all(
        sum(edge(v, w) in E for w in V - {v}) == 2 for v in V)


def exact_pool_test(v, matching, retained, E):
    U = {v} | {x for p in matching for x in p}
    if not induced_odd_cycle(U, E):
        return False
    if not all(induced_odd_cycle(c, E) for c in retained):
        return False
    if retained and tuple(sorted(U)) >= min(tuple(sorted(c)) for c in retained):
        return False
    path_nodes = U - {v}
    ends = sorted(x for x in path_nodes if sum(edge(x, y) in E for y in path_nodes - {x}) == 1)
    if len(ends) != 2 or any(edge(v, x) not in E for x in ends):
        return False
    path = [ends[0]]
    while len(path) < len(path_nodes):
        nxt = [x for x in path_nodes - set(path) if edge(x, path[-1]) in E]
        if len(nxt) != 1:
            return False
        path.append(nxt[0])
    return {edge(path[i], path[i+1]) for i in range(0, len(path), 2)} == set(matching)


def i_targets(cycles, matching, E):
    ans = []
    for ch, cyc in enumerate(cycles):
        for j, v in enumerate(cyc):
            path = tuple(cyc[j+1:] + cyc[:j])
            for p in matching:
                rest = tuple(q for q in matching if q != p)
                retained = tuple(c for i, c in enumerate(cycles) if i != ch)
                for a, b in (p, p[::-1]):
                    if edge(path[-1], a) not in E or edge(b, path[0]) not in E:
                        continue
                    c = path + (a, b)
                    for d in (directed(c), directed(c[::-1])):
                        ans.append({"channel": ch, "root": v, "borrowed": p, "even": d,
                                    "matching": rest, "retained": tuple(map(directed, retained)),
                                    "pool": exact_pool_test(v, rest, retained, E)})
    identities = [(x["root"], x["even"], x["matching"], x["retained"]) for x in ans]
    assert len(identities) == len(set(identities)), "duplicate actual I target"
    return ans


def r_count(c, M, E):
    return sum(edge(v, a) not in E for v in c for p in M for a in p)


def issue26():
    cycles = [tuple(range(5))] + [tuple(range(a, a+5)) for a in (11, 16, 21, 26)]
    M = ((5, 6), (7, 8), (9, 10))
    E = set(M) | {(8, 9)}
    for c in cycles:
        E |= edges(c)
        E |= {edge(v, a) for v in c for p in M for a in p}
    E -= {(0, 8), (0, 9)}
    assert connected(range(31), E)
    assert all(induced_odd_cycle(c, E) for c in cycles)
    assert edges((1, 5, 6)) <= E
    actual = i_targets(cycles, M, E)
    degrees = [sum(t["channel"] == i for t in actual) for i in range(5)]
    rs = [r_count(c, M, E) for c in cycles]
    weight = Fq(1, 12)
    W = len(actual) * weight
    K = sum(max(Fq(0), 3 - Fq(r, 5)) / Fq(3, 5) for r in rs)
    collisions = [t for t in actual if t["pool"]]
    B = len(collisions) * weight
    assert degrees == [52, 60, 60, 60, 60]
    assert W == K == Fq(73, 3) and len(collisions) == 4 and B == Fq(1, 3)
    assert all(t["root"] == 0 and t["borrowed"] == (5, 6) for t in collisions)
    return {"source_cover_has_no_triangles": True, "ambient_triangle": [1, 5, 6],
            "missing_cross_counts": rs, "channel_degrees": degrees,
            "distinct_actual_I_outputs": len(actual), "K": str(K), "complete_W": str(W),
            "collision_targets": collisions, "B": str(B), "W_minus_K": str(W-K),
            "old_33_1_false": W-K < B, "R27_loss": str(Fq(2, 5)*B),
            "W_minus_one": str(W-1), "R27_exact_condition_holds": Fq(2, 5)*B <= W-1}


def issue24():
    cycles = [(0, 1, 2)] + [tuple(range(a, a+5)) for a in (9, 14, 19, 24)]
    M = ((3, 4), (5, 6), (7, 8))
    E = set(M) | edges((0, 5, 6, 7, 8))
    for c in cycles:
        E |= edges(c)
        for v in c:
            if v != 0:
                E |= {edge(v, a) for p in M for a in p}
    E |= edges((1, 2, 3, 4))
    assert induced_odd_cycle((0, 5, 6, 7, 8), E)
    assert exact_pool_test(0, ((5, 6), (7, 8)), cycles[1:], E)
    cyc = (1, 2, 3, 4)
    legal_blocks = []
    for i in range(4):
        p = cyc[i], cyc[(i+1) % 4]
        rest = tuple(cyc[(i+j) % 4] for j in range(2, 4))
        if edge(0, rest[0]) in E and edge(0, rest[-1]) in E:
            legal_blocks.append(tuple(sorted(p)))
    K = sum(max(Fq(0), 3 - Fq(r_count(c, M, E), len(c))) /
            Fq(len(c)+1, 2*len(c)) for c in cycles)
    w = Fq(1, 4*3) / Fq(2, 3)
    assert legal_blocks == [(3, 4)] and K >= 20 and w == Fq(1, 8)
    return {"named_graph_vertices": 29, "borrowed_block": [3, 4], "legal_blocks": legal_blocks,
            "shortest_distance_three_pairs_on_C4": [], "actual_three_edge_arc": [2, 3, 4, 1],
            "original_K_of_actual_inverse": str(K), "old_I_edge_weight": str(w),
            "old_I_directions": 2, "old_I_load": str(2*w),
            "two_old_rule_zero_domino_directions_total": "1", "old_rule_total": str(1+2*w)}


def r14_edges():
    R = tuple(range(18))
    S = tuple(range(18, 23))
    missing = {edge(18+j, 2*j+d) for j in range(5) for d in (0, 2)}
    E = edges(R) | {edge(a, b) for a, b in combinations(S, 2)}
    E |= {edge(a, b) for a in R for b in S} - missing
    return E, missing


def historical_c_inverses_and_new_r26_defect():
    E, missing = r14_edges()
    odd = (18, 14, 15, 16, 17, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)
    old_pair = ((21, 22),)
    A = Fq(2, 3) + Fq(18, 34)
    r = r_count(odd, old_pair, E)
    K = max(Fq(0), 1-Fq(r, 17)) / A
    C = Fq(4, 125)
    Gamma = K+C
    witnesses = []
    triangle = (13, 19, 20)
    for i in range(3):
        c4 = triangle[:i+1] + (12,) + triangle[i+1:]
        assert edges(c4) <= E
        assert all(edge(c4[j-1], c4[(j+1) % 4]) in E for j in range(4))
        assert not set(c4) <= set(range(18, 23))
        witnesses.append(c4)
    assert edges(odd) <= E and r == 4 and K == Fq(39, 61)
    assert Gamma == Fq(5119, 7625) < 1
    actual_degree = len(i_targets([odd], old_pair, E))
    assert actual_degree == 56
    # A different, legal V-R inverse invalidates only the quoted adjacency sentence.
    qvr = (18,) + tuple(range(1, 17))
    mvr = ((0, 17),)
    retained_c4 = (19, 20, 21, 22)
    assert edges(qvr) <= E and edges(retained_c4) <= E and (0, 17) in E
    assert set(qvr) | set(retained_c4) | {0, 17} == set(range(23))
    assert len(qvr) + len(retained_c4) + 2 == 23
    vr_targets = i_targets([qvr], mvr, E)
    assert any(t["root"] == 18 and t["even"] == tuple(range(18)) for t in vr_targets)
    rvr = r_count(qvr, mvr, E)
    assert edge(18, 0) in missing and edge(18, 17) in E
    assert rvr == 31 and rvr >= 2*(18-3)
    kvr = max(Fq(0), 1-Fq(rvr, 17)) / A
    assert kvr == 0 and len(vr_targets) == 2
    current_r26 = (ROOT / "research/NARAYANAN_01_ROUND26.md").read_text()
    assert "The root v is F-adjacent to a,b for this inverse" in current_r26
    return {"R52_repaired_C_inverses": {"odd": odd, "matching": old_pair, "C4_tours": witnesses,
                    "r": r, "A": str(A), "K": str(K), "S": "0", "P": "0", "C": str(C),
                    "Gamma": str(Gamma), "actual_I_degree": actual_degree,
                    "correct_upper_Gamma": str(1/A+C)},
            "R53_new_R26_supporting_statement_defect": {"root": 18, "borrowed_pair": [0, 17],
                    "odd": qvr, "retained_C4": retained_c4, "missing_F_edge": [0, 18],
                    "legal_target_root": 18, "legal_target_even": list(range(18)),
                    "r": rvr, "valid_lower_bound": 30, "K": str(kvr), "C": str(C),
                    "Gamma": str(C), "actual_I_outputs": vr_targets,
                    "severity": "P2 supporting placement statement; inequality and exclusion unaffected"}}


def arithmetic():
    k, m = 5, 31
    lhs = 1 + Fq(12*k, 2*m-1)
    rhs = Fq(2*m-1, 2*m-3)
    A = 13*Fq(4, 6) + Fq(6, 10)
    inv_sum = 5/A
    assert lhs == Fq(121, 61) and rhs == Fq(61, 59) and lhs > rhs
    assert inv_sum == Fq(75, 139) < Fq(5, 9)
    q = 28
    phi = Fq(3*q, q-1)
    full_A = phi + Fq(q, 2*(q-1))
    wrong = 4*(q-1) - (q-1)*phi
    right = 4*(q-1) - (q-1)*full_A
    assert wrong == 24 and right == 10
    return {"issue23_triangle_output_length": 4,
            "issue25_K_threshold": str(lhs), "R25_K_threshold": str(rhs),
            "issue25_cross_product_form": "(6k-1)(2m-3)-2", "minimum_at_k5_m3": 85,
            "issue25_thirteen_C4_A": str(A), "sum_inv_A": str(inv_sum),
            "W_surplus_R28": str(Fq(6, 5)*inv_sum), "W_surplus_uniform": "2/3",
            "actual_source_in_strict_gap_not_claimed": True,
            "issue27_q": q, "issue27_Phi": str(phi), "issue27_A": str(full_A),
            "wrong_threshold": str(wrong), "correct_threshold": str(right)}


def source_hygiene_and_contracts():
    tracked = subprocess.check_output(["git", "ls-files", "*.md"], cwd=ROOT, text=True).splitlines()
    control_hits = []
    for name in tracked:
        b = (ROOT/name).read_bytes()
        bad = {str(c): b.count(bytes([c])) for c in (8, 12, 13) if bytes([c]) in b}
        if bad:
            control_hits.append({"path": name, "control_bytes": bad})
    assert len(control_hits) == 4 and all(sum(x["control_bytes"].values()) == 1 for x in control_hits)
    sources = [ROOT / "HANDOFF.md"] + sorted((ROOT / "research").glob("NARAYANAN_01*.md"))
    literal_hits = []
    for path in sources:
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if "\\`" in line or "\\n- " in line:
                literal_hits.append({"path": str(path.relative_to(ROOT)), "line": n, "text": line})
    assert not literal_hits
    source = (ROOT / "Narayanan01.lean").read_text()
    assert sha(ROOT / "Narayanan01.lean") == "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
    assert "def Conjecture : Prop :=" in source and "∀ i : Fin (n - 1)" in source
    assert "SimpleGraph (Fin n)" in source and "1 ≤ n" in source
    assert "lean_lib Narayanan01" in (ROOT / "lakefile.lean").read_text()
    workflow = (ROOT / ".github/workflows/narayanan-research.yml").read_text()
    assert "branches: [narayanan-01-20261201]" in workflow
    assert "build-args: Narayanan01 Narayanan44RootWord" in workflow
    assert "audit/narayanan01/lean_axioms.lean" in workflow
    G = {(0, 1), (1, 2)}
    ham = [p for p in permutations(range(3)) if all(edge(p[i], p[i+1]) in G for i in range(2))]
    perm = [p for p in permutations(range(3)) if all(p[i] == i or edge(i, p[i]) in G for i in range(3))]
    assert ham == [(0, 1, 2), (2, 1, 0)] and len(perm) == 3
    followup = json.loads((ROOT / "audit/narayanan01/round52/issue_review/historical_corrections_followup.json").read_text())
    unchanged_corrections = {p: sha(ROOT/p) == h for p, h in followup["source_hashes"].items()}
    assert all(unchanged_corrections.values())
    return {"mutable_source_files_scanned": len(sources), "mutable_escape_hits": literal_hits,
            "frozen_control_byte_exceptions": control_hits,
            "original_Lean_SHA256": sha(ROOT / "Narayanan01.lean"),
            "original_conjecture_is_definition": True, "Hamilton_orders_path3": ham,
            "permanent_path3": len(perm), "path3_closing_edge_absent": True,
            "R52_F1_F2_corrections_unchanged": unchanged_corrections,
            "Main_Lean_SHA256": sha(ROOT / "Main.lean")}


def issue20_archival_ci():
    base = ROOT / "audit/narayanan01/round51_resumed/issues/retrieved"
    jobs = read_payload(base / "issue20_jobs.envelope.json")["jobs"]
    log = read_payload(base / "issue20_logs.envelope.json")
    assert len(jobs) == 1
    job = jobs[0]
    assert job["id"] == 144974024243 and job["run_id"] == 47313344339
    assert job["head_sha"] == "fdd33b81fcf151e9174118bbe93706e3501a25a8"
    assert job["status"] == "completed" and job["conclusion"] == "success"
    expected = re.findall(r"#print axioms (Narayanan01\.[A-Za-z0-9_]+)",
                          (ROOT / "audit/narayanan01/lean_axioms.lean").read_text())
    actual = re.findall(r"'(Narayanan01\.[A-Za-z0-9_]+)' depends on axioms: \[([^\]]*)\]", log)
    assert len(expected) == len(actual) == 11 and {x[0] for x in actual} == set(expected)
    assert all(set(a.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"} for _, a in actual)
    assert sha(ROOT / "Narayanan01.lean") in log and job["head_sha"] in log
    assert "Replayed Narayanan01" in log
    return {"run": job["run_id"], "job": job["id"], "head": job["head_sha"],
            "conclusion": job["conclusion"], "source_hash_bound_in_log": True,
            "axiom_closures": actual, "original_target_status": "Replayed Narayanan01",
            "fresh_local_original_target_compilation_claimed": False}


def main():
    manifests = [verify_manifest(HERE/name) for name in
                 ("INPUT_SHA256SUMS.txt", "ADDITIONAL_INPUT_SHA256SUMS.txt", "SOURCE_SHA256SUMS.txt")]
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    assert head == BASE_HEAD
    result = {"initial_head": head, "verified_input_manifests": manifests,
              "fresh_intake_comparison": intake(), "issue24_literal_C4": issue24(),
              "issue26_literal_original_domain_counterexample": issue26(),
              "historical_and_new_inverse_checks": historical_c_inverses_and_new_r26_defect(),
              "exact_arithmetic": arithmetic(), "source_and_target_contract": source_hygiene_and_contracts(),
              "issue20_archival_evidence_reparse": issue20_archival_ci(),
              "scope": "Named finite controls and exact comparisons; no graph-order sweep, no Lean execution, no new theorem."}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
