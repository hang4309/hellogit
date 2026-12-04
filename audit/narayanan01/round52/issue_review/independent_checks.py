#!/usr/bin/env python3
"""Independent bounded issue audit. No production imports or graph-order search."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations, permutations
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent

def edge(a, b):
    return tuple(sorted((a, b)))

def cycle_edges(c):
    return {edge(c[i], c[(i+1) % len(c)]) for i in range(len(c))}

def canon(c):
    c = tuple(c)
    return min(c[i:] + c[:i] for i in range(len(c)))

def connected(vertices, edges):
    vertices = set(vertices)
    if not vertices:
        return True
    seen = {min(vertices)}
    while True:
        new = seen | {b for a in seen for b in vertices if edge(a, b) in edges}
        if new == seen:
            return seen == vertices
        seen = new

def induced_cycle(vertices, edges):
    vertices = set(vertices)
    return all(sum(edge(v,u) in edges for u in vertices if u != v) == 2
               for v in vertices) and connected(vertices, edges)

def i_outputs(cycles, matching, edges):
    rows = []
    for channel, cyc in enumerate(cycles):
        for pos, root in enumerate(cyc):
            path = list(cyc[pos+1:] + cyc[:pos])
            for pair in matching:
                for a,b in (pair, pair[::-1]):
                    legal = edge(path[0], a) in edges and edge(path[-1], b) in edges
                    if legal:
                        c = canon(path + [b,a])
                        for directed in (c, canon(c[::-1])):
                            remaining = tuple(p for p in matching if p != pair)
                            U = {root} | {v for p in remaining for v in p}
                            retained = [q for j,q in enumerate(cycles) if j != channel]
                            collision = (len(U) >= 5 and induced_cycle(U, edges)
                                         and all(len(q) >= 5 and induced_cycle(q, edges) for q in retained)
                                         and tuple(sorted(U)) < min(tuple(sorted(q)) for q in retained))
                            rows.append((channel, root, pair, directed, remaining, collision))
    return rows

def check_handoffs():
    checks = []
    for manifest in ("INPUT_SHA256SUMS.txt", "SOURCE_SHA256SUMS.txt"):
        for line in (HERE/manifest).read_text().splitlines():
            expected, name = line.split("  ", 1)
            actual = hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
            checks.append({"path": name, "sha256": actual, "match": actual == expected})
    assert all(c["match"] for c in checks)
    return {"verified_files": len(checks), "mismatches": []}

def issue_inventory():
    intake = HERE.parent/"intake"
    out = []
    for n in range(20,28):
        issue = json.loads((intake/f"issue_{n}.json").read_text())["structuredContent"]["issue"]
        comments = json.loads((intake/f"comments_{n}.json").read_text())["structuredContent"]["comments"]
        assert issue["comments"] == len(comments) == 0
        out.append({"number": n, "state": issue["state"], "declared_comments": issue["comments"],
                    "retrieved_comments": len(comments), "title": issue["title"]})
    inv = json.loads((intake/"new_issues.json").read_text())["structuredContent"]["issues"]
    return {"reviewed": out, "search_issue_numbers": [r["issue_number"] for r in inv],
            "highest_returned_issue": max(r["issue_number"] for r in inv)}

def hygiene():
    tracked = subprocess.check_output(["git", "ls-files", "*.md"], cwd=ROOT, text=True).splitlines()
    controls = []
    for name in tracked:
        data = (ROOT/name).read_bytes()
        hits = [{"byte": b, "count": data.count(bytes([b]))} for b in (8,12,13) if bytes([b]) in data]
        if hits:
            controls.append({"path": name, "hits": hits})
    sources = ["HANDOFF.md"] + [p.as_posix() for p in Path("research").glob("NARAYANAN_01*.md")]
    bad = []
    for name in sources:
        text = (ROOT/name).read_text()
        for token in ("\\`", "\\n- "):
            for i,line in enumerate(text.splitlines(), 1):
                if token in line:
                    bad.append({"path": name, "line": i, "token": token, "text": line})
    assert not bad
    return {"controls": controls, "mutable_escape_hits": bad}

def issue24_c4():
    cycle = (0,1,2,3)
    root_neighbors = {0,1}
    shortest_distance_three_pairs = [p for p in combinations(cycle,2)
        if min(abs(p[0]-p[1]), 4-abs(p[0]-p[1])) == 3]
    blocks = set()
    for direction in (cycle, cycle[::-1]):
        for j in range(4):
            arc = tuple(direction[(j+k)%4] for k in range(4))
            if arc[0] in root_neighbors and arc[3] in root_neighbors:
                blocks.add(tuple(sorted(arc[1:3])))
    w = 1/(Q(4)*3*Q(2,3))
    assert shortest_distance_three_pairs == [] and blocks == {(2,3)}
    assert 2*w == Q(1,4)
    return {"shortest_distance_three_pairs": shortest_distance_three_pairs,
            "actual_three_edge_arc_blocks": sorted(blocks), "inverse_directions": 2,
            "I_edge_weight": str(w), "I_load": str(2*w), "old_definition_total_load": str(1+2*w)}

def issue25_thresholds():
    # The cross-multiplied difference is (6k-1)(2m-3)-2, >=85.
    lower = (6*5-1)*(2*3-3)-2
    phi = 13*Q(4,2*(4-1))
    A = phi+Q(6,10)
    sigma = 5/A
    threshold = Q(5,9)
    assert lower == 85 and sigma == Q(75,139) and sigma < threshold
    return {"cross_multiplied_difference_min_for_k_ge5_m_ge3": lower,
            "m31_k5_K_threshold": str(1+Q(60,61)), "round25_threshold": str(Q(61,59)),
            "k5_m3_E13C4_phi": str(phi), "A": str(A), "sum_inverse_A": str(sigma),
            "comparison_threshold": str(threshold), "R28_surplus": str(Q(6,5)*sigma),
            "uniform_surplus": str(Q(2,3)), "actual_row_in_gap_constructed": False}

def issue26_counterexample():
    cycles = [tuple(range(5))] + [tuple(range(a,a+5)) for a in (11,16,21,26)]
    matching = ((5,6),(7,8),(9,10))
    vertices = set(range(31))
    F = set().union(*(cycle_edges(c) for c in cycles)) | set(matching) | {(8,9)}
    for cyc in cycles:
        F |= {edge(x,y) for x in cyc for p in matching for y in p}
    F -= {(0,8),(0,9)}
    assert connected(vertices,F)
    assert all(induced_cycle(c,F) for c in cycles)
    assert cycle_edges((1,5,6)) <= F
    rows = i_outputs(cycles,matching,F)
    ledger = []
    for i,cyc in enumerate(cycles):
        r = sum(edge(v,w) not in F for v in cyc for p in matching for w in p)
        z = u = 0
        for j,v in enumerate(cyc):
            x,y = cyc[(j-1)%len(cyc)],cyc[(j+1)%len(cyc)]
            for a,b in matching:
                for cross in (((x,a),(y,b)),((x,b),(y,a))):
                    missing = sum(edge(*p) not in F for p in cross)
                    z += missing > 0
                    u += missing == 2
        d = sum(row[0] == i for row in rows)
        ell = max(0,4*len(cyc)*len(matching)-4*r)
        assert 2*r == z+u and d == 4*len(cyc)*len(matching)-2*z
        ledger.append({"channel": i+1,"r":r,"z":z,"u":u,"d":d,"ell":ell})
    identities = {(r[1],r[3],r[4],r[0]) for r in rows}
    assert len(identities) == len(rows)
    coll = [r for r in rows if r[-1]]
    W = Q(len(rows),12)
    K = Q(sum(r["ell"] for r in ledger),12)
    B = Q(len(coll),12)
    assert W == K == Q(73,3) and B == Q(1,3)
    assert len(coll) == 4 and {r[1] for r in coll} == {0} and {r[2] for r in coll} == {(5,6)}
    return {"channel_ledger":ledger,"I_edge_weight":"1/12","actual_outputs":len(rows),
            "duplicate_identities":len(rows)-len(identities),"collision_outputs":len(coll),
            "collision_even_cycles":[r[3] for r in coll],"W":str(W),"K":str(K),"B":str(B),
            "surplus_domination_false": W-K < B, "R27_loss":str(Q(2,5)*B),
            "row_surplus":str(W-1),"R27_actual_condition_holds":Q(2,5)*B <= W-1}

def current_r18_false_placement():
    e = 18
    R = tuple(range(e))
    S = tuple(range(e,e+5))
    F = cycle_edges(R) | {edge(*p) for p in combinations(S,2)}
    G_cross = {edge(e+j,2*j+d) for j in range(5) for d in (0,2)}
    F |= {edge(r,s) for r in R for s in S} - G_cross
    odd = (18,14,15,16,17,0,1,2,3,4,5,6,7,8,9,10,11)
    even = (13,19,12,20)
    matching = ((21,22),)
    mixed_triangle = (13,19,20)
    assert cycle_edges(odd) <= F and cycle_edges(even) <= F
    assert cycle_edges(mixed_triangle) <= F and edge(21,22) in F
    assert set(odd) | set(even) | {21,22} == set(range(23))
    assert len(set(odd)&set(even)) == 0
    r = sum(edge(v,w) not in F for v in odd for w in matching[0])
    A = Q(2,3)+Q(e,2*(e-1))
    K = max(Q(0),1-Q(r,len(odd)))/A
    chords = {p for p in combinations(odd,2) if edge(*p) in F and edge(*p) not in cycle_edges(odd)}
    assert all(18 in p for p in chords)
    h = sum(edge(even[(j-1)%4],even[(j+1)%4]) in F for j in range(4))
    C = Q(h,7*e-1)
    Gamma = K+C
    outputs = i_outputs([odd],matching,F)
    # This helper's collision test has no retained odd support when k=1;
    # no collision can arise here because U has size one.
    assert r == 4 and K == Q(39,61) and h == 4 and Gamma == Q(5119,7625)
    assert Gamma < 1 and not set(even) <= set(S)
    return {"carrier_e":e,"R":R,"S":S,"G_cross_edges":sorted(G_cross),
            "D_source":{"odd":odd,"matching":[[12,13],[19,20],[21,22]]},
            "mixed_P_target":{"root":12,"triangle":mixed_triangle,"odd":odd,"matching":matching},
            "actual_C_inverse":{"odd":odd,"even":even,"matching":matching},
            "r":r,"claimed_lower_bound_2e_minus6":2*(e-3),"A":str(A),"K":str(K),
            "S_contribution":"0","P_contribution":"0","C":str(C),"Gamma":str(Gamma),
            "nonqualification_still_true":Gamma < 1,"I_output_degree":len(outputs),
            "even_cycle_inside_S":set(even) <= set(S)}

def issue27_arithmetic():
    q=28
    phi=Q(3*q,q-1)
    A=phi+Q(q,2*(q-1))
    assert 4*(q-1)-(q-1)*phi == 24
    assert 4*(q-1)-(q-1)*A == 10
    return {"q":q,"Phi":str(phi),"A":str(A),"wrong_Phi_threshold":24,
            "correct_A_threshold":10,"r_lower_bound":q-10}

def original_contract():
    src=(ROOT/"Narayanan01.lean").read_text()
    sha=hashlib.sha256(src.encode()).hexdigest()
    assert sha == "7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
    assert "def Conjecture : Prop :=" in src and "1 ≤ n" in src
    assert "∀ i : Fin (n - 1)" in src and "SimpleGraph (Fin n)" in src
    assert "lean_lib Narayanan01" in (ROOT/"lakefile.lean").read_text()
    assert "branches: [narayanan-01-20261201]" in (ROOT/".github/workflows/narayanan-research.yml").read_text()
    F = {(0,2)}
    G = {(0,1),(1,2)}
    orders = [p for p in permutations(range(3)) if all(edge(p[i],p[i+1]) in G for i in range(2))]
    legal = [p for p in permutations(range(3)) if all(i == p[i] or edge(i,p[i]) in G for i in range(3))]
    assert orders == [(0,1,2),(2,1,0)] and len(legal) == 3 and edge(0,2) not in G
    return {"source_sha256":sha,"Conjecture_kind":"definition, not theorem",
            "path3_forward_reverse_distinct":orders,"path3_permanent":len(legal),
            "closing_edge_absent":True,"complement_edges":sorted(F),
            "target_registered":True,"research_branch_trigger_present":True}

def main():
    result={"head":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
            "handoffs":check_handoffs(),"issues":issue_inventory(),"hygiene":hygiene(),
            "issue23_triangle_new_even_length":3+1,"issue24_C4":issue24_c4(),
            "issue25_thresholds":issue25_thresholds(),"issue26_counterexample":issue26_counterexample(),
            "current_R18_false_placement":current_r18_false_placement(),
            "issue27_normalization":issue27_arithmetic(),"original_contract":original_contract()}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
