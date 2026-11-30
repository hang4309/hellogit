#!/usr/bin/env python3
"""Fresh verifier: finite named affine tables, literal replies, and DFA orbits.

No Grundy evaluator, recursive game construction, parameter samples, legacy
program execution, or author/reviewer evidence is used.  The only legacy
Python content interpreted is the two literal DFA constant assignments.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path("/workspace/scratch/261f044369bd")
REPO = ROOT / "open-math-research"
OUT = ROOT / "six2_fresh_verifier"
HEAD = "5275716774783ba7434176e07e4f6d64d6062fac"
FROZEN = {
    "A": ("six2_parent_author/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md", "8c505c73dd2cd9f411cd2b1a5db2598c34bf90e7ed9644c077af7c83ca02bd8c"),
    "B": ("six2_interface_author/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md", "8696f01d11c7a778e0d9bb2ee601af0cd52fd7c401a14a5fe3bf57d30c7adf4b"),
    "C": ("six2_suffix_author/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION.md", "87a6b927b991a388f986a58dd428273a9e5f01991828e6ca57fc7907189e5381"),
    "D": ("six2_delta_author/CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md", "4eb8d10a9c5c063d340acbc156072cd59254ad3680afbe87b48f1d0a622f5310"),
    "C_R2": ("six2_suffix_author/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md", "fea226a348761d6acffeed8a9efbbbb30c37bf187f4cb2f423194dad0c72e26a"),
    "E": ("six2_prefix_author/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md", "4e9b338fff29837cdc060a91d292b93739adcda763f827ab25b1ed69e2e5169f"),
}
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_FOUR_LEFT_BASE_D3.md": "d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd",
    "CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md": "07d23121378c6dac456ad181a66bd15fbc1a739d7587339c7ab33fbdaa9544b1",
    "crim4_q_child_automaton_check.py": "e47d9dd2e1ea8b844c1c2bebb1f2f7e8cd7ff1b77d70fced4a0b3f2f37829431",
    "CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "CRIM4_Q_SIX_LEFT_EVEN_ROW.md": "6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e",
    "CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md": "2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_SIX_LEFT_EVEN_BASE.md": "ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}

FAILURES: list[str] = []
CHECKS = 0
EVIDENCE: dict = {"scope": __doc__, "tables": {}, "replies": [], "source_uses": [], "logical_certificates": [], "findings": []}


def check(condition: bool, claim: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(claim)
        print("FAIL", claim)


def event(kind: str, **data) -> None:
    print(kind, json.dumps(data, sort_keys=True, ensure_ascii=False))


@dataclass(frozen=True)
class Aff:
    a: int
    b: int

    def __add__(self, other):
        other = aff(other)
        return Aff(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        other = aff(other)
        return Aff(self.a - other.a, self.b - other.b)

    def __str__(self):
        if self.a == 0:
            return str(self.b)
        base = "x" if self.a == 1 else str(self.a) + "*x"
        return base if self.b == 0 else base + ("+" if self.b > 0 else "") + str(self.b)


def aff(value) -> Aff:
    return value if isinstance(value, Aff) else Aff(0, int(value))


def tup(*values) -> tuple[Aff, ...]:
    return tuple(aff(v) for v in values)


def parse(text: str) -> tuple[Aff, ...]:
    values = []
    for word in text.split():
        if word.startswith("x"):
            values.append(Aff(1, int(word[1:]) if len(word) > 1 else 0))
        else:
            values.append(Aff(0, int(word)))
    return tuple(values)


def fmt(position) -> str:
    return "(" + ",".join(map(str, position)) + ")"


@dataclass(frozen=True)
class Domain:
    variable: str
    lower: int
    parity: int

    def contains(self, number: Fraction) -> bool:
        return number.denominator == 1 and number >= self.lower and int(number) % 2 == self.parity

    def minimum(self, expression: Aff) -> int:
        assert expression.a >= 0, "No descending unbounded expression permitted"
        return expression.a * self.lower + expression.b

    def label(self) -> str:
        return self.variable + ">=" + str(self.lower) + ", parity=" + str(self.parity)


ODD = Domain("d", 3, 1)
EVEN = Domain("c", 4, 0)
EVEN2 = Domain("c", 2, 0)
X = Aff(1, 0)
ZERO = Aff(0, 0)


def apply(position, operation: str, domain: Domain):
    result = list(position)
    if operation.startswith("D") and operation != "Drop":
        index = int(operation[1:]) - 1
        assert 0 <= index < len(result)
        assert domain.minimum(result[index]) > 0
        result[index] = result[index] - 1
        while result and result[0] == ZERO:
            del result[0]
    elif operation.startswith("M"):
        assert len(operation) == 3
        first, second = int(operation[1]) - 1, int(operation[2]) - 1
        assert second == first + 1 and 0 <= first < second < len(result)
        result[first:second + 1] = [result[first] + result[second]]
    else:
        assert operation == "Drop" and result
        result.pop()
    return tuple(result)


# This is the entire whitelist of complete one-step inventories.  Reply
# targets are checked by apply(), never by calling this inventory function.
PREFIXES = {
    "V": tup(2, 0, 1, 1),
    "U": tup(2, 1, 1, 0),
    "R": tup(3, 1, 1, 1),
    "W": tup(5, 1),
    "R0": tup(3, 1),
    "S": tup(1, 1, 3, 1),
    "T": tup(2, 0, 1, 1, 1),
    "J": tup(2, 1, 1, 0, 1),
}
SPEC = {
    "A.P": (tup(*([1] * 6), X, 1, 1), ODD),
    "B.L": (tup(1, 1, 1, 2, 1, X, 1), ODD),
    "C.bare00": (tup(X, 0, 0), EVEN),
    "C.S6_B": (tup(*([1] * 6), X, 0, 0), EVEN),
    "C.H": (tup(*([1] * 6), X, 1, 1), EVEN),
    "C.K": (tup(*([1] * 6), X, 0, 1), ODD),
    "D.Vstar": (tup(2, 0, 1, 1, X, 0), ODD),
    "D.Delta": (tup(1, 1, 0, 1, 1, X, 0), ODD),
}
for prefix_name, prefix in PREFIXES.items():
    SPEC["C.E_" + prefix_name] = (prefix + tup(X, 1, 1), EVEN)
    SPEC["C.B_" + prefix_name] = (prefix + tup(X, 0, 0), EVEN)
    if prefix_name in {"T", "J"}:
        SPEC["C.C_" + prefix_name] = (prefix + tup(X + 1, 0), EVEN)
    else:
        SPEC["C.A_" + prefix_name] = (prefix + tup(X - 1, 1, 0), EVEN)

E_PREFIXES = {
    "P1": tup(2, 1, 0, 1, 1),
    "P2": tup(2, 1, 1, 1, 0),
    "P3": tup(2, 2, 1, 1),
    "P4": tup(2, 1, 1, 2),
}
for prefix_name, prefix in E_PREFIXES.items():
    SPEC["E.A_" + prefix_name] = (prefix + tup(X, 1, 0), ODD)
SPEC.update({
    "E.odd00_short": (tup(2, 1, 1, 1, X, 0, 0), ODD),
    "E.odd00_long": (tup(2, 1, 1, 1, 1, X, 0, 0), ODD),
    "E.even0_short": (tup(2, 1, 1, 1, X, 0), EVEN2),
    "E.even0_long": (tup(2, 1, 1, 1, 1, X, 0), EVEN2),
    "E.L": (tup(2, 1, 1, 1, 1, X, 1, 1), ODD),
    "E.I": (tup(1, 1, 1, 1, 1, X, 1), ODD),
    "E.H": (tup(3, 1, 1, X, 0), ODD),
})


def inventory(name: str):
    assert name in SPEC
    position, domain = SPEC[name]
    result = {}
    for i, entry in enumerate(position, 1):
        if domain.minimum(entry) > 0:
            result["D" + str(i)] = apply(position, "D" + str(i), domain)
        else:
            assert entry == ZERO
    for i in range(1, len(position)):
        operation = "M" + str(i) + str(i + 1)
        result[operation] = apply(position, operation, domain)
    result["Drop"] = apply(position, "Drop", domain)
    return result


def solve_equality(left, right, domain):
    """Solve all coordinate affine equalities, including isolated endpoints."""
    if len(left) != len(right):
        return "impossible", None
    proposed = None
    for a, b in zip(left, right):
        difference = a - b
        if difference.a == 0:
            if difference.b != 0:
                return "impossible", None
        else:
            value = Fraction(-difference.b, difference.a)
            if proposed is not None and proposed != value:
                return "impossible", None
            proposed = value
    if proposed is None:
        return "identical", None
    return ("isolated_in_domain" if domain.contains(proposed) else "isolated_outside_domain"), str(proposed)


def bind_inputs():
    actual_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    check(actual_head == HEAD, "fixed repository HEAD")
    manifest = {"head": actual_head, "frozen": {}, "accepted": {}}
    for name, (relative, expected_hash) in FROZEN.items():
        data = (ROOT / relative).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        check(digest == expected_hash, "frozen hash " + name)
        manifest["frozen"][name] = {"path": str(ROOT / relative), "sha256": digest, "expected": expected_hash, "bytes": len(data)}
    for name, expected_hash in SOURCES.items():
        relative = "research/" + name
        data = (REPO / relative).read_bytes()
        committed = subprocess.check_output(["git", "show", HEAD + ":" + relative], cwd=REPO)
        digest = hashlib.sha256(data).hexdigest()
        check(data == committed, "accepted source matches fixed commit: " + name)
        check(digest == expected_hash, "accepted source hash: " + name)
        manifest["accepted"][relative] = {"sha256": digest, "bytes": len(data), "matches_fixed_commit": data == committed}
    (OUT / "INPUT_HASH_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    event("INPUT_BINDING", frozen=len(FROZEN), accepted=len(SOURCES), head=actual_head)


def read_literal_dfa():
    tree = ast.parse((REPO / "research/crim4_q_child_automaton_check.py").read_text())
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"DELTA", "ACCEPTING"}:
                    constants[target.id] = ast.literal_eval(node.value)
    check(set(constants) == {"DELTA", "ACCEPTING"}, "only required literal DFA constants found")
    check(len(constants["DELTA"]) == 17, "DFA has 17 states")
    check(constants["ACCEPTING"] == {0, 1, 2, 4, 10, 14, 16}, "accepted state set")
    second_tree = ast.parse((REPO / "research/crim4_family_automaton_check.py").read_text())
    second_constants = {}
    for node in second_tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"TRANSITIONS", "ACCEPTING"}:
                    value = node.value
                    if target.id == "ACCEPTING":
                        assert isinstance(value, ast.Call) and isinstance(value.func, ast.Name)
                        assert value.func.id == "frozenset" and len(value.args) == 1 and not value.keywords
                        value = value.args[0]
                    second_constants[target.id] = ast.literal_eval(value)
    check(second_constants["TRANSITIONS"] == constants["DELTA"], "fifth draft's literal transition source equals the same accepted DFA")
    check(second_constants["ACCEPTING"] == constants["ACCEPTING"], "fifth draft's literal accepting set is identical")
    return constants["DELTA"], constants["ACCEPTING"]


def fixed_word(position):
    assert all(entry.a == 0 and entry.b >= 0 for entry in position)
    return "".join("E" * entry.b + "N" for entry in position)


def read_word(start, word):
    state = start
    for letter in word:
        state = DELTA[state][0 if letter == "E" else 1]
    return state


def dfa_certificate(position, domain):
    variable_indices = [i for i, value in enumerate(position) if value.a]
    if not variable_indices:
        final = read_word(0, fixed_word(position))
        return {"prefix_state": 0, "seed_exponent": None, "seed": final, "ee_orbit": [], "repeat": None, "suffix": "", "final_states": [final], "status": "P" if final in ACCEPTING else "N"}
    assert len(variable_indices) == 1
    index = variable_indices[0]
    value = position[index]
    assert value.a == 1
    prefix_state = read_word(0, fixed_word(position[:index]))
    seed_exponent = domain.minimum(value)
    assert seed_exponent >= 0
    seed = read_word(prefix_state, "E" * seed_exponent)
    orbit, state = [], seed
    while state not in orbit:
        orbit.append(state)
        state = read_word(state, "EE")
        assert len(orbit) <= 17
    suffix = "N" + fixed_word(position[index + 1:])
    final_states = sorted({read_word(s, suffix) for s in orbit})
    statuses = {"P" if s in ACCEPTING else "N" for s in final_states}
    assert len(statuses) == 1
    return {"prefix_state": prefix_state, "seed_exponent": seed_exponent, "seed": seed, "ee_orbit": orbit, "repeat": state, "suffix": suffix, "final_states": final_states, "status": next(iter(statuses))}


TABLES = {}
DFA = {}


def expected_collisions(name):
    if name in {"A.P", "B.L", "C.H", "E.L", "E.I"}:
        return []
    if name == "C.K":
        return [("M78", "M89")]
    if name == "D.Vstar":
        return [("M12", "M23"), ("M56", "Drop")]
    if name == "D.Delta":
        return [("M23", "M34"), ("M67", "Drop")]
    if name == "C.bare00":
        return [("M12", "M23", "Drop")]
    if name == "C.S6_B":
        return [("M78", "M89", "Drop")]
    if name.startswith("E.A_"):
        prefix_name = name[4:]
        length = len(SPEC[name][0])
        groups = [("M" + str(length - 1) + str(length), "Drop")]
        if prefix_name == "P1":
            groups.append(("M23", "M34"))
        if prefix_name == "P2":
            groups.append(("M45", "M56"))
        return groups
    if name in {"E.odd00_short", "E.odd00_long"}:
        length = len(SPEC[name][0])
        return [("M" + str(length - 2) + str(length - 1), "M" + str(length - 1) + str(length), "Drop")]
    if name in {"E.even0_short", "E.even0_long", "E.H"}:
        length = len(SPEC[name][0])
        return [("M" + str(length - 1) + str(length), "Drop")]
    family, prefix_name = name[2:].split("_", 1)
    length = len(SPEC[name][0])
    groups = []
    if prefix_name in {"V", "T"}:
        groups.append(("M12", "M23"))
    if prefix_name in {"U", "J"}:
        groups.append(("M34", "M45"))
    if family in {"A", "C"}:
        groups.append(("M" + str(length - 1) + str(length), "Drop"))
    if family == "B":
        groups.append(("M" + str(length - 2) + str(length - 1), "M" + str(length - 1) + str(length), "Drop"))
    return groups


def check_all_tables():
    expected_counts = {
        "A.P": (18, 18), "B.L": (14, 14), "C.H": (18, 18), "C.K": (17, 16),
        "D.Vstar": (10, 8), "D.Delta": (12, 10), "C.bare00": (4, 2), "C.S6_B": (16, 14),
        "E.A_P1": (14, 12), "E.A_P2": (14, 12), "E.A_P3": (13, 12), "E.A_P4": (13, 12),
        "E.odd00_short": (12, 10), "E.odd00_long": (14, 12),
        "E.even0_short": (11, 10), "E.even0_long": (13, 12),
        "E.L": (16, 16), "E.I": (14, 14), "E.H": (9, 8),
    }
    for name, (position, domain) in SPEC.items():
        options = inventory(name)
        TABLES[name] = options
        DFA[name] = {}
        groups = {}
        for operation, child in options.items():
            groups.setdefault(child, []).append(operation)
            certificate = dfa_certificate(child, domain)
            DFA[name][operation] = certificate
            event("OPTION", family=name, operation=operation, child=fmt(child), domain=domain.label(), **certificate)
        actual_pairs = set()
        isolated = []
        collision_counts = {}
        for left, right in itertools.combinations(options, 2):
            kind, value = solve_equality(options[left], options[right], domain)
            collision_counts[kind] = collision_counts.get(kind, 0) + 1
            if kind == "identical":
                actual_pairs.add(frozenset((left, right)))
            if kind == "isolated_in_domain":
                isolated.append((left, right, value))
        expected_pairs = {frozenset(pair) for group in expected_collisions(name) for pair in itertools.combinations(group, 2)}
        check(not isolated, name + ": no isolated affine collisions in the full domain")
        check(actual_pairs == expected_pairs, name + ": complete affine collision partition")
        if name in expected_counts:
            check((len(options), len(groups)) == expected_counts[name], name + ": raw and distinct counts")
        elif name in {"C.E_T", "C.E_J"}:
            check((len(options), len(groups)) == (15, 14), name + ": stated 15/14 count")
        payload = {"position": fmt(position), "domain": domain.label(), "raw_operations": len(options), "distinct_children": len(groups), "collisions": [v for v in groups.values() if len(v) > 1], "pair_equation_results": collision_counts, "isolated_domain_collisions": isolated, "rows": {op: {"child": fmt(child), **DFA[name][op]} for op, child in options.items()}}
        EVIDENCE["tables"][name] = payload
        event("TABLE", family=name, **{k: v for k, v in payload.items() if k != "rows"})


PARENT_LITERAL = {
    "D1": "1 1 1 1 1 x 1 1", "D2": "1 0 1 1 1 1 x 1 1",
    "D3": "1 1 0 1 1 1 x 1 1", "D4": "1 1 1 0 1 1 x 1 1",
    "D5": "1 1 1 1 0 1 x 1 1", "D6": "1 1 1 1 1 0 x 1 1",
    "D7": "1 1 1 1 1 1 x-1 1 1", "D8": "1 1 1 1 1 1 x 0 1",
    "D9": "1 1 1 1 1 1 x 1 0", "M12": "2 1 1 1 1 x 1 1",
    "M23": "1 2 1 1 1 x 1 1", "M34": "1 1 2 1 1 x 1 1",
    "M45": "1 1 1 2 1 x 1 1", "M56": "1 1 1 1 2 x 1 1",
    "M67": "1 1 1 1 1 x+1 1 1", "M78": "1 1 1 1 1 1 x+1 1",
    "M89": "1 1 1 1 1 1 x 2", "Drop": "1 1 1 1 1 1 x 1",
}
L_LITERAL = {
    "D1": "1 1 2 1 x 1", "D2": "1 0 1 2 1 x 1",
    "D3": "1 1 0 2 1 x 1", "D4": "1 1 1 1 1 x 1",
    "D5": "1 1 1 2 0 x 1", "D6": "1 1 1 2 1 x-1 1",
    "D7": "1 1 1 2 1 x 0", "M12": "2 1 2 1 x 1",
    "M23": "1 2 2 1 x 1", "M34": "1 1 3 1 x 1",
    "M45": "1 1 1 3 x 1", "M56": "1 1 1 2 x+1 1",
    "M67": "1 1 1 2 1 x+1", "Drop": "1 1 1 2 1 x",
}
K_LITERAL = {
    "D1": "1 1 1 1 1 x 0 1", "D2": "1 0 1 1 1 1 x 0 1",
    "D3": "1 1 0 1 1 1 x 0 1", "D4": "1 1 1 0 1 1 x 0 1",
    "D5": "1 1 1 1 0 1 x 0 1", "D6": "1 1 1 1 1 0 x 0 1",
    "D7": "1 1 1 1 1 1 x-1 0 1", "D9": "1 1 1 1 1 1 x 0 0",
    "M12": "2 1 1 1 1 x 0 1", "M23": "1 2 1 1 1 x 0 1",
    "M34": "1 1 2 1 1 x 0 1", "M45": "1 1 1 2 1 x 0 1",
    "M56": "1 1 1 1 2 x 0 1", "M67": "1 1 1 1 1 x+1 0 1",
    "M78": "1 1 1 1 1 1 x 1", "M89": "1 1 1 1 1 1 x 1",
    "Drop": "1 1 1 1 1 1 x 0",
}
VSTAR_LITERAL = {
    "D1": "1 0 1 1 x 0", "D3": "2 0 0 1 x 0", "D4": "2 0 1 0 x 0",
    "D5": "2 0 1 1 x-1 0", "M12": "2 1 1 x 0", "M23": "2 1 1 x 0",
    "M34": "2 0 2 x 0", "M45": "2 0 1 x+1 0",
    "M56": "2 0 1 1 x", "Drop": "2 0 1 1 x",
}
E_L_LITERAL = {
    "D1": "1 1 1 1 1 x 1 1", "D2": "2 0 1 1 1 x 1 1",
    "D3": "2 1 0 1 1 x 1 1", "D4": "2 1 1 0 1 x 1 1",
    "D5": "2 1 1 1 0 x 1 1", "D6": "2 1 1 1 1 x-1 1 1",
    "D7": "2 1 1 1 1 x 0 1", "D8": "2 1 1 1 1 x 1 0",
    "M12": "3 1 1 1 x 1 1", "M23": "2 2 1 1 x 1 1",
    "M34": "2 1 2 1 x 1 1", "M45": "2 1 1 2 x 1 1",
    "M56": "2 1 1 1 x+1 1 1", "M67": "2 1 1 1 1 x+1 1",
    "M78": "2 1 1 1 1 x 2", "Drop": "2 1 1 1 1 x 1",
}
E_I_LITERAL = {
    "D1": "1 1 1 1 x 1", "D2": "1 0 1 1 1 x 1",
    "D3": "1 1 0 1 1 x 1", "D4": "1 1 1 0 1 x 1",
    "D5": "1 1 1 1 0 x 1", "D6": "1 1 1 1 1 x-1 1",
    "D7": "1 1 1 1 1 x 0", "M12": "2 1 1 1 x 1",
    "M23": "1 2 1 1 x 1", "M34": "1 1 2 1 x 1",
    "M45": "1 1 1 2 x 1", "M56": "1 1 1 1 x+1 1",
    "M67": "1 1 1 1 1 x+1", "Drop": "1 1 1 1 1 x",
}
E_H_LITERAL = {
    "D1": "2 1 1 x 0", "D2": "3 0 1 x 0", "D3": "3 1 0 x 0",
    "D4": "3 1 1 x-1 0", "M12": "4 1 x 0", "M23": "3 2 x 0",
    "M34": "3 1 x+1 0", "M45": "3 1 1 x", "Drop": "3 1 1 x",
}


def check_literal_tables():
    for name, literal in [("A.P", PARENT_LITERAL), ("C.H", PARENT_LITERAL), ("B.L", L_LITERAL), ("C.K", K_LITERAL), ("D.Vstar", VSTAR_LITERAL), ("E.L", E_L_LITERAL), ("E.I", E_I_LITERAL), ("E.H", E_H_LITERAL)]:
        check(TABLES[name] == {op: parse(text) for op, text in literal.items()}, name + ": every literal displayed row equals the independent move translation")
    a_states = {op: 5 for op in TABLES["A.P"]}
    a_states.update({"D1": 14, "Drop": 2, "D3": 12, "D5": 12, "M23": 12, "M45": 12, "M67": 12})
    l_states = dict(zip(L_LITERAL, [5, 8, 14, 9, 9, 14, 9, 8, 14, 2, 14, 14, 9, 12]))
    k_states = dict(zip(K_LITERAL, [12, 8, 14, 8, 14, 8, 8, 2, 8, 14, 8, 14, 8, 14, 2, 2, 5]))
    i_states = dict(zip(E_I_LITERAL, [2, 5, 12, 5, 12, 12, 12, 5, 12, 5, 12, 5, 12, 14]))
    for name, expected in [("A.P", a_states), ("B.L", l_states), ("C.K", k_states), ("E.I", i_states)]:
        for op, state in expected.items():
            check(DFA[name][op]["final_states"] == [state], name + " exact final DFA state " + op)
    # B supplies a full prefix/seed/suffix table, independently bound here.
    l_seeds = {
        "D1": (5, 3, 8, "NEN"), "D2": (8, 3, 5, "NEN"),
        "D3": (14, 3, 16, "NEN"), "D4": (3, 3, 11, "NEN"),
        "D5": (9, 3, 11, "NEN"), "D6": (12, 2, 12, "NEN"),
        "D7": (12, 3, 15, "NN"), "M12": (8, 3, 5, "NEN"),
        "M23": (14, 3, 16, "NEN"), "M34": (2, 3, 4, "NEN"),
        "M45": (14, 3, 16, "NEN"), "M56": (12, 4, 12, "NEN"),
        "M67": (12, 4, 12, "N"), "Drop": (12, 3, 15, "N"),
    }
    for op, expected in l_seeds.items():
        cert = DFA["B.L"][op]
        check((cert["prefix_state"], cert["seed_exponent"], cert["seed"], cert["suffix"]) == expected, "B.L literal seed tuple " + op)
        check(cert["ee_orbit"] == [cert["seed"]] and cert["repeat"] == cert["seed"], "B.L EE fixed point " + op)
    e_l_seeds = {
        "D1": (3, 3, 11, "NENEN", 14), "D2": (8, 3, 5, "NENEN", 2),
        "D4": (8, 3, 5, "NENEN", 2), "M34": (8, 3, 5, "NENEN", 2),
        "D6": (5, 2, 5, "NENEN", 2), "M56": (5, 4, 5, "NENEN", 2),
        "M78": (5, 3, 8, "NEEN", 2),
    }
    e_i_seeds = {
        "D1": (10, 3, 4, "NEN", 2),
        "D2": (5, 3, 8, "NEN", 5), "D4": (5, 3, 8, "NEN", 5),
        "M12": (5, 3, 8, "NEN", 5), "M34": (5, 3, 8, "NEN", 5),
        "D3": (12, 3, 15, "NEN", 12), "M23": (12, 3, 15, "NEN", 12),
        "M45": (12, 3, 15, "NEN", 12), "D5": (13, 3, 15, "NEN", 12),
        "D6": (3, 2, 9, "NEN", 12), "D7": (3, 3, 11, "NN", 12),
        "M56": (10, 4, 2, "NEN", 5), "M67": (3, 4, 9, "N", 12),
        "Drop": (3, 3, 11, "N", 14),
    }
    for name, expected_table in (("E.L", e_l_seeds), ("E.I", e_i_seeds)):
        for op, expected in expected_table.items():
            cert = DFA[name][op]
            check((cert["prefix_state"], cert["seed_exponent"], cert["seed"], cert["suffix"], cert["final_states"][0]) == expected, name + " exact seed/suffix assertion " + op)
            check(cert["ee_orbit"] == [cert["seed"]] and cert["repeat"] == cert["seed"], name + " EE fixed point " + op)


EXACT = {}
DEPENDENCIES = {}


def source_use(name, source, parameter, domain, lower, parity, value, position):
    minimum = domain.minimum(parameter)
    actual_parity = (parameter.a * domain.parity + parameter.b) % 2
    check(minimum >= lower, name + " source lower bound")
    check(actual_parity == parity, name + " source parity")
    check(parameter.a >= 0, name + " monotone affine domain")
    record = {"name": name, "source": source, "parameter": str(parameter), "domain": domain.label(), "minimum": minimum, "required_minimum": lower, "parity": actual_parity, "required_parity": parity, "exact_value": value, "position": fmt(position)}
    EVIDENCE["source_uses"].append(record)
    event("SOURCE_USE", **record)
    EXACT[name] = (position, domain, value)
    DEPENDENCIES[name] = {"accepted:" + source}


def source_fixed(name, source, domain, value, position):
    record = {"name": name, "source": source, "domain": "fixed tuple", "exact_value": value, "position": fmt(position)}
    EVIDENCE["source_uses"].append(record)
    event("SOURCE_USE", **record)
    EXACT[name] = (position, domain, value)
    DEPENDENCIES[name] = {"accepted:" + source}


def instantiate(name, original, parameter, domain):
    position, original_domain, value = EXACT[original]
    check(domain.minimum(parameter) >= original_domain.lower, name + ": substitution meets proved lower bound")
    check((parameter.a * domain.parity + parameter.b) % 2 == original_domain.parity, name + ": substitution meets proved parity")
    new_position = tuple(Aff(e.a * parameter.a, e.a * parameter.b + e.b) for e in position)
    EXACT[name] = (new_position, domain, value)
    DEPENDENCIES[name] = {original}
    event("INSTANTIATION", name=name, established_lemma=original, parameter=str(parameter), domain=domain.label(), target=fmt(new_position), value=value)


def reply(start, operation, target, domain, reason):
    observed = apply(start, operation, domain)
    check(observed == target, reason + ": actual legal reply identity")
    record = {"from": fmt(start), "move": operation, "to": fmt(target), "domain": domain.label(), "reason": reason, "valid": observed == target}
    EVIDENCE["replies"].append(record)
    event("REPLY", **record)


def established_reply(family, child_operation, reply_operation, target_name):
    position, domain = SPEC[family]
    check(target_name in EXACT, family + ": target is established before use: " + target_name)
    target, target_domain, value = EXACT[target_name]
    check(target_domain == domain, family + ": target domain is the identical affine parameter domain")
    reply(TABLES[family][child_operation], reply_operation, target, domain, family + "." + child_operation + " -> " + target_name)
    return value


def certify_one(family, nonzero_reply_map):
    options = TABLES[family]
    actual_nonzero = {op for op in options if DFA[family][op]["status"] == "N"}
    check(actual_nonzero == set(nonzero_reply_map), family + ": exhaustive P / actual SG-1-reply partition")
    check(any(DFA[family][op]["status"] == "P" for op in options), family + ": actual zero option exists")
    dependencies = {"accepted:DFA"}
    for op, (move, target_name) in nonzero_reply_map.items():
        value = established_reply(family, op, move, target_name)
        check(value == 1, family + ": reply target has separately justified value 1")
        dependencies.add(target_name)
    EXACT[family] = (*SPEC[family], 1)
    DEPENDENCIES[family] = dependencies
    certificate = {"lemma": family, "criterion": "zero option exists; every option is zero or has a justified value-one reply", "nonzero_children": sorted(actual_nonzero), "conclusion": "exact value 1"}
    EVIDENCE["logical_certificates"].append(certificate)
    event("MEX_CRITERION", **certificate)


def bind_old_positive_uses():
    source_use("old.A_four_d", "FourBase(1)", X, ODD, 3, 1, 2, tup(1, 1, 1, 1, X, 1, 1))
    source_use("old.A_four_d2", "FourBase(1)", X + 2, ODD, 3, 1, 2, tup(1, 1, 1, 1, X + 2, 1, 1))
    source_use("old.A_six_d", "OddSix(1)", X, ODD, 3, 1, 2, tup(*([1] * 6), X))
    source_use("old.A_six_d2", "OddSix(1)", X + 2, ODD, 3, 1, 2, tup(*([1] * 6), X + 2))
    source_use("old.A_terminal", "Old.Theorem3(d odd>=3,n=1,S6 OAE)", X, ODD, 3, 1, 1, tup(*([1] * 6), X, 1, 0))
    source_use("old.B_E2", "Interface(1), even c>=2", aff(2), ODD, 2, 0, 2, tup(1, 1, 1, 2, 1))
    source_use("old.B_S_d1", "Evenrow(3), even c>=0", X + 1, ODD, 0, 0, 1, tup(1, 1, 3, 1, X + 1))
    source_use("old.B_W", "TerminalTwo.statement, odd d>=3", X, ODD, 3, 1, 2, tup(1, 2, 1, X, 2))
    for name, prefix in PREFIXES.items():
        lower = 2 if name in {"R0", "T", "J"} else 0
        source = "Four.III.4" if name == "R0" else "Evenrow(" + ("4" if name in {"T", "J"} else "3" if name == "S" else "2") + ")"
        source_use("old.row_" + name, source, X, EVEN, lower, 0, 1, prefix + tup(X))
    source_use("old.C_six_row", "Evenrow(1), even c>=2", X, EVEN, 2, 0, 1, tup(*([1] * 6), X))
    source_use("old.C_terminal", "Old.Theorem3(d odd>=3,n=1,S6 OAE)", X - 1, EVEN, 3, 1, 1, tup(*([1] * 6), X - 1, 1, 0))
    source_use("old.D_V_dminus1", "Evenrow(2), even c>=0", X - 1, ODD, 0, 0, 1, tup(2, 0, 1, 1, X - 1))
    check(ODD.minimum(X - 1) == 2, "D uses even V only at c=d-1>=2, including exact endpoint 2")
    source_use("old.E_S4Y", "Old.Theorem3(d odd>=3,n=1,S4 OAE)", X, ODD, 3, 1, 1, tup(1, 1, 1, 1, X, 1, 0))
    source_use("old.E_RY", "Old.Theorem3(d odd>=3,n=1,R OAE)", X, ODD, 3, 1, 1, tup(3, 1, 1, 1, X, 1, 0))
    source_use("old.E_Interface_d", "Interface(1), positive odd parameter", X, ODD, 1, 1, 1, tup(1, 1, 1, X, 1))
    source_use("old.E_Interface_d2", "Interface(1), positive odd parameter", X + 2, ODD, 1, 1, 1, tup(1, 1, 1, X + 2, 1))
    source_use("old.E_Four_d2", "Four.II statement, positive odd parameter", X + 2, ODD, 1, 1, 1, tup(1, 1, 1, 1, X + 2))
    source_fixed("old.E_S5", "Four.II.1", ODD, 1, tup(1, 1, 1, 1, 1))
    source_fixed("old.E_K", "SixLeftEvenBase(1)", ODD, 1, tup(2, 1, 1, 1, 1, 1))


def prove_protected_suffix_lift():
    # The general prefix pairing/survival statement is a fixed accepted
    # theorem.  This check verifies every new suffix hypothesis and the
    # algebraic domain and well-founded measure needed to instantiate it.
    certify_one("C.bare00", {})
    for op, child in TABLES["C.bare00"].items():
        check(EVEN.minimum(child[0]) >= 2, "bare suffix child retains initial EE: " + op)
        check(DFA["C.bare00"][op]["status"] == "P", "bare suffix child is P: " + op)
    for state in (0, 2, 10):
        check(read_word(state, "EE") == 2, "OAE state agrees after EE: " + str(state))
    tile_action = {"EE": [2, 2, 2], "NN": [0, 2, 10], "ENEN": [10, 2, 10]}
    for tile, states in tile_action.items():
        check([read_word(s, tile) for s in (0, 2, 10)] == states, "accepted OAE tile transition " + tile)
    check(fixed_word(tup(*([1] * 6))) == "ENEN" * 3, "S6 is an OAE tile concatenation")
    check(fixed_word(PREFIXES["S"]) == "ENEN" + "EE" + "ENEN", "S prefix is an OAE tile concatenation")
    check((EVEN.parity + 3) % 2 == 1 and EVEN.lower >= 4, "bare (c,0,0) has EEEE/NNN and odd length")
    # Row pairing decreases the complete length by 2, including even spill.
    # Column pairing decreases it by 2+t where the trimmed N count t>=0.
    induction = {"lemma": "C.general_protected_suffix_lift", "old_inputs": ["Old Lemma 3.1", "Old Lemma 3.2 including partner survival"], "suffix_domain": "c even>=4; even nonnegative row spill preserves domain", "base": "C.bare00 all children P and initially EE", "row_length_change": "-2", "column_length_change": "-2-t, t>=0 even", "zero": "any suffix move", "no_one": "suffix children are P; prefix children have a smaller same-class value-one reply", "conclusion": "G(mu meld (c,0,0))=1 for OAE mu"}
    EVIDENCE["logical_certificates"].append(induction)
    event("SYMBOLIC_INDUCTION", **induction)
    EXACT["C.S6_B"] = (*SPEC["C.S6_B"], 1)
    DEPENDENCIES["C.S6_B"] = {"C.bare00", "accepted:Old.Lemma3.1", "accepted:Old.Lemma3.2"}
    # Explicit counterexample to the draft's exact length wording, with
    # two prescribed replies only and no additional child inventory.
    start = tup(1, 1, X, 0, 0)
    middle = apply(start, "D1", EVEN)
    end = apply(middle, "D1", EVEN)
    check(end == tup(X, 0, 0), "S2 column-pair canonicalization witness")
    length_start = sum((e for e in start), Aff(0, len(start)))
    length_end = sum((e for e in end), Aff(0, len(end)))
    check(length_start - length_end == aff(4), "column-pair example decreases length by 4")
    finding = {"id": "F1", "severity": "P2 proof wording", "file": "C §2.1", "quoted_claim": "The total word is shorter by two letters", "counterexample": "mu=S2; D1 followed by D1 maps (1,1,c,0,0) to (c,0,0)", "observed_length_change": "-4", "correct_requirement": "strictly shorter, at least two letters", "effect": "the induction and theorem remain valid; exact-two wording is false"}
    EVIDENCE["findings"].append(finding)
    event("FINDING", **finding)


def prove_terminal_and_extended_families():
    for name in ("V", "U", "R", "W", "R0"):
        for family in ("A", "B"):
            full = "C." + family + "_" + name
            check(all(c["final_states"] == [2] for c in DFA[full].values()), full + ": every child ends exactly in state 2")
            certify_one(full, {})
    for name in ("T", "J"):
        for family in ("B", "C"):
            full = "C." + family + "_" + name
            check(all(c["final_states"] == [2] for c in DFA[full].values()), full + ": every child ends exactly in state 2")
            certify_one(full, {})
    for family in ("A", "B"):
        certify_one("C." + family + "_S", {"D1": ("D1", "C." + family + "_R0"), "M23": ("M12", "C." + family + "_W")})
    for name in ("V", "U", "R", "W", "R0", "S"):
        length = len(PREFIXES[name])
        maps = {
            "D" + str(length + 1): ("D" + str(length + 3), "C.A_" + name),
            "D" + str(length + 2): ("D" + str(length + 3), "C.B_" + name),
            "Drop": ("Drop", "old.row_" + name),
        }
        if name == "S":
            maps.update({"D1": ("D1", "C.E_R0"), "M23": ("M12", "C.E_W")})
        certify_one("C.E_" + name, maps)
    for name, smaller in (("T", "V"), ("J", "U")):
        certify_one("C.E_" + name, {
            "D7": ("D8", "C.B_" + name),
            "M56": ("D5", "C.E_" + smaller),
            "M67": ("D7", "C.C_" + name),
            "Drop": ("Drop", "old.row_" + name),
        })


def check_parent_A():
    replies = {"D2": ("D1", "old.A_four_d"), "M56": ("M56", "old.A_four_d2"), "M67": ("M56", "old.A_four_d2"), "M78": ("M78", "old.A_six_d2"), "M89": ("Drop", "old.A_six_d")}
    for op, (move, target) in replies.items():
        check(established_reply("A.P", op, move, target) == 2, "A parent reply target value 2")
    for op in ("D1", "Drop"):
        check(DFA["A.P"][op]["status"] == "P", "A explicit old zero witness " + op)
    check(TABLES["A.P"]["D9"] == EXACT["old.A_terminal"][0], "A one-witness is exactly Old's specified suffix lift")
    closed = set(replies) | {"D1", "Drop", "D9"}
    remaining = set(TABLES["A.P"]) - closed
    expected = {"D3", "D4", "D5", "D6", "D7", "D8", "M12", "M23", "M34", "M45"}
    check(len(closed) == 8 and remaining == expected, "A exact eight exclusions and ten open no-two obligations")
    for outer_total in (5 + 2, 6 + 1):
        check(outer_total % 2 == 1 and ODD.lower >= 3, "A old odd-spike zero theorem domain")
    EVIDENCE["logical_certificates"].append({"lemma": "A.parent_condition", "zero": ["D1", "Drop"], "one": "D9 by old exact suffix theorem", "known_no_two": sorted(closed), "condition_for_exact_two": "all ten remaining children avoid 2", "remaining": sorted(remaining)})
    DEPENDENCIES["A.parent_condition"] = set(target for _, target in replies.values()) | {"old.A_terminal", "accepted:odd-spike-P"}


def check_B():
    # Direct existing-input M56 exclusion.
    check(established_reply("A.P", "M56", "M56", "old.A_four_d2") == 2, "B direct M56 target")
    child = TABLES["B.L"]["M67"]
    zero_target = tup(1, 1, 2, 1, X + 1)
    reply(child, "D1", zero_target, ODD, "B.L M67 zero witness")
    check(dfa_certificate(zero_target, ODD)["status"] == "P", "B M67 zero witness, uniformly even c=d+1>=4")
    check(established_reply("B.L", "M67", "M34", "old.B_S_d1") == 1, "B M67 actual one witness")
    check(established_reply("B.L", "M67", "Drop", "old.B_E2") == 2, "B M67 actual two witness")
    check(established_reply("B.L", "Drop", "Drop", "old.B_E2") == 2, "B final-child actual two reply")
    zero_rows = {op for op in TABLES["B.L"] if DFA["B.L"][op]["status"] == "P"}
    check(zero_rows == {"D3", "D6", "M23", "M34", "M45", "M56"}, "B six exact P rows")
    unresolved = set(TABLES["B.L"]) - zero_rows - {"M67", "Drop"}
    check(unresolved == {"D1", "D2", "D4", "D5", "D7", "M12"}, "B exact unresolved no-two rows")
    one_candidates = unresolved | {"Drop"}
    certificate = {"lemma": "B.L conditional mex", "zero_present": True, "no_two_equivalent_to": sorted(unresolved), "one_witness_can_only_be_in": sorted(one_candidates), "M67": "has actual values 0,1,2 among its options, hence >=3", "conclusion": "G(L)=2 iff all six unresolved rows avoid 2 and at least one of the seven possible rows has value 1"}
    EVIDENCE["logical_certificates"].append(certificate)
    event("CONDITIONAL_MEX", **certificate)
    reply(tup(1, 1, 1, 2, 1, X, 1, 1), "Drop", SPEC["B.L"][0], ODD, "B proposed U -> L conditional reply")
    reply(tup(1, 1, 1, 2, 1, X, 1, 1), "M78", tup(1, 1, 1, 2, 1, X, 2), ODD, "B alternative U -> H")
    raised = tup(3, 2, 1, X, 2)
    cert = dfa_certificate(raised, ODD)
    check((cert["prefix_state"], cert["seed"], cert["suffix"], cert["final_states"]) == (5, 8, "NEEN", [2]), "B raised W exact zero chain")
    check(cert["ee_orbit"] == [8] and cert["repeat"] == 8, "B raised W EE fixed point")
    check(cert["status"] == "P", "B raised W is 0, so the old equal-positive prefix-lemma hypotheses fail")
    event("DFA_CERTIFICATE", family="B.W_plus2", child=fmt(raised), **cert)
    DEPENDENCIES["B.L_condition"] = {"old.B_E2", "old.B_S_d1", "accepted:DFA"}
    DEPENDENCIES["B.failed_prefix_shortcut"] = {"old.B_W", "accepted:S2.prefix_reply_lemma", "accepted:DFA"}


def check_C_central_and_right():
    known = {
        "D3": ("M12", "C.E_T"), "D5": ("M12", "C.E_J"),
        "D7": ("D9", "old.C_terminal"), "D8": ("D9", "C.S6_B"),
        "M23": ("M12", "C.E_R"), "M45": ("M34", "C.E_S"),
        "Drop": ("Drop", "old.C_six_row"),
    }
    p_rows = set()
    for op in TABLES["C.H"]:
        if DFA["C.H"][op]["status"] == "P":
            p_rows.add(op)
            expected = 14 if op == "M67" else 2
            check(DFA["C.H"][op]["final_states"] == [expected], "C H exact stated P state " + op)
    check(p_rows == {"D2", "D4", "D6", "D9", "M12", "M34", "M56", "M67", "M78", "M89"}, "C H exact P subset")
    for op, (move, target) in known.items():
        check(established_reply("C.H", op, move, target) == 1, "C H actual one reply")
    check(set(TABLES["C.H"]) - p_rows - set(known) == {"D1"}, "C H has exactly the one unresolved no-one row")
    check(len(p_rows) > 0, "C H zero exists independent of unresolved D1")
    interface = tup(*([1] * 5), X + 1, 1)
    reply(TABLES["C.H"]["D1"], "M67", interface, EVEN, "C optional sufficient condition: open E5 interface")
    certificate = {"lemma": "C.H conditional theorem", "condition": "G(X_c(5,2)) != 1", "conclusion": "G(X_c(6,2)) = 1 iff condition", "zero_rows": sorted(p_rows), "justified_value_one_reply_rows": sorted(known), "open_interface_is_not_an_input": True, "if_condition_fails": "zero and one are both options, hence parent >=2"}
    EVIDENCE["logical_certificates"].append(certificate)
    event("CONDITIONAL_MEX", **certificate)
    DEPENDENCIES["C.H_condition"] = set(target for _, target in known.values()) | {"accepted:DFA"}
    check(established_reply("A.P", "M78", "M78", "old.A_six_d2") == 2, "C right-interface direct exclusion")
    target = tup(*([1] * 6), X - 1, 0, 1)
    reply(SPEC["C.K"][0], "D7", target, ODD, "C K proposed central reply, exact value remains unproved")
    check(target not in [EXACT[key][0] for key in EXACT if EXACT[key][1] == ODD and EXACT[key][2] == 2], "C K even six-left F target is not silently treated as an exact-two premise")


def check_D():
    family = "D.Vstar"
    certify_one(family, {"M56": ("D5", "old.D_V_dminus1"), "Drop": ("D5", "old.D_V_dminus1")})
    protected = ("D3", "D4", "D5", "M12", "M34", "M45")
    for op in protected:
        child = TABLES[family][op]
        length = sum((entry for entry in child), Aff(0, len(child)))
        check(child[0] == aff(2) and child[-1] == aff(0), "D protected EE/NN ends " + op)
        check(length == X + 9 and (ODD.parity + 9) % 2 == 0, "D exact protected even word length " + op)
        check(DFA[family][op]["status"] == "P", "D protected child P " + op)
    first = DFA[family]["D1"]
    check((first["prefix_state"], first["seed"], first["ee_orbit"], first["repeat"], first["suffix"], first["final_states"]) == (5, 8, [8], 8, "NN", [2]), "D exceptional first-child exact chain")
    reply(SPEC["D.Delta"][0], "M12", SPEC["D.Vstar"][0], ODD, "D Delta has actual newly proved SG-1 reply")
    interface = tup(*([1] * 5), X, 1)
    j_child = tup(1, 1, 0, 1, 1, X, 1)
    reply(interface, "D3", j_child, ODD, "D E5 D3 literal child")
    reply(j_child, "D7", SPEC["D.Delta"][0], ODD, "D proposed J terminal decrement reaches Delta")
    DEPENDENCIES["D.Delta_not_one"] = {"D.Vstar"}
    DEPENDENCIES["D.failed_J_reply"] = {"D.Delta_not_one"}
    certificate = {"lemma": "D failed reply certificate", "Vstar": "exact 1", "Delta": "not 1 by its actual Vstar option", "J_final_decrement": "reaches Delta, therefore cannot be an SG-1 reply", "no_assigned_values": ["E5", "J", "Delta exact value", "principal X_d(6,2)"]}
    EVIDENCE["logical_certificates"].append(certificate)
    event("SCOPE", **certificate)


LOWER = {}


def lower_bound_two(name, position, domain, value_one_target):
    zero_target = apply(position, "Drop", domain)
    zero_cert = dfa_certificate(zero_target, domain)
    check(zero_cert["status"] == "P", name + ": actual final-deletion zero")
    target, target_domain, target_value = EXACT[value_one_target]
    check(target_domain == domain and target_value == 1, name + ": exact one premise and parameter domain")
    final_decrement = "D" + str(len(position))
    reply(position, final_decrement, target, domain, name + ": actual one-witness decrement")
    reply(position, "Drop", zero_target, domain, name + ": actual zero-witness deletion")
    LOWER[name] = (position, domain, 2)
    DEPENDENCIES[name] = {value_one_target, "accepted:DFA"}
    certificate = {"lemma": name, "position": fmt(position), "domain": domain.label(), "zero_option": fmt(zero_target), "zero_dfa": zero_cert, "one_option": value_one_target, "conclusion": "value at least 2; no exact value 2 inferred"}
    EVIDENCE["logical_certificates"].append(certificate)
    event("LOWER_BOUND", **certificate)


def protected_child_check(name, operation, expected_length):
    child = TABLES[name][operation]
    domain = SPEC[name][1]
    length = sum((entry for entry in child), Aff(0, len(child)))
    check(domain.minimum(child[0]) >= 2 and child[-1] == ZERO, name + "." + operation + ": protected EE/NN ends")
    check(length == expected_length, name + "." + operation + ": exact word length")
    check((length.a * domain.parity + length.b) % 2 == 0, name + "." + operation + ": even word length")
    check(DFA[name][operation]["status"] == "P", name + "." + operation + ": old protected-ends P agrees with DFA")


def check_E_supports():
    check(fixed_word(tup(1, 1, 1, 1)) == "ENEN" * 2, "E S4 is OAE by its exact tile word")
    check(fixed_word(tup(3, 1, 1, 1)) == "EE" + "ENEN" * 2, "E R is OAE by its exact tile word")
    check((6, 5, 4, 3)[::2] == (6, 4), "E R odd-indexed row lengths are even")
    check((4, 4, 4, 3, 2, 1)[::2] == (4, 4, 2), "E R conjugate odd-indexed row lengths are even")
    first_replies = {"P1": "M34", "P2": "M56", "P3": "D2", "P4": "D4"}
    for prefix_name, prefix in E_PREFIXES.items():
        name = "E.A_" + prefix_name
        check(len(fixed_word(prefix)) == 10 and fixed_word(prefix).startswith("EE"), name + ": exact length-10 EE-initial prefix")
        check(read_word(0, fixed_word(prefix)) == 2, name + ": exact prefix state 2")
        certify_one(name, {"D1": (first_replies[prefix_name], "old.E_S4Y")})
        length = len(SPEC[name][0])
        terminal_merge = "M" + str(length - 1) + str(length)
        for op in TABLES[name]:
            if op not in {"D1", terminal_merge, "Drop"}:
                protected_child_check(name, op, X + 13)
        terminal = DFA[name]["Drop"]
        check((terminal["prefix_state"], terminal["seed_exponent"], terminal["seed"], terminal["suffix"], terminal["final_states"]) == (2, 3, 4, "NEN", [2]), name + ": final-N exceptional exact P chain")
        check(terminal["ee_orbit"] == [4] and terminal["repeat"] == 4, name + ": terminal EE fixed point")
        lower_bound_two("E.bound_" + prefix_name, prefix + tup(X, 1, 1), ODD, name)
    certify_one("E.odd00_short", {})
    certify_one("E.odd00_long", {"D1": ("M12", "E.odd00_short")})
    for name, constant in (("E.odd00_short", 11), ("E.odd00_long", 13)):
        for op in TABLES[name]:
            if op != "D1":
                protected_child_check(name, op, X + constant)
    check(TABLES["E.odd00_short"]["D1"] == tup(1, 1, 1, 1, X, 0, 0), "E odd00 short first-E is exactly S4 meld odd (d,0,0)")
    check((ODD.parity + 3) % 2 == 0 and ODD.lower >= 3, "E odd (d,0,0) suffix has even length, initial EEE and NNN")
    lower_bound_two("E.bound_odd01", tup(2, 1, 1, 1, 1, X, 0, 1), ODD, "E.odd00_long")
    certify_one("E.even0_short", {})
    certify_one("E.even0_long", {"D1": ("M12", "E.even0_short")})
    for name, constant in (("E.even0_short", 10), ("E.even0_long", 12)):
        length = len(SPEC[name][0])
        terminal_merge = "M" + str(length - 1) + str(length)
        for op in TABLES[name]:
            if op not in {"D1", terminal_merge, "Drop"}:
                protected_child_check(name, op, X + constant)
        terminal = DFA[name]["Drop"]
        check((terminal["prefix_state"], terminal["seed_exponent"], terminal["seed"], terminal["suffix"], terminal["final_states"]) == (5, 2, 5, "N", [2]), name + ": final-N exact even-row P chain")
        check(terminal["ee_orbit"] == [5] and terminal["repeat"] == 5, name + ": EE fixed point at endpoint c=2")
    check(TABLES["E.even0_short"]["D1"] == tup(1, 1, 1, 1, X, 0), "E even0 short first-E is exactly S4 meld (c,0)")
    check(EVEN2.lower == 2 and (EVEN2.parity + 2) % 2 == 0, "E even rectangle suffix has initial EE and even length including c=2")
    instantiate("E.even0_long_at_d1", "E.even0_long", X + 1, ODD)
    lower_bound_two("E.bound_even1_at_d1", tup(2, 1, 1, 1, 1, X + 1, 1), ODD, "E.even0_long_at_d1")
    lower_bound_two("E.bound_R", tup(3, 1, 1, 1, X, 1, 1), ODD, "old.E_RY")
    certify_one("E.H", {})
    for op in TABLES["E.H"]:
        if op not in {"M45", "Drop"}:
            protected_child_check("E.H", op, X + 9)
    last = DFA["E.H"]["Drop"]
    check((last["prefix_state"], last["seed"], last["ee_orbit"], last["repeat"], last["suffix"], last["final_states"]) == (8, 5, [5], 5, "N", [2]), "E.H exceptional final-N exact chain")


def check_E_conditions_and_failures():
    p_rows = {op for op in TABLES["E.L"] if DFA["E.L"][op]["status"] == "P"}
    check(p_rows == {"D1", "D2", "D4", "D6", "D8", "M34", "M56", "M78"}, "E L exactly eight P rows")
    lower_rows = {"D3": "E.bound_P1", "D5": "E.bound_P2", "D7": "E.bound_odd01", "M12": "E.bound_R", "M23": "E.bound_P3", "M45": "E.bound_P4", "M67": "E.bound_even1_at_d1"}
    for op, premise in lower_rows.items():
        position, domain, bound = LOWER[premise]
        check(position == TABLES["E.L"][op] and domain == ODD and bound == 2, "E L actual zero/one lower bound is for precisely row " + op)
    check(set(TABLES["E.L"]) - p_rows - set(lower_rows) == {"Drop"}, "E L exact residual is only T")
    conditional = {"lemma": "E.L conditional equivalence", "zero_rows": sorted(p_rows), "at_least_two_rows": sorted(lower_rows), "remaining": "T=final-deletion child", "conclusion": "G(L)=1 iff G(T)!=1; if G(T)=1 only G(L)>=2 follows"}
    EVIDENCE["logical_certificates"].append(conditional)
    event("CONDITIONAL_MEX", **conditional)
    DEPENDENCIES["E.L_condition"] = set(lower_rows.values()) | {"accepted:DFA"}
    reply(TABLES["E.L"]["Drop"], "D1", SPEC["E.I"][0], ODD, "E conditional T -> I sufficient reply; I=1 remains unproved")
    i_reply_map = {"D2": ("D1", "old.E_Interface_d"), "M45": ("M45", "old.E_Interface_d2"), "M56": ("M56", "old.E_Four_d2"), "M67": ("Drop", "old.E_S5")}
    for op, (move, target) in i_reply_map.items():
        check(established_reply("E.I", op, move, target) == 1, "E I actual old one reply")
    i_p_rows = {op for op in TABLES["E.I"] if DFA["E.I"][op]["status"] == "P"}
    check(i_p_rows == {"D1", "Drop"}, "E I exactly two zero rows")
    remaining = set(TABLES["E.I"]) - i_p_rows - set(i_reply_map)
    check(remaining == {"D3", "D4", "D5", "D6", "D7", "M12", "M23", "M34"}, "E I exactly six closed and eight residual rows")
    conditional = {"lemma": "E.I conditional equivalence", "zero_rows": sorted(i_p_rows), "old_value_one_reply_rows": sorted(i_reply_map), "remaining": sorted(remaining), "conclusion": "G(I)=1 iff every one of the eight residual rows avoids 1"}
    EVIDENCE["logical_certificates"].append(conditional)
    event("CONDITIONAL_MEX", **conditional)
    DEPENDENCIES["E.I_condition"] = set(target for _, target in i_reply_map.values()) | {"accepted:DFA"}
    # All three failed certificates have prescribed actual moves; none is an
    # expansion of its surrounding parent's tree.
    failed_b = tup(1, 1, 0, 1, 1, X, 1, 1)
    reply(TABLES["A.P"]["D4"], "D1", failed_b, ODD, "E failed current-parent D4 reply route")
    for move in ("M23", "M34"):
        reply(failed_b, move, EXACT["old.A_four_d"][0], ODD, "E B^(2) has an actual old SG-2 option")
    reply(tup(*([1] * 7)), "M12", EXACT["old.E_K"][0], ODD, "E I1=S7 has actual accepted SG-1 option")
    shifted = tup(3, 1, 1, X, 1)
    reply(shifted, "D5", SPEC["E.H"][0], ODD, "E shifted S2 suffix has actual newly proved SG-1 option")
    for op in ("D4", "M12", "M34"):
        cert = DFA["E.I"][op]
        check(cert["status"] == "N" and cert["final_states"] == [5], "E rejected provisional P guess is uniformly false: " + op)
    failures = {"failed_B_two_right_lift": "B^(2) has an exact-2 option, so B^(2)!=2", "failed_I_parameter_one_base": "I1=S7 has an exact-1 option, so I1!=1", "failed_shifted_S2_input": "J has exact-1 option H, so J!=1", "rejected_P_guesses": ["I.D4", "I.M12", "I.M34"], "promoted_parent_or_interface_values": False}
    EVIDENCE["logical_certificates"].append(failures)
    event("FAILED_SHORTCUT_CERTIFICATES", **failures)
    DEPENDENCIES["E.failed_B_reply"] = {"old.A_four_d"}
    DEPENDENCIES["E.failed_I1_base"] = {"old.E_K"}
    DEPENDENCIES["E.failed_shifted_suffix"] = {"E.H"}


def check_R2_revision_binding():
    old = (ROOT / FROZEN["C"][0]).read_text()
    new = (ROOT / FROZEN["C_R2"][0]).read_text()
    before = "The total word is shorter by two letters, so strong induction on that\nlength gives a value-one reply. The partner remains legal by the exact\n"
    after = "The total word is shorter by at least two letters; trimming can remove\nadditional leading Ns. Strong induction on the total word length therefore\ngives a value-one reply. The partner remains legal by the exact\n"
    check(old.count(before) == 1, "R2 source replacement has exactly one match")
    check(old.replace(before, after) == new, "R2 has exactly the strict-descent wording change and no other change")
    binding = {"original_hash": FROZEN["C"][1], "revision_hash": FROZEN["C_R2"][1], "only_change": "exactly two -> at least two, with leading-N trimming explanation", "strict_descent": "row -2; column -2-t with even t>=0", "mathematical_tables_rerun_for_revision": False, "finding_F1": "corrected in accepted R2; original evidence retained"}
    EVIDENCE["revision_binding"] = binding
    event("REVISION_BINDING", **binding)


def check_logic_and_dependencies():
    # A direct Boolean check of the logical normal forms, not SG evaluation.
    for zero_present, one_present, two_absent in itertools.product((False, True), repeat=3):
        exact_two_criterion = zero_present and one_present and two_absent
        if zero_present and one_present:
            check(exact_two_criterion == two_absent, "A mex-2 conditional normal form")
        if zero_present:
            check(exact_two_criterion == (one_present and two_absent), "B mex-2 conditional normal form")
    for open_avoids_one in (False, True):
        all_children_avoid_one = open_avoids_one and True
        check(all_children_avoid_one == open_avoids_one, "C mex-1 conditional normal form with independent zero")
    unresolved_names = {"open.E5", "open.X_c52", "open.K_even", "A.P_value", "B.L_value", "C.H_value", "E.L_value", "E.T_value", "E.I_value"}
    for name, dependencies in DEPENDENCIES.items():
        check(not (dependencies & unresolved_names), name + ": no unresolved interface or parent used as premise")
        check(name not in dependencies, name + ": no unsupported self-dependency")
    remaining = {name: {d for d in deps if not d.startswith("accepted:")} for name, deps in DEPENDENCIES.items()}
    for name, deps in remaining.items():
        check(deps <= set(remaining), name + ": every new premise has an established node")
    order = []
    while remaining:
        ready = sorted(name for name, deps in remaining.items() if not deps)
        if not ready:
            check(False, "new proof dependency graph is acyclic")
            break
        order.extend(ready)
        for name in ready:
            del remaining[name]
        for deps in remaining.values():
            deps.difference_update(ready)
    EVIDENCE["dependency_order"] = order
    EVIDENCE["dependencies"] = {name: sorted(deps) for name, deps in DEPENDENCIES.items()}
    event("DEPENDENCY_ORDER", count=len(order), order=order, unproved_interfaces_used=False)


if __name__ == "__main__":
    bind_inputs()
    DELTA, ACCEPTING = read_literal_dfa()
    check_all_tables()
    check_literal_tables()
    bind_old_positive_uses()
    prove_protected_suffix_lift()
    prove_terminal_and_extended_families()
    check_parent_A()
    check_B()
    check_C_central_and_right()
    check_D()
    check_E_supports()
    check_E_conditions_and_failures()
    check_R2_revision_binding()
    check_logic_and_dependencies()
    EVIDENCE["checks"] = CHECKS
    EVIDENCE["failures"] = FAILURES
    EVIDENCE["exit_code"] = 1 if FAILURES else 0
    EVIDENCE["table_count"] = len(TABLES)
    EVIDENCE["raw_operation_count"] = sum(len(t) for t in TABLES.values())
    EVIDENCE["distinct_child_count_within_each_family"] = sum(len(set(t.values())) for t in TABLES.values())
    (OUT / "independent_evidence.json").write_text(json.dumps(EVIDENCE, ensure_ascii=False, indent=2) + "\n")
    event("FINAL", checks=CHECKS, failures=len(FAILURES), tables=len(TABLES), raw_operations=EVIDENCE["raw_operation_count"], distinct_children=EVIDENCE["distinct_child_count_within_each_family"], mathematical_assertions="PASS" if not FAILURES else "FAIL", text_precision_findings=len(EVIDENCE["findings"]))
    sys.exit(EVIDENCE["exit_code"])
