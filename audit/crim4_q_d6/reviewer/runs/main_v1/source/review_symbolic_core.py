"""Independent symbolic review primitives: no Grundy evaluator or recursion.

Only one-step operation lists for explicitly supplied named positions are built.
The single unbounded parameter is represented by exact affine integer pairs.
DFA conclusions use closure of the finite EE transition orbit, never a sweep of
parameter values.  Older executable code is only parsed as AST for constants.
"""

from dataclasses import dataclass
from fractions import Fraction
import ast
import hashlib
import itertools
import re
import subprocess


FIXED_COMMIT = "6eacee8f915d56d170e84354bb65e81f395f6e90"
REPOSITORY = "/workspace/scratch/ed9e1de5dec9/open-math-research"
DFA_PATH = "research/crim4_family_automaton_check.py"
DFA_SHA256 = "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66"


@dataclass(frozen=True)
class A:
    slope: int
    offset: int

    def __add__(self, other):
        if isinstance(other, int):
            other = A(0, other)
        return A(self.slope + other.slope, self.offset + other.offset)

    def __sub__(self, other):
        if isinstance(other, int):
            other = A(0, other)
        return A(self.slope - other.slope, self.offset - other.offset)

    def at(self, value):
        return self.slope * value + self.offset

    def shifted(self, amount):
        return A(self.slope, self.offset + self.slope * amount)

    def __str__(self):
        if self.slope == 0:
            return str(self.offset)
        assert self.slope == 1
        return "d" if self.offset == 0 else "d" + ("+" if self.offset > 0 else "") + str(self.offset)


ZERO = A(0, 0)


def atom(s):
    s = str(s).strip().replace(" ", "").replace("c", "d")
    if re.fullmatch(r"-?\d+", s):
        return A(0, int(s))
    m = re.fullmatch(r"d(?:([+-])(\d+))?", s)
    assert m, repr(s)
    return A(1, 0 if m[1] is None else (1 if m[1] == "+" else -1) * int(m[2]))


def tup(s):
    if isinstance(s, tuple) and all(isinstance(x, A) for x in s):
        return s
    if isinstance(s, (list, tuple)):
        return tuple(atom(x) for x in s)
    s = s.strip().strip("`").strip().removeprefix("(").removesuffix(")")
    ans = []
    for item in s.split(","):
        item = item.strip()
        m = re.fullmatch(r"(\d+)\^(\d+)", item)
        if m:
            ans.extend([A(0, int(m[1]))] * int(m[2]))
        else:
            ans.append(atom(item))
    return tuple(ans)


def show(p):
    return "(" + ",".join(map(str, p)) + ")"


def require_canonical(p, minimum):
    assert p and p[0].slope >= 0 and p[0].at(minimum) > 0, show(p)
    assert all(x.slope >= 0 and x.at(minimum) >= 0 for x in p), show(p)


def move(p, label, minimum):
    """One specified legal operation, preserving internal/trailing zeros."""
    p = tup(p)
    require_canonical(p, minimum)
    if label in {"drop", "L"}:
        return p[:-1]
    if label.startswith("D"):
        i = int(label[1:]) - 1
        assert 0 <= i < len(p) and p[i].slope >= 0 and p[i].at(minimum) > 0, (show(p), label)
        q = p[:i] + (p[i] - 1,) + p[i + 1:]
        while q and q[0] == ZERO:
            q = q[1:]
        assert not q or q[0].at(minimum) > 0, ("endpoint requires a separate canonical form", show(q))
        return q
    m = re.fullmatch(r"M(\d)(\d)", label)
    assert m, label
    i, j = int(m[1]) - 1, int(m[2]) - 1
    assert j == i + 1 and 0 <= i < j < len(p), (show(p), label)
    return p[:i] + (p[i] + p[j],) + p[j + 1:]


def one_step(p, minimum):
    """The exhaustive operation set of this one named parent only."""
    p = tup(p)
    require_canonical(p, minimum)
    labels = []
    for i, x in enumerate(p, 1):
        assert x == ZERO or x.at(minimum) > 0, ("operation domain split needed", show(p), i)
        if x != ZERO:
            labels.append(f"D{i}")
    labels += [f"M{i}{i+1}" for i in range(1, len(p))]
    labels.append("drop")
    return {label: move(p, label, minimum) for label in labels}


def equality_domain(p, q, minimum):
    """Solve all affine equalities over d=minimum+2k, k>=0."""
    if len(p) != len(q):
        return None
    root = None
    for x, y in zip(p, q):
        a, b = x.slope - y.slope, x.offset - y.offset
        if a == 0:
            if b != 0:
                return None
        else:
            r = Fraction(-b, a)
            if root is not None and root != r:
                return None
            root = r
    if root is None:
        return "all"
    if root.denominator != 1 or root < minimum or (int(root) - minimum) % 2:
        return None
    return int(root)


def collision_groups(operations, minimum):
    groups = {}
    for label, child in operations.items():
        groups.setdefault(child, []).append(label)
    exceptions = []
    for a, b in itertools.combinations(groups, 2):
        d = equality_domain(a, b, minimum)
        if d is not None:
            exceptions.append((show(a), show(b), d))
    assert not exceptions, ("extra parameter-dependent collisions", exceptions)
    return groups


