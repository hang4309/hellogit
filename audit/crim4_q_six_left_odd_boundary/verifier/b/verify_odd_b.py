#!/usr/bin/env python3
"""Independent, non-recursive symbolic verification of the frozen odd-B note.

Only reads the frozen note and four git blobs. Old Python is parsed as AST
literal data, never imported or executed. No SG/mex evaluator, game-tree
search, parameter sweep, old tests, certificates, or CI are used.

Run: python3 verify_odd_b.py --repo REPO --proof NOTE --out OUTPUT_DIR
Python 3.9+ standard library only; no third-party dependencies.
"""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess


COMMIT = "f03275461ca53370cce7fc7686566c8dbeb6a59d"
PROOF_SHA = "754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8"
SOURCES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


def require(condition, explanation):
    if not condition:
        raise AssertionError(explanation)


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Affine:
    """a*h+b, with one arbitrary nonnegative integer h."""
    a: int = 0
    b: int = 0

    def __add__(self, other):
        return Affine(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Affine(self.a - other.a, self.b - other.b)

    def __str__(self):
        if self.a == 0:
            return str(self.b)
        return f"{self.a}h{self.b:+}"


ZERO, ONE = Affine(0, 0), Affine(0, 1)


def expression(s, variables):
    """A restricted arithmetic reader, not eval()."""
    node = ast.parse(s, mode="eval").body

    def walk(n):
        if isinstance(n, ast.Constant) and type(n.value) is int:
            return Affine(0, n.value)
        if isinstance(n, ast.Name) and n.id in variables:
            return variables[n.id]
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
            left, right = walk(n.left), walk(n.right)
            return left + right if isinstance(n.op, ast.Add) else left - right
        raise ValueError(f"Unsupported affine expression: {s}")

    return walk(node)


def position(s, variables=None):
    variables = variables or {}
    return tuple(expression(x.strip(), variables) for x in s.strip("()").split(","))


def shown(p):
    return "(" + ",".join(map(str, p)) + ")"


def normalize(p):
    p = list(p)
    while p and p[0] == ZERO:
        p.pop(0)
    require(all(x.a >= 0 and x.b >= 0 for x in p), "Nonnegative domain")
    if p:
        require(p[0].b > 0, "Leading zero at an endpoint needs a domain split")
    return tuple(p)


def move(p, operation):
    p = list(p)
    if operation == "Drop":
        require(bool(p), "Drop requires a nonempty tuple")
        return normalize(p[:-1])
    if operation.startswith("D"):
        i = int(operation[1:]) - 1
        require(0 <= i < len(p) and p[i].b > 0 and p[i].a >= 0,
                f"Uniformly legal decrement {operation}")
        p[i] = p[i] - ONE
        return normalize(p)
    match = re.fullmatch(r"M([1-9])([1-9])", operation)
    require(match is not None, f"Merge syntax {operation}")
    i, j = (int(x) - 1 for x in match.groups())
    require(j == i + 1 and 0 <= i < j < len(p), f"Adjacent merge {operation}")
    return normalize(p[:i] + [p[i] + p[j]] + p[j+1:])


def one_step(p):
    """One explicit level only, called only for the two new named families."""
    ops = {}
    for i, x in enumerate(p, 1):
        if x == ZERO:
            continue
        require(x.b > 0 and x.a >= 0, "Positive-coordinate domain split required")
        ops[f"D{i}"] = move(p, f"D{i}")
    for i in range(1, len(p)):
        op = f"M{i}{i+1}"
        ops[op] = move(p, op)
    ops["Drop"] = move(p, "Drop")
    return ops


def equality_locus(p, q):
    """Solve all coordinate equations exactly; never sample h."""
    if len(p) != len(q):
        return {"kind": "none", "reason": "different lengths"}
    root = None
    for i, (x, y) in enumerate(zip(p, q), 1):
        z = x - y
        if z.a == 0:
            if z.b != 0:
                return {"kind": "none", "reason": f"coordinate {i}: {z.b}=0 impossible"}
            continue
        candidate = Fraction(-z.b, z.a)
        if root is not None and root != candidate:
            return {"kind": "none", "reason": "inconsistent coordinate roots"}
        root = candidate
    if root is None:
        return {"kind": "identical", "domain": "all h>=0"}
    if root.denominator != 1 or root < 0:
        return {"kind": "none", "reason": f"only algebraic root {root}, outside nonnegative integers"}
    return {"kind": "endpoint_or_isolated", "h": int(root)}


def collision_check(ops, expected_pair):
    observations = []
    actual = []
    for (a, p), (b, q) in itertools.combinations(ops.items(), 2):
        locus = equality_locus(p, q)
        observations.append({"operations": [a, b], **locus})
        if locus["kind"] != "none":
            require(locus["kind"] == "identical", f"Extra collision: {a}, {b}, {locus}")
            actual.append(frozenset((a, b)))
    require(actual == [frozenset(expected_pair)], f"Duplicate operation groups: {actual}")
    return observations


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def table_rows(text):
    for line in text.splitlines():
        if line.startswith("|"):
            yield [x.strip() for x in line.strip().strip("|").split("|")]


def proof_table(text, variables, generated):
    rows, observed = [], {}
    for cells in table_rows(text):
        label = cells[0]
        if not (re.match(r"[DM][1-9]", label) or label.startswith("Delete ")):
            continue
        ops = ["Drop"] if label.startswith("Delete ") else re.findall(r"D[1-9]|M[1-9][1-9]", label)
        match = re.search(r"\(([^()]+)\)", cells[1])
        require(match is not None, f"Displayed literal child absent: {cells}")
        child = position(match.group(1), variables)
        for op in ops:
            require(op not in observed, f"Repeated table operation: {op}")
            require(generated.get(op) == child, f"Wrong literal child for {op}")
            observed[op] = child
        rows.append({"ops": ops, "child": child, "cells": cells})
    require(observed == generated, "The displayed one-step table does not cover exactly all legal operations")
    require(len({r["child"] for r in rows}) == len(rows), "Two displayed rows collide identically")
    return rows


def literal_dfa(source):
    assignments = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    assignments[target.id] = node.value
    transitions = ast.literal_eval(assignments["TRANSITIONS"])
    accepting_node = assignments["ACCEPTING"]
    require(isinstance(accepting_node, ast.Call)
            and isinstance(accepting_node.func, ast.Name)
            and accepting_node.func.id == "frozenset"
            and len(accepting_node.args) == 1
            and not accepting_node.keywords, "Expected literal frozenset wrapper")
    # The call itself is never evaluated. Only its literal set argument is read.
    accepting = frozenset(ast.literal_eval(accepting_node.args[0]))
    require(len(transitions) == 17 and all(len(x) == 2 for x in transitions), "17-state DFA shape")
    require(all(type(t) is int and 0 <= t < 17 for row in transitions for t in row), "DFA range")
    require(accepting == frozenset({0, 1, 2, 4, 10, 14, 16}), "Accepting-state binding")
    return transitions, accepting


def dfa_step(transitions, state, letter):
    return transitions[state][0 if letter == "E" else 1]


def run_constant_tuple(transitions, p, initial=0):
    state = initial
    for x in p:
        require(x.a == 0 and x.b >= 0, "DFA input must be a literal constant prefix")
        for _ in range(x.b):
            state = dfa_step(transitions, state, "E")
        state = dfa_step(transitions, state, "N")
    return state


def orbit(transitions, p):
    if all(x.a == 0 for x in p):
        return {"kind": "constant", "final": run_constant_tuple(transitions, p)}
    require(all(x.a == 0 for x in p[:-1]) and p[-1].a == 2,
            "Only constant-prefix E^(b+2h)N orbit is admitted")
    state = run_constant_tuple(transitions, p[:-1])
    prefix_state = state
    for _ in range(p[-1].b):
        state = dfa_step(transitions, state, "E")
    ee = dfa_step(transitions, dfa_step(transitions, state, "E"), "E")
    require(ee == state, "EE is not a fixed point; a stronger finite orbit certificate is needed")
    return {"kind": "all_parameter_EE_fixed", "b": p[-1].b,
            "prefix_state": prefix_state, "after_base_E": state,
            "after_EE": ee, "final": dfa_step(transitions, state, "N")}


def domain(x, minimum, parity):
    require(x.a >= 0 and x.b >= minimum, f"Domain lower bound {minimum}: {x}")
    require(x.a % 2 == 0 and x.b % 2 == parity, f"Domain parity {parity}: {x}")
    return {"parameter": str(x), "minimum": minimum, "parity": "odd" if parity else "even"}


def anchored(source, filename, needle):
    require(needle in source, f"Missing fixed source statement: {needle}")
    offset = source.index(needle)
    return {"source": filename, "line": source[:offset].count("\n") + 1, "exact_anchor": needle}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--proof", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    proof_bytes = args.proof.read_bytes()
    require(sha(proof_bytes) == PROOF_SHA and len(proof_bytes) == 9810, "Frozen draft hash/size mismatch")
    proof = proof_bytes.decode()
    print(f"FROZEN DRAFT: {len(proof_bytes)} bytes; SHA256 {sha(proof_bytes)}; matches handoff")
    source_text = {}
    manifest = {"commit": COMMIT, "proof": {"name": args.proof.name, "sha256": sha(proof_bytes), "bytes": len(proof_bytes)}, "sources": []}
    for filename, expected in SOURCES.items():
        data = subprocess.check_output(["git", "-C", str(args.repo), "show", f"{COMMIT}:{filename}"])
        require(sha(data) == expected, f"Fixed source hash mismatch: {filename}")
        source_text[filename] = data.decode()
        manifest["sources"].append({"path": filename, "sha256": sha(data), "bytes": len(data)})
        print(f"SOURCE HASH: {filename} {sha(data)}")
    rules_name, four_name, ledger_name, dfa_name = SOURCES.keys()
    rules, four, ledger = (source_text[x] for x in (rules_name, four_name, ledger_name))
    anchors = [
        anchored(rules, rules_name, "1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero."),
        anchored(rules, rules_name, "2. Merge any adjacent pair of increments by replacing them with their sum."),
        anchored(rules, rules_name, "3. Delete the last increment."),
        anchored(four, four_name, "G(2,0,c)=1 for odd c, and 2 for even c>=2."),
        anchored(four, four_name, "For every positive c, put A_c=(1,1,1,1,c)."),
        anchored(four, four_name, "\\boxed{G(A_c)=1\\quad(c\\text{ odd}),\\qquad\nG(A_c)=2\\quad(c\\text{ even}).}"),
        anchored(four, four_name, "so G(B)=1."),
        anchored(four, four_name, "G(P_c)=2\\ (c\\text{ odd}),\\quad G(P_c)=0\\ (c\\text{ even}),"),
        anchored(four, four_name, "The actual zero-parameter positions above supply the c=1 starts."),
        anchored(four, four_name, "We have G(B_*)=2. Indeed its complete option-value set is {0,1,3}:"),
        anchored(four, four_name, "\\boxed{G(Z_c)=1\\quad(c\\ge2\\text{ even}),\\qquad\nZ_c=(1,1,0,1,c).}"),
        anchored(four, four_name, "- J_c merges its last two increments to D_(c+1), of value 1 by\n  (0.1); hence it is not 1."),
        anchored(ledger, ledger_name, "$$\\boxed{D4,D5,D6,M12,M23,M34.}$$"),
        anchored(ledger, ledger_name, "central child D7=X4(6,0) has exact value 1"),
    ]
    # Fixed inputs are source-domain bindings, not a re-proof of their old proofs.
    trans, accepting = literal_dfa(source_text[dfa_name])
    c, d = Affine(2, 2), Affine(2, 3)
    parents = {"Lambda": position("2,0,1,c", {"c": c}), "B": position("1,1,0,1,1,d", {"d": d})}
    generated = {name: one_step(p) for name, p in parents.items()}
    blocks = {"Lambda": section(proof, "## 2.", "## 3."), "B": section(proof, "## 3.", "This explicitly identifies")}
    tables = {name: proof_table(blocks[name], {"c": c, "d": d}, generated[name]) for name in parents}
    collisions = {
        "Lambda": collision_check(generated["Lambda"], ("M12", "M23")),
        "B": collision_check(generated["B"], ("M23", "M34")),
    }
    require((len(generated["Lambda"]), len(tables["Lambda"])) == (7, 6), "Lambda operation/child count")
    require((len(generated["B"]), len(tables["B"])) == (11, 10), "B operation/child count")
    print("ONE-STEP COVERAGE: Lambda 7 legal operations / 6 distinct children; B 11 / 10")
    print("AFFINE COLLISIONS: 76 exact pair systems; only Lambda M12=M23 and B M23=M34; no extra endpoint")
    states, orbit_rows = {}, {}
    for name, rows in tables.items():
        for row in rows:
            key = name + " " + "=".join(row["ops"])
            obs = orbit(trans, row["child"])
            states[(name, row["ops"][0])] = obs["final"]
            orbit_rows[key] = {"tuple": shown(row["child"]), **obs}
            if name == "B":
                require(int(row["cells"][2]) == obs["final"], f"B state mismatch: {key}")
            if name == "Lambda" and "state 2" in row["cells"][2]:
                require(obs["final"] == 2, f"Lambda zero-state mismatch: {key}")
    displayed_orbits = {}
    for cells in table_rows(section(proof, "## 4.", "## 5.")):
        if cells[0].startswith(("Lambda ", "B ")):
            key = cells[0]
            require(key in orbit_rows, f"Unrecognized orbit row: {key}")
            obs = orbit_rows[key]
            measured = [obs[k] for k in ("b", "after_base_E", "after_EE", "final")]
            require(list(map(int, cells[1:])) == measured, f"Frozen finite orbit error: {key}")
            displayed_orbits[key] = measured
    require(len(displayed_orbits) == 14, "Complete set of 14 variable orbit rows")
    require(states[("Lambda", "Drop")] == 8 and states[("B", "Drop")] == 12, "Constant final-drop states")
    for key, obs in orbit_rows.items():
        print(f"DFA {key}: {obs}")
    lambda_zero = ["D1", "D3", "D4", "M12"]
    b_zero = ["D2", "D4", "D5", "M45"]
    for name, ops in (("Lambda", lambda_zero), ("B", b_zero)):
        for op in ops:
            require(states[(name, op)] in accepting, f"Zero certificate fails: {name} {op}")
    domains = {
        "Lambda_D1_P_even_zero": domain(c, 1, 0),
        "Lambda_M34_D_odd_one": domain(c + ONE, 1, 1),
        "Lambda_drop_D_short_one": domain(ONE, 1, 1),
        "B_M23_A_odd_one": domain(d, 1, 1),
        "B_M56_Z_even_one": domain(d + ONE, 2, 0),
        "B_D6_reply_A_even_two": domain(d - ONE, 1, 0),
        "B_M12_reply_Lambda_even_two": domain(d + ONE, 2, 0),
        "B_D1_reply_P_odd_two": domain(ONE, 1, 1),
    }
    reply_specs = [
        ("M12", "M45", position("2,0,1,d+1", {"d": d}), "new Lambda, c=d+1"),
        ("Drop", "Drop", position("1,1,0,1"), "fixed B_star"),
        ("D6", "M23", position("1,1,1,1,d-1", {"d": d}), "fixed A_even, c=d-1"),
        ("D1", "Drop", position("1,0,1,1"), "fixed P_1"),
    ]
    replies = []
    for first, reply, target, source in reply_specs:
        start = generated["B"][first]
        require(move(start, reply) == target, f"Reply edge fails: B {first} / {reply}")
        item = {"B_child": first, "from": shown(start), "reply_operation_local": reply,
                "target": shown(target), "exact_two_source": source}
        replies.append(item)
        print(f"LEGAL REPLY: {item}")
    displayed_targets = {}
    for cells in table_rows(section(proof, "This explicitly identifies", "All four replies")):
        op = "Drop" if cells[0] == "Final deletion" else cells[0]
        if op not in {spec[0] for spec in reply_specs}:
            continue
        target_text = re.search(r"\(([^()]+)\)", cells[1])
        require(target_text is not None and op not in displayed_targets, "Unique displayed reply target")
        displayed_targets[op] = position(target_text.group(1), {"d": d})
    require(displayed_targets == {spec[0]: spec[2] for spec in reply_specs}, "Frozen four-target table agrees with literal replies")
    lambda_certs = {"D1": "0", "D3": "0", "D4": "0", "M12": "0", "M34": "1", "Drop": "1"}
    b_certs = {"D1": "reply_to_2", "D2": "0", "D4": "0", "D5": "0", "D6": "reply_to_2",
               "M12": "reply_to_2", "M23": "1", "M45": "0", "M56": "1", "Drop": "reply_to_2"}
    for name, certs in (("Lambda", lambda_certs), ("B", b_certs)):
        require(set(certs) == {row["ops"][0] for row in tables[name]}, f"Certificate coverage {name}")
        require("0" in certs.values() and "1" in certs.values(), f"Missing 0/1 witnesses: {name}")
        require(set(certs.values()) <= {"0", "1", "reply_to_2"}, f"Unexcluded option: {name}")
    # This checks the proof's logical certificate inventory; it never evaluates SG or a mex function.
    endpoints = {}
    for name, rows in tables.items():
        endpoints[name + (" at c=2" if name == "Lambda" else " at d=3")] = [
            {"ops": row["ops"], "tuple": [x.b for x in row["child"]]} for row in rows]
    require([x.b for x in generated["Lambda"]["D4"]] == [2, 0, 1, 1], "Actual c=2 predecessor")
    require((d - ONE).b == 2 and (d + ONE).b == 4, "d=3 target minima")
    parent = position("1,1,1,1,1,1,d", {"d": d})
    d4 = move(parent, "D4")
    require(d4 == position("1,1,1,0,1,1,d", {"d": d}), "Parent D4 identity")
    require(move(d4, "D1") == parents["B"], "D4 literal reply to B")
    selected_d4 = position("1,1,1,0,1,1,5")
    require(move(selected_d4, "D1") == position("1,1,0,1,1,5"), "Selected d=5 D4 reply")
    dependencies = {
        "Lambda_even_2": ["fixed_DFA_zero", "fixed_P_even_0", "fixed_D_odd_1", "fixed_short_D_1"],
        "B_odd_2": ["fixed_DFA_zero", "fixed_A_odd_1", "fixed_A_even_2", "fixed_Z_even_1", "fixed_P1_2", "fixed_Bstar_2", "Lambda_even_2"],
        "parent_D4_not_2": ["B_odd_2"],
    }
    order = {key: i for i, key in enumerate(dependencies)}
    for conclusion, premises in dependencies.items():
        for premise in premises:
            if premise in order:
                require(order[premise] < order[conclusion], "New dependency cycle")
    print("BOUNDARIES: c=2 Lambda predecessor is (2,0,1,1); d=3 replies use c=2 and c=4; no parameter zero")
    print("SOURCE DOMAINS: D, P, B_star, A and Z exact statements located; old J_c source only states not-1")
    print("DEPENDENCIES: fixed inputs -> new Lambda_even=2 -> B_odd=2 -> D4!=2; acyclic")
    print("SCOPE: D4 closed only; remaining D5,D6,M12,M23,M34; no parent SG equality or global theorem claimed")
    results = {
        "verdict": "VERIFIED within the four fixed accepted-input bindings",
        "prohibited_operations_performed": [],
        "source_statement_anchors": anchors,
        "one_step_tables": {name: [{"operations": r["ops"], "tuple": shown(r["child"])} for r in rows] for name, rows in tables.items()},
        "affine_collision_systems": collisions,
        "finite_dfa_orbits": orbit_rows,
        "source_domains": domains,
        "literal_replies": replies,
        "certificate_inventory": {"Lambda": lambda_certs, "B": b_certs},
        "endpoints": endpoints,
        "dependency_DAG": dependencies,
        "remaining_parent_obligations": ["D5", "D6", "M12", "M23", "M34"],
        "limitations": ["Fixed old mathematical results and DFA classification theorem are accepted inputs, not re-proved.",
                        "No exact values assigned to the four B children excluded by replies.",
                        "No conclusion for the parent SG equality, general Q, or staircase conjecture."],
    }
    (args.out / "source_hashes.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    (args.out / "verification_results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print("RESULT: all independent symbolic checks passed; no SG evaluator was used")


if __name__ == "__main__":
    main()
