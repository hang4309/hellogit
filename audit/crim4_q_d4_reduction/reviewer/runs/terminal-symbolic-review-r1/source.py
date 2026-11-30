"""Independent symbolic review of the four terminal families.

No SG evaluation, recurrence, tree expansion, parameter sweep, old executable,
or current author executable is used. This program only reconstructs the
named one-step moves, solves affine equalities, checks fixed DFA identities,
and checks the five named reply edges and their accepted theorem domains.
"""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict, Counter
import ast
import hashlib
import itertools
import json
import re

ROOT = Path(__file__).resolve().parent
AUTHOR = Path("/workspace/scratch/ed9e1de5dec9/q_d4_terminal_author/frozen/CRIM4_Q_D4_TERMINAL_SUPPORTS.md")
EXPECTED = "77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df"
raw = AUTHOR.read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED
text = raw.decode()
snapshot = ROOT / "terminal_input.md"
assert not snapshot.exists()
snapshot.write_bytes(raw)
print("INPUT_SHA256", EXPECTED)

# Only literal AST data extraction. No accepted source module is imported,
# executed, compiled, or used as a source of procedural code.
accepted = ROOT / "accepted" / "crim4_family_automaton_check.py"
tree = ast.parse(accepted.read_text())
literals = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        key = node.targets[0].id
        if key == "TRANSITIONS":
            literals[key] = ast.literal_eval(node.value)
        elif key == "ACCEPTING":
            assert isinstance(node.value, ast.Call)
            assert isinstance(node.value.func, ast.Name) and node.value.func.id == "frozenset"
            assert len(node.value.args) == 1 and not node.value.keywords
            literals[key] = frozenset(ast.literal_eval(node.value.args[0]))
T = literals["TRANSITIONS"]
P = literals["ACCEPTING"]
assert len(T) == 17 and all(len(t) == 2 for t in T)
assert P == frozenset({0, 1, 2, 4, 10, 14, 16})
assert all(0 <= n < 17 for t in T for n in t)
print("DFA_LITERAL_DATA", json.dumps({"transitions": T, "accepting": sorted(P)}))

def delta(s, w):
    for letter in w:
        assert letter in "EN"
        s = T[s][0 if letter == "E" else 1]
    return s

# A coordinate is the exact affine polynomial a*d+b, with rational solving
# below. Positivity is proved from slope and minimum d=3, not sampled.
Z = (0, 0)
D = (1, 0)
def C(n):
    return (0, n)

def family(*xs):
    return tuple(D if x == "d" else C(x) for x in xs)

parents = {
    "V2": family(1, 0, 2, "d", 1, 0),
    "F2": family(3, 0, 2, "d", 1, 0),
    "T2": family(1, 0, 1, 0, 1, 1, "d", 1, 0),
    "T56": family(1, 1, 1, 0, 2, "d", 1, 0),
}
targets = {
    "OldS2": family(1, 1, "d", 1, 0),
    "OldS4": family(1, 1, 1, 1, "d", 1, 0),
    **parents,
}

def coordinate_str(x):
    a, b = x
    if not a:
        return str(b)
    assert a == 1
    return "d" + (f"+{b}" if b > 0 else str(b) if b < 0 else "")

def tuple_str(xs):
    return "(" + ",".join(map(coordinate_str, xs)) + ")"

def positive(x):
    a, b = x
    assert a >= 0
    if x == Z:
        return False
    assert 3 * a + b > 0, ("domain not constant in positivity", x)
    return True

def canonical(xs):
    xs = list(xs)
    while xs and xs[0] == Z:
        xs.pop(0)
    assert all(x == Z or positive(x) for x in xs)
    return tuple(xs)

def apply(xs, label):
    xs = list(xs)
    if label.startswith("D"):
        i = int(label[1:]) - 1
        assert 0 <= i < len(xs) and positive(xs[i])
        a, b = xs[i]
        xs[i] = (a, b - 1)
    elif label.startswith("M"):
        assert len(label) == 3
        i, j = int(label[1]) - 1, int(label[2]) - 1
        assert j == i + 1 and 0 <= i < j < len(xs)
        a, b = xs[i]
        c, e = xs[j]
        xs[i:j+1] = [(a+c, b+e)]
    else:
        assert label == "drop" and xs
        xs.pop()
    return canonical(xs)

