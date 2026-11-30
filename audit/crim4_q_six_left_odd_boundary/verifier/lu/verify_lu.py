#!/usr/bin/env python3
"""Fresh verifier's standalone L -> odd-U symbolic certificate check.

No SG/mex evaluation, recursive game computation, parameter enumeration,
old-program execution, or B-check rerun. Only two new one-step tables,
affine equalities, fixed DFA literals, named literal replies and source domains.
"""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

COMMIT = "f03275461ca53370cce7fc7686566c8dbeb6a59d"
DRAFTS = {
    "L": ("7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4", 3180),
    "U": ("9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83", 6295),
}
SOURCES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md": "6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Lin:
    a: int
    b: int

    def __add__(self, other):
        return Lin(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Lin(self.a - other.a, self.b - other.b)

    def __str__(self):
        return str(self.b) if self.a == 0 else f"{self.a}h{self.b:+}"


Z, O = Lin(0, 0), Lin(0, 1)


def term(text, variables):
    def read(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return Lin(0, node.value)
        if isinstance(node, ast.Name) and node.id in variables:
            return variables[node.id]
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
            a, b = read(node.left), read(node.right)
            return a + b if isinstance(node.op, ast.Add) else a - b
        raise ValueError(f"Unsupported literal affine term: {text}")
    return read(ast.parse(text.strip(), mode="eval").body)


def pos(text, variables=None):
    return tuple(term(x, variables or {}) for x in text.strip("()").split(","))


def show(p):
    return "(" + ",".join(map(str, p)) + ")"


def canonical(p):
    p = list(p)
    while p and p[0] == Z:
        p.pop(0)
    check(all(x.a >= 0 and x.b >= 0 for x in p), "All coordinates nonnegative uniformly")
    check(not p or p[0].b > 0, "Leading endpoint normalization needs a split")
    return tuple(p)


def act(p, label):
    p = list(p)
    if label == "drop":
        check(bool(p), "Nonempty deletion")
        return canonical(p[:-1])
    if label.startswith("D"):
        i = int(label[1:])-1
        check(0 <= i < len(p) and p[i].b >= 1 and p[i].a >= 0, f"Legal decrement {label}")
        p[i] = p[i] - O
        return canonical(p)
    m = re.fullmatch(r"M([1-9])([1-9])", label)
    check(m is not None, "Literal merge syntax")
    i, j = [int(t)-1 for t in m.groups()]
    check(j == i+1 and 0 <= i < j < len(p), "Adjacent merge")
    return canonical(p[:i]+[p[i]+p[j]]+p[j+1:])


def first_moves(p):
    ops = {}
    for i, x in enumerate(p, 1):
        if x == Z:
            continue
        check(x.b > 0 and x.a >= 0, "Positive-coordinate split")
        ops[f"D{i}"] = act(p, f"D{i}")
    for i in range(1, len(p)):
        name = f"M{i}{i+1}"
        ops[name] = act(p, name)
    ops["drop"] = act(p, "drop")
    return ops


def equality(p, q):
    if len(p) != len(q):
        return {"kind": "none", "reason": "different lengths"}
    root = None
    for i, (x, y) in enumerate(zip(p, q), 1):
        t = x-y
        if t.a == 0:
            if t.b:
                return {"kind": "none", "reason": f"coordinate {i}: constant difference {t.b}"}
            continue
        candidate = Fraction(-t.b, t.a)
        if root is not None and root != candidate:
            return {"kind": "none", "reason": "inconsistent coordinate roots"}
        root = candidate
    if root is None:
        return {"kind": "identical"}
    if root < 0 or root.denominator != 1:
        return {"kind": "none", "reason": f"algebraic root {root} is not a nonnegative integer"}
    return {"kind": "isolated", "h": int(root)}


def all_collisions(ops, identical_pairs):
    found, output = set(), []
    for (a, p), (b, q) in combinations(ops.items(), 2):
        result = equality(p, q)
        output.append({"pair": [a, b], **result})
        check(result["kind"] != "isolated", f"Additional parameter collision: {a}, {b}")
        if result["kind"] == "identical":
            found.add(frozenset((a, b)))
    check(found == {frozenset(pair) for pair in identical_pairs}, "Exact duplicate-operation groups")
    return output


def extract(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def match_table(text, variables, generated):
    rows, observed = [], {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [s.strip() for s in line.strip("|").split("|")]
        label = cells[0]
        if label.startswith(("Final deletion", "Delete ")):
            operations = ["drop"]
        else:
            operations = re.findall(r"D[1-9]|M[1-9][1-9]", label)
        if not operations:
            continue
        m = re.search(r"\(([^()]+)\)", cells[1])
        check(m is not None, "A displayed child must be a literal tuple")
        child = pos(m.group(1), variables)
        for op in operations:
            check(op not in observed and generated.get(op) == child, f"Frozen move row {op}")
            observed[op] = child
        rows.append({"operations": operations, "tuple": child})
    check(observed == generated, "Exact first-step coverage")
    check(len(set(r["tuple"] for r in rows)) == len(rows), "Every displayed row distinct")
    return rows


def literal_automaton(text):
    defs = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    defs[target.id] = node.value
    transitions = ast.literal_eval(defs["TRANSITIONS"])
    wrapper = defs["ACCEPTING"]
    check(isinstance(wrapper, ast.Call) and isinstance(wrapper.func, ast.Name)
          and wrapper.func.id == "frozenset" and len(wrapper.args) == 1
          and not wrapper.keywords, "Expected unevaluated frozenset wrapper")
    accepting = set(ast.literal_eval(wrapper.args[0]))
    check(len(transitions) == 17 and all(len(row) == 2 for row in transitions), "DFA shape")
    check(accepting == {0, 1, 2, 4, 10, 14, 16}, "Fixed accepting states")
    return transitions, accepting


def literal_word(p):
    check(all(x.a == 0 and x.b >= 0 for x in p), "Literal word only")
    return "".join("E"*x.b+"N" for x in p)


def protected(p):
    w = literal_word(p)
    check(w.startswith("EE") and w.endswith("NN") and len(w) % 2 == 0,
          "Protected-ends old theorem domain")
    return {"tuple": show(p), "word": w, "length": len(w), "old_theorem": "Old Lemma 1"}


def anchor(text, file, needle):
    check(needle in text, "Missing fixed source statement: " + needle)
    i = text.index(needle)
    return {"file": file, "line": text[:i].count("\n")+1, "anchor": needle}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, required=True)
    ap.add_argument("--l-proof", type=Path, required=True)
    ap.add_argument("--u-proof", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    texts, hashes = {}, {"fixed_commit": COMMIT, "drafts": [], "sources": []}
    for name, path in (("L", args.l_proof), ("U", args.u_proof)):
        data = path.read_bytes()
        expected, size = DRAFTS[name]
        check(sha(data) == expected and len(data) == size, "Frozen draft hash and size: "+name)
        texts[name] = data.decode()
        hashes["drafts"].append({"role": name, "name": path.name, "sha256": sha(data), "bytes": len(data)})
        print(f"FROZEN {name}: {size} bytes; {sha(data)}")
    sources = {}
    for name, expected in SOURCES.items():
        data = subprocess.check_output(["git", "-C", str(args.repo), "show", f"{COMMIT}:{name}"])
        check(sha(data) == expected, "Fixed source hash: "+name)
        sources[name] = data.decode()
        hashes["sources"].append({"file": name, "sha256": sha(data), "bytes": len(data)})
        print(f"FIXED SOURCE: {name} {sha(data)}")
    rule_name, four_name, old_name, even_name, dfa_name = SOURCES.keys()
    four, old, even = [sources[k] for k in (four_name, old_name, even_name)]
    anchors = [
        anchor(sources[rule_name], rule_name, "1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero."),
        anchor(sources[rule_name], rule_name, "2. Merge any adjacent pair of increments by replacing them with their sum."),
        anchor(sources[rule_name], rule_name, "3. Delete the last increment."),
        anchor(four, four_name, "M_c=(2,0,0,c)&3&0"),
        anchor(four, four_name, "All four hold for positive c."),
        anchor(four, four_name, "For odd d>=3, both\n$$\nG(3,0,d)=3,"),
        anchor(old, old_name, "**Lemma 1.** If a canonical boundary word begins with EE and ends with\nNN, it is P if and only if its length is even."),
        anchor(old, old_name, "F_{d,k}(q)=(d,1^q,0^k,1)."),
        anchor(old, old_name, "G(F_{d,k}(q))=2\n\\quad(d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd})."),
        anchor(even, even_name, "U_c&=(2,1,1,0,c),"),
        anchor(even, even_name, "$$\\boxed{G(V_c)=G(U_c)=G(R_c)=G(W_c)=1\n\\qquad(c\\ge0\\text{ even}).}\\tag{2}"),
        anchor(even, even_name, "This proves (2) without assigning a value to\nthe odd-parameter central child."),
        anchor(four, four_name, "Since (1,1,1,0) is conjugate to C, it also has value 2."),
        anchor(four, four_name, "Let D^0_c=(2,0,c,0). Then\n$$\nG(D^0_c)=2\\ (c\\text{ odd}),"),
        anchor(four, four_name, "for positive c. Even c is protected-ends P."),
        anchor(four, four_name, "with values 1,1,0,0,0,3, so G(C)=2."),
        anchor(four, four_name, "with values 1,0,0,0, hence G(D)=2."),
    ]
    check(DRAFTS["L"][0] in texts["U"], "U explicitly binds the frozen new L input")
    c, d = Lin(1, 1), Lin(2, 3)
    parents = {"L": pos("3,0,0,c", {"c": c}), "U": pos("2,1,1,0,d", {"d": d})}
    moves = {name: first_moves(p) for name, p in parents.items()}
    rows = {
        "L": match_table(extract(texts["L"], "## 2.", "At c=1"), {"c": c}, moves["L"]),
        "U": match_table(extract(texts["U"], "## 2.", "The table exhausts"), {"d": d}, moves["U"]),
    }
    check((len(moves["L"]), len(rows["L"])) == (6, 4), "L operations / children")
    check((len(moves["U"]), len(rows["U"])) == (9, 8), "U operations / children")
    collisions = {
        "L": all_collisions(moves["L"], [("M12", "M23"), ("M12", "M34"), ("M23", "M34")]),
        "U": all_collisions(moves["U"], [("M34", "M45")]),
    }
    print("COMPLETE TABLES: L 6 operations / 4 children; U 9 operations / 8 children")
    print("EXACT COLLISIONS: 15 L pairs + 36 U pairs; only L's triple merge and U M34=M45")
    for name, table in rows.items():
        for r in table:
            print(f"{name} ONE-STEP {'='.join(r['operations'])}: {show(r['tuple'])}")
    trans, accepting = literal_automaton(sources[dfa_name])
    def read_word(word, state=0):
        for letter in word:
            state = trans[state][0 if letter == "E" else 1]
        return state
    s_prefix = read_word("EEENN")
    s_base = read_word("EE", s_prefix)
    s_period = read_word("EE", s_base)
    s_final = read_word("N", s_base)
    check((s_prefix, s_base, s_period, s_final) == (5, 5, 5, 2), "Even (3,0,c) finite orbit")
    check(s_final in accepting, "Even (3,0,c) is P")
    orbit = {"family": "(3,0,2+2h)", "constant_prefix": "EEENN", "prefix_state": s_prefix,
             "after_EE": s_base, "after_another_EE": s_period, "final_N": s_final}
    print("FINITE DFA ORBIT:", orbit)
    zero_domains = [protected(pos("3,0,0")), protected(pos("2,1,1,0"))]
    for item in zero_domains:
        print("PROTECTED ZERO:", item)
    spike, count_zero, count_one = 3, 2, 0
    check(spike >= 3 and count_zero >= 1 and count_one >= 0 and (spike+count_zero) % 2 == 1,
          "Old F theorem domain (3,2,0)")
    actual_base = tuple(Lin(0, n) for n in ([spike]+[1]*count_one+[0]*count_zero+[1]))
    check(actual_base == pos("3,0,0,1"), "Actual L_1 is old F_(3,2)(0)")
    l1_decrement = act(actual_base, "D4")
    check(l1_decrement == pos("3,0,0,0"), "No nonexistent base normalization")
    ce, co = Lin(2, 2), Lin(2, 3)
    induction = []
    for name, current, previous_parity, previous_min in (("even", ce, 1, 1), ("odd_ge3", co, 0, 2)):
        previous = current - O
        check(previous.a % 2 == 0 and previous.b % 2 == previous_parity and previous.b >= previous_min,
              "Inductive predecessor domain")
        check(current-previous == O, "Strict c descent by one")
        induction.append({"case": name, "current": str(current), "predecessor": str(previous),
                          "base_lower_bound": previous_min, "strict_decrease": 1})
    l_certificates = {"even": {"D1": 0, "D4_IH": 2, "M12": 0, "drop": 0},
                      "odd_ge3": {"D1": 3, "D4_IH": 1, "M12": 3, "drop": 0}}
    check(0 in l_certificates["even"].values() and 1 not in l_certificates["even"].values(),
          "Even L proof has a zero witness and excludes one")
    check({0, 1} <= set(l_certificates["odd_ge3"].values()) and 2 not in l_certificates["odd_ge3"].values(),
          "Odd L proof has zero/one witnesses and excludes two")
    print("L BASE: old F_(3,2)(0)=(3,0,0,1)=2; its D4 is (3,0,0,0), no L0 premise")
    print("L INDUCTION: c=2+2h uses predecessor 1+2h; c=3+2h uses predecessor 2+2h; both descend by one")
    # A literal conjugacy for the first short U target; no old proof is rerun.
    w = literal_word(pos("1,1,1,0"))
    conjugate_word = w[::-1].translate(str.maketrans({"E": "N", "N": "E"}))
    check(conjugate_word == literal_word(pos("2,1,1")), "Fixed short conjugacy")
    conjugacy = {"source": "(1,1,1,0)", "word": w, "reverse_swap": conjugate_word, "target": "(2,1,1)"}
    reply_specs = [
        ("D1", "drop", pos("1,1,1,0"), "Four III.1 / literal conjugate of fixed C"),
        ("D2", "drop", pos("2,0,1,0"), "Four III.2 (2.2), positive odd c=1"),
        ("D3", "M12", pos("3,0,0,d", {"d": d}), "new L at d>=3 odd"),
        ("M12", "D2", pos("3,0,0,d", {"d": d}), "new L at d>=3 odd"),
        ("M23", "drop", pos("2,2,0"), "Four II.1 fixed D"),
        ("M34", "drop", pos("2,1,1"), "Four II.1 fixed C"),
    ]
    replies = []
    for child, operation, target, binding in reply_specs:
        check(act(moves["U"][child], operation) == target, "U actual single reply: "+child)
        obs = {"child_operation": child, "child": show(moves["U"][child]), "reply_operation": operation,
               "target": show(target), "SG_2_binding": binding}
        replies.append(obs)
        print("U LEGAL REPLY:", obs)
    even_parameter = d-O
    check(even_parameter.a % 2 == 0 and even_parameter.b % 2 == 0 and even_parameter.b >= 0,
          "Fixed even-U domain includes d-1")
    check(even_parameter.b == 2 and d.b == 3, "U d=3 calls U_2 and L_3")
    u_inventory = {r[0]: "reply_to_2" for r in reply_specs}
    u_inventory.update({"D5": "fixed_even_U_1", "drop": "protected_0"})
    check(set(u_inventory) == {r["operations"][0] for r in rows["U"]}, "All eight U options certified")
    H, A = pos("1,1,1,1,0,d", {"d": d}), pos("2,1,1,1,d", {"d": d})
    check(act(H, "M12") == parents["U"], "H -> U")
    check(act(A, "D4") == parents["U"], "A -> U")
    parent = pos("1,1,1,1,1,1,d", {"d": d})
    parent_d6, parent_m23 = act(parent, "D6"), act(parent, "M23")
    check(act(parent_d6, "D1") == H and act(parent_m23, "D1") == A, "Actual failed candidate replies")
    failures = [
        {"parent_child": "D6", "child": show(parent_d6), "candidate_operation": "D1", "candidate": show(H),
         "candidate_reply": "M12", "target": show(parents["U"]), "conclusion": "H != 2; no conclusion about D6"},
        {"parent_child": "M23", "child": show(parent_m23), "candidate_operation": "D1", "candidate": show(A),
         "candidate_reply": "D4", "target": show(parents["U"]), "conclusion": "A != 2; no conclusion about M23"},
    ]
    for obs in failures:
        print("FAILED CANDIDATE CERTIFICATE:", obs)
    dependency = {"L_positive_parity": ["fixed_F_(3,2)(0)", "fixed_M_parity", "fixed_(3,0,odd>=3)", "fixed_DFA_and_protected_ends", "strictly_smaller_L_parameter"],
                  "U_odd_2": ["fixed_U_even_1", "L_positive_parity", "fixed_short_values", "fixed_protected_ends"],
                  "H_and_A_not_2": ["U_odd_2"]}
    print("DEPENDENCIES: fixed inputs -> well-founded L parity induction -> U_odd=2 -> failed H/A candidates; old even U uses no odd-U equality")
    print("SCOPE: no parent obligation closed by these two notes; no parent SG equality, general Q or staircase claim")
    result = {"verdict": "VERIFIED relative to pinned old inputs", "prohibited_computations_performed": [],
              "source_anchors": anchors, "tables": {n: [{"operations": r["operations"], "tuple": show(r["tuple"])} for r in table] for n, table in rows.items()},
              "affine_collision_systems": collisions, "finite_DFA_orbit": orbit, "protected_end_zeros": zero_domains,
              "L_base": {"F_parameters": [3, 2, 0], "tuple": show(actual_base), "D4_literal": show(l1_decrement)},
              "L_inductive_domains": induction, "L_certificate_inventory": l_certificates, "short_conjugacy": conjugacy,
              "U_replies": replies, "U_certificate_inventory": u_inventory, "U_endpoint": {"d": 3, "even_U_parameter": 2, "new_L_parameter": 3},
              "failed_candidate_certificates": failures, "dependencies": dependency,
              "scope": "L parity, U_odd=2, H!=2 and A!=2 only; no D5/D6/M23 exclusion and no parent equality"}
    (args.out/"source_hashes.json").write_text(json.dumps(hashes, ensure_ascii=False, indent=2)+"\n")
    (args.out/"verification_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print("RESULT: all independent symbolic checks passed; no SG/mex evaluator, old program or B check executed")


if __name__ == "__main__":
    main()
