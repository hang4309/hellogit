#!/usr/bin/env python3
"""Independent affine one-step certificates and finite-DFA closure, Q only.

No SG evaluator, recursive traversal, numerical parameter sweep, or old checker
execution is implemented. Every parent below is a named family in the three
public drafts. Replies apply one specified legal move, never a descendant
search. The accepted eighteen-child X(4,4) ledger is an imported premise.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

HEAD = "064d7b7d2f1e389a07e329b8e4357ba1e5895bed"
DRAFTS = {
    "hk": {"95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668": "original author draft"},
    "r": {"1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67": "original author draft"},
    "a": {"f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43": "original author draft"},
}
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md": "2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f",
    "CRIM4_Q_DC_PREFIX_X_STRIPS.md": "e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf",
    "CRIM4_Q_FOUR_LEFT_TWO_GAPS.md": "123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96",
    "CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md": "b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c",
    "CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md": "ea15228d5ef25c17dc8f8ffde8f9797dc8173fea3d9c8fb65db2ac6bdcc0fb9d",
    "CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md": "4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1",
    "CRIM4_Q_FOUR_LEFT_BASE_D3.md": "d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd",
    "CRIM4_Q_TERMINAL_TWO_SUPPORT.md": "63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}

@dataclass(frozen=True)
class Aff:
    a: int = 0
    b: int = 0

    def __add__(self, other):
        z = aff(other)
        return Aff(self.a + z.a, self.b + z.b)

    __radd__ = __add__

    def __sub__(self, other):
        z = aff(other)
        return Aff(self.a - z.a, self.b - z.b)

    def __str__(self):
        return str(self.b) if self.a == 0 else f"{self.a}h{self.b:+d}"

def aff(x):
    return x if isinstance(x, Aff) else Aff(0, x)

def seq(*xs):
    return tuple(aff(x) for x in xs)

def fmt(xs):
    return "(" + ",".join(map(str, xs)) + ")"

def domain(x, lower, parity=None):
    x = aff(x)
    assert x.a >= 0 and x.b >= lower, (str(x), lower)
    if parity is not None:
        assert x.a % 2 == 0 and x.b % 2 == parity, (str(x), parity)

def normalize(xs):
    ys = tuple(xs)
    while ys and ys[0] == Aff():
        ys = ys[1:]
    if ys:
        domain(ys[0], 1)
        for x in ys[1:]:
            domain(x, 0)
    return ys

def move(xs, op):
    """Apply exactly the specified public one-step operation, zero based."""
    ys = list(xs)
    if op == "F":
        assert ys
        return normalize(ys[:-1])
    kind, index = op
    if kind == "D":
        domain(ys[index], 1)
        ys[index] = ys[index] - 1
    else:
        assert kind == "M" and 0 <= index < len(ys) - 1
        ys[index:index + 2] = [ys[index] + ys[index + 1]]
    return normalize(ys)

def possible_collision(xs, ys):
    if len(xs) != len(ys):
        return False
    candidate = None
    for x, y in zip(xs, ys):
        da, db = x.a - y.a, x.b - y.b
        if da == 0:
            if db:
                return False
        else:
            root = Fraction(-db, da)
            if candidate is not None and root != candidate:
                return False
            candidate = root
    return candidate is None or (candidate >= 0 and candidate.denominator == 1)

def immediate(xs):
    """One-step operation classes for a declared symbolic parent only."""
    operations = []
    for i, x in enumerate(xs):
        if x == Aff():
            continue
        domain(x, 1)  # Forces a separate endpoint branch if needed.
        operations.append(("D", i))
    operations += [("M", i) for i in range(len(xs) - 1)] + ["F"]
    result = {}
    for op in operations:
        result.setdefault(move(xs, op), []).append(op)
    distinct = list(result)
    for i, first in enumerate(distinct):
        for second in distinct[:i]:
            assert not possible_collision(first, second), (fmt(first), fmt(second))
    return result, len(operations)

EVENTS = []
FAMILIES = []
DFA_CHECKS = []
REPLIES = []
CONTRACTS = {}

def event(message):
    print(message)
    EVENTS.append(message)

def delta(state, word):
    for letter in word:
        state = TRANSITIONS[state][letter == "N"]
    return state

def closure(states, block):
    """Least fixed point of a finite DFA block; arbitrary repeat count."""
    reached = set(states)
    todo = list(states)
    while todo:
        destination = delta(todo.pop(), block)
        if destination not in reached:
            reached.add(destination)
            todo.append(destination)
    return reached

def dfa_states(xs):
    reached = {0}
    traces = []
    for x in xs:
        domain(x, 0)
        seeds = {delta(state, "E" * x.b) for state in reached}
        if x.a:
            assert x.a == 2, "Only parity-parametrized affine E blocks are used"
            after_e = closure(seeds, "EE")
            traces.append({"seed": sorted(seeds), "block": "EE", "closure": sorted(after_e)})
        else:
            after_e = seeds
        reached = {delta(state, "N") for state in after_e}
    return reached, traces

@dataclass(frozen=True)
class Evidence:
    exact: int | None
    excluded: frozenset
    reason: str

def exact(value, reason):
    return Evidence(value, frozenset({0, 1, 2, 3} - {value}), reason)

def P(xs, label="fixed DFA"):
    states, traces = dfa_states(xs)
    assert states and states <= ACCEPTING, (fmt(xs), sorted(states))
    DFA_CHECKS.append({"sequence": fmt(xs), "states": sorted(states), "blocks": traces})
    return exact(0, f"{label}; all terminal states {sorted(states)} are accepting")

S, D, R, C, A = seq(1, 1), seq(2, 0), seq(3, 1), seq(1, 1, 0, 0), seq(1, 1, 1, 1)

def fixed(name, target, x=None, *, q=0, n=4, prefix=()):
    """Explicit published theorem schemas, with exact source domains."""
    if name == "D_even_row":
        domain(x, 2, 0); expected, value = D + seq(x), 2
    elif name == "D_odd_row":
        domain(x, 1, 1); expected, value = D + seq(x), 1
    elif name == "three_even_two_row":
        domain(x, 2, 0); expected, value = seq(3, x), 2
    elif name == "rectangle_three":
        expected, value = seq(3, 0), 2
    elif name == "M_even":
        domain(x, 2, 0); expected, value = seq(2, 0, 0, x), 0
    elif name == "M_odd":
        domain(x, 1, 1); expected, value = seq(2, 0, 0, x), 3
    elif name == "U":
        domain(x, 2, 0); expected, value = seq(3, 0, x, 1), 2
    elif name == "old_W":
        domain(x, 3, 1); expected, value = seq(3, 0, x, 0, 1), 2
    elif name == "D_odd_terminal_two":
        domain(x, 3, 1); expected, value = D + seq(x, 2), 2
    elif name == "bare_F_three_two":
        expected, value = seq(3, 0, 0, 1), 2
    elif name == "E":
        assert prefix in ((), S, D, C)
        domain(x, 4, 0); expected, value = prefix + seq(x, 2, 1), 2
    elif name == "J":
        assert prefix in ((), S, D)
        domain(x, 5, 1); expected, value = prefix + seq(x, 2, 0, 1), 2
    elif name == "X4":
        assert prefix in ((), S, D)
        domain(x, 5, 1); expected, value = prefix + seq(x, 1, 1, 1, 1), 2
    elif name == "R_F_even":
        domain(x, 4, 0); assert isinstance(q, int) and q >= 0
        expected, value = R + seq(x) + seq(*([1] * q), 0, 1), 2
    elif name == "R_F_odd":
        domain(x, 5, 1); assert isinstance(q, int) and q >= 0
        expected, value = R + seq(x) + seq(*([1] * q), 0, 0, 1), 2
    elif name == "R_Z_0_1":
        domain(x, 5, 1); expected, value = R + seq(x, 0, 1, 0, 1), 2
    elif name == "R_Y":
        domain(x, 3, 1); assert isinstance(n, int) and n >= 1 and n % 2
        expected, value = R + seq(x) + seq(*([1] * n), 0), 1
    elif name == "W":
        assert prefix in ((), S, D, C)
        domain(x, 4, 0); expected, value = prefix + seq(x, 2, 0), 1
    elif name == "A_X2":
        domain(x, 3, 1); expected, value = A + seq(x, 1, 1), 2
    elif name == "A_F_even":
        domain(x, 4, 0); assert isinstance(q, int) and q >= 0
        expected, value = A + seq(x) + seq(*([1] * q), 0, 1), 2
    elif name == "A_even_row":
        domain(x, 2, 0); expected, value = A + seq(x), 2
    else:
        raise AssertionError(name)
    assert target == expected, (name, fmt(target), fmt(expected))
    return exact(value, "accepted fixed input " + name)

def new(name, target, x=None):
    assert name in CONTRACTS, ("unproved new dependency", name)
    if name == "V":
        domain(x, 2, 0); expected = seq(3, 0, x, 2)
    elif name == "K":
        domain(x, 2, 0); expected = seq(3, 0, x, 3)
    elif name == "H":
        domain(x, 3, 1); expected = seq(3, 0, x, 2, 1)
    elif name == "HN":
        domain(x, 3, 1); expected = seq(3, 0, x, 2, 0)
    elif name == "R_L_lower2":
        domain(x, 5, 1); expected = R + seq(x, 1, 1)
    elif name == "R_T1":
        domain(x, 5, 1); expected = R + seq(x, 1, 2)
    elif name == "R_T2":
        domain(x, 5, 1); expected = R + seq(x, 1, 1, 2)
    elif name == "R_J":
        domain(x, 5, 1); expected = R + seq(x, 2, 0, 1)
    elif name == "R_E":
        domain(x, 4, 0); expected = R + seq(x, 2, 1)
    elif name == "R_X4":
        domain(x, 5, 1); expected = R + seq(x, 1, 1, 1, 1)
    elif name == "R_W":
        domain(x, 4, 0); expected = R + seq(x, 2, 0)
    elif name == "A_W":
        domain(x, 4, 0); expected = A + seq(x, 2, 0)
    elif name == "A_E":
        domain(x, 4, 0); expected = A + seq(x, 2, 1)
    elif name == "A_X4":
        domain(x, 5, 1); expected = A + seq(x, 1, 1, 1, 1)
    else:
        expected = {"T_fixed": seq(3, 0, 0, 2), "L_fixed": seq(3, 0, 3), "B_fixed": seq(3, 0, 0, 3)}[name]
    assert target == expected, (name, fmt(target), fmt(expected))
    value = CONTRACTS[name]
    if value == "lower2":
        return Evidence(None, frozenset({0, 1}), "new R_L lower bound >=2")
    return exact(value, "new certificate " + name)

def reply(child, op, target, evidence):
    actual = move(child, op)
    assert actual == target, (fmt(child), op, fmt(actual), fmt(target))
    assert evidence.exact is not None
    REPLIES.append({"child": fmt(child), "operation": op, "target": fmt(target), "target_value": evidence.exact, "source": evidence.reason})
    return Evidence(None, frozenset({evidence.exact}), f"one legal reply {op} to {fmt(target)}: {evidence.reason}")

def known_reply(child, op, name, target, x=None, **kw):
    return reply(child, op, target, fixed(name, target, x, **kw))

def fresh_reply(child, op, name, target, x=None):
    return reply(child, op, target, new(name, target, x))

def certify(name, parent, rows, value, expected_count, domain_text, *, install=True):
    generated, raw_count = immediate(parent)
    assert len(rows) == len({child for child, _ in rows}), (name, "duplicate manual rows")
    supplied = dict(rows)
    assert set(supplied) == set(generated), (name, "complete-child-set mismatch", [fmt(x) for x in set(generated) - set(supplied)], [fmt(x) for x in set(supplied) - set(generated)])
    assert len(generated) == expected_count
    exact_values = {e.exact for e in supplied.values() if e.exact is not None}
    assert set(range(value)) <= exact_values, (name, exact_values, value)
    for child, evidence in supplied.items():
        assert value in evidence.excluded, (name, fmt(child), evidence)
    record = {"name": name, "domain": domain_text, "parent": fmt(parent), "raw_operations": raw_count, "distinct_children": len(generated), "exact_witness_values": sorted(exact_values), "excluded_from_every_child": value, "derived_value": value, "children": [{"child": fmt(child), "operations": generated[child], "exact": evidence.exact, "reason": evidence.reason} for child, evidence in rows]}
    FAMILIES.append(record)
    if install:
        assert name not in CONTRACTS
        CONTRACTS[name] = value
    event(f"{name}: {domain_text}; raw operations={raw_count}, distinct children={len(generated)}, exact witnesses={sorted(exact_values)}, every child avoids {value}; value={value}")

def all_p_rows(parent):
    return [(child, P(child)) for child in immediate(parent)[0]]

def prefix_R_rows(suffix, schema, x):
    a, rest = suffix[0], suffix[1:]
    children = [seq(2, 1, a) + rest, seq(3, 0, a) + rest, seq(4, a) + rest, seq(3, a + 1) + rest]
    targets = [S + suffix, D + suffix, seq(a + 4) + rest, seq(a + 4) + rest]
    ops = [("D", 0), ("D", 0), ("M", 0), ("M", 0)]
    prefixes = [S, D, (), ()]
    parameters = [x, x, x + 4, x + 4]
    return [(child, known_reply(child, op, schema, target, parameter, prefix=prefix)) for child, target, op, parameter, prefix in zip(children, targets, ops, parameters, prefixes)]

def protected_odd_one(xs, label):
    domain(xs[0], 3)
    assert xs[-1] == Aff() and xs[-2] == Aff()
    total = sum(xs, Aff()) + len(xs)
    domain(total, 1, 1)
    return exact(1, f"{label}: initial EEE and final NNN, odd length {total}; each letter deletion retains EE/NN at even length")

def check_finite_dfa_invariants():
    assert delta(0, "EE") == 2
    reached = {(2, 0)}
    todo = list(reached)
    while todo:
        state, parity = todo.pop()
        for letter in "EN":
            item = (delta(state, letter), 1 - parity)
            if item not in reached:
                reached.add(item); todo.append(item)
    assert reached == {(2, 0), (8, 0), (4, 1), (5, 1)}
    for state, parity in reached:
        assert (delta(state, "NN") in ACCEPTING) == (parity == 0)
    assert all(delta(state, "EE") == state for state in (2, 4, 5, 8))
    event("DFA protected ends: complete reachable product states=" + str(sorted(reached)) + "; NN acceptance iff total length even; EE fixes 2,4,5,8")
    for prefix in ((), S, D, R, C, A):
        state = dfa_states(prefix)[0]
        assert len(state) == 1 and state <= {0, 2, 10}
        assert {delta(s, "EE") for s in state} == {2}
    event("OAE prefixes bare/S/D/R/C/A: their DFA states synchronize to 2 after EE")
    for prefix in (seq(2, 1), seq(3, 0), seq(4)):
        assert dfa_states(prefix)[0] == {5}
    first_three = closure({delta(5, "EEEEE")}, "EE")
    first_three = {delta(s, "N") for s in first_three}
    fourth = closure({delta(8, "EEEEEE")}, "EE")
    fourth = {delta(s, "N") for s in fourth}
    assert first_three == fourth == {5}
    tails = closure(first_three, "EN")
    assert tails == {5} and {delta(s, "EEN") for s in tails} == {2}
    event("R T-prefix children: d=5+2h, arbitrary (EN)^t; EE closure={8} before N, EN closure={5}, terminal EEN state={2}; all t>=0 covered")

def run_new_certificates():
    c, d = Aff(2, 2), Aff(2, 3)
    rows = []
    for child in [seq(2, 0, c, 2), seq(3, 0, c-1, 2), seq(3, c, 2), seq(3, 0, c+2), seq(3, 0, c)]:
        rows.append((child, P(child)))
    u = seq(3, 0, c, 1)
    rows.append((u, fixed("U", u, c)))
    certify("V", seq(3, 0, c, 2), rows, 1, 6, "c=2+2h, h>=0")

    child = seq(2, 0, 0, 2)
    f = seq(3, 0, 0, 1)
    certify("T_fixed", seq(3, 0, 0, 2), [(child, fixed("M_even", child, 2)), (f, fixed("bare_F_three_two", f)), (seq(3, 0, 2), P(seq(3, 0, 2))), (seq(3, 0, 0), P(seq(3, 0, 0)))], 1, 4, "fixed symbolic base")
    child = seq(2, 0, 3)
    rectangle = seq(3, 0)
    certify("L_fixed", seq(3, 0, 3), [(child, fixed("D_odd_row", child, 3)), (seq(3, 0, 2), P(seq(3, 0, 2))), (seq(3, 3), P(seq(3, 3))), (rectangle, fixed("rectangle_three", rectangle))], 3, 4, "fixed symbolic base")
    child = seq(2, 0, 0, 3)
    certify("B_fixed", seq(3, 0, 0, 3), [(child, fixed("M_odd", child, 3)), (seq(3, 0, 0, 2), new("T_fixed", seq(3, 0, 0, 2))), (seq(3, 0, 3), new("L_fixed", seq(3, 0, 3))), (seq(3, 0, 0), P(seq(3, 0, 0)))], 2, 4, "fixed symbolic base")

    for suffix, parameter in (("base", aff(2)), ("step", Aff(2, 4))):
        c = parameter
        child = seq(2, 0, c, 3); target = seq(2, 0, c)
        rows = [(child, known_reply(child, "F", "D_even_row", target, c))]
        child = seq(3, 0, c-1, 3); target = seq(3, 0, c-2, 3)
        if suffix == "base":
            evidence = new("B_fixed", target)
        else:
            domain(c-2, 2, 0)
            assert c - (c-2) == aff(2)
            evidence = exact(2, "K induction hypothesis at c-2; even >=2, strict decrease 2")
        rows.append((child, reply(child, ("D", 2), target, evidence)))
        child = seq(3, 0, c, 2); rows.append((child, new("V", child, c)))
        child = seq(3, c, 3); target = seq(3, c)
        rows.append((child, known_reply(child, "F", "three_even_two_row", target, c)))
        child = seq(3, 0, c+3); target = seq(3, 0)
        rows.append((child, known_reply(child, "F", "rectangle_three", target)))
        child = seq(3, 0, c); rows.append((child, P(child)))
        certify("K_" + suffix, seq(3, 0, c, 3), rows, 2, 6, "c=2" if suffix == "base" else "c=4+2h, h>=0", install=False)
    CONTRACTS["K"] = 2
    event("K induction: c=2 base plus c=4+2h step covers all even c>=2, with rank decrease 2")

    parent = seq(3, 0, d, 2, 0)
    total = sum(parent, Aff()) + len(parent)
    assert total == d + 10
    certify("HN", parent, all_p_rows(parent), 1, 6, "d=3+2h; whole word ends exactly NN")
    rows = []
    child = seq(2, 0, d, 2, 1); target = seq(2, 0, d, 2)
    rows.append((child, known_reply(child, "F", "D_odd_terminal_two", target, d)))
    child = seq(3, 0, d-1, 2, 1); target = seq(3, 0, d+1, 1)
    rows.append((child, known_reply(child, ("M", 2), "U", target, d+1)))
    child = seq(3, 0, d, 1, 1); target = seq(3, 0, d, 0, 1)
    rows.append((child, known_reply(child, ("D", 3), "old_W", target, d)))
    child = seq(3, 0, d, 2, 0); rows.append((child, new("HN", child, d)))
    child = seq(3, d, 2, 1); target = seq(d+3, 2, 1)
    rows.append((child, known_reply(child, ("M", 0), "E", target, d+3)))
    child = seq(3, 0, d+2, 1); target = seq(3, 0, d+1, 1)
    rows.append((child, known_reply(child, ("D", 2), "U", target, d+1)))
    child = seq(3, 0, d, 3); target = seq(3, 0, d-1, 3)
    rows.append((child, fresh_reply(child, ("D", 2), "K", target, d-1)))
    child = seq(3, 0, d, 2); rows.append((child, P(child)))
    certify("H", seq(3, 0, d, 2, 1), rows, 2, 8, "d=3+2h, h>=0; K minimum c=2 included")

    d = Aff(2, 5)
    lower_parent = R + seq(d, 1, 1)
    child0, child1 = move(lower_parent, "F"), move(lower_parent, ("D", 4))
    assert child0 == R + seq(d, 1) and child1 == R + seq(d, 1, 0)
    assert P(child0).exact == 0 and fixed("R_Y", child1, d, n=1).exact == 1
    CONTRACTS["R_L_lower2"] = "lower2"
    event("R_L_lower2: d=5+2h; specified final deletion/decrement legally reach exact values 0 and 1; only lower bound >=2 used")
    for t in (1, 2):  # two distinct claimed theorem shapes, not parameter sampling
        suffix = seq(d) + seq(*([1] * t), 2)
        prefix_children = [seq(2, 1) + suffix, seq(3, 0) + suffix, seq(4) + suffix, seq(3, d+1) + suffix[1:]]
        rows = [(child, P(child)) for child in prefix_children]
        if t == 1:
            p_suffixes = [seq(d-1, 1, 2), seq(d, 0, 2), seq(d+1, 2), seq(d, 3), seq(d, 1)]
        else:
            p_suffixes = [seq(d-1, 1, 1, 2), seq(d, 0, 1, 2), seq(d, 1, 0, 2), seq(d, 1, 1, 1), seq(d+1, 1, 2), seq(d, 2, 2)]
            child = R + seq(d, 1, 3); target = R + seq(d, 1, 2)
            rows.append((child, fresh_reply(child, ("D", 4), "R_T1", target, d)))
        rows += [(R + tail, P(R + tail)) for tail in p_suffixes]
        child = R + seq(d, 1, 1); rows.append((child, new("R_L_lower2", child, d)))
        certify("R_T" + str(t), R + suffix, rows, 1, 8 + 2*t, f"d=5+2h, t={t}")

    suffix = seq(d, 2, 0, 1)
    rows = prefix_R_rows(suffix, "J", d)
    child = R + seq(d-1, 2, 0, 1); target = R + seq(d+1, 0, 1)
    rows.append((child, known_reply(child, ("M", 2), "R_F_even", target, d+1)))
    child = R + seq(d, 1, 0, 1); target = R + seq(d, 0, 0, 1)
    rows.append((child, known_reply(child, ("D", 3), "R_F_odd", target, d)))
    child = R + seq(d, 2, 0, 0); rows.append((child, protected_odd_one(child, "R_J one witness")))
    child = R + seq(d+2, 0, 1); target = R + seq(d+1, 0, 1)
    rows.append((child, known_reply(child, ("D", 2), "R_F_even", target, d+1)))
    child = R + seq(d, 2, 1); target = seq(3, 0, d, 2, 1)
    rows.append((child, fresh_reply(child, ("D", 1), "H", target, d)))
    child = R + seq(d, 2, 0); rows.append((child, P(child)))
    certify("R_J", R + suffix, rows, 2, 10, "d=5+2h, h>=0; final decrement is NNN")

    c = Aff(2, 4)
    parent = R + seq(c, 2, 0)
    assert sum(parent, Aff()) + len(parent) == c + 11
    certify("R_W", parent, all_p_rows(parent), 1, 8, "c=4+2h, h>=0; whole word ends exactly NN")
    suffix = seq(c, 2, 1)
    rows = prefix_R_rows(suffix, "E", c)
    child = R + seq(c-1, 2, 1); target = seq(3, 0, c-1, 2, 1)
    rows.append((child, fresh_reply(child, ("D", 1), "H", target, c-1)))
    child = R + seq(c, 1, 1); target = R + seq(c, 0, 1)
    rows.append((child, known_reply(child, ("D", 3), "R_F_even", target, c)))
    child = R + seq(c, 2, 0); rows.append((child, new("R_W", child, c)))
    child = R + seq(c+2, 1); target = seq(3, 0, c+2, 1)
    rows.append((child, known_reply(child, ("D", 1), "U", target, c+2)))
    child = R + seq(c, 3); target = seq(3, 0, c, 3)
    rows.append((child, fresh_reply(child, ("D", 1), "K", target, c)))
    child = R + seq(c, 2); rows.append((child, P(child)))
    certify("R_E", R + suffix, rows, 2, 10, "c=4+2h, h>=0; H minimum d=3 included")

    rows = prefix_R_rows(seq(d, 1, 1, 1, 1), "X4", d)
    child = R + seq(d-1, 1, 1, 1, 1); target = R + seq(d-1, 1, 1, 0, 1)
    rows.append((child, known_reply(child, ("D", 5), "R_F_even", target, d-1, q=2)))
    child = R + seq(d, 0, 1, 1, 1); target = R + seq(d, 0, 1, 0, 1)
    rows.append((child, known_reply(child, ("D", 5), "R_Z_0_1", target, d)))
    child = R + seq(d, 1, 0, 1, 1); target = R + seq(d, 1, 0, 0, 1)
    rows.append((child, known_reply(child, ("D", 5), "R_F_odd", target, d, q=1)))
    child = R + seq(d, 1, 1, 0, 1); target = R + seq(d-1, 1, 1, 0, 1)
    rows.append((child, known_reply(child, ("D", 2), "R_F_even", target, d-1, q=2)))
    child = R + seq(d, 1, 1, 1, 0); rows.append((child, fixed("R_Y", child, d, n=3)))
    child = R + seq(d+1, 1, 1, 1); target = R + seq(d+1, 1, 0, 1)
    rows.append((child, known_reply(child, ("D", 4), "R_F_even", target, d+1, q=1)))
    child = R + seq(d, 2, 1, 1); target = R + seq(d, 2, 0, 1)
    rows.append((child, fresh_reply(child, ("D", 4), "R_J", target, d)))
    child = R + seq(d, 1, 2, 1); target = R + seq(d+1, 2, 1)
    rows.append((child, fresh_reply(child, ("M", 2), "R_E", target, d+1)))
    child = R + seq(d, 1, 1, 2); rows.append((child, new("R_T2", child, d)))
    child = R + seq(d, 1, 1, 1); rows.append((child, P(child)))
    certify("R_X4", R + seq(d, 1, 1, 1, 1), rows, 2, 14, "d=5+2h, h>=0; exactly four right ones")

    # Complete bare W suffix list and two finite prefix contractions.
    suffix = seq(c, 2, 0)
    suffix_children = [seq(c-1, 2, 0), seq(c, 1, 0), seq(c+2, 0), seq(c, 2)]
    generated, raw = immediate(suffix)
    assert set(generated) == set(suffix_children) and raw == 5
    for child in suffix_children:
        domain(child[0], 2)
        P(child); P(R + child); P(A + child)
    event("W suffix: exactly four distinct children from five operations; all begin EE and end in accepting DFA states for bare/R/A")
    # R row rechecked by explicitly specified paired replies to fixed W values.
    r_prefix = prefix_R_rows(suffix, "W", c)
    assert all(1 in e.excluded for _, e in r_prefix)
    rows = []
    a_prefix_data = [
        (seq(1,1,1)+suffix, ("D",0), S+suffix, "W", c, S),
        (seq(1,0,1,1)+suffix, ("D",0), S+suffix, "W", c, S),
        (seq(1,1,0,1)+suffix, ("D",3), C+suffix, "W", c, C),
        (seq(1,1,1,0)+suffix, ("D",2), C+suffix, "W", c, C),
        (seq(2,1,1)+suffix, ("M",0), R+suffix, "R_W", c, R),
        (seq(1,2,1)+suffix, ("M",0), R+suffix, "R_W", c, R),
        (seq(1,1,2)+suffix, ("M",2), S+seq(c+2,2,0), "W", c+2, S),
        (seq(1,1,1,c+1,2,0), ("M",2), S+seq(c+2,2,0), "W", c+2, S),
    ]
    for child, op, target, theorem, parameter, prefix in a_prefix_data:
        e = new(theorem, target, parameter) if theorem == "R_W" else fixed(theorem, target, parameter, prefix=prefix)
        rows.append((child, reply(child, op, target, e)))
    rows += [(A+child, P(A+child)) for child in suffix_children]
    certify("A_W", A+suffix, rows, 1, 12, "c=4+2h, h>=0; exact NN suffix, finite R-then-A contraction")

    suffix = seq(c,2,1)
    rows = []
    prefix_data = [
        (seq(1,1,1)+suffix, ("D",0), S+suffix, "E", c, S),
        (seq(1,0,1,1)+suffix, ("D",0), S+suffix, "E", c, S),
        (seq(1,1,0,1)+suffix, ("D",3), C+suffix, "E", c, C),
        (seq(1,1,1,0)+suffix, ("D",2), C+suffix, "E", c, C),
        (seq(2,1,1)+suffix, ("M",0), R+suffix, "R_E", c, R),
        (seq(1,2,1)+suffix, ("M",0), R+suffix, "R_E", c, R),
        (seq(1,1,2)+suffix, ("M",2), S+seq(c+2,2,1), "E", c+2, S),
        (seq(1,1,1,c+1,2,1), ("M",2), S+seq(c+2,2,1), "E", c+2, S),
    ]
    for child, op, target, theorem, parameter, prefix in prefix_data:
        e = new(theorem, target, parameter) if theorem == "R_E" else fixed(theorem, target, parameter, prefix=prefix)
        rows.append((child, reply(child, op, target, e)))
    child = A+seq(c-1,2,1); target = A+seq(c-1,1,1)
    rows.append((child, known_reply(child, ("D",5), "A_X2", target, c-1)))
    child = A+seq(c,1,1); target = A+seq(c,0,1)
    rows.append((child, known_reply(child, ("D",5), "A_F_even", target, c)))
    child = A+seq(c,2,0); rows.append((child, new("A_W", child, c)))
    child = A+seq(c+2,1); target = A+seq(c+2)
    rows.append((child, known_reply(child, "F", "A_even_row", target, c+2)))
    child = A+seq(c,3); target = A+seq(c)
    rows.append((child, known_reply(child, "F", "A_even_row", target, c)))
    child = A+seq(c,2); rows.append((child, P(child)))
    certify("A_E", A+suffix, rows, 2, 14, "c=4+2h, h>=0; old X2 endpoint d=3 included")

    remaining = [
        (seq(2,1,1,d,1,1,1,1), ("M",0), R+seq(d,1,1,1,1), "R_X4", d),
        (seq(1,2,1,d,1,1,1,1), ("M",0), R+seq(d,1,1,1,1), "R_X4", d),
        (A+seq(d,1,2,1), ("M",4), A+seq(d+1,2,1), "A_E", d+1),
    ]
    for child, op, target, theorem, parameter in remaining:
        e = fresh_reply(child, op, theorem, target, parameter)
        assert 2 in e.excluded
    # The complete old ledger is explicitly not regenerated here.
    CONTRACTS["A_X4"] = 2
    event("Accepted v4 ledger: imported 15 exclusions and 0/1 witnesses unchanged; checked only remaining M12/M23/M78 legal replies; X_d(4,4)=2 for d=5+2h")
    child = seq(1,1,1,1,1,c,1,1,1,1)
    target = A+seq(c+1,1,1,1,1)
    e = fresh_reply(child, ("M",4), "A_X4", target, c+1)
    assert 2 in e.excluded
    event("Corollary: X_c(5,4) -> X_(c+1)(4,4) by the one left-interface merge; c=4+2h implies c+1>=5 odd; parent !=2")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--proof-hk", required=True)
    parser.add_argument("--proof-r", required=True)
    parser.add_argument("--proof-a", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    proofs = {}
    for name, path in (("hk", args.proof_hk), ("r", args.proof_r), ("a", args.proof_a)):
        data = Path(path).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        assert digest in DRAFTS[name], (name, digest, "unapproved proof bytes")
        proofs[name] = {"path": str(Path(path).resolve()), "sha256": digest, "binding": DRAFTS[name][digest]}
    event("Proof bytes: all three input SHA-256 values match their frozen independent-verification bindings")
    sources = {}
    for filename, expected in SOURCE_HASHES.items():
        path = "research/" + filename
        data = subprocess.run(["git", "-C", args.repo, "show", HEAD+":"+path], check=True, capture_output=True).stdout
        actual = hashlib.sha256(data).hexdigest()
        assert actual == expected, (path, actual, expected)
        sources[path] = {"sha256": actual, "git_object": HEAD+":"+path}
        if filename == "crim4_family_automaton_check.py":
            # Only the fixed DFA constant declaration is parsed, never the old program.
            declaration = re.search(rb"^TRANSITIONS\s*=\s*(\([\s\S]*?\n\))", data, re.M)
            assert declaration
            global TRANSITIONS, ACCEPTING
            TRANSITIONS = ast.literal_eval(declaration.group(1).decode())
            ACCEPTING = {0,1,2,4,10,14,16}
            assert len(TRANSITIONS) == 17
    event(f"Fixed sources: {len(sources)} byte hashes match Git objects at {HEAD}; no old program executed")
    check_finite_dfa_invariants()
    run_new_certificates()
    event(f"Observed totals: {len(FAMILIES)} complete new-family certificates; {len(REPLIES)} specified legal replies; {len(DFA_CHECKS)} symbolic DFA identities; no sampled parameter grid")
    event("VERDICT: all stated new-family proof obligations verified, relative to the accepted fixed mathematical inputs; no P0/P1/P2 mathematical finding")
    report = {"fixed_head": HEAD, "proofs": proofs, "sources": sources, "method": "exact affine h>=0 arithmetic; complete one-step classifications of declared new families; finite least-fixed-point DFA block closure; named fixed input theorems with domain checks", "constraints": ["no SG evaluator", "no recursive game tree", "no finite numerical parameter sweep", "no old test/certificate/CI execution", "old 18-child v4 ledger not regenerated"], "families": FAMILIES, "dfa_identities": DFA_CHECKS, "legal_replies": REPLIES, "events": EVENTS, "verdict": "approve new mathematical proof chain conditional only on fixed accepted inputs"}
    (out / "verification_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    (out / "observed_output.txt").write_text("\n".join(EVENTS)+"\n")

if __name__ == "__main__":
    main()
