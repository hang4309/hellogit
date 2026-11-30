#!/usr/bin/env python3
"""Review only exact affine one-step tables and finite-state identities.

No SG function, mex calculator, recursive move expansion, parameter scan,
or author program is executed. Positive values are manually reviewed
contracts; the code checks the actual targets and the claimed zero rows.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--repo", type=Path, required=True, help="Git checkout containing the frozen accepted revision")
parser.add_argument("--short", type=Path, help="Short-K manuscript; defaults to its research filename")
parser.add_argument("--od3", type=Path, help="O-D3 manuscript; defaults to its research filename")
parser.add_argument("--first-reply", type=Path, help="O-D2 first-reply obstruction manuscript; defaults to its research filename")
args = parser.parse_args()
FROZEN_REVISION = "6495f318a05ab106f31f42c5a8a606964a938a08"
INPUT_BINDINGS = {}


def manuscript(explicit, filename, expected):
    path = explicit or args.repo / "research" / filename
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == expected, (str(path), digest, expected)
    INPUT_BINDINGS[filename] = digest
    return data.decode()


SHORT = manuscript(args.short, "CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md", "75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a")
OD3 = manuscript(args.od3, "CRIM4_Q_D4_O_D3_REPLY.md", "cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806")
FIRST = manuscript(args.first_reply, "CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md", "c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440")
dfa_data = subprocess.check_output(["git", "-C", str(args.repo), "show", f"{FROZEN_REVISION}:research/crim4_family_automaton_check.py"])
assert hashlib.sha256(dfa_data).hexdigest() == "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66"
INPUT_BINDINGS["crim4_family_automaton_check.py"] = hashlib.sha256(dfa_data).hexdigest()
source = dfa_data.decode()
transitions = accepting = None
for node in ast.parse(source).body:
    if isinstance(node, ast.Assign):
        names = [target.id for target in node.targets if isinstance(target, ast.Name)]
        if "TRANSITIONS" in names:
            transitions = ast.literal_eval(node.value)
        if "ACCEPTING" in names:
            assert isinstance(node.value, ast.Call) and node.value.func.id == "frozenset"
            accepting = frozenset(ast.literal_eval(node.value.args[0]))
assert len(transitions) == 17 and accepting == {0, 1, 2, 4, 10, 14, 16}


def coord(item):
    item = item.strip()
    if re.fullmatch(r"\d+", item):
        return (0, int(item))
    match = re.fullmatch(r"[cd]([+-]\d+)?", item)
    assert match, item
    return (1, int(match[1] or 0))


def position(text):
    found = [s for s in re.findall(r"\(([0-9cd,+\-\s]+)\)", text) if "," in s]
    assert len(found) == 1, (text, found)
    return tuple(coord(item) for item in found[0].split(","))


def show(p):
    def render(ab):
        a, b = ab
        assert a in (0, 1)
        return str(b) if a == 0 else ("x" if b == 0 else f"x{b:+d}")
    return "(" + ",".join(map(render, p)) + ")"


def positive(ab, minimum):
    a, b = ab
    assert a >= 0
    if a == b == 0:
        return False
    assert a * minimum + b > 0
    return True


def move(p, op, minimum=2):
    if op == "drop":
        assert p
        return p[:-1]
    if op.startswith("D"):
        i = int(op[1:]) - 1
        assert positive(p[i], minimum)
        a, b = p[i]
        q = p[:i] + ((a, b - 1),) + p[i + 1:]
        while q and q[0] == (0, 0):
            q = q[1:]
        return q
    match = re.fullmatch(r"M(\d)(\d)", op)
    assert match
    i, j = int(match[1]) - 1, int(match[2]) - 1
    assert j == i + 1
    a, b = p[i]
    e, f = p[j]
    return p[:i] + ((a + e, b + f),) + p[j + 1:]


def operations(p, minimum):
    labels = [f"D{i+1}" for i, ab in enumerate(p) if positive(ab, minimum)]
    labels += [f"M{i+1}{i+2}" for i in range(len(p) - 1)] + ["drop"]
    return {label: move(p, label, minimum) for label in labels}


def collide(left, right, minimum, parity):
    if len(left) != len(right):
        return "length"
    fixed = None
    for (a, b), (c, d) in zip(left, right):
        m, n = a - c, b - d
        if m == 0:
            if n:
                return "constant_contradiction"
            continue
        value = Fraction(-n, m)
        if fixed is not None and value != fixed:
            return "inconsistent_equations"
        fixed = value
    if fixed is None:
        return "identical"
    if fixed.denominator == 1 and fixed >= minimum and (parity is None or fixed.numerator % 2 == parity):
        return f"collision_{fixed}"
    return f"outside_domain_{fixed}"


def state(word, q=0):
    for letter in word:
        assert letter in "EN"
        q = transitions[q][letter == "N"]
    return q


def fixed_word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return "".join("E" * b + "N" for _, b in p)


def uniform_profile(p, minimum):
    varying = [i for i, (a, _) in enumerate(p) if a]
    assert len(varying) == 1
    i = varying[0]
    assert p[i][0] == 1
    prefix = fixed_word(p[:i])
    suffix = "N" + fixed_word(p[i + 1:])
    seed = minimum + p[i][1]
    assert seed >= 1
    q = state(prefix)
    r = state("E" * seed, q)
    assert state("EE", r) == r, (show(p), minimum, r)
    return (prefix, q, seed, r, suffix, state(suffix, r))


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def rows(block):
    answer = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        fields = [field.strip().strip("`") for field in line.strip("|").split("|")]
        ops = re.findall(r"D\d+|M\d\d|drop", fields[0])
        if ops:
            answer.append((ops, fields[1:]))
    return answer


def profile_rows(block):
    answer = {}
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        fields = [field.strip().strip("`") for field in line.strip("|").split("|")]
        if len(fields) != 7 or not re.fullmatch(r"[EN]+", fields[1]):
            continue
        assert fields[0] not in answer
        answer[fields[0]] = (fields[1], int(fields[2]), int(fields[3]), int(fields[4]), fields[5], int(fields[6]))
    return answer


short_aliases = {
    "R_(c-1)": position("(2,0,0,0,c-1)"),
    "L_(c-1)": position("(1,1,0,0,0,c-1)"),
    "R_c": position("(2,0,0,0,c)"),
    "L_c": position("(1,1,0,0,0,c)"),
    "V_(c-1)": position("(2,1,0,0,0,c-1)"),
}


def parse_child(cell):
    return short_aliases[cell] if cell in short_aliases else position(cell)


table_defs = [
    ("short.R_even", position("(2,0,0,0,c)"), 2, 0,
     section(SHORT, "For even c>=2 the complete R table is:", "For even c>=2 the complete L table is:"), False),
    ("short.L_even", position("(1,1,0,0,0,c)"), 2, 0,
     section(SHORT, "For even c>=2 the complete L table is:", "## 3."), False),
    ("short.V_all", position("(2,1,0,0,0,c)"), 2, None,
     section(SHORT, "For c>=2, V has", "## 4."), False),
    ("short.B_odd", position("(2,1,0,0,1,d)"), 3, 1,
     section(SHORT, "## 4.", "## 5."), False),
    ("od3.B_odd", position("(2,0,0,0,0,d,1)"), 3, 1,
     section(OD3, "## 3.", "## 4."), True),
    ("od3.R_odd", position("(1,1,0,0,0,0,d,0)"), 3, 1,
     section(OD3, "## 4.", "## 5."), True),
    ("od3.K_odd", position("(1,1,0,0,0,1,d,1)"), 3, 1,
     section(OD3, "## 5.", "## 6."), True),
    ("first.J_odd", position("(1,0,0,1,d,2)"), 3, 1,
     section(FIRST, "## 2.", "## 3."), True),
]
report = {"tables": {}, "DFA_profiles": [], "fixed_zero_words": [], "edges": [], "conjugations": []}
inventory = {}
main_rows = {}
for name, parent, minimum, parity, text, with_state in table_defs:
    recorded = {}
    distinct = []
    for labels, fields in rows(text):
        child = parse_child(fields[0])
        assert child not in distinct, (name, "repeated row", show(child))
        distinct.append(child)
        for label in labels:
            assert label not in recorded
            recorded[label] = child
        if with_state:
            assert uniform_profile(child, minimum)[-1] == int(fields[1]), (name, labels)
    generated = operations(parent, minimum)
    assert generated == recorded, name
    eq = Counter()
    for i, left in enumerate(distinct):
        for right in distinct[i + 1:]:
            result = collide(left, right, minimum, parity)
            assert result != "identical" and not result.startswith("collision"), (name, show(left), show(right), result)
            eq[result] += 1
    groups = defaultdict(list)
    for label, child in generated.items():
        groups[child].append(label)
    report["tables"][name] = {
        "parent": show(parent), "minimum": minimum, "parity": parity,
        "raw_operations": len(generated), "distinct_rows": len(distinct),
        "pair_equations": sum(eq.values()), "equation_results": dict(eq),
        "duplicate_groups": [labels for labels in groups.values() if len(labels) > 1],
    }
    inventory[name] = generated
    main_rows[name] = distinct

# Check every claimed short zero profile directly against its actual child.
short_profiles = profile_rows(section(SHORT, "## 5.", "## 6."))
assert len(short_profiles) == 9
for label, claimed in short_profiles.items():
    family, op = label.split()
    name = {"V_even": "short.V_all", "B_odd": "short.B_odd"}[family]
    minimum = 2 if family == "V_even" else 3
    actual = uniform_profile(inventory[name][op], minimum)
    assert actual == claimed, (label, actual, claimed)
    assert actual[-1] in accepting
    report["DFA_profiles"].append({"label": "short." + label, "minimum": minimum, "profile": actual})

# Independently check the zero parity uses imported via hooks, M and C,
# without converting a rejecting state into a numerical value.
for name, op in [("short.R_even", "D1"), ("short.R_even", "M12"), ("short.L_even", "D1")]:
    actual = uniform_profile(inventory[name][op], 2)
    assert actual[-1] in accepting
    report["DFA_profiles"].append({"label": name + "." + op + " supplementary zero", "minimum": 2, "profile": actual})

for family, start, end in [("B", "### B profiles", "### R profiles"), ("R", "### R profiles", "### K profiles"), ("K", "### K profiles", "## 7.")]:
    parsed = profile_rows(section(OD3, start, end))
    name = f"od3.{family}_odd"
    assert len(parsed) == len(main_rows[name])
    for label, claimed in parsed.items():
        first_op = re.findall(r"D\d+|M\d\d|drop", label)[0]
        actual = uniform_profile(inventory[name][first_op], 3)
        assert actual == claimed, (name, label, actual, claimed)
        report["DFA_profiles"].append({"label": name + "." + label, "minimum": 3, "profile": actual})

first_profiles = profile_rows(section(FIRST, "## 5.", "## 6."))
assert len(first_profiles) == 8
for label, claimed in first_profiles.items():
    first_op = re.findall(r"D\d+|M\d\d|drop", label)[0]
    actual = uniform_profile(inventory["first.J_odd"][first_op], 3)
    assert actual == claimed
    report["DFA_profiles"].append({"label": "first.J_odd." + label, "minimum": 3, "profile": actual})
actual_s = uniform_profile(position("(3,0,0,1,d,1,1)"), 3)
assert actual_s == ("EEENNNEN", 8, 3, 5, "NENEN", 2)
assert actual_s[-1] in accepting
report["DFA_profiles"].append({"label": "first.S_odd", "minimum": 3, "profile": actual_s})
actual_w = uniform_profile(position("(1,0,0,1,d,1,1)"), 3)
assert actual_w[-1] not in accepting
report["DFA_profiles"].append({"label": "first.W_odd supplementary non-P only", "minimum": 3, "profile": actual_w})

for text in ["(2,0,0,0)", "(2,1,0,0,0)"]:
    word = fixed_word(position(text))
    q = state(word)
    assert q in accepting
    report["fixed_zero_words"].append({"position": text, "word": word, "state": q})


def edge(label, p, op, target, minimum=2):
    assert move(p, op, minimum) == target, (label, show(p), op, show(target))
    report["edges"].append({"label": label, "source": show(p), "move": op, "target": show(target)})


def named_edge(label, family, op, reply, target, minimum=2):
    edge(label, inventory[family][op], reply, position(target), minimum)


# Short proof: real V1 boundary uses three actual options.
v1 = position("(2,1,0,0,0,1)")
for op, target in [("drop", "(2,1,0,0,0)"), ("D6", "(2,1,0,0,0,0)"), ("D1", "(1,1,0,0,0,1)")]:
    edge("short.V1." + op, v1, op, position(target))
named_edge("short.V odd D2 reply", "short.V_all", "D2", "M12", "(2,0,0,0,c)", 3)
named_edge("short.V odd M12 reply", "short.V_all", "M12", "D1", "(2,0,0,0,c)", 3)
named_edge("short.V odd zero-merge reply", "short.V_all", "M23", "D1", "(1,1,0,0,c)", 3)
edge("short.K actual B option", position("(1,1,1,0,0,1,d)"), "M12", position("(2,1,0,0,1,d)"), 3)
edge("short.V89 rejected candidate target", position("(1,1,1,0,0,1,d,2)"), "drop", position("(1,1,1,0,0,1,d)"), 3)
edge("short.V78 rejected candidate target", position("(1,1,1,0,0,1,d+1,1)"), "M78", position("(1,1,1,0,0,1,d+2)"), 3)

# O-D3 proof: all reply obligations plus the actual two edges from O.
named_edge("od3.B central induction", "od3.B_odd", "D6", "D6", "(2,0,0,0,0,d-2,1)", 3)
named_edge("od3.B fixed rectangle reply", "od3.B_odd", "drop", "drop", "(2,0,0,0,0)", 3)
named_edge("od3.R final row reply", "od3.R_odd", "drop", "M23", "(1,1,0,0,0,d)", 3)
named_edge("od3.K D1 reply", "od3.K_odd", "D1", "drop", "(1,0,0,0,1,d)", 3)
named_edge("od3.K D8 reply", "od3.K_odd", "D8", "D6", "(1,1,0,0,0,0,d,0)", 3)
named_edge("od3.K M12 reply", "od3.K_odd", "M12", "D5", "(2,0,0,0,0,d,1)", 3)
named_edge("od3.K M78 reply", "od3.K_odd", "M78", "M67", "(1,1,0,0,0,d+2)", 3)
named_edge("od3.K drop reply", "od3.K_odd", "drop", "D1", "(1,0,0,0,1,d)", 3)
edge("od3.O local D3", position("(1,1,1,0,0,1,d,1,1)"), "D3", position("(1,1,0,0,0,1,d,1,1)"), 3)
edge("od3.UO3 actual value-two reply", position("(1,1,0,0,0,1,d,1,1)"), "drop", position("(1,1,0,0,0,1,d,1)"), 3)

# Final candidate obstruction. No recursive W or S inventories are made.
named_edge("first.J D1 reply", "first.J_odd", "D1", "D1", "(d,2)", 3)
named_edge("first.J M45 reply", "first.J_odd", "M45", "D5", "(1,0,0,d+1,1)", 3)
edge("first.W actual J option", position("(1,0,0,1,d,1,1)"), "M67", position("(1,0,0,1,d,2)"), 3)
edge("first.UO2 proposed W target", position("(1,0,1,0,0,1,d,1,1)"), "D1", position("(1,0,0,1,d,1,1)"), 3)
edge("first.OM12 proposed S target", position("(2,1,0,0,1,d,1,1)"), "M12", position("(3,0,0,1,d,1,1)"), 3)
edge("first.OM23 proposed S target", position("(1,2,0,0,1,d,1,1)"), "M12", position("(3,0,0,1,d,1,1)"), 3)
edge("first.O local D2 identification", position("(1,1,1,0,0,1,d,1,1)"), "D2", position("(1,0,1,0,0,1,d,1,1)"), 3)


def conjugation(label, p, target):
    source_word, target_word = fixed_word(position(p)), fixed_word(position(target))
    assert source_word[::-1].translate(str.maketrans("EN", "NE")) == target_word
    report["conjugations"].append({"label": label, "source": p, "target": target, "source_word": source_word, "target_word": target_word})


conjugation("short.L drop", "(1,1,0,0,0)", "(4,1)")
conjugation("short.V0", "(2,1,0,0,0,0)", "(5,1,0)")
conjugation("short.B drop", "(2,1,0,0,1)", "(1,3,1,0)")
conjugation("od3.fixed rectangle", "(2,0,0,0,0)", "(5,0)")
conjugation("od3.actual B1", "(2,0,0,0,0,1,1)", "(1,1,5,0)")
conjugation("od3.optional actual K1", "(1,1,0,0,0,1,1,1)", "(1,1,1,4,1)")
conjugation("first.actual W1", "(1,0,0,1,1,1,1)", "(1,1,1,1,3)")

report["totals"] = {
    "raw_operations": sum(t["raw_operations"] for t in report["tables"].values()),
    "distinct_rows": sum(t["distinct_rows"] for t in report["tables"].values()),
    "affine_pair_comparisons": sum(t["pair_equations"] for t in report["tables"].values()),
    "manuscript_DFA_profiles": len(report["DFA_profiles"]) - 4,
    "supplementary_DFA_profiles": 4,
    "fixed_zero_words": len(report["fixed_zero_words"]),
    "actual_edges": len(report["edges"]),
    "fixed_conjugations": len(report["conjugations"]),
}
report["boundary_scope"] = {
    "short.R_L": "even c>=2; odd predecessor at c=2 equals the accepted actual odd-1 base",
    "short.V": "V1>=3 from three actual options; even induction starts at c=2; odd equality starts at c=3",
    "od3.B": "actual B1 via the prefix rectangle at c=5; every subsequent induction call decreases d by two",
    "od3.K": "all odd d>=3 from direct support calls; no K induction or use of its optional endpoint",
}
report["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
report["input_revision"] = FROZEN_REVISION
report["input_bindings"] = INPUT_BINDINGS
print(json.dumps(report, ensure_ascii=False, indent=2))
