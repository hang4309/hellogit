#!/usr/bin/env python3
"""Reviewer-owned symbolic reconstruction for the frozen even Y / O-M67 proof.

Only literal pinned DFA data is parsed; no author checker/observations are read.
There is no SG evaluator, recursive tree, numeric sweep, old program, or CI.
The affine parameter is even c>=4; d is an exact alias for c-1.
"""
from __future__ import annotations
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

PIN = "40ef6b9aef3663d4e1efbb1dd70541d7291ef0de"
MANUSCRIPT_SHA = "11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64"
COMPANION_SHA = "e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_D4_U1_OBSTRUCTION.md": "144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md": "c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_D4_O_TWO_REDUCTION.md": "04b742e5e4b7a846a7f11d65b3360bbf2b3077b12db3c5eeaf9d937d328405a8",
    "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "d74d3c34e46f2e85a2b13797eba62714806a74f36fc497dc422c57bb450266f9",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def subtract(x, y):
    return (x[0] - y[0], x[1] - y[1])


def affine(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return (0, node.value)
    if isinstance(node, ast.Name) and node.id in {"c", "d"}:
        return (1, 0 if node.id == "c" else -1)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        f = add if isinstance(node.op, ast.Add) else subtract
        return f(affine(node.left), affine(node.right))
    raise AssertionError(f"Not an allowed affine expression: {ast.dump(node)}")


def position(text):
    return tuple(affine(ast.parse(s.strip(), mode="eval").body)
                 for s in text.strip("() ").split(","))


def show_term(t):
    a, b = t
    if a == 0:
        return str(b)
    return ("c" if a == 1 else f"{a}*c") + (f"+{b}" if b > 0 else str(b) if b < 0 else "")


def show(p):
    return "(" + ",".join(map(show_term, p)) + ")"


def minimum(t):
    assert t[0] >= 0
    return 4 * t[0] + t[1]


def trim(p):
    while p and p[0] == (0, 0):
        p = p[1:]
    assert not p or minimum(p[0]) > 0
    return p


def operations(p):
    assert minimum(p[0]) > 0 and all(minimum(t) >= 0 for t in p)
    out = {}
    for i, term in enumerate(p):
        if minimum(term) > 0:
            child = p[:i] + (subtract(term, (0, 1)),) + p[i+1:]
            out[f"D{i+1}"] = trim(child)
        else:
            assert term == (0, 0), "Would require a separate boundary cell"
    for i in range(len(p)-1):
        out[f"M{i+1}{i+2}"] = p[:i] + (add(p[i], p[i+1]),) + p[i+2:]
    out["drop"] = p[:-1]
    return out


def groups(raw):
    out = {}
    for label, p in raw.items():
        out.setdefault(p, []).append(label)
    return out


def collision(p, q):
    if len(p) != len(q):
        return {"impossible": "different lengths", "lengths": [len(p), len(q)]}
    equations = [subtract(x, y) for x, y in zip(p, q)]
    nonzero_constants = [(i+1, b) for i, (a, b) in enumerate(equations) if not a and b]
    if nonzero_constants:
        return {"impossible": "nonzero constant coordinate", "witness": nonzero_constants[0]}
    variable = [(a, b) for a, b in equations if a]
    if not variable:
        raise AssertionError("An unmerged identical row remains")
    candidate = Fraction(-variable[0][1], variable[0][0])
    if any(a*candidate+b for a, b in equations):
        return {"impossible": "inconsistent affine equations", "candidate": str(candidate)}
    in_domain = candidate.denominator == 1 and candidate >= 4 and candidate.numerator % 2 == 0
    assert not in_domain, (show(p), show(q), candidate)
    return {"impossible": "unique solution outside even c>=4", "candidate": str(candidate)}


def table_from_manuscript(section):
    result = {}
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        if not re.match(r"^(D\d|M\d|drop)", fields[0]):
            continue
        labels = re.findall(r"D\d+|M\d+|drop", fields[0])
        tuples = re.findall(r"\(([^()]*,[^()]*)\)", fields[1])
        assert len(tuples) == 1, fields
        p = position(tuples[0])
        assert p not in result
        result[p] = labels
    return result


def load_dfa(text):
    assignments = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "TRANSITIONS":
                assignments[name] = ast.literal_eval(node.value)
            if name == "ACCEPTING":
                assert isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                assert node.value.func.id == "frozenset" and len(node.value.args) == 1
                assignments[name] = frozenset(ast.literal_eval(node.value.args[0]))
    transitions, accepting = assignments["TRANSITIONS"], assignments["ACCEPTING"]
    assert len(transitions) == 17 and all(len(row) == 2 for row in transitions)
    assert accepting == {0, 1, 2, 4, 10, 14, 16}
    return transitions, accepting


def walk(transitions, state, word):
    for letter in word:
        assert letter in "EN"
        state = transitions[state][letter == "N"]
    return state


def constant_word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return "".join("E"*b + "N" for a, b in p)


def profile(p, transitions, accepting):
    variable = [i for i, t in enumerate(p) if t[0]]
    assert len(variable) == 1
    i = variable[0]
    assert p[i][0] == 1
    u, v = constant_word(p[:i]), "N"+constant_word(p[i+1:])
    q = walk(transitions, 0, u)
    exponent = minimum(p[i])
    state = walk(transitions, q, "E"*exponent)
    orbit = []
    while state not in orbit:
        orbit.append(state)
        state = walk(transitions, state, "EE")
    cycle_start = orbit.index(state)
    assert cycle_start <= 1 and len(orbit)-cycle_start == 1
    final = [walk(transitions, s, v) for s in orbit]
    return {"u": u, "prefix_state": q, "initial_exponent": exponent,
            "run_states": orbit, "EE_cycle_starts": cycle_start,
            "EE_image_of_seed": walk(transitions, orbit[0], "EE"), "v": v,
            "final_states": final, "zero_by_orbit": [s in accepting for s in final]}


def instantiate(p, c):
    return tuple(a*c+b for a, b in p)


def transpose_increment(p):
    cumulative = list(itertools.accumulate(p))
    columns = [sum(r >= j for r in cumulative) for j in range(1, cumulative[-1]+1)]
    bottom_to_top = list(reversed(columns))
    return tuple(b-a for a, b in zip([0]+bottom_to_top, bottom_to_top))


def conjugation_check(p, expected):
    assert transpose_increment(p) == expected
    word = constant_word(tuple((0, n) for n in p))
    conjugate = word[::-1].translate(str.maketrans("EN", "NE"))
    assert conjugate == constant_word(tuple((0, n) for n in expected))
    return {"source": p, "target": expected, "word": word, "conjugate_word": conjugate}


def oae_check(p):
    cumulative = list(itertools.accumulate(p))
    rows_top = list(reversed(cumulative))
    columns_left = [sum(r >= j for r in cumulative) for j in range(1, cumulative[-1]+1)]
    assert all(n % 2 == 0 for n in rows_top[::2])
    assert all(n % 2 == 0 for n in columns_left[::2])
    return {"prefix": p, "rows_top_to_bottom": rows_top, "columns_left_to_right": columns_left,
            "canonical_word": constant_word(tuple((0, n) for n in p))}


def check_argument(term, lower, parity):
    assert minimum(term) >= lower and (minimum(term) % 2) == parity
    return {"argument": show_term(term), "whole_domain_minimum": minimum(term), "required_minimum": lower,
            "parity": "odd" if parity else "even", "parity_step": 2*term[0]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("/workspace/scratch/41e6a1a96562/open-math-research"))
    parser.add_argument("--proof-dir", type=Path, default=Path("/workspace/scratch/41e6a1a96562/om67_frozen_inputs"))
    parser.add_argument("--manuscript", type=Path)
    parser.add_argument("--companion", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("/workspace/scratch/41e6a1a96562/reviewer_om67/even_y_run"))
    args = parser.parse_args()
    manuscript_path = args.manuscript or args.proof_dir/"CRIM4_Q_O_M67_EVEN_REPLY.md"
    companion_path = args.companion or args.proof_dir/"CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md"
    assert git(args.repo, "rev-parse", "HEAD").decode().strip() == PIN
    raw_manuscript = manuscript_path.read_bytes()
    assert digest(raw_manuscript) == MANUSCRIPT_SHA
    manuscript = raw_manuscript.decode()
    raw_companion = companion_path.read_bytes()
    assert digest(raw_companion) == COMPANION_SHA
    companion = raw_companion.decode()
    assert COMPANION_SHA in manuscript
    sources = {}
    for name, expected in SOURCE_HASHES.items():
        raw = git(args.repo, "show", f"{PIN}:research/{name}")
        assert digest(raw) == expected
        assert (args.repo/"research"/name).read_bytes() == raw
        assert expected in manuscript
        sources[name] = raw.decode()

    # Bind actual source formulas, including restrictions which are material at
    # the least c=4. Accepted sources are premises, not programs to be rerun.
    f34 = sources["CRIM4_Q_D4_U1_OBSTRUCTION.md"]
    for exact in ("G(F_3(c))=2\\ (c\\text{ odd})", "G(F_3(c))=1\\ (c\\text{ even}),\\quad c\\ge1.",
                  "G(F_4(c))=2\\ (c\\text{ even}),\\quad c\\ge1."):
        assert exact in f34
    four = sources["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"]
    assert "(c even >=4,k=1)" in four and "with q>=0" in four
    assert "C=(1,1,0,0)" in four
    assert "Hence both restricted C-prefix F families are SG 2 for every q>=0." in four
    previous = sources["CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md"]
    assert "G(A_{3,c})=2\\quad(c\\ge2\\text{ even})" in previous
    assert "G(T_d)=2\\quad(d\\ge3\\text{ odd})" in previous
    assert "G(Y_d)\\ne2\\quad(d\\ge3\\text{ odd})" in previous
    old = sources["CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md"]
    assert "If $\\mu$ is OAE, including the empty partition" in old
    assert "G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1" in old
    assert "\\quad(d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd})" in old
    assert "G(T_{3,c})=2\\quad(c\\ge2\\text{ even})" in companion

    transitions, accepting = load_dfa(sources["crim4_family_automaton_check.py"])
    definitions = {"S": position("2,0,0,0,c,0,0"), "R": position("2,0,0,0,c,1,1"),
                   "Y": position("1,1,0,0,0,c,1,1"), "V": position("1,1,1,0,0,c,1,1")}
    counts = {"S": (9,4), "R": (11,8), "Y": (13,10), "V": (14,12)}
    section_numbers = {"S": 2, "R": 3, "Y": 4, "V": 5}
    tables, profile_by_key = {}, {}
    raw_total = distinct_total = pairs_total = 0
    for name, parent in definitions.items():
        raw = operations(parent)
        grouped = groups(raw)
        assert (len(raw), len(grouped)) == counts[name]
        n = section_numbers[name]
        body = manuscript.split(f"## {n}.", 1)[1].split(f"## {n+1}.", 1)[0]
        assert table_from_manuscript(body) == grouped, name
        collisions = [{"left": show(p), "right": show(q), **collision(p, q)}
                      for p, q in itertools.combinations(grouped, 2)]
        rows = []
        for p, labels in grouped.items():
            prof = profile(p, transitions, accepting)
            assert len(prof["run_states"]) == 1 and prof["EE_cycle_starts"] == 0
            assert prof["initial_exponent"] >= 3
            profile_by_key[name+" "+",".join(labels)] = prof
            rows.append({"operations": labels, "child": show(p), "actual_c4": instantiate(p, 4), "DFA": prof})
        tables[name] = {"parent": show(parent), "raw_operations": len(raw), "distinct_children": len(grouped),
                        "rows": rows, "all_pair_collision_certificates": collisions}
        raw_total += len(raw); distinct_total += len(grouped); pairs_total += len(collisions)
    assert (raw_total, distinct_total, pairs_total) == (47, 34, 145)

    checked_profiles = set()
    name = None
    for line in manuscript.split("## 7.", 1)[1].split("## 8.", 1)[0].splitlines():
        heading = re.match(r"### ([SRYV]) profiles", line)
        if heading:
            name = heading[1]
        if not re.match(r"\| (?:D\d|M\d|drop)", line):
            continue
        fields = [x.strip().strip("`") for x in line.strip("|").split("|")]
        labels, u, q, exponent, run, v, final = fields
        key = name+" "+labels
        p = profile_by_key[key]
        assert [u, int(q), int(exponent), int(run), v, int(final)] == [p["u"], p["prefix_state"], p["initial_exponent"], p["run_states"][0], p["v"], p["final_states"][0]]
        checked_profiles.add(key)
    assert checked_profiles == set(profile_by_key)

    # Each required response below is a single child-to-target edge, verified
    # independently by the legal operation generator. Values attach only via
    # the named exact source contracts or the preceding complete new mex.
    replies = [
        ("R", "D5", "D7", "2,0,0,0,c-1,1,0", "OAE exact Y", (1,-1), 3, 1, 1),
        ("R", "D6", "D7", "2,0,0,0,c,0,0", "new S", (1,0), 4, 0, 1),
        ("R", "drop", "D1", "1,0,0,0,c,1", "F3 even", (1,0), 1, 0, 1),
        ("Y", "D2", "drop", "1,0,0,0,0,c,1", "F4 even", (1,0), 1, 0, 2),
        ("Y", "D6", "D8", "1,1,0,0,0,c-1,1,0", "old T odd", (1,-1), 3, 1, 2),
        ("Y", "D7", "M23", "1,1,0,0,c,0,1", "C-prefix F", (1,0), 4, 0, 2),
        ("Y", "D8", "D1", "1,0,0,0,c,1,0", "old A3", (1,0), 2, 0, 2),
        ("Y", "M23", "D6", "1,1,0,0,c,0,1", "C-prefix F", (1,0), 4, 0, 2),
        ("Y", "M67", "D1", "1,0,0,0,c+1,1", "F3 odd", (1,1), 1, 1, 2),
        ("Y", "M78", "D1", "1,0,0,0,c,2", "independently reviewed T3", (1,0), 2, 0, 2),
        ("V", "D1", "D6", "1,1,0,0,c,0,1", "C-prefix F", (1,0), 4, 0, 2),
    ]
    edge_records, certified_rows = [], {}
    for family, first_move, reply, target_text, contract, argument, lower, parity, value in replies:
        child = operations(definitions[family])[first_move]
        target = position(target_text)
        assert operations(child)[reply] == target
        domain = check_argument(argument, lower, parity)
        edge_records.append({"family": family, "first_move": first_move, "child": show(child),
                             "reply": reply, "target": show(target), "contract": contract,
                             "contract_domain": domain, "target_value": value})
        certified_rows[(family, child)] = value

    prefix = (2,0,0,0)
    oae = oae_check(prefix)
    assert oae["rows_top_to_bottom"] == [2,2,2,2] and oae["columns_left_to_right"] == [4,4]
    suffix = position("c-1,1,0")
    literal_prefix = tuple((0,x) for x in prefix)
    assert literal_prefix + suffix == position("2,0,0,0,c-1,1,0")
    assert constant_word(literal_prefix) == "EENNNN"
    oae.update({"suffix": show(suffix), "odd_t": check_argument((1,-1), 3, 1), "n": 1,
                "literal_meld": show(literal_prefix+suffix), "exact_value": 1})

    # Source C really is (1,1,0,0), k=1, q=0: no inferred arbitrary lift.
    c_prefix = position("1,1,0,0")
    bare_f = position("c,0,1")
    assert c_prefix + bare_f == position("1,1,0,0,c,0,1")

    new_values = {"S": 1, "R": 1, "Y": 2}
    mex_certificates = {}
    for family in ("S", "R", "Y"):
        target_value = new_values[family]
        known_values = set()
        row_certificates = []
        for p, labels in groups(operations(definitions[family])).items():
            prof = profile_by_key[family+" "+",".join(labels)]
            if prof["zero_by_orbit"] == [True]:
                cert = {"exact_value": 0, "reason": "whole-domain DFA"}
                known_values.add(0)
            elif family == "Y" and p == definitions["R"]:
                cert = {"exact_value": 1, "reason": "preceding complete R proof"}
                known_values.add(1)
            else:
                assert certified_rows[(family, p)] == target_value
                cert = {"excluded_value": target_value, "reason": "checked one-step response to exact target value"}
            row_certificates.append({"child": show(p), "operations": labels, **cert})
        assert set(range(target_value)) <= known_values
        assert all(x.get("exact_value") != target_value for x in row_certificates)
        mex_certificates[family] = {"value": target_value, "present_values": sorted(known_values), "complete_rows": row_certificates}

    # All informational zero assertions in the V table are also checked.
    v_zero_labels = {"D2", "D6", "D7", "M12", "M34"}
    for label, p in operations(definitions["V"]).items():
        if label in v_zero_labels:
            assert profile(p, transitions, accepting)["zero_by_orbit"] == [True]
    assert operations(definitions["V"])["D3"] == definitions["Y"]
    frontier_edges = [{"source": show(definitions["V"]), "move": "D3", "target": show(definitions["Y"]), "target_value": 2}]

    # Reconstruct the pinned O table independently as structural scope evidence.
    # Parameter d is represented by c-1, so c=4 is exactly the old d=3 endpoint.
    o_parent = position("1,1,1,0,0,1,d,1,1")
    o_raw, o_group = operations(o_parent), groups(operations(o_parent))
    assert len(o_raw) == 16 and len(o_group) == 14
    old_o = sources["CRIM4_Q_D4_O_TWO_REDUCTION.md"]
    old_o_block = old_o.split("## 2.", 1)[1].split("## 3.", 1)[0]
    assert table_from_manuscript(old_o_block) == o_group
    o_pairs = [{"left": show(p), "right": show(q), **collision(p,q)} for p,q in itertools.combinations(o_group,2)]
    assert len(o_pairs) == 91
    assert o_raw["M67"] == definitions["V"]
    frontier_edges.insert(0, {"source": show(o_parent), "move": "M67", "target": show(definitions["V"]), "target_value": "excluded from 2 by the next single edge"})
    baseline_rows = {"D2","D8","M12","M23","M67","M89"}
    assert "D2,D8,M12,M23,M67,M89" in old_o.split("**Current update (1 December", 1)[0]
    remaining = baseline_rows - {"M67"}
    assert remaining == {"D2","D8","M12","M23","M89"}
    central = o_raw["D7"]
    smaller_o = position("1,1,1,0,0,1,c-3,1,1")
    assert operations(central)["D7"] == smaller_o
    assert instantiate(smaller_o,4) == (1,1,1,0,0,1,1,1,1)
    actual_o1 = conjugation_check((1,1,1,0,0,1,1,1,1), (1,1,1,1,3,1,1))
    original = position("1,1,1,1,1,1,d,1,1")
    original_raw = operations(original)
    assert len(original_raw) == len(groups(original_raw)) == 18
    original_pair_certificates = [collision(p,q) for p,q in itertools.combinations(original_raw.values(),2)]
    assert len(original_pair_certificates) == 153
    ledger = sources["CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"]
    scope_body = ledger.split("### 32.5", 1)[1].split("## 33.",1)[0]
    assert "13/18 closed for odd d>=5" in scope_body and "12/18" in scope_body
    scope = {"baseline_noncentral_rows": sorted(baseline_rows), "removed": ["M67"],
             "remaining_noncentral_rows": sorted(remaining), "pointwise_conditions_with_central": 6,
             "pointwise_at_d3": 5, "central_reply": {"source": show(central), "move": "D7", "target": show(smaller_o),
                 "condition": "requires O_(d-2)=2; established only at actual d=3 here"},
             "old_actual_O1_conjugation": actual_o1,
             "original_parent_raw_distinct": [18,18], "original_collision_pairs": len(original_pair_certificates),
             "original_closed_counts_unchanged": {"odd d>=5": "13/18", "d=3": "12/18"}}

    out = {"kind": "independent symbolic reconstruction, no SG computation", "pin": PIN,
           "manuscript_sha256": MANUSCRIPT_SHA, "companion_sha256": COMPANION_SHA,
           "companion_acceptance": "Independent reviewer terminal_two_review.py and REVIEW_TERMINAL_TWO.md, not author assertion",
           "source_sha256": SOURCE_HASHES, "domain": "even c>=4", "tables": tables,
           "new_table_counts": {"raw": raw_total, "distinct_within_tables_sum": distinct_total, "pairs": pairs_total, "profiles": len(profile_by_key)},
           "child_reply_edges": edge_records, "exact_OAE_application": oae,
           "C_prefix_F_application": {"prefix": show(c_prefix), "bare_F": show(bare_f), "k":1, "q":0,
                                      "domain": check_argument((1,0),4,0)},
           "complete_mex_certificates": mex_certificates, "frontier_edges": frontier_edges,
           "pinned_O_structural_inventory": {"raw":16, "distinct":14, "pair_certificates": o_pairs},
           "scope": scope, "dependency_order": ["accepted old inputs and independently reviewed T3", "S=1", "R=1", "Y=2", "V!=2", "O-M67 closed"],
           "new_induction": "none", "SG_evaluations": 0, "parameter_sweeps":0,
           "claimed_equalities": ["S=1", "R=1", "Y=2"], "no_Y_or_V_c2_claim": True}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir/"even_y_observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent even-Y / O-M67 symbolic review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("4 complete tables: 47 raw operations; 34 summed distinct rows; 145 all-domain affine pairs")
    print("34 exact whole-domain EE-fixed profiles; 11 child reply edges; 2 frontier edges")
    print("Exact OAE definition and suffix; C-prefix c>=4; actual c=4 source domains all valid")
    print("Supplemental old O inventory: 16/14/91; original parent: 18 distinct, unchanged 13/18 or 12/18")
    print("Accepted S=1, R=1, Y=2, V!=2, and only local O-M67 closure for even c>=4")


if __name__ == "__main__":
    main()


