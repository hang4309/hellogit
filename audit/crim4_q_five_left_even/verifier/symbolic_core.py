"""Fresh static verifier primitives. No SG evaluation, recursion, or parameter sweep.

The sole parameter is h in Z_{≥0}; coordinates are exact affine forms k*h+b.
Move construction is restricted by callers to named one-step tables and literal
replies. DFA input is parsed as AST literals; no old module is imported/run.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import ast
import hashlib


@dataclass(frozen=True)
class Affine:
    k: int = 0
    b: int = 0

    def __add__(self, other):
        other = affine(other)
        return Affine(self.k + other.k, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        other = affine(other)
        return Affine(self.k - other.k, self.b - other.b)

    def __str__(self):
        if not self.k:
            return str(self.b)
        return f"{self.k}h{self.b:+d}"


def affine(x):
    return x if isinstance(x, Affine) else Affine(0, int(x))


def comp(*xs):
    return tuple(affine(x) for x in xs)


def fmt(xs):
    return "(" + ",".join(map(str, xs)) + ")"


class Audit:
    def __init__(self):
        self.count = 0
        self.failures = []

    def check(self, condition, label, observed):
        self.count += 1
        print(f"{'PASS' if condition else 'FAIL'} {self.count:04d} {label}: {observed}", flush=True)
        if not condition:
            self.failures.append((label, str(observed)))
        return bool(condition)

    def finish(self):
        print(f"TOTAL assertions={self.count} failures={len(self.failures)}", flush=True)
        for label, observed in self.failures:
            print(f"RETAINED_FAILURE {label}: {observed}", flush=True)
        return 0 if not self.failures else 1


def verify_hash(path, expected, audit):
    data = Path(path).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if not audit.check(actual == expected, f"sha256 {path}", actual):
        raise RuntimeError("Hash mismatch: content was not decoded/read as a proof")
    return data


def normalize(xs):
    xs = tuple(xs)
    while xs and xs[0] == affine(0):
        xs = xs[1:]
    if xs and not (xs[0].k >= 0 and xs[0].b >= 1):
        raise ValueError("Leading positivity changes on domain: split domain first")
    return xs


def legal_composition(xs):
    return (not xs or xs[0].b >= 1) and all(x.k >= 0 and x.b >= 0 for x in xs)


def one_step(xs):
    """Exact prescribed local move semantics, without any descendant search."""
    if not legal_composition(xs):
        raise ValueError("Invalid symbolic composition")
    out = {}
    for j, x in enumerate(xs):
        if x.b >= 1:
            out[f"D{j+1}"] = normalize(xs[:j] + (x - 1,) + xs[j+1:])
        elif x != affine(0):
            raise ValueError("Coordinate positivity changes on h>=0")
    for j in range(len(xs) - 1):
        out[f"M{j+1}{j+2}"] = xs[:j] + (xs[j] + xs[j+1],) + xs[j+2:]
    if xs:
        out["drop"] = xs[:-1]
    return out


def literal_reply(xs, operation):
    """Apply the one specified move; never expand the target's other moves."""
    if operation == "drop":
        if not xs:
            raise ValueError("Empty drop")
        return xs[:-1]
    if operation.startswith("D"):
        j = int(operation[1:]) - 1
        if not (0 <= j < len(xs) and xs[j].b >= 1 and xs[j].k >= 0):
            raise ValueError("Decrement not uniformly legal")
        return normalize(xs[:j] + (xs[j] - 1,) + xs[j+1:])
    if operation.startswith("M") and len(operation) == 3:
        j, ell = int(operation[1]) - 1, int(operation[2]) - 1
        if ell != j + 1 or not 0 <= j < len(xs)-1:
            raise ValueError("Merge not adjacent/in range")
        return xs[:j] + (xs[j] + xs[j+1],) + xs[j+2:]
    raise ValueError("Unrecognized literal operation")


def collision(xs, ys):
    """Solve all coordinate equations jointly over integer h>=0."""
    if len(xs) != len(ys):
        return "none:length", None
    root = None
    for x, y in zip(xs, ys):
        diff = x - y
        if diff.k == 0:
            if diff.b != 0:
                return "none:constant", None
        else:
            r = Fraction(-diff.b, diff.k)
            if root is not None and r != root:
                return "none:inconsistent", None
            root = r
    if root is None:
        return "all", None
    if root.denominator == 1 and root >= 0:
        return "endpoint" if root == 0 else "isolated", root
    return "none:outside-integer-domain", root


