"""Reviewer-owned static algebra; no SG evaluator or game-tree traversal."""
from __future__ import annotations

import ast
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json
import re


@dataclass(frozen=True)
class Affine:
    coefficient: int
    constant: int

    def __add__(self, other):
        other = affine(other)
        return Affine(self.coefficient + other.coefficient, self.constant + other.constant)

    def __sub__(self, other):
        other = affine(other)
        return Affine(self.coefficient - other.coefficient, self.constant - other.constant)

    def __str__(self):
        if self.coefficient == 0:
            return str(self.constant)
        head = "p" if self.coefficient == 1 else f"{self.coefficient}p"
        return head if self.constant == 0 else head + f"{self.constant:+d}"


def affine(value):
    return value if isinstance(value, Affine) else Affine(0, value)


def position(*values):
    return tuple(map(affine, values))


P = Affine(1, 0)
ZERO = affine(0)


@dataclass(frozen=True)
class Domain:
    name: str
    minimum: int
    step: int = 2

    def lower(self, term):
        term = affine(term)
        if term.coefficient < 0:
            raise AssertionError("Unbounded negative slope is unsupported")
        return term.coefficient * self.minimum + term.constant

    def contains(self, value):
        return value.denominator == 1 and value >= self.minimum and (value - self.minimum) % self.step == 0

    def prove_target(self, term, minimum, parity):
        term = affine(term)
        assert self.lower(term) >= minimum
        assert term.coefficient * self.step % 2 == 0
        assert self.lower(term) % 2 == parity
        return {"expression": str(term), "minimum": self.lower(term), "parity": parity}


def display(word):
    return "(" + ",".join(map(str, word)) + ")"


def normalize(word):
    word = tuple(word)
    offset = 0
    while offset < len(word) and word[offset] == ZERO:
        offset += 1
    return word[offset:]


def apply_move(word, move, domain):
    """Apply exactly one explicitly named move; never recurse."""
    if move == "Drop":
        assert word
        return word[:-1]
    if move.startswith("D"):
        index = int(move[1:]) - 1
        assert 0 <= index < len(word) and domain.lower(word[index]) > 0
        result = list(word)
        result[index] = result[index] - 1
        return normalize(result)
    if move.startswith("M"):
        indices = tuple(int(k) - 1 for k in move[1:].split("_")) if "_" in move else tuple(int(k) - 1 for k in move[1:])
        assert len(indices) == 2 and indices[1] == indices[0] + 1
        left, right = indices
        assert 0 <= left and right < len(word)
        return word[:left] + (word[left] + word[right],) + word[right + 1:]
    raise AssertionError(move)


def one_step(word, domain):
    """Complete list for one named parent, never called recursively."""
    result = {}
    for index, entry in enumerate(word, 1):
        low = domain.lower(entry)
        assert low >= 0
        if low > 0:
            result[f"D{index}"] = apply_move(word, f"D{index}", domain)
        else:
            assert entry == ZERO, "Domain must split when positivity changes"
    for index in range(1, len(word)):
        name = f"M{index}{index + 1}" if index + 1 < 10 else f"M{index}_{index + 1}"
        result[name] = apply_move(word, name, domain)
    result["Drop"] = apply_move(word, "Drop", domain)
    return result


def collision(left, right, domain):
    """Solve every affine coordinate equality over the entire domain."""
    if len(left) != len(right):
        return {"kind": "none", "reason": "length"}
    value = None
    equations = []
    for x, y in zip(left, right):
        difference = x - y
        equations.append((difference.coefficient, difference.constant))
        if difference.coefficient == 0:
            if difference.constant != 0:
                return {"kind": "none", "reason": "inconsistent_constant", "equations": equations}
        else:
            candidate = Fraction(-difference.constant, difference.coefficient)
            if value is not None and value != candidate:
                return {"kind": "none", "reason": "incompatible_equalities", "equations": equations}
            value = candidate
    if value is None:
        return {"kind": "all", "reason": "identical_affine_tuples"}
    return {"kind": "point" if domain.contains(value) else "none", "candidate": str(value), "in_domain": domain.contains(value), "equations": equations}