def all_one_steps(xs):
    labels = [f"D{i+1}" for i, x in enumerate(xs) if positive(x)]
    labels += [f"M{i+1}{i+2}" for i in range(len(xs)-1)]
    labels += ["drop"]
    return {label: apply(xs, label) for label in labels}

def affine(node):
    if isinstance(node, ast.Constant):
        assert isinstance(node.value, int)
        return C(node.value)
    if isinstance(node, ast.Name):
        assert node.id == "d"
        return D
    assert isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub))
    a, b = affine(node.left)
    c, e = affine(node.right)
    sign = 1 if isinstance(node.op, ast.Add) else -1
    return a + sign*c, b + sign*e

def parse_tuple(s):
    node = ast.parse(s, mode="eval").body
    assert isinstance(node, ast.Tuple)
    return tuple(affine(n) for n in node.elts)

def word_profile(xs):
    ids = [i for i, (a, b) in enumerate(xs) if a]
    assert len(ids) == 1
    i = ids[0]
    assert xs[i][0] == 1
    u = "".join("E"*b + "N" for a, b in xs[:i])
    v = "N" + "".join("E"*b + "N" for a, b in xs[i+1:])
    seed = 3 + xs[i][1]
    assert seed >= 2
    q = delta(0, u)
    r = delta(q, "E" * seed)
    ee = delta(r, "EE")
    assert ee == r, (tuple_str(xs), q, seed, r, ee)
    s = delta(r, v)
    return u, q, seed, r, v, s

def collision(xs, ys):
    if len(xs) != len(ys):
        return {"kind": "different_length"}
    roots = set()
    equations = []
    for (a,b), (c,e) in zip(xs, ys):
        slope, const = a-c, b-e
        equations.append([slope, const])
        if not slope and const:
            return {"kind": "constant_contradiction", "equations": equations}
        if slope:
            roots.add(Fraction(-const, slope))
    if len(roots) > 1:
        return {"kind": "inconsistent_roots", "equations": equations, "roots": list(map(str, sorted(roots)))}
    if not roots:
        return {"kind": "identical"}
    r, = roots
    legal = r.denominator == 1 and r >= 3 and r.numerator % 2 == 1
    assert not legal, ("unreported legal collision", tuple_str(xs), tuple_str(ys), str(r))
    return {"kind": "excluded_root", "equations": equations, "root": str(r)}

claims = {}
for name in parents:
    head = re.search(r"^## \d+\. " + re.escape(name) + r":.*$", text, re.M)
    assert head, name
    start = head.end()
    end = re.search(r"^## ", text[start:], re.M)
    block = text[start: start + end.start() if end else len(text)]
    tables = [[]]
    for line in block.splitlines():
        if line.startswith("| Operation(s) |"):
            tables.append([])
        elif line.startswith("| ") and not line.startswith("|---"):
            tables[-1].append([x.strip() for x in line.strip("|").split("|")])
    assert len(tables) == 3 and tables[0] == []
    value_rows, state_rows = tables[1:]
    claims[name] = []
    for row, pr in zip(value_rows, state_rows, strict=True):
        assert len(row) == 4 and len(pr) == 7
        labels = tuple(row[0].split(", "))
        assert tuple(pr[0].split(", ")) == labels
        xs = parse_tuple(row[1].strip("`"))
        profile = (pr[1].strip("`"), int(pr[2]), int(pr[3]), int(pr[4]), pr[5].strip("`"), int(pr[6]))
        assert profile[-1] == int(row[2])
        claims[name].append((labels, xs, profile, row[3]))

