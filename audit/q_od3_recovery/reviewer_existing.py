#!/usr/bin/env python3
"""Independent exact one-layer review; no SG evaluator or parameter sweep.

Coordinates are affine pairs (a,b) representing a*d+b. Only positive
decrements, adjacent merges and final deletion are enumerated. State claims
are verified by the d=3 seed and an EE fixed point, never by parameter scans.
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
args = parser.parse_args()
FROZEN_REVISION = "6495f318a05ab106f31f42c5a8a606964a938a08"
INPUT_BINDINGS = {}


def pinned_text(name, expected):
    data = subprocess.check_output(["git", "-C", str(args.repo), "show", f"{FROZEN_REVISION}:research/{name}"])
    digest = hashlib.sha256(data).hexdigest()
    assert digest == expected, (name, digest, expected)
    INPUT_BINDINGS[name] = digest
    return data.decode()


TERMINAL = pinned_text("CRIM4_Q_D4_O_TERMINAL_REPLY.md", "ed14a885ddf22fa95110ae30090cef35efcd51c7f27f572bf36b67375d7f85be")
TWO = pinned_text("CRIM4_Q_D4_O_TWO_REDUCTION.md", "3f3768d2f7392e527ef5ba705f405fc30ba43aa238d9e5716b8742433072715d")
SOURCE = pinned_text("crim4_family_automaton_check.py", "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66")

# Read only literal data; do not import or execute the accepted program.
TRANSITIONS = None
ACCEPTING = None
for node in ast.parse(SOURCE).body:
    if isinstance(node, ast.Assign):
        names = [n.id for n in node.targets if isinstance(n, ast.Name)]
        if "TRANSITIONS" in names:
            TRANSITIONS = ast.literal_eval(node.value)
        if "ACCEPTING" in names:
            assert isinstance(node.value, ast.Call)
            assert isinstance(node.value.func, ast.Name)
            assert node.value.func.id == "frozenset"
            ACCEPTING = frozenset(ast.literal_eval(node.value.args[0]))
assert len(TRANSITIONS) == 17
assert ACCEPTING == {0, 1, 2, 4, 10, 14, 16}


def coordinate(text):
    text = text.strip()
    if re.fullmatch(r"\d+", text):
        return (0, int(text))
    match = re.fullmatch(r"d([+-]\d+)?", text)
    assert match, text
    return (1, int(match[1] or 0))


def tup(text):
    matches = re.findall(r"\(([0-9d,+\-\s]+)\)", text)
    matches = [item for item in matches if "," in item]
    assert len(matches) == 1, (text, matches)
    return tuple(coordinate(item) for item in matches[0].split(","))


def show(position):
    def item(p):
        a, b = p
        if a == 0:
            return str(b)
        assert a == 1
        return "d" if b == 0 else f"d{b:+d}"
    return "(" + ",".join(map(item, position)) + ")"


def trim(position):
    position = tuple(position)
    while position and position[0] == (0, 0):
        position = position[1:]
    return position


def legal_positive(p):
    # All coefficients used here are nonnegative. Checking the minimum d=3
    # therefore proves the domain condition for every d>=3.
    a, b = p
    assert a >= 0
    if a == 0 and b == 0:
        return False
    assert 3 * a + b > 0, p
    return True


def apply(position, operation):
    if operation == "drop":
        assert position
        return position[:-1]
    if operation.startswith("D"):
        i = int(operation[1:]) - 1
        assert legal_positive(position[i])
        a, b = position[i]
        return trim(position[:i] + ((a, b - 1),) + position[i + 1:])
    match = re.fullmatch(r"M(\d)(\d)", operation)
    assert match
    i, j = int(match[1]) - 1, int(match[2]) - 1
    assert j == i + 1
    a, b = position[i]
    c, e = position[j]
    return position[:i] + ((a + c, b + e),) + position[j + 1:]


def one_layer(position):
    operations = [f"D{i+1}" for i, p in enumerate(position) if legal_positive(p)]
    operations += [f"M{i+1}{i+2}" for i in range(len(position) - 1)]
    operations += ["drop"]
    return {op: apply(position, op) for op in operations}


def equality_domain(left, right):
    """Solve simultaneous affine equalities exactly over odd d>=3."""
    if len(left) != len(right):
        return "different_length"
    candidate = None
    for (a, b), (c, e) in zip(left, right):
        slope, constant = a - c, b - e
        if slope == 0:
            if constant != 0:
                return "constant_contradiction"
            continue
        here = Fraction(-constant, slope)
        if candidate is not None and here != candidate:
            return "inconsistent_equations"
        candidate = here
    if candidate is None:
        return "identical"
    if candidate.denominator == 1 and candidate >= 3 and candidate.numerator % 2:
        return f"domain_collision_at_{candidate}"
    return f"outside_domain_{candidate}"


def state(word, initial=0):
    q = initial
    for letter in word:
        assert letter in "EN"
        q = TRANSITIONS[q][0 if letter == "E" else 1]
    return q


def profile(position):
    variables = [i for i, (a, _) in enumerate(position) if a != 0]
    assert len(variables) == 1
    i = variables[0]
    assert position[i][0] == 1
    u = "".join("E" * b + "N" for a, b in position[:i])
    v = "N" + "".join("E" * b + "N" for a, b in position[i + 1:])
    seed = 3 + position[i][1]
    assert seed > 0
    q = state(u)
    r = state("E" * seed, q)
    assert state("EE", r) == r, (show(position), r)
    s = state(v, r)
    return (u, q, seed, r, v, s)


def between(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def table_rows(block):
    rows = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        columns = [c.strip().strip("`") for c in line.strip("|").split("|")]
        operations = re.findall(r"D\d+|M\d\d|drop", columns[0])
        if not operations:
            continue
        rows.append((operations, tup(columns[1]), int(columns[2]), columns[3]))
    return rows


def profiles(block):
    result = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        fields = [field.strip().strip("`") for field in line.strip("|").split("|")]
        if len(fields) != 7 or not re.fullmatch("[EN]+", fields[1]):
            continue
        result.append((fields[0], (fields[1], int(fields[2]), int(fields[3]), int(fields[4]), fields[5], int(fields[6]))))
    return result


PARENTS = {
    "Z0": tup("(2,0,0,0,1,d,0)"),
    "Z1": tup("(3,0,0,1,d,0)"),
    "F0": tup("(2,0,0,0,1,d,1,0)"),
    "F1": tup("(3,0,0,1,d,1,0)"),
    "E": tup("(2,1,0,0,d+1,1,0)"),
    "T": tup("(1,1,1,0,0,1,d,1,0)"),
    "O": tup("(1,1,1,0,0,1,d,1,1)"),
}
SECTIONS = {
    "Z0": ("### 2.1 Z0:", "### 2.2 Z1:"),
    "Z1": ("### 2.2 Z1:", "## 3."),
    "F0": ("## 3.", "## 4."),
    "F1": ("## 4.", "## 5."),
    "E": ("## 5.", "## 6."),
    "T": ("## 6.", "## 7."),
}
PROFILE_ROWS = defaultdict(list)
for label, entry in profiles(between(TERMINAL, "### 7.1", "### 7.3")):
    PROFILE_ROWS[label.split()[0]].append(entry)
for family, start, end in [("E", "### 7.3", "### 7.4"), ("T", "### 7.4", "## 8.")]:
    PROFILE_ROWS[family] = [entry for _, entry in profiles(between(TERMINAL, start, end))]
PROFILE_ROWS["O"] = [entry for _, entry in profiles(between(TWO, "## 7.", "## 8."))]

report = {"method": "exact affine one-layer operations, simultaneous equality solving, seed plus EE fixed-point proofs", "tables": {}, "edges": [], "conjugations": []}
inventories = {}
for family, parent in PARENTS.items():
    source = TWO if family == "O" else TERMINAL
    start, end = ("## 2.", "## 3.") if family == "O" else SECTIONS[family]
    rows = table_rows(between(source, start, end))
    generated = one_layer(parent)
    recorded = {}
    seen = set()
    classifications = {}
    for operations, position, claimed_state, reason in rows:
        assert position not in seen, (family, show(position), "duplicate displayed row")
        seen.add(position)
        actual_profile = profile(position)
        assert actual_profile[-1] == claimed_state, (family, operations, actual_profile, claimed_state)
        classifications[position] = claimed_state in ACCEPTING
        for op in operations:
            assert op not in recorded
            recorded[op] = position
    assert generated == recorded, (family, generated, recorded)
    assert [profile(row[1]) for row in rows] == PROFILE_ROWS[family], family
    collisions = Counter()
    for i, row in enumerate(rows):
        for other in rows[i + 1:]:
            solution = equality_domain(row[1], other[1])
            assert solution != "identical" and not solution.startswith("domain_collision"), (family, show(row[1]), show(other[1]), solution)
            collisions[solution] += 1
    grouped = defaultdict(list)
    for op, child in generated.items():
        grouped[child].append(op)
    report["tables"][family] = {
        "parent": show(parent), "raw_operations": len(generated),
        "distinct_rows": len(rows), "P_rows": sum(classifications.values()),
        "N_rows": len(rows) - sum(classifications.values()),
        "DFA_profiles_checked": len(PROFILE_ROWS[family]),
        "pair_equations_checked": sum(collisions.values()),
        "pair_equation_results": dict(collisions),
        "exact_duplicate_groups": [ops for ops in grouped.values() if len(ops) > 1],
        "d3_extra_collision": False,
    }
    inventories[family] = generated


def edge(label, source, op, target):
    assert apply(source, op) == target, (label, show(source), op, show(target))
    report["edges"].append({"label": label, "source": show(source), "operation": op, "target": show(target), "affine_identity": True})


# Independently specified response contracts, rather than values inferred
# from the numerical identity of a rejecting automaton state.
response_contracts = [
    ("F0", "drop", "D7", PARENTS["Z0"]),
    ("F1", "drop", "D6", PARENTS["Z1"]),
    ("E", "drop", "D5", tup("(2,1,0,0,d,1)")),
    ("T", "D1", "drop", tup("(1,1,0,0,1,d,1)")),
    ("T", "D3", "M12", PARENTS["F0"]),
    ("T", "M23", "M12", PARENTS["F1"]),
    ("T", "M67", "M12", PARENTS["E"]),
]
covered = defaultdict(set)
for family, first_op, reply, target in response_contracts:
    child = inventories[family][first_op]
    assert profile(child)[-1] not in ACCEPTING
    edge(f"{family}.{first_op} reply", child, reply, target)
    covered[family].add(child)
for family in ("Z0", "Z1", "F0", "F1", "E", "T"):
    non_p = {child for child in inventories[family].values() if profile(child)[-1] not in ACCEPTING}
    assert covered[family] == non_p, (family, covered[family], non_p)
    assert any(profile(child)[-1] in ACCEPTING for child in inventories[family].values())
report["terminal_non_P_response_coverage"] = "all 7 distinct non-P rows have exactly their specified legal replies"

edge("O terminal witness", PARENTS["O"], "D9", PARENTS["T"])
edge("J^O no-two reply", inventories["O"]["M34"], "M34", tup("(1,1,1,1,d,1,1)"))
edge("central decreasing reply", inventories["O"]["D7"], "D7", tup("(1,1,1,0,0,1,d-2,1,1)"))
edge("H actual O option", tup("(1,1,1,0,1,1,d,1,1)"), "D5", PARENTS["O"])
edge("V89 candidate reply only", inventories["O"]["M89"], "drop", tup("(1,1,1,0,0,1,d)"))
edge("V78 candidate reply only", inventories["O"]["M78"], "M78", tup("(1,1,1,0,0,1,d+2)"))


def fixed_word(position):
    assert all(a == 0 for a, _ in position)
    return "".join("E" * b + "N" for _, b in position)


def conjugation(label, source, target):
    word = fixed_word(source)
    transformed = word[::-1].translate(str.maketrans("EN", "NE"))
    assert transformed == fixed_word(target)
    report["conjugations"].append({"label": label, "source_word": word, "conjugate_word": transformed, "target": show(target)})


conjugation("actual O1 base", tup("(1,1,1,0,0,1,1,1,1)"), tup("(1,1,1,1,3,1,1)"))
conjugation("K1 obstruction", tup("(1,1,1,0,0,1,1)"), tup("(1,1,3,1,1)"))
edge("conjugate K1 has covered two-left option", tup("(1,1,3,1,1)"), "M45", tup("(1,1,3,2)"))

report["totals"] = {
    "raw_operations": sum(row["raw_operations"] for row in report["tables"].values()),
    "distinct_rows": sum(row["distinct_rows"] for row in report["tables"].values()),
    "pair_equations_checked": sum(row["pair_equations_checked"] for row in report["tables"].values()),
    "DFA_profiles_checked": sum(row["DFA_profiles_checked"] for row in report["tables"].values()),
    "legal_reply_edges_checked": len(report["edges"]),
    "fixed_conjugations_checked": len(report["conjugations"]),
}
report["limitations"] = [
    "P/N correctness uses the accepted DFA theorem; this script checks its exact application.",
    "Accepted Cgap=1, Wj=1, four-left value 2 and two-left value 2 contracts are proof inputs, not computed SG values.",
    "No exact positive value of O_d for odd d>=3 is computed or established.",
    "No SG evaluation, recursive game tree, parameter sweep, old certificate execution, or test suite is performed.",
]
report["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
report["input_revision"] = FROZEN_REVISION
report["input_bindings"] = INPUT_BINDINGS
print(json.dumps(report, ensure_ascii=False, indent=2))