def collisions(options, domain):
    return [{"left": a, "right": b, **collision(options[a], options[b], domain)} for a, b in combinations(options, 2)]


def read_dfa(path):
    """Only ast.literal_eval of two literal assignments; no imports/exec."""
    names = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"DELTA", "ACCEPTING"}:
                    assert target.id not in names
                    names[target.id] = ast.literal_eval(node.value)
    table = names["DELTA"]
    accepting = names["ACCEPTING"]
    assert len(table) == 17 and all(len(row) == 2 and all(0 <= x < 17 for x in row) for row in table)
    assert accepting == {0, 1, 2, 4, 10, 14, 16}
    return table, accepting


def follow(table, state, letters):
    for letter in letters:
        assert letter in "EN"
        state = table[state][letter == "N"]
    return state


def constant_word(entries):
    assert all(e.coefficient == 0 and e.constant >= 0 for e in entries)
    return "".join("E" * e.constant + "N" for e in entries)


def dfa_certificate(table, accepting, word, domain):
    variables = [j for j, value in enumerate(word) if value.coefficient != 0]
    if not variables:
        letters = constant_word(word)
        end = follow(table, 0, letters)
        return {"word": letters, "final_states": [end], "accepting": end in accepting, "kind": "constant"}
    assert len(variables) == 1
    index = variables[0]
    value = word[index]
    assert value.coefficient == 1
    prefix = constant_word(word[:index])
    suffix = "N" + constant_word(word[index + 1:])
    prefix_state = follow(table, 0, prefix)
    exponent = domain.lower(value)
    assert exponent >= 0
    seed = follow(table, prefix_state, "E" * exponent)
    orbit, state = [], seed
    while state not in orbit:
        assert len(orbit) < 18
        orbit.append(state)
        state = follow(table, state, "E" * domain.step)
    ends = [follow(table, state, suffix) for state in orbit]
    return {"kind": "affine", "prefix_word": prefix, "prefix_state": prefix_state, "offset": value.constant, "seed_exponent": exponent, "seed_state": seed, "orbit": orbit, "cycle_return": state, "suffix": suffix, "final_states": sorted(set(ends)), "accepting": all(s in accepting for s in ends)}


def markdown_table(text, header):
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header))
    output = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        output.append([x.strip() for x in line.strip().strip("|").split("|")])
    return output


def operation_label(text):
    if "Drop" in text or "deletion" in text or "Delete" in text:
        return "Drop"
    match = re.match(r"(D\d+|M\d+)", text)
    assert match, text
    return match.group(1)


def parse_tuple(text, variable="d"):
    inner = re.search(r"\(([^()]*)\)", text).group(1)
    entries = []
    for token in inner.split(","):
        token = token.strip()
        if token == variable:
            entries.append(P)
        elif token.startswith(variable):
            entries.append(P + int(token[len(variable):]))
        else:
            entries.append(affine(int(token)))
    return tuple(entries)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bind_manifest(path):
    manifest = json.loads(path.read_text())
    for record in manifest["drafts"] + manifest["accepted_sources"]:
        assert sha256(Path(record["frozen_path"])) == record["sha256"], record
    return manifest


def acyclic(edges):
    """Kahn elimination on a theorem dependency graph, not game recursion."""
    nodes = set(edges)
    for dependencies in edges.values():
        nodes.update(dependencies)
    todo = {key: set(edges.get(key, ())) for key in nodes}
    order = []
    while todo:
        ready = sorted(key for key, deps in todo.items() if not deps)
        assert ready, f"Dependency cycle: {todo}"
        order.extend(ready)
        for key in ready:
            del todo[key]
        for dependencies in todo.values():
            dependencies.difference_update(ready)
    return order


def is_oae_fixed(word):
    assert all(x.coefficient == 0 for x in word)
    total, bottom_rows = 0, []
    for x in word:
        total += x.constant
        bottom_rows.append(total)
    top_rows = bottom_rows[::-1]
    heights = [sum(row >= column for row in top_rows) for column in range(1, total + 1)]
    return all(x % 2 == 0 for x in top_rows[::2]) and all(x % 2 == 0 for x in heights[::2])