def check_table(name, parent, claimed, duplicate_groups, audit):
    actual = one_step(parent)
    audit.check(set(actual) == set(claimed), f"{name} operation completeness",
                f"actual={list(actual)} claimed={list(claimed)}")
    for op in sorted(set(actual) | set(claimed)):
        got, want = actual.get(op), claimed.get(op)
        audit.check(got == want, f"{name} literal child {op}",
                    f"actual={fmt(got) if got is not None else None}; claimed={fmt(want) if want is not None else None}")
        if got is not None:
            audit.check(legal_composition(got), f"{name}/{op} whole-domain legal",
                        f"coordinate minima at h=0: {[x.b for x in got]}; coefficients={[x.k for x in got]}")
    expected_pairs = {frozenset(pair) for group in duplicate_groups for pair in combinations(group, 2)}
    found_pairs = set()
    exceptional = []
    for left, right in combinations(actual, 2):
        result, root = collision(actual[left], actual[right])
        if result == "all":
            found_pairs.add(frozenset((left, right)))
        elif result in {"endpoint", "isolated"}:
            exceptional.append((left, right, result, str(root)))
        print(f"COLLISION {name}/{left}:{right} result={result} root={root}", flush=True)
    audit.check(found_pairs == expected_pairs, f"{name} exact all-domain duplicates",
                f"actual={sorted(map(sorted,found_pairs))}; expected={sorted(map(sorted,expected_pairs))}")
    audit.check(not exceptional, f"{name} no hidden endpoint/interior collision", exceptional)
    audit.check(len(set(actual.values())) == len(actual)-sum(len(g)-1 for g in duplicate_groups),
                f"{name} distinct child count", len(set(actual.values())))
    return actual


class LiteralDFA:
    def __init__(self, verified_bytes):
        tree = ast.parse(verified_bytes.decode())
        assignments = {}
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        assignments[target.id] = node.value
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                assignments[node.target.id] = node.value
        self.transitions = ast.literal_eval(assignments["TRANSITIONS"])
        accept = assignments["ACCEPTING"]
        if not (isinstance(accept, ast.Call) and isinstance(accept.func, ast.Name)
                and accept.func.id == "frozenset" and len(accept.args) == 1 and not accept.keywords):
            raise ValueError("Unexpected accepting-state literal wrapper")
        self.accepting = frozenset(ast.literal_eval(accept.args[0]))

    def word(self, state, text):
        for letter in text:
            if letter not in "EN":
                raise ValueError("Nonalphabet letter")
            state = self.transitions[state][0 if letter == "E" else 1]
        return state

    def orbit(self, state, block="EE"):
        values, first = [], {}
        while state not in first:
            first[state] = len(values)
            values.append(state)
            state = self.word(state, block)
        return tuple(values), first[state]

    def terminal_states(self, xs, name):
        """One parameter run, fully covered by a finite transition orbit."""
        if sum(x.k != 0 for x in xs) > 1:
            raise ValueError("Shared-variable dependence needs a joint orbit")
        states = {0}
        for index, x in enumerate(xs, 1):
            if x.k < 0 or x.b < 0:
                raise ValueError("Negative exponent")
            states = {self.word(s, "E" * x.b) for s in states}
            if x.k:
                union = set()
                for s in sorted(states):
                    values, cycle = self.orbit(s, "E" * x.k)
                    print(f"ORBIT {name} coordinate={index} exponent={x} block=E^{x.k} values={values} cycle_index={cycle}", flush=True)
                    union.update(values)
                states = union
            states = {self.word(s, "N") for s in states}
        return states

    def prove_p(self, name, xs, audit):
        states = self.terminal_states(xs, name)
        audit.check(bool(states) and states <= self.accepting, f"{name} exact whole-domain P", sorted(states))
        return states

    def prove_n(self, name, xs, audit):
        states = self.terminal_states(xs, name)
        audit.check(bool(states) and not states & self.accepting, f"{name} exact whole-domain N", sorted(states))
        return states


def protected_even(name, xs, audit):
    length = sum(xs, affine(0)) + len(xs)
    condition = (bool(xs) and xs[0].k >= 0 and xs[0].b >= 2
                 and len(xs) >= 2 and xs[-1] == affine(0)
                 and length.k % 2 == 0 and length.b % 2 == 0)
    audit.check(condition, f"{name} Old Lemma 1 exact hypotheses",
                f"min initial run={xs[0].b}; trailing zero={xs[-1]}; canonical length={length}")


def mex_one(name, per_operation_facts, complete_operations, audit):
    audit.check(set(per_operation_facts) == set(complete_operations), f"{name} mex coverage",
                sorted(per_operation_facts.items()))
    audit.check(all(v in {"P", "reply-to-1"} for v in per_operation_facts.values()),
                f"{name} every option excludes 1", sorted(per_operation_facts.items()))
    audit.check("P" in per_operation_facts.values(), f"{name} zero option exists",
                [op for op, fact in per_operation_facts.items() if fact == "P"])
    print(f"DEDUCTION {name}: complete option set contains 0 and excludes 1; mex is 1. No SG evaluator used.", flush=True)
