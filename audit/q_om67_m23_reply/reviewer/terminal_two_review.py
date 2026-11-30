#!/usr/bin/env python3
"""Independent symbolic review of the frozen O-M67 terminal-two manuscript.

No author module is read/imported/executed. No game-value evaluator, recursive
tree, parameter sweep, old checker, or CI is used. The only automaton input is
two literal assignments obtained by parsing the pinned source as inert AST.
All parameter comparisons below are exact affine equations over even c >= 2.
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
MANUSCRIPT_SHA = "e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_TERMINAL_TWO_SUPPORT.md": "63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
    "CRIM4_Q_D4_U1_OBSTRUCTION.md": "144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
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
    if isinstance(node, ast.Name) and node.id == "c":
        return (1, 0)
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
    return 2 * t[0] + t[1]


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
    in_domain = candidate.denominator == 1 and candidate >= 2 and candidate.numerator % 2 == 0
    assert not in_domain, (show(p), show(q), candidate)
    return {"impossible": "unique solution outside even c>=2", "candidate": str(candidate)}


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("/workspace/scratch/41e6a1a96562/open-math-research"))
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--manuscript", type=Path)
    location.add_argument("--proof-dir", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("/workspace/scratch/41e6a1a96562/reviewer_om67/terminal_two_run"))
    args = parser.parse_args()
    if args.manuscript is None:
        proof_dir = args.proof_dir or Path("/workspace/scratch/41e6a1a96562/draft_om67_terminal")
        args.manuscript = proof_dir/"CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md"
    assert git(args.repo, "rev-parse", "HEAD").decode().strip() == PIN
    manuscript_bytes = args.manuscript.read_bytes()
    assert digest(manuscript_bytes) == MANUSCRIPT_SHA, "Frozen manuscript identity failed before decoding"
    manuscript = manuscript_bytes.decode()
    sources = {}
    identity = {}
    for name, expected in SOURCE_HASHES.items():
        raw = git(args.repo, "show", f"{PIN}:research/{name}")
        assert digest(raw) == expected, name
        assert (args.repo/"research"/name).read_bytes() == raw, name
        sources[name] = raw.decode()
        identity[name] = expected
        if name != "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md":
            assert expected in manuscript

    terminal_source = sources["CRIM4_Q_TERMINAL_TWO_SUPPORT.md"]
    assert "Define, for positive c," in terminal_source
    for exact in ("G(U_c)=1\\ (c\\text{ even})", "G(V_c)=1\\ (c\\text{ odd})", "G(V_c)=2\\ (c\\text{ even})", "actual base V1 is conjugate to $(1,1,3)$"):
        assert exact in terminal_source, exact
    assert "G(F_3(c))=1\\ (c\\text{ even}),\\quad c\\ge1." in sources["CRIM4_Q_D4_U1_OBSTRUCTION.md"]
    assert "Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when\nk+c is odd." in sources["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"]
    assert "G(R^*_c)=2\\ (c\\text{ even}),\\quad c\\ge1." in sources["CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md"]

    transitions, accepting = load_dfa(sources["crim4_family_automaton_check.py"])
    definitions = {"T2": position("1,0,0,c,2"), "T3": position("1,0,0,0,c,2")}
    expected_counts = {"T2": (8, 6), "T3": (9, 6)}
    section_names = {"T2": ("## 2.", "## 3."), "T3": ("## 3.", "## 4.")}
    tables = {}
    all_profiles = {}
    total_pairs = 0
    for name, p in definitions.items():
        raw = operations(p)
        grouped = groups(raw)
        assert (len(raw), len(grouped)) == expected_counts[name]
        begin, end = section_names[name]
        block = manuscript.split(begin, 1)[1].split(end, 1)[0]
        assert table_from_manuscript(block) == grouped
        collisions = []
        for left, right in itertools.combinations(grouped, 2):
            collisions.append({"left": show(left), "right": show(right), **collision(left, right)})
        total_pairs += len(collisions)
        rows = []
        for child, labels in grouped.items():
            key = name + " " + ",".join(labels)
            prof = profile(child, transitions, accepting)
            all_profiles[key] = prof
            rows.append({"operations": labels, "child": show(child), "actual_c2": instantiate(child, 2), "DFA": prof})
        tables[name] = {"parent": show(p), "raw_operations": len(raw), "distinct_children": len(grouped),
                        "rows": rows, "all_pair_collision_certificates": collisions}
    assert total_pairs == 30

    # Compare the complete manuscript profile table, including the nontrivial
    # EE transient. The orbit is finite-state algebra, not a parameter sample.
    seen = set()
    for line in manuscript.split("## 7.", 1)[1].splitlines():
        if not re.match(r"\| T[23] ", line):
            continue
        fields = [x.strip().strip("`") for x in line.strip("|").split("|")]
        key, u, q, e, seed, ee, v, final = fields
        prof = all_profiles[key]
        assert [u, int(q), int(e), int(seed), int(ee), v] == [prof["u"], prof["prefix_state"], prof["initial_exponent"], prof["run_states"][0], prof["EE_image_of_seed"], prof["v"]]
        if len(prof["final_states"]) == 1:
            assert int(final) == prof["final_states"][0]
        else:
            assert final == "5 at c=2; 12 at c>=4"
            assert prof["run_states"] == [6, 11] and prof["final_states"] == [5, 12]
        seen.add(key)
    assert seen == set(all_profiles) and len(seen) == 12
    assert sum(len(p["run_states"]) > 1 for p in all_profiles.values()) == 1

    reply_specs = [
        ("T2 D4", "1,0,0,c-1,2", "D5", "1,0,0,c-1,1", "F2 odd", (1, -1), 1, 1),
        ("T2 M12/M23/M34", "1,0,c,2", "D4", "1,0,c,1", "F1 even", (1, 0), 0, 1),
        ("L source", "1,1,0,0,0,c,2", "D1", "1,0,0,0,c,2", "new T3 even", (1, 0), 0, 2),
    ]
    reply_edges = []
    for row, source, move, target, contract, argument, parity, target_value in reply_specs:
        assert operations(position(source))[move] == position(target)
        assert minimum(argument) >= (2 if parity == 0 else 1)
        assert (2*argument[0] + argument[1]) % 2 == parity
        reply_edges.append({"row": row, "source": source, "move": move, "target": target,
                            "contract": contract, "argument": show_term(argument),
                            "minimum_argument": minimum(argument), "parity": parity,
                            "target_value": target_value})

    # Exact imported-contract applications, as a ledger, not a game evaluator.
    contract_calls = [
        {"row": "T2 D4 reply", "contract": "F2", "argument": "c-1", "minimum": 1, "parity": "odd", "value": 1},
        {"row": "T2 D5", "contract": "F2", "argument": "c", "minimum": 2, "parity": "even", "value": 2},
        {"row": "T2 zero-block merge reply", "contract": "F1", "argument": "c", "minimum": 2, "parity": "even", "value": 1},
        {"row": "T3 D6", "contract": "F3", "argument": "c", "minimum": 2, "parity": "even", "value": 1},
    ]
    for name, k in (("T2", 2), ("T3", 3)):
        for row, argument in (("last merge", (1, 2)), ("drop", (1, 0))):
            assert k >= 0 and minimum(argument) >= 1
            expected = 3 if (k+minimum(argument)) % 2 == 0 else 0
            assert expected == (3 if name == "T2" else 0)
            contract_calls.append({"row": name+" "+row, "contract": "hook", "k": k,
                                   "argument": show_term(argument), "minimum": minimum(argument), "value": expected})

    # Each certificate attaches to the independently generated row order.
    t2_row_certificates = [
        {"exact_value": 0, "reason": "DFA"},
        {"excluded_value": 1, "reason": "legal D5 to F2(c-1)=1"},
        {"exact_value": 2, "reason": "F2 even"},
        {"excluded_value": 1, "reason": "legal D4 to F1(c)=1"},
        {"exact_value": 3, "reason": "hook k2 at c+2"},
        {"exact_value": 3, "reason": "hook k2 at c"},
    ]
    t3_exact_values = [0, 0, 1, 1, 0, 0]
    assert tables["T2"]["rows"][0]["DFA"]["zero_by_orbit"] == [True]
    for row, certificate in zip(tables["T2"]["rows"], t2_row_certificates):
        assert certificate.get("exact_value") != 1
        assert "exact_value" in certificate or certificate["excluded_value"] == 1
        if "exact_value" in certificate:
            assert row["DFA"]["zero_by_orbit"] == [certificate["exact_value"] == 0]
        row["value_certificate"] = certificate
    assert any(c.get("exact_value") == 0 for c in t2_row_certificates)
    for row, value in zip(tables["T3"]["rows"], t3_exact_values):
        assert row["DFA"]["zero_by_orbit"] == [value == 0]
        row["value_certificate"] = {"exact_value": value}
    assert set(t3_exact_values) == {0, 1} and 2 not in t3_exact_values

    bases = [
        conjugation_check((1,0,0,1,1), (1,1,3)),
        conjugation_check((1,0,0,0,1,1), (1,1,4)),
    ]
    out = {"kind": "independent symbolic review, no SG computation", "pin": PIN,
           "manuscript_sha256": MANUSCRIPT_SHA, "source_sha256": identity,
           "domain": "even c>=2", "tables": tables, "contract_applications": contract_calls,
           "reply_edges": reply_edges, "actual_old_base_conjugations": bases,
           "dependency_order": ["accepted inputs", "T2=1", "T3=2", "L!=2"],
           "new_induction": "none", "new_sg_evaluations": 0, "numeric_parameter_sweeps": 0,
           "total_raw_operations": 17, "total_distinct_rows": 12,
           "all_domain_distinct_row_pairs": total_pairs, "DFA_profiles": len(all_profiles),
           "nonstationary_seed_profiles": 1, "single_reply_edges": len(reply_edges),
           "claims_accepted": ["T2(c)=1 for even c>=2", "T3(c)=2 for even c>=2", "(1,1,0,0,0,c,2)!=2 for even c>=2"],
           "claims_not_proved": ["O-M67 closure", "O value", "original parent value", "general Q"]}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir/"terminal_two_observations.json").write_text(json.dumps(out, indent=2, ensure_ascii=False)+"\n")
    print("Independent terminal-two symbolic review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("17 raw operations; 12 distinct children; 30 exact all-domain collision exclusions")
    print("12 whole-domain DFA profiles; 1 true c=2 transient; 3 legal reply edges")
    print("8 exact old-contract calls; 2 old-base conjugation identities; no new induction")
    print("Accepted only T2=1, T3=2 and literal L!=2 for even c>=2")


if __name__ == "__main__":
    main()