all_collisions = []
derived = {}
totals = Counter()
for name, xs in parents.items():
    edges = all_one_steps(xs)
    groups = defaultdict(list)
    for label, child in edges.items():
        groups[child].append(label)
    claimed_groups = {child: labels for labels, child, _, _ in claims[name]}
    assert len(claimed_groups) == len(claims[name])
    assert dict(groups) == {child: list(labels) for child, labels in claimed_groups.items()}
    all_labels = [label for labels, _, _, _ in claims[name] for label in labels]
    assert len(all_labels) == len(set(all_labels)) == len(edges)
    expected_profiles = {child: profile for _, child, profile, _ in claims[name]}
    dispositions = {child: disposition for _, child, _, disposition in claims[name]}
    nonzero = []
    derived[name] = []
    for child, labels in groups.items():
        p = word_profile(child)
        assert p == expected_profiles[child], (name, labels, p, expected_profiles[child])
        status = "P" if p[-1] in P else "N"
        if status == "P":
            assert dispositions[child] == "P, hence value 0"
        else:
            nonzero.append(child)
        row = {"labels": labels, "child": tuple_str(child), "u": p[0], "q": p[1], "seed_exponent": p[2], "r": p[3], "EE(r)": delta(p[3], "EE"), "v": p[4], "state": p[5], "PN": status}
        derived[name].append(row)
        print("ROW", name, json.dumps(row))
    for (x, xl), (y, yl) in itertools.combinations(groups.items(), 2):
        result = collision(x,y)
        assert result["kind"] != "identical"
        row = {"family": name, "left": xl, "right": yl, **result}
        all_collisions.append(row)
        print("COLLISION", json.dumps(row))
    nump = len(groups) - len(nonzero)
    actual_counts = (len(edges), len(groups), nump, len(nonzero))
    expected_counts = {"V2": (10,8,7,1), "F2": (10,8,8,0), "T2": (15,12,11,1), "T56": (14,12,9,3)}[name]
    assert actual_counts == expected_counts
    print("COUNTS", name, actual_counts)
    totals.update(raw=len(edges), distinct=len(groups), P=nump, N=len(nonzero))

# Compute OAE properties from partition geometry rather than accepting the
# asserted tile names or parity description.
for n in (2,4):
    increments = [1] * n
    cumulative = list(itertools.accumulate(increments))
    rows = list(reversed(cumulative))
    columns = [sum(length >= j for length in rows) for j in range(1, rows[0]+1)]
    assert all(length % 2 == 0 for length in rows[::2])
    assert all(height % 2 == 0 for height in columns[::2])
    assert targets[f"OldS{n}"] == tuple(map(C, increments)) + family("d", 1, 0)
    print("OLD_THEOREM_3_DOMAIN", json.dumps({"prefix": [1]*n, "word": "EN"*n, "rows_top_down": rows, "columns_left_right": columns, "suffix": "Y_d(1)", "d": "odd >=3", "n": 1, "OAE": True}))

expected_replies = {
    ("V2", "M12"): ("D2", "OldS2"),
    ("T2", "M12"): ("M23", "OldS4"),
    ("T56", "D1"): ("D1", "V2"),
    ("T56", "M23"): ("M12", "F2"),
    ("T56", "M34"): ("D4", "OldS4"),
}
rank = {"OldS2": 0, "OldS4": 0, "V2": 1, "F2": 1, "T2": 2, "T56": 2}
replies = []
for name, data in claims.items():
    for labels, child, profile, disposition in data:
        if profile[-1] in P:
            continue
        reply, target = expected_replies[(name, labels[0])]
        assert disposition == reply + " to " + target
        actual = apply(child, reply)
        assert actual == targets[target]
        assert rank[target] < rank[name]
        record = {"family": name, "child_operations": labels, "child": tuple_str(child), "reply": reply, "target_name": target, "target": tuple_str(actual), "dependency_rank_from": rank[name], "dependency_rank_to": rank[target]}
        print("LEGAL_REPLY", json.dumps(record))
        replies.append(record)
assert len(replies) == 5

# This performs no search: it checks only the two explicitly claimed H edges
# and their last-coordinate decrements.
H = family(1,1,1,0,1,1,"d",1,1)
for label, target in (("D2", "T2"), ("M56", "T56")):
    child = apply(H,label)
    reply_label = "D" + str(len(child))
    target_tuple = apply(child,reply_label)
    assert target_tuple == parents[target]
    print("H_ROW_EXCLUSION", json.dumps({"H_operation": label, "H_child": tuple_str(child), "reply": reply_label, "target": target, "assertion": "child SG != 1 only"}))

assert totals == Counter(raw=49, distinct=40, P=35, N=5)
assert len(all_collisions) == 188
collision_summary = Counter(row["kind"] for row in all_collisions)
print("COLLISION_SUMMARY", json.dumps(collision_summary, sort_keys=True))
print("TOTALS", json.dumps(totals, sort_keys=True))
(ROOT / "terminal_derived.json").write_text(json.dumps({"rows": derived, "collisions": all_collisions, "replies": replies, "totals": dict(totals)}, indent=2) + "\n")
print("REVIEWER_CHECKER_RESULT: all exact symbolic assertions satisfied; mathematical grade is in sealed reviewer report")
