#!/usr/bin/env python3
"""Fresh, independent symbolic verification of one F-family proof.

Only standard-library code. No SG evaluation, game-tree recursion, parameter
sweep, old checker execution, author program, or reviewer program is used.
--output names a new JSON FILE. The proof may be placed flat beside this script.
"""

from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess
import sys
import traceback


PIN = "6154612f14970fc488489487e0212fc006cff3ec"
PROOF_NAME = "CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md"
PROOF_HASH = "47116e5f112176bca88926ba468ab972e66340105c1f9c7c4caf4bf795e97f49"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_D4_U2_OBSTRUCTION.md": "20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975",
    "CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md": "033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876",
}


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Affine:
    """a*d+b on the symbolic domain d=3+2*n, n a nonnegative integer."""
    a: int
    b: int

    def __add__(self, other):
        if isinstance(other, int):
            other = Affine(0, other)
        return Affine(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        if isinstance(other, int):
            other = Affine(0, other)
        return Affine(self.a - other.a, self.b - other.b)

    def at(self, d):
        return self.a * d + self.b

    def positive(self):
        return self.a >= 0 and self.at(3) > 0

    def nonnegative(self):
        return self.a >= 0 and self.at(3) >= 0

    def label(self):
        if self.a == 0:
            return str(self.b)
        lead = "d" if self.a == 1 else str(self.a) + "d"
        return lead + ("+" + str(self.b) if self.b > 0 else str(self.b) if self.b else "")


ZERO = Affine(0, 0)
D = Affine(1, 0)


def pos(*coordinates):
    return tuple(x if isinstance(x, Affine) else Affine(0, x) for x in coordinates)


def tuple_label(position):
    return "(" + ",".join(x.label() for x in position) + ")"


def encoded(position):
    return {"tuple": tuple_label(position), "coordinates": [[x.a, x.b] for x in position]}


def canonical(position):
    if not position:
        return True
    return position[0].positive() and all(x.nonnegative() for x in position[1:])


def decrement(position, index):
    """One-based local index; trim newly leading zeros only."""
    if index < 1 or index > len(position) or not position[index - 1].positive():
        raise ValueError("illegal decrement " + str(index) + " in " + tuple_label(position))
    result = list(position)
    result[index - 1] = result[index - 1] - 1
    if index == 1:
        while result and result[0] == ZERO:
            result.pop(0)
    result = tuple(result)
    if not canonical(result):
        raise ValueError("target needs a domain split, which this checker must not guess")
    return result


def merge(position, index):
    if index < 1 or index >= len(position):
        raise ValueError("illegal merge")
    i = index - 1
    return position[:i] + (position[i] + position[i + 1],) + position[i + 2:]


def move(position, operation):
    if operation == "drop":
        if not position:
            raise ValueError("drop from empty position")
        return position[:-1]
    if operation.startswith("D"):
        return decrement(position, int(operation[1:]))
    match = re.fullmatch(r"M([1-8])([2-9])", operation)
    if match and int(match.group(2)) == int(match.group(1)) + 1:
        return merge(position, int(match.group(1)))
    raise ValueError("unsupported operation " + operation)


def complete_f_inventory(position):
    """The sole complete one-step expansion in this verifier."""
    operations = []
    for i, coordinate in enumerate(position, 1):
        if coordinate.positive():
            operations.append(("D" + str(i), decrement(position, i)))
        elif coordinate != ZERO:
            raise ValueError("decrement legality is not constant over the full domain")
    for i in range(1, len(position)):
        operations.append(("M" + str(i) + str(i + 1), merge(position, i)))
    operations.append(("drop", position[:-1]))
    return operations


def parse_position(text):
    result = []
    for term in text.strip().strip("()").split(","):
        term = term.strip()
        if re.fullmatch(r"-?\d+", term):
            result.append(Affine(0, int(term)))
        else:
            match = re.fullmatch(r"d([+-]\d+)?", term)
            if not match:
                raise ValueError("unexpected tuple term " + repr(term))
            result.append(Affine(1, int(match.group(1) or 0)))
    return tuple(result)


def collision(left, right):
    """Solve all coordinate equations over Q; intersect with odd d>=3."""
    record = {"left": tuple_label(left), "right": tuple_label(right)}
    if len(left) != len(right):
        return record | {"solution": "empty", "reason": "different tuple lengths", "domain_collision": False}
    equations = [x - y for x, y in zip(left, right)]
    record["equations_a_d_plus_b_equals_zero"] = [[e.a, e.b] for e in equations]
    candidate = None
    for equation in equations:
        if equation.a == 0:
            if equation.b:
                return record | {"solution": "empty", "reason": "nonzero constant equation", "domain_collision": False}
        else:
            root = Fraction(-equation.b, equation.a)
            if candidate is None:
                candidate = root
            elif root != candidate:
                return record | {"solution": "empty", "reason": "incompatible exact rational roots", "domain_collision": False}
    if candidate is None:
        return record | {"solution": "all", "domain_collision": True}
    in_domain = candidate.denominator == 1 and candidate.numerator >= 3 and candidate.numerator % 2 == 1
    return record | {"solution": str(candidate), "domain_collision": in_domain}


def literal_dfa(source_bytes):
    """Read only the TRANSITIONS tuple and ACCEPTING literal set, never exec."""
    found = {}
    for node in ast.parse(source_bytes).body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        names = [x.id for x in targets if isinstance(x, ast.Name)]
        for name in names:
            if name == "TRANSITIONS":
                found[name] = ast.literal_eval(node.value)
            elif name == "ACCEPTING":
                value = node.value
                if not (isinstance(value, ast.Call) and isinstance(value.func, ast.Name)
                        and value.func.id == "frozenset" and len(value.args) == 1 and not value.keywords):
                    raise ValueError("ACCEPTING is not the expected literal set wrapper")
                found[name] = frozenset(ast.literal_eval(value.args[0]))
    return found["TRANSITIONS"], found["ACCEPTING"]


def state_after(transitions, state, word):
    for letter in word:
        state = transitions[state][0 if letter == "E" else 1]
    return state


def constant_word(coordinates):
    if any(c.a != 0 or c.b < 0 for c in coordinates):
        raise ValueError("not a constant nonnegative tuple")
    return "".join("E" * c.b + "N" for c in coordinates)


def profile(position, transitions):
    variable = [i for i, coordinate in enumerate(position) if coordinate.a]
    if len(variable) != 1:
        raise ValueError("expected exactly one affine coordinate")
    i = variable[0]
    coordinate = position[i]
    if coordinate.a != 1:
        raise ValueError("expected coefficient one")
    prefix = constant_word(position[:i])
    suffix = "N" + constant_word(position[i + 1:])
    seed = coordinate.at(3)
    if seed < 0:
        raise ValueError("negative seed")
    q = state_after(transitions, 0, prefix)
    r = state_after(transitions, q, "E" * seed)
    ee = state_after(transitions, r, "EE")
    final = state_after(transitions, r, suffix)
    return {"prefix": prefix, "prefix_state": q, "offset_b": coordinate.b,
            "seed_exponent": seed, "seed_state": r, "EE_state": ee,
            "suffix": suffix, "final_state": final, "whole_domain": ee == r}


def excerpt(text, begin, end):
    start = text.index(begin)
    stop = text.index(end, start) if end else len(text)
    return {"first_line": text[:start].count("\n") + 1,
            "last_line": text[:stop].count("\n") + 1,
            "text": text[start:stop]}


def table_lines(section):
    for line in section.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells and (cells[0].startswith("D") or cells[0].startswith("M") or cells[0] == "drop"):
                yield cells


def operation_list(cell):
    cell = cell.split(", with")[0]
    return tuple(x.strip() for x in cell.split(","))


def check_all(args, evidence):
    checks = evidence["checks"]

    def require(name, observed, expected):
        success = observed == expected
        checks.append({"name": name, "observed": observed, "expected": expected, "pass": success})
        print(json.dumps(checks[-1], ensure_ascii=False, sort_keys=True))
        if not success:
            raise AssertionError(name)

    repo = Path(args.repo).resolve()
    proof_dir = Path(args.proof_dir).resolve()
    evidence["locations"] = {"repo": str(repo), "proof_dir": str(proof_dir), "output": str(Path(args.output).resolve())}
    proof_bytes = (proof_dir / PROOF_NAME).read_bytes()
    require("proof bytes are the supplied frozen manuscript", sha(proof_bytes), PROOF_HASH)
    # Decode only after the hash has matched.
    proof = proof_bytes.decode("utf-8")
    evidence["proof_input"] = {"name": PROOF_NAME, "sha256": sha(proof_bytes), "bytes": len(proof_bytes)}
    sources = {}
    source_records = []
    for name, expected_hash in SOURCE_HASHES.items():
        command = ["git", "-C", str(repo), "show", PIN + ":research/" + name]
        completed = subprocess.run(command, capture_output=True, check=False)
        if completed.returncode:
            raise RuntimeError({"git_argv": command, "exit": completed.returncode, "stderr": completed.stderr.decode(errors="replace")})
        blob = completed.stdout
        require("pinned source hash: " + name, sha(blob), expected_hash)
        sources[name] = blob
        source_records.append({"name": name, "git_argv": command, "sha256": sha(blob), "bytes": len(blob)})
    evidence["pinned_sources"] = source_records

    game = sources["CRIM4_COMPOSITION_GAME.md"].decode()
    four = sources["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"].decode()
    old_u = sources["CRIM4_Q_D4_U2_OBSTRUCTION.md"].decode()
    old_a = sources["CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md"].decode()
    contract_excerpts = {
        "game_rules": excerpt(game, "## 1. Increment encoding", "## 3. Staircases"),
        "four_part_II_statement": excerpt(four, "### Statement", "### Dependencies, with no S4 circularity"),
        "four_part_II_induction": excerpt(four, "### 5. Joint induction on the final increment", "## Part III."),
        "Bgap_and_V_statement": excerpt(old_u, "For odd d>=3, write", "## 1. Frozen and accepted inputs"),
        "E_including_actual_one": excerpt(old_u, "## 2. The short drop support E", "## 3. Complete proof of the even V support"),
        "V_even_domain": excerpt(old_u, "## 3. Complete proof of the even V support", "The following literal DFA identities"),
        "Bgap_derivation": excerpt(old_u, "## 4. U2 is excluded", "## 5. Three literal witnesses"),
        "old_dependency_direction": excerpt(old_u, "## 6. Dependency and evidence boundary", "The new full tables"),
        "A_accepted_residual_criterion": excerpt(old_a, "## 3. Exact pointwise criterion", "## 5. Why the alternative A1 base"),
    }
    evidence["old_contract_excerpts_not_reproved"] = contract_excerpts
    require("Four formula is in Part II unnumbered Statement", "For every positive c, put A_c=(1,1,1,1,c). Then" in contract_excerpts["four_part_II_statement"]["text"], True)
    require("Four even c has value two", "G(A_c)=2\\quad(c\\text{ even})" in contract_excerpts["four_part_II_statement"]["text"], True)
    require("Four row statement is not (1.1)", "\\tag{1.1}" in contract_excerpts["four_part_II_statement"]["text"], False)
    require("Old Bgap exact tuple and odd domain", "B^{gap}_d&=(1,0,0,1,1,d,1)" in contract_excerpts["Bgap_and_V_statement"]["text"] and "G(B^{gap}_d)=1" in contract_excerpts["Bgap_and_V_statement"]["text"] and "d\\ge3\\text{ odd}" in contract_excerpts["Bgap_and_V_statement"]["text"], True)
    require("Old V exact tuple and even domain", "G(1,0,0,0,1,c,1)=1\\quad(c\\ge2\\text{ even})" in contract_excerpts["Bgap_and_V_statement"]["text"], True)
    require("Old E actual c=1 is explicitly proved", "At c=1 the option values are exactly `(0,0,0,1,0,3)`, whose mex is 2." in contract_excerpts["E_including_actual_one"]["text"], True)

    transitions, accepting = literal_dfa(sources["crim4_family_automaton_check.py"])
    require("DFA has exactly 17 states and two literal columns", [len(transitions), all(len(row) == 2 for row in transitions)], [17, True])
    require("DFA accepting set", sorted(accepting), [0, 1, 2, 4, 10, 14, 16])
    require("DFA transition targets stay in range", all(isinstance(q, int) and 0 <= q < 17 for row in transitions for q in row), True)
    evidence["dfa_literal"] = {"initial_state": 0, "columns": ["E", "N"], "transitions": transitions, "accepting": sorted(accepting), "positive_values_inferred_from_rejection": False}

    f = pos(1, 0, 0, 0, 1, 1, D, 1)
    raw = complete_f_inventory(f)
    groups = {}
    for operation, child in raw:
        groups.setdefault(child, []).append(operation)
    rows = [(tuple(operations), child) for child, operations in groups.items()]
    require("raw legal operation names", [op for op, _ in raw], ["D1", "D5", "D6", "D7", "D8", "M12", "M23", "M34", "M45", "M56", "M67", "M78", "drop"])
    require("raw and distinct row counts", [len(raw), len(rows)], [13, 10])
    require("only universal collision group", [list(ops) for ops, _ in rows if len(ops) > 1], [["M12", "M23", "M34", "M45"]])
    evidence["raw_operations"] = [{"operation": op, "child": encoded(child)} for op, child in raw]

    section3 = proof.split("## 3. The complete F_d table", 1)[1].split("## 4. Strict induction", 1)[0]
    declared = []
    declared_states = {}
    for cells in table_lines(section3):
        tuple_text = re.search(r"\([^()]*\)", cells[1]).group()
        ops = operation_list(cells[0])
        declared.append((ops, parse_position(tuple_text)))
        declared_states[ops] = int(cells[2])
    require("every manuscript F row equals reconstructed operations and child", [(list(ops), tuple_label(child)) for ops, child in declared], [(list(ops), tuple_label(child)) for ops, child in rows])
    require("D1 trims the initial one plus all three new leading zeros", tuple_label(move(f, "D1")), "(1,1,d,1)")
    require("D8 retains its terminal zero", move(f, "D8")[-1] == ZERO, True)

    comparisons = []
    for (left_ops, left), (right_ops, right) in combinations(rows, 2):
        comparisons.append({"left_ops": left_ops, "right_ops": right_ops} | collision(left, right))
    require("all distinct-row affine systems solved", len(comparisons), 45)
    require("pair collisions on all odd d>=3", sum(x["domain_collision"] for x in comparisons), 0)
    evidence["all_45_affine_pair_solutions"] = comparisons

    section6 = proof.split("## 6. Whole-domain symbolic profiles", 1)[1].split("## 7. Author record", 1)[0]
    declared_profiles = {}
    for cells in table_lines(section6):
        ops = operation_list(cells[0])
        declared_profiles[ops] = {"prefix": cells[1].strip("`"), "prefix_state": int(cells[2]), "seed_exponent": int(cells[3]), "seed_state": int(cells[4]), "EE_state": int(cells[5]), "suffix": cells[6].strip("`"), "final_state": int(cells[7])}
    profiles = []
    for ops, child in rows:
        observed = profile(child, transitions)
        comparison = {key: observed[key] for key in declared_profiles[ops]}
        require("DFA profile " + ",".join(ops), comparison, declared_profiles[ops])
        require("row state matches main table " + ",".join(ops), observed["final_state"], declared_states[ops])
        profiles.append({"operations": list(ops), "child": encoded(child)} | observed)
    require("all ten seed states are EE fixed", [len(profiles), sum(x["whole_domain"] for x in profiles)], [10, 10])
    zero_ops = [p["operations"][0] for p in profiles if p["final_state"] in accepting]
    require("exact zero rows from whole-domain accepting profiles", zero_ops, ["D1", "D5", "D6", "D8", "M56", "M78"])
    evidence["F_distinct_rows_with_whole_domain_profiles"] = profiles

    # Four specified edges. No expansion of U, A, or either reply source.
    a = pos(1, 1, 0, 0, 1, 1, D, 1, 1)
    u = pos(1, 0, 0, 0, 1, 1, D, 1, 1)
    central = move(f, "D7")
    drop_child = move(f, "drop")
    f_smaller = pos(1, 0, 0, 0, 1, 1, D - 2, 1)
    e1 = pos(1, 0, 0, 0, 1, 1)
    specified = [("A to U", a, "D2", u), ("U to F", u, "drop", f),
                 ("F central child to F(d-2)", central, "D7", f_smaller),
                 ("F drop child to fixed E(1)", drop_child, "drop", e1)]
    edges = []
    for name, source, operation, target in specified:
        actual = move(source, operation)
        require("actual local edge: " + name, tuple_label(actual), tuple_label(target))
        edges.append({"name": name, "source": encoded(source), "operation_local_to_source": operation, "target": encoded(actual)})
    evidence["four_specified_edges"] = edges
    require("drop reply has no d coordinate", all(c.a == 0 for c in move(drop_child, "drop")), True)
    require("central reply legal at domain endpoint", central[6].at(3), 2)

    # One actual finite conjugacy, not a new option table or SG calculation.
    f1_tuple = tuple(c.at(1) for c in f)
    cumulative = []
    total = 0
    for c in f1_tuple:
        total += c
        cumulative.append(total)
    column_heights = [sum(length >= column for length in cumulative) for column in range(1, max(cumulative) + 1)]
    conjugate_rows = list(reversed(column_heights))
    previous = 0
    conjugate_increments = []
    for length in conjugate_rows:
        conjugate_increments.append(length - previous)
        previous = length
    original_word = constant_word(pos(*f1_tuple))
    transformed_word = original_word[::-1].translate(str.maketrans("EN", "NE"))
    target_word = constant_word(pos(*conjugate_increments))
    require("actual F1 tuple", list(f1_tuple), [1, 0, 0, 0, 1, 1, 1, 1])
    require("actual F1 row lengths", cumulative, [1, 1, 1, 1, 2, 3, 4, 5])
    require("actual conjugate row lengths", conjugate_rows, [1, 2, 3, 4, 8])
    require("actual conjugate increments", conjugate_increments, [1, 1, 1, 1, 4])
    require("actual reverse/exchange boundary identity", [original_word, transformed_word, target_word], ["ENNNNENENENEN", "ENENENENEEEEN", "ENENENENEEEEN"])
    evidence["fixed_F1_conjugacy"] = {"original_increments": f1_tuple, "original_rows_bottom_to_top": cumulative, "columns_left_to_right": column_heights, "conjugate_rows_bottom_to_top": conjugate_rows, "conjugate_increments": conjugate_increments, "original_word": original_word, "transformed_word": transformed_word, "target_word": target_word, "old_contract": "Four Part II unnumbered Statement at positive even c=4"}

    # The complete positions and parameter substitutions are matched literally.
    children = {ops[0]: child for ops, child in rows}
    contracts = [
        {"id": "Four_even_row", "source": "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md", "location": "Part II, unnumbered Statement; Section 5", "target": tuple_label(pos(*conjugate_increments)), "domain": "positive even c", "substitution": "c=4", "value": 2},
        {"id": "Bgap", "source": "CRIM4_Q_D4_U2_OBSTRUCTION.md", "location": "equation (1), Section 4", "target": tuple_label(children["M12"]), "domain": "odd d>=3", "substitution": "unchanged d=3+2n", "value": 1},
        {"id": "V_even", "source": "CRIM4_Q_D4_U2_OBSTRUCTION.md", "location": "equation (2), Section 3", "target": tuple_label(children["M67"]), "domain": "even c>=2", "substitution": "c=d+1=4+2n", "value": 1},
        {"id": "E1", "source": "CRIM4_Q_D4_U2_OBSTRUCTION.md", "location": "Section 2, equation (3), explicit c=1 mex", "target": tuple_label(e1), "domain": "odd c>=1", "substitution": "c=1", "value": 2},
    ]
    require("Bgap complete target match", children["M12"] == pos(1, 0, 0, 1, 1, D, 1), True)
    require("V complete target match", children["M67"] == pos(1, 0, 0, 0, 1, D + 1, 1), True)
    require("positive-contract domain endpoint checks", {"Four_c": 4, "Four_even_positive": 4 > 0 and 4 % 2 == 0, "Bgap_d": 3, "V_c_min": (D + 1).at(3), "V_all_even": (2 * (D + 1).a) % 2 == 0 and (D + 1).at(3) % 2 == 0, "E_c": 1}, {"Four_c": 4, "Four_even_positive": True, "Bgap_d": 3, "V_c_min": 4, "V_all_even": True, "E_c": 1})
    evidence["accepted_positive_contract_substitutions"] = contracts

    first_central = [c.at(3) for c in central]
    first_target = [c.at(3) for c in f_smaller]
    require("d=3 central source", first_central, [1, 0, 0, 0, 1, 1, 2, 1])
    require("d=3 reply reaches proved F1", first_target, list(f1_tuple))
    # n(d)=(d-1)/2; n(d-2)=(d-3)/2; exact rational coefficients.
    current_rank = (Fraction(1, 2), Fraction(-1, 2))
    next_rank = (Fraction(1, 2), Fraction(-3, 2))
    require("rank decreases identically by one", [str(current_rank[i] - next_rank[i]) for i in (0, 1)], ["0", "1"])
    require("new induction argument positive odd on full step domain", [f_smaller[6].at(3), 2 * f_smaller[6].a, f_smaller[6].at(3) % 2], [1, 2, 1])
    evidence["induction"] = {"domain": "positive odd d=1+2n, n>=0", "base": "F1 by one fixed conjugacy and the accepted Four even row at c=4", "step_domain": "odd d=3+2m, m>=0", "rank": "(d-1)/2", "only_recursive_call": "F_(d-2)", "rank_difference": 1, "first_step_d": 3, "first_central_source": first_central, "first_recursive_target": first_target, "d3_old_calls": ["Bgap d=3", "V_even c=4", "E c=1"], "A1_assumed": False, "U_exact_value_assumed": False}

    zero_set = set(zero_ops)
    old_one_set = {"M12", "M67"}
    reply_two_set = {"D7", "drop"}
    actual_set = {ops[0] for ops, _ in rows}
    require("mex coverage by justified classes", sorted(zero_set | old_one_set | reply_two_set), sorted(actual_set))
    require("mex classes pairwise disjoint", bool(zero_set & old_one_set or zero_set & reply_two_set or old_one_set & reply_two_set), False)
    require("six exact zero, two exact one, two certified no-two reply rows", [len(zero_set), len(old_one_set), len(reply_two_set)], [6, 2, 2])
    evidence["mex_reasoning"] = {"zeros": sorted(zero_set), "ones": sorted(old_one_set), "reply_to_value_two_exclusions": sorted(reply_two_set), "all_options_avoid_two": True, "zero_and_one_present": True, "conclusion": "F_d=2 for every positive odd d", "exact_values_of_reply_sources_assigned": False}

    a_table = old_a.split("## 2. The complete A_d", 1)[1].split("## 3. Exact pointwise criterion", 1)[0]
    old_open_rows = [operation_list(cells[0])[0] for cells in table_lines(a_table) if "OPEN" in cells[-1]]
    require("accepted A pointwise residual list", old_open_rows, ["D2", "D6", "D7", "D8", "M12", "M56", "M67", "M78", "M89"])
    remaining = [name for name in old_open_rows if name != "D2"]
    noncentral = [name for name in remaining if name != "D7"]
    require("remaining pointwise rows after this one exclusion", remaining, ["D6", "D7", "D8", "M12", "M56", "M67", "M78", "M89"])
    require("remaining universal noncentral rows", noncentral, ["D6", "D8", "M12", "M56", "M67", "M78", "M89"])
    actual_c2 = pos(1, 1, 0, 0, 1, 1, 2, 1, 1)
    require("A actual boundary remains the accepted nine-coordinate C2", "C_2=(1,1,0,0,1,1,2,1,1)" in contract_excerpts["A_accepted_residual_criterion"]["text"], True)
    require("A C2 differs from the eight-coordinate F first central child", tuple_label(actual_c2) == tuple_label(pos(*first_central)), False)
    evidence["A_application_scope"] = {"closed": "A-local D2 only", "U_conclusion": "G(1,0,0,0,1,1,d,1,1)!=2 for odd d>=3", "U_exact_value": None, "old_pointwise_count": 9, "remaining_pointwise_count": len(remaining), "remaining_pointwise_operations": remaining, "remaining_universal_noncentral_count": len(noncentral), "remaining_universal_noncentral_operations": noncentral, "unchanged_fixed_boundary": tuple_label(actual_c2), "A_exact_value_proved": False, "original_D3_closed": False, "original_parent_row_increment": 0}

    dependency_edges = [
        ["Four_even_row_accepted", "F1"], ["conjugacy_invariance_accepted", "F1"],
        ["F1", "F_positive_odd_induction"], ["P_N_DFA_accepted", "F_positive_odd_induction"],
        ["Bgap_accepted", "F_positive_odd_induction"], ["V_even_accepted", "F_positive_odd_induction"],
        ["E1_accepted", "F_positive_odd_induction"],
        ["F_positive_odd_induction", "U_no_two"], ["U_no_two", "A_local_D2_closed"],
        ["accepted_A_residual_criterion", "A_residual_count_update"],
        ["A_local_D2_closed", "A_residual_count_update"],
    ]
    vertices = set(sum(dependency_edges, []))
    remaining_vertices = set(vertices)
    order = []
    while remaining_vertices:
        ready = sorted(v for v in remaining_vertices if not any(target == v and source in remaining_vertices for source, target in dependency_edges))
        if not ready:
            raise AssertionError("unranked dependency cycle")
        order.extend(ready)
        remaining_vertices.difference_update(ready)
    require("all theorem-level dependency nodes acyclic", len(order), len(vertices))
    require("no A1 or exact A/U claim is used as an input node", any(v in vertices for v in ["A1", "A_exact", "U_exact"]), False)
    evidence["dependency_audit"] = {"edges": dependency_edges, "topological_order": order, "internal_induction_edge": "F_d uses F_(d-2) only, rank falls by one", "old_contracts_treated_as_accepted_leaves": True, "transitive_old_proofs_reproved": False}
    evidence["accepted_scope"] = {"one_new_exact_positive_family": "F_d=2, d>=1 odd", "consequence": "U_d!=2, d>=3 odd", "new_complete_tables": 1, "raw_operations": 13, "distinct_rows": 10, "pair_systems": 45, "EE_profiles": 10, "specified_edges": 4, "fixed_conjugacies": 1, "new_auxiliary_families_expanded": 0, "old_mathematical_theorems_reproved": False}
    evidence["limitations"] = ["Symbolic computational corroboration and independent mathematical review, not proof-assistant formalization.", "The accepted P/N automaton theorem, conjugacy invariance, four old positive contracts, and old A residual reduction are premise interfaces, not reproved here.", "The six zero classifications use acceptance only; rejecting states assign no exact positive nimber.", "No exact value for U or A, no original-parent row closure, and no general Q/staircase result is established."]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--proof-dir", required=True)
    parser.add_argument("--output", required=True, help="new JSON FILE; will never overwrite")
    args = parser.parse_args()
    output = Path(args.output).resolve()
    if output.exists():
        parser.error("output already exists: " + str(output))
    if not output.parent.is_dir():
        parser.error("output parent directory must exist")
    source_path = Path(__file__).resolve()
    program_bytes = source_path.read_bytes()
    evidence = {"schema": "fresh-F-verification-v1", "role": "fresh independent Verifier", "started_utc": utc(), "argv": [sys.executable, *sys.argv], "program": {"path": str(source_path), "sha256": sha(program_bytes), "bytes": len(program_bytes)}, "fixed_source_pin": PIN, "checks": [], "failures": []}
    code = 0
    try:
        check_all(args, evidence)
    except Exception as exc:
        code = 1
        evidence["failures"].append({"type": type(exc).__name__, "message": str(exc), "traceback": traceback.format_exc()})
        traceback.print_exc(file=sys.stderr)
    evidence["finished_utc"] = utc()
    evidence["check_count"] = len(evidence["checks"])
    evidence["all_checks_pass"] = code == 0 and all(c["pass"] for c in evidence["checks"])
    evidence["checker_intended_exit_code"] = code
    evidence["program_unchanged_during_run"] = source_path.read_bytes() == program_bytes
    if not evidence["program_unchanged_during_run"]:
        evidence["all_checks_pass"] = False
        code = 1
        evidence["checker_intended_exit_code"] = code
    with output.open("x", encoding="utf-8") as stream:
        json.dump(evidence, stream, ensure_ascii=False, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"evidence_file": str(output), "sha256": sha(output.read_bytes()), "checks": len(evidence["checks"]), "failures": len(evidence["failures"]), "all_checks_pass": evidence["all_checks_pass"], "checker_exit_code": code}, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