class PN:
    def __init__(self):
        raw = subprocess.check_output(["git", "show", FIXED_COMMIT + ":" + DFA_PATH], cwd=REPOSITORY)
        assert hashlib.sha256(raw).hexdigest() == DFA_SHA256
        tree = ast.parse(raw)
        assignments = {t.id: n.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
        self.transitions = ast.literal_eval(assignments["TRANSITIONS"])
        acc = assignments["ACCEPTING"]
        assert isinstance(acc, ast.Call) and isinstance(acc.func, ast.Name) and acc.func.id == "frozenset" and len(acc.args) == 1 and not acc.keywords
        self.accepting = frozenset(ast.literal_eval(acc.args[0]))
        assert len(self.transitions) == 17 and self.accepting == {0, 1, 2, 4, 10, 14, 16}
        self.profiles = {}

    def read(self, state, word):
        for letter in word:
            assert letter in "EN"
            state = self.transitions[state][letter == "N"]
        return state

    def profile(self, p, minimum):
        p = tup(p)
        variables = [(i, a) for i, a in enumerate(p) if a.slope != 0]
        if not variables:
            assert all(a.offset >= 0 for a in p)
            word = "".join("E" * a.offset + "N" for a in p)
            s = self.read(0, word)
            return {"kind": "fixed named position", "word": word, "final_states": [s], "P": s in self.accepting}
        assert len(variables) == 1 and variables[0][1].slope == 1, show(p)
        i, a = variables[0]
        before = "".join("E" * x.offset + "N" for x in p[:i])
        after = "N" + "".join("E" * x.offset + "N" for x in p[i + 1:])
        seed_exponent = a.at(minimum)
        assert seed_exponent >= 0
        q = self.read(0, before)
        r = self.read(q, "E" * seed_exponent)
        orbit = []
        current = r
        while current not in orbit:
            orbit.append(current)
            current = self.read(current, "EE")
        finals = sorted({self.read(s, after) for s in orbit})
        profile = {"kind": "finite EE orbit identity", "prefix": before, "suffix": after, "minimum": minimum, "exponent_offset": a.offset, "prefix_state": q, "seed_state": r, "EE_orbit": orbit, "repeat_state": current, "final_states": finals, "P": all(s in self.accepting for s in finals)}
        assert all(s in self.accepting for s in finals) or all(s not in self.accepting for s in finals), ("nonuniform P/N domain", show(p), profile)
        self.profiles[(p, minimum)] = profile
        return profile


def oae_fixed(prefix):
    """Direct finite row/column parity check of an explicitly fixed prefix."""
    prefix = tup(prefix) if prefix else ()
    assert all(a.slope == 0 for a in prefix)
    if not prefix:
        return True
    sums, total = [], 0
    for a in prefix:
        assert a.offset >= 0
        total += a.offset
        sums.append(total)
    rows = list(reversed(sums))
    return all(rows[i] % 2 == 0 for i in range(0, len(rows), 2)) and all(sum(r >= j for r in rows) % 2 == 0 for j in range(1, total + 1, 2))


def protected_odd(p, minimum):
    """Exact hypotheses of Old Corollary 1.1, not a heuristic SG test."""
    p = tup(p)
    assert p[0].at(minimum) >= 3 and p[0].slope >= 0
    assert len(p) >= 3 and p[-2:] == (ZERO, ZERO)
    assert (sum(a.at(minimum) for a in p) + len(p)) % 2 == 1
    return {"source": "Old Corollary 1.1", "initial_E_lower_bound": p[0].at(minimum), "terminal_zero_count_at_least": 2, "word_length_parity": "odd"}


def oae_Y(p, minimum, split):
    """Verify one explicit application of Old Theorem 3."""
    p = tup(p)
    prefix, suffix = p[:split], p[split:]
    assert oae_fixed(prefix), show(prefix)
    assert len(suffix) >= 3 and suffix[-1] == ZERO
    n = len(suffix) - 2
    assert n >= 1 and n % 2 == 1 and all(a == A(0, 1) for a in suffix[1:-1])
    spike = suffix[0]
    assert spike.slope >= 0 and spike.at(minimum) >= 3 and spike.at(minimum) % 2 == 1
    return {"source": "Old Theorem 3", "OAE_prefix": show(prefix), "odd_spike_lower_bound": spike.at(minimum), "odd_n": n}


def match_contract(target, target_minimum, shape, source_minimum):
    """Solve a named source's parameter substitution and check its exact domain."""
    target, shape = tup(target), tup(shape)
    assert len(target) == len(shape), (show(target), show(shape))
    shift = None
    for a, b in zip(target, shape):
        assert a.slope == b.slope
        if b.slope == 0:
            assert a.offset == b.offset
        else:
            assert b.slope == 1
            k = a.offset - b.offset
            assert shift is None or shift == k
            shift = k
    if shift is None:
        assert target == shape
        return {"parameter": "fixed"}
    assert target_minimum + shift >= source_minimum
    assert (target_minimum + shift - source_minimum) % 2 == 0
    return {"parameter": "d" + (f"+{shift}" if shift > 0 else str(shift) if shift < 0 else ""), "minimum_argument": target_minimum + shift, "source_minimum": source_minimum}
