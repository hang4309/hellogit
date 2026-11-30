#!/usr/bin/env python3
"""Independent, narrowly scoped symbolic verification of the two frozen M12 notes.

Only five named one-step lists are constructed. No SG function, SG recursion,
game-tree expansion, parameter sample, imported old checker, or CI is used.
Positive source theorems are accepted premises whose identities/domains are bound.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess


COMMIT = "e3bf7bd655826ed87601ad3cf81e2b456bc33f2b"
ODD_HASH = "888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7"
EVEN_HASH = "6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3"
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_SIX_LEFT_EVEN_BASE.md": "ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26",
    "CRIM4_Q_SIX_LEFT_EVEN_ROW.md": "6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e",
    "CRIM4_Q_SIX_LEFT_G_RESPONSE.md": "682f2cbb7454956a2b92b4fff56297f7535d0f51586f5c87ba4fa8797e54d6de",
    "CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md": "78b71ee220b1d25ed030a037b73f5781382ca632e3ece026574ea12bacbfc37c",
    "CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md": "73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74",
    "CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md": "42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec",
    "CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md": "2912c29f671820f02df65211a4445c10a92996a7e451b64e590ac26c0d0a797f",
    "CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md": "d7c151e4c3b4609c8bd061206fbf10c6faf2cc4c450c0b754f3f1babcdbc44a4",
}


@dataclass(frozen=True)
class Affine:
    """a*h+b, for a single arbitrary integer h >= 0."""
    a: int
    b: int

    def __add__(self, other):
        if isinstance(other, int):
            other = Affine(0, other)
        return Affine(self.a + other.a, self.b + other.b)

    def __str__(self):
        if self.a == 0:
            return str(self.b)
        return f"{self.a}h{self.b:+d}"


def pos(*xs):
    return tuple(x if isinstance(x, Affine) else Affine(0, x) for x in xs)


def show(xs):
    return "(" + ",".join(map(str, xs)) + ")"


def normalize(xs):
    xs = tuple(xs)
    while xs and xs[0] == Affine(0, 0):
        xs = xs[1:]
    assert all(x.a >= 0 and x.b >= 0 for x in xs)
    assert not xs or xs[0].b > 0, "No unhandled leading-zero boundary is allowed"
    return xs


def single_move(xs, label):
    if label == "drop":
        assert xs
        return normalize(xs[:-1])
    if label.startswith("D"):
        i = int(label[1:]) - 1
        assert 0 <= i < len(xs) and xs[i].b > 0
        return normalize(xs[:i] + (xs[i] + (-1),) + xs[i+1:])
    assert re.fullmatch(r"M[1-9][1-9]", label)
    i, j = int(label[1]) - 1, int(label[2]) - 1
    assert j == i + 1 and 0 <= i < j < len(xs)
    return normalize(xs[:i] + (xs[i] + xs[j],) + xs[j+1:])


def one_step(xs):
    """Called only on the five named new proof parents listed in main()."""
    moves = {}
    for i, x in enumerate(xs):
        if x.b > 0:
            moves[f"D{i+1}"] = single_move(xs, f"D{i+1}")
        else:
            assert x.a == 0, "No parameter-dependent legality is hidden"
    for i in range(len(xs) - 1):
        label = f"M{i+1}{i+2}"
        moves[label] = single_move(xs, label)
    moves["drop"] = single_move(xs, "drop")
    return moves


def equality_domain(xs, ys):
    """Solve every affine coordinate equality exactly, with no sample values."""
    if len(xs) != len(ys):
        return "none"
    value = None
    for x, y in zip(xs, ys):
        a, b = x.a - y.a, x.b - y.b
        if a == 0:
            if b != 0:
                return "none"
        else:
            root = Fraction(-b, a)
            if value is not None and value != root:
                return "none"
            value = root
    if value is None:
        return "all"
    if value.denominator != 1 or value < 0:
        return "none"
    return f"h={value.numerator}"


def source_bytes(repo, name):
    return subprocess.check_output(
        ["git", "show", f"{COMMIT}:research/{name}"], cwd=repo
    )


def load_dfa(data):
    """Only literal assignments are interpreted; no old code is executed."""
    assignments = {}
    for node in ast.parse(data).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"TRANSITIONS", "ACCEPTING"}:
                    assignments[target.id] = node.value
    transitions = ast.literal_eval(assignments["TRANSITIONS"])
    accepting_node = assignments["ACCEPTING"]
    assert isinstance(accepting_node, ast.Call)
    assert isinstance(accepting_node.func, ast.Name) and accepting_node.func.id == "frozenset"
    assert len(accepting_node.args) == 1 and not accepting_node.keywords
    accepting = frozenset(ast.literal_eval(accepting_node.args[0]))
    assert len(transitions) == 17 and accepting == {0, 1, 2, 4, 10, 14, 16}
    assert all(len(row) == 2 and all(0 <= x < 17 for x in row) for row in transitions)
    return transitions, accepting


def dfa_identity(xs, transitions, accepting):
    state = 0
    block = None
    for x in xs:
        prefix = state
        # This is a finite word seed at the least exponent, not parameter sampling.
        for _ in range(x.b):
            state = transitions[state][0]
        if x.a:
            assert x.a == 2 and block is None
            fixed = transitions[transitions[state][0]][0]
            assert fixed == state, f"EE is not fixed at {state}"
            block = {"prefix_state": prefix, "minimum_exponent": x.b,
                     "after_minimum": state, "after_EE": fixed}
        state = transitions[state][1]
    return {"variable_block": block, "final_state": state, "is_P": state in accepting}


def extract_section(text, heading, next_heading):
    start = text.index(heading)
    end = text.index(next_heading, start) if next_heading else len(text)
    return text[start:end]


def parse_table(section, parameter):
    result = []
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        fields = [x.strip() for x in line.strip().strip("|").split("|")]
        if not re.match(r"^(D[1-9]|M[1-9]|[Ff]inal deletion|Delete)", fields[0]):
            continue
        labels = re.findall(r"\bD[1-9]\b|\bM[1-9][1-9]\b", fields[0])
        if re.search(r"deletion|Delete", fields[0]):
            labels.append("drop")
        tuples = [m for m in re.findall(r"\(([0-9cd,+\- ]+)\)", fields[1]) if "," in m]
        assert len(tuples) == 1, (fields[0], fields[1], tuples)
        coords = []
        for token in tuples[0].replace(" ", "").split(","):
            if re.fullmatch(r"[0-9]+", token):
                coords.append(Affine(0, int(token)))
            else:
                m = re.fullmatch(r"([cd])([+-][0-9]+)?", token)
                assert m and parameter is not None
                coords.append(parameter + int(m[2] or 0))
        state_claim = None
        if fields[2].isdigit():
            state_claim = int(fields[2])
        else:
            m = re.search(r"state ([0-9]+)", fields[2])
            if m:
                state_claim = int(m[1])
        result.append((labels, tuple(coords), state_claim))
    return result


def check_table(name, parent, manuscript_section, parameter, counts, repeats, state_claims,
                modes, transitions, accepting):
    generated = one_step(parent)
    printed = parse_table(manuscript_section, parameter)
    printed_by_op = {}
    for labels, child, state_claim in printed:
        for label in labels:
            assert label not in printed_by_op
            printed_by_op[label] = (child, state_claim)
    assert set(printed_by_op) == set(generated), (name, set(printed_by_op), set(generated))
    pair_solutions = []
    for (op1, child1), (op2, child2) in combinations(generated.items(), 2):
        domain = equality_domain(child1, child2)
        if domain != "none":
            pair_solutions.append((op1, op2, domain))
    assert pair_solutions == repeats, (name, pair_solutions)
    assert (len(generated), len(set(generated.values()))) == counts
    assert len(printed) == counts[1]
    assert set(modes) == set(generated) == set(state_claims)
    rows = []
    for op, child in generated.items():
        assert printed_by_op[op][0] == child, (name, op, show(child))
        identity = dfa_identity(child, transitions, accepting)
        assert identity["final_state"] == state_claims[op]
        if printed_by_op[op][1] is not None:
            assert printed_by_op[op][1] == identity["final_state"]
        assert identity["is_P"] == (modes[op] == "P")
        rows.append({"operation": op, "child": show(child), "mode": modes[op], **identity})
    p_children = {generated[op] for op in generated if modes[op] == "P"}
    assert p_children
    summary = {"name": name, "parent": show(parent), "domain": "integer h >= 0",
               "raw_operations": len(generated), "distinct_children": len(set(generated.values())),
               "pair_equations_checked": len(generated)*(len(generated)-1)//2,
               "coincidences": pair_solutions, "P_children": len(p_children), "rows": rows}
    print(json.dumps(summary, ensure_ascii=False))
    return summary, generated


def require_fragments(sources, name, fragments):
    text = sources[name].decode()
    for fragment in fragments:
        assert fragment in text, (name, fragment)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--odd-manuscript", required=True, type=Path)
    parser.add_argument("--even-manuscript", required=True, type=Path)
    parser.add_argument("--evidence", required=True, type=Path)
    args = parser.parse_args()

    manuscripts = {}
    bindings = {"accepted_commit": COMMIT, "manuscripts": {}, "sources": {}}
    # Verify bytes BEFORE decoding or interpreting either manuscript.
    for name, path, expected in [("odd", args.odd_manuscript, ODD_HASH),
                                 ("even", args.even_manuscript, EVEN_HASH)]:
        data = path.read_bytes()
        actual = sha256(data).hexdigest()
        assert actual == expected, (name, actual, expected)
        bindings["manuscripts"][name] = {"path": str(path.resolve()), "sha256": actual}
        manuscripts[name] = data.decode()
    sources = {}
    for name, expected in SOURCES.items():
        data = source_bytes(args.repo, name)
        actual = sha256(data).hexdigest()
        assert actual == expected, (name, actual, expected)
        sources[name] = data
        bindings["sources"][name] = {"sha256": actual, "bytes": len(data)}
    print("HASH_BINDINGS", json.dumps(bindings, ensure_ascii=False))

    transitions, accepting = load_dfa(sources["crim4_family_automaton_check.py"])
    print("DFA_LITERAL_DATA", json.dumps({"initial": 0, "transitions": transitions,
                                          "accepting": sorted(accepting)}))
    odd, even = manuscripts["odd"], manuscripts["even"]
    c, d = Affine(2, 2), Affine(2, 3)
    configurations = [
        ("M0", pos(2,1,2,0), extract_section(even, "## 2.", "## 3."), None,
         (7,6), [("M34","drop","all")], {}, {}),
        ("M_even", pos(2,1,2,c), extract_section(even, "## 3.", "## 4."), c,
         (8,8), [], {"D4":8}, {"D4":"reply"}),
        ("C_even", pos(2,1,1,2,c), extract_section(even, "## 4.", "## 5."), c,
         (10,10), [], {"D1":9,"D5":8}, {"D1":"reply","D5":"reply"}),
        ("A_even", pos(2,1,0,1,1,c), extract_section(odd, "## 2.", "## 3."), c,
         (11,10), [("M23","M34","all")], {"D1":9,"D6":8},
         {"D1":"reply","D6":"reply"}),
        ("W_odd", pos(2,1,1,1,1,d), extract_section(odd, "## 3.", "## 4."), d,
         (12,12), [], {"D1":14,"D3":8,"D5":8,"M12":8,"M23":8,"M45":8,"drop":5},
         {"D3":"reply","D5":"reply","M12":"reply","M23":"reply","M45":"reply","drop":"bound"}),
    ]
    tables, children = [], {}
    mode_maps = {}
    for name, parent, section, parameter, counts, repeats, exception_states, exception_modes in configurations:
        # Labels are prescribed by the five exact parent shapes, not sampled parameters.
        labels = [f"D{i+1}" for i,x in enumerate(parent) if x.b > 0]
        labels += [f"M{i+1}{i+2}" for i in range(len(parent)-1)] + ["drop"]
        states = {op:exception_states.get(op,2) for op in labels}
        modes = {op:exception_modes.get(op,"P") for op in labels}
        result, children[name] = check_table(name, parent, section, parameter, counts,
                                            repeats, states, modes, transitions, accepting)
        tables.append(result)
        mode_maps[name] = modes

    replies = []
    discharged = set()
    def reply(family, child_op, operation, target, theorem, parameter=None, parity=None, minimum=None):
        child = children[family][child_op]
        actual = single_move(child, operation)
        assert actual == target, (family, child_op, show(actual), show(target))
        if parameter is not None:
            assert parameter.a == 2 and parameter.b >= minimum and parameter.b % 2 == parity
        entry = {"table":family,"child_operation":child_op,"reply_operation":operation,
                 "from":show(child),"to":show(target),"value_one_source":theorem}
        if parameter is not None:
            entry["source_domain"] = {"parameter":str(parameter),"minimum":minimum,"parity":parity}
        replies.append(entry)
        discharged.add((family,child_op))
    reply("M_even","D4","D4",pos(2,1,2,c+(-2)),"M_even induction",c+(-2),0,0)
    reply("C_even","D1","M12",pos(2,1,2,c),"completed M_even",c,0,0)
    reply("C_even","D5","D5",pos(2,1,1,2,c+(-2)),"C_even induction",c+(-2),0,0)
    reply("A_even","D1","M12",pos(2,0,1,1,c),"accepted V_even",c,0,0)
    reply("A_even","D6","D6",pos(2,1,0,1,1,c+(-2)),"A_even induction",c+(-2),0,0)
    reply("W_odd","D3","D6",pos(2,1,0,1,1,d+(-1)),"completed A_even",d+(-1),0,0)
    reply("W_odd","D5","D6",pos(2,1,1,1,0,d+(-1)),"accepted G_even",d+(-1),0,0)
    reply("W_odd","M12","D5",pos(3,1,1,1,d+(-1)),"accepted R_even",d+(-1),0,0)
    reply("W_odd","M23","D4",pos(2,2,1,0,d),"accepted Y_odd",d,1,3)
    reply("W_odd","M45","D5",pos(2,1,1,2,d+(-1)),"completed C_even",d+(-1),0,0)
    assert discharged == {(name,op) for name,modes in mode_maps.items()
                          for op,mode in modes.items() if mode == "reply"}
    assert children["W_odd"]["drop"] == pos(2,1,1,1,1)
    print("LITERAL_VALUE_ONE_REPLIES", json.dumps(replies, ensure_ascii=False))

    # Bind exact accepted theorem identities. This is not a re-proof of old mathematics.
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_EVEN_BASE.md",[
        "D&=(2,1,1,2,0)","A&=(2,1,0,1,1,0)","G(E)=G(C)=G(D)=G(A)=1"])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_EVEN_ROW.md",[
        "V_c&=(2,0,1,1,c)","R_c&=(3,1,1,1,c)",
        "G(V_c)=G(U_c)=G(R_c)=G(W_c)=1",r"(c\ge0\text{ even})"])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_G_RESPONSE.md",[
        r"\mathcal G_t=(2,1,1,1,0,t)",r"G(\mathcal G_c)=1\quad(c\ge0\text{ even})"])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md",[
        "For odd d>=3",r"G(\mathcal Y_d)=1",r"\mathcal Y_d=(2,2,1,0,d)"])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md",[
        r"G(P_a)\ge3", "P0=(2,1,1,1,1)"])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md",[
        "For odd d>=3", "L_d=(2,1,1,1,1,d,1,1)","T_d=(2,1,1,1,1,d,1)",
        r"G(L_d)=1\quad\Longleftrightarrow\quad G(T_d)\ne1",
        "No exact value", "of I_d or T_d is assumed or established in (1)."])
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md",[
        r"G(D7(X_d(6,2)))=1\qquad(d\ge5\text{ odd})",
        "For d=3 the central parameter would be c=2, outside (1) and R2"])
    bases = {"M0":pos(2,1,2,0),"C0":pos(2,1,1,2,0),"A0":pos(2,1,0,1,1,0)}
    induction = []
    for family, op, move, base_name in [("M_even","D4","D4","M0"),
                                       ("C_even","D5","D5","C0"),
                                       ("A_even","D6","D6","A0")]:
        target = single_move(children[family][op],move)
        assert target[-1] == Affine(2,0)
        # Exact base identity at h=0 (the stated c=2 boundary), no value sampling.
        assert tuple(Affine(0,x.b) for x in target) == bases[base_name]
        assert len(target) == len(bases[base_name]) and bases[base_name][-1] == Affine(0,0)
        induction.append({"family":family,"rank":"c/2","rank_decrease":1,
                          "target_parameter":str(c+(-2)),"minimum_target":0,
                          "base":show(bases[base_name]),"trailing_zero_retained":True})
    print("INDUCTION_BOUNDARIES", json.dumps(induction))

    # Verify manuscript prefix/EE details, beyond just their final states.
    for table in tables:
        name = table["name"]
        for row in table["rows"]:
            block = row["variable_block"]
            if block is None:
                continue
            op = row["operation"]
            if name in {"M_even","C_even","A_even"}:
                expected_prefix = 5
                if row["mode"] == "reply":
                    expected_prefix = 12 if op == "D1" else 2
                if name == "A_even" and op == "M56":
                    expected_prefix = 8
                assert block["prefix_state"] == expected_prefix
            if name == "W_odd":
                expected_prefix = 3 if op == "D1" else 8 if op in {"D2","D4","M34"} else 2 if row["mode"] == "reply" else 5
                assert block["prefix_state"] == expected_prefix

    W, T, L, P = pos(2,1,1,1,1,d), pos(2,1,1,1,1,d,1), pos(2,1,1,1,1,d,1,1), pos(1,1,1,1,1,1,d,1,1)
    assert single_move(T,"drop") == W
    assert single_move(P,"M12") == L
    J = pos(2,1,1,2,d)
    assert single_move(J,"D5") == pos(2,1,1,2,d+(-1))
    links = {"odd_J": [show(J),"D5",show(single_move(J,"D5"))],
             "T_reply": [show(T),"drop",show(W)],"original_M12": [show(P),"M12",show(L)],
             "accepted_iff_domain": "odd d >= 3", "new_M12_domain": "odd d >= 3"}
    print("FINAL_LITERAL_LINKS", json.dumps(links))

    dependencies = {
        "M0":[], "C0_fixed":[], "A0_fixed":[], "V_even_fixed":[],
        "R_even_fixed":[], "G_even_fixed":[], "Y_odd_fixed":[],
        "P0_bound_fixed":[], "L_iff_fixed":[],
        "M_even":["M0"], "C_even":["C0_fixed","M_even"],
        "A_even":["A0_fixed","V_even_fixed"],
        "W_odd":["C_even","A_even","R_even_fixed","G_even_fixed","Y_odd_fixed","P0_bound_fixed"],
        "T_not_one":["W_odd"],"L_one":["T_not_one","L_iff_fixed"],"M12_not_two":["L_one"],
    }
    completed = []
    pending = dict(dependencies)
    while pending:
        ready = [node for node,parents in pending.items() if set(parents) <= set(completed)]
        assert ready, ("Dependency cycle",pending)
        for node in ready:
            completed.append(node)
            del pending[node]
    print("DEPENDENCY_ORDER", json.dumps(completed))

    original = {f"D{i}" for i in range(1,10)} | {f"M{i}{i+1}" for i in range(1,9)} | {"drop"}
    old_closed = {"D1","D2","D9","M56","M67","M78","M89","drop"}
    old_open = original - old_closed
    assert old_open == {"D3","D4","D5","D6","D7","D8","M12","M23","M34","M45"}
    require_fragments(sources,"CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md",[
        "D3,D4,D5,D6,D7,D8,M12,M23,M34,M45."])
    remainder_ge5 = original - old_closed - {"D7","M12"}
    remainder_d3 = original - old_closed - {"M12"}
    assert remainder_ge5 == {"D3","D4","D5","D6","D8","M23","M34","M45"}
    assert remainder_d3 == remainder_ge5 | {"D7"}
    # The old D7 input uses c=d-1. Its lower endpoint is 2 at d=3 and 4 at d=5.
    assert (d+(-1)).b == 2 < 4
    assert (Affine(2,5)+(-1)).b == 4
    ledger = {"old_closed_count":len(old_closed),"newly_closed":"M12",
              "odd_d_ge5":{"closed":10,"open":sorted(remainder_ge5)},
              "d3":{"closed":9,"open":sorted(remainder_d3),"D7":"outside accepted domain"}}
    print("ORIGINAL_PARENT_LEDGER",json.dumps(ledger))

    evidence = {"bindings":bindings,"tables":tables,"literal_replies":replies,
                "induction_boundaries":induction,"final_links":links,"dependencies":dependencies,
                "dependency_order":completed,"parent_ledger":ledger,
                "accepted_scope":["M_even = C_even = A_even = 1 for all even c >= 0",
                                  "W_odd = 1 for all odd d >= 3",
                                  "T_odd != 1 and original M12 L_odd = 1 for all odd d >= 3"],
                "limitations":["Relative to accepted P/N and positive source theorems at the fixed commit",
                               "No Lean kernel check or human certification", "No SG evaluation or parameter sampling"]}
    args.evidence.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
    print("VERDICT: all new symbolic obligations checked; no detected defect; source premises reused, not re-proved.")


if __name__ == "__main__":
    main()
