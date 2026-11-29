#!/usr/bin/env python3
"""Fresh one-step verifier for the locked Q left-reply/base manuscripts.

No game-tree/SG evaluator, parameter sweep, or imported test is executed.
Existing nimber theorems are explicit input contracts; the DFA is read as
literal data from one hash-locked git blob.  Affine identities and collision
equations are exact over the entire stated integer arithmetic progression.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

BASE = "a38867595284c3eb0d2bc1a6f8de761e0f88ddef"
NEW = {
    "first": ("q_first_zero_final.md", "research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md",
              "329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a"),
    "second": ("q_second_zero_final.md", "research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md",
               "ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd"),
    "last": ("q_last_merge_base_final.md", "research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md",
             "4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1"),
}
OLD = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md": "63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
    "research/CRIM4_Q_FIRST_LEFT_MERGE.md": "8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617",
    "research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md": "2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f",
    "research/CRIM4_Q_LEFT_ZERO_C_REPLY.md": "0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


@dataclass(frozen=True, order=True)
class Aff:
    a: int = 0
    b: int = 0

    def __add__(self, other):
        other = aff(other)
        return Aff(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        other = aff(other)
        return Aff(self.a - other.a, self.b - other.b)

    def at(self, value):
        return self.a * value + self.b

    def substitute(self, value):
        return Aff(self.a * value.a, self.a * value.b + self.b)

    def text(self, variable="d"):
        if not self.a:
            return str(self.b)
        s = variable if self.a == 1 else f"{self.a}*{variable}"
        return s if self.b == 0 else f"{s}{self.b:+d}"


def aff(x):
    return x if isinstance(x, Aff) else Aff(0, x)


def pos(*xs):
    return tuple(map(aff, xs))


def show(p, variable="d"):
    return "(" + ",".join(x.text(variable) for x in p) + ")"


@dataclass(frozen=True)
class Domain:
    minimum: int
    parity: int
    name: str = "d"

    def __post_init__(self):
        assert self.minimum % 2 == self.parity

    def text(self):
        return f"{self.name}>={self.minimum}, {self.name}%2={self.parity}"

    def minimum_of(self, expression):
        assert expression.a >= 0, "Negative affine slope needs a different domain proof"
        return expression.at(self.minimum)

    def contains(self, value):
        return value.denominator == 1 and value >= self.minimum and int(value) % 2 == self.parity


d = Aff(1, 0)
ODD3, ODD5, EVEN4 = Domain(3, 1), Domain(5, 1), Domain(4, 0, "c")
OBS = {"method": "exact affine one-step/collision and DFA seed-plus-EE-loop verification",
       "base_commit": BASE, "input_hashes": {}, "option_sets": [], "one_step_replies": [],
       "dfa_identities": [], "imported_domain_contracts": [], "mex_certificates": [],
       "lower_bound_certificates": [], "boundary_gates": []}


def valid(p, domain):
    assert p and domain.minimum_of(p[0]) > 0
    assert all(domain.minimum_of(x) >= 0 for x in p)


def normalize(p):
    p = tuple(p)
    while p and p[0] == aff(0):
        p = p[1:]
    return p


def moves(p, domain):
    """Exactly one application of the composition move definition."""
    valid(p, domain)
    output = []
    for i, value in enumerate(p):
        minimum = domain.minimum_of(value)
        if minimum >= 1:
            q = list(p)
            q[i] = value - 1
            q = normalize(q) if i == 0 else tuple(q)
            output.append((f"decrement[{i+1}]", q))
        else:
            assert value == aff(0), "Unsplit parameter-dependent zero boundary"
    for i in range(len(p) - 1):
        output.append((f"merge[{i+1},{i+2}]", p[:i] + (p[i] + p[i+1],) + p[i+2:]))
    output.append(("delete_last", p[:-1]))
    return output


def collision(p, q, domain):
    """Solve the entire simultaneous affine equality, not a parameter sample."""
    if len(p) != len(q):
        return {"equation_result": "different tuple lengths", "in_domain": False}
    candidate = None
    for x, y in zip(p, q):
        z = x - y
        if z.a == 0:
            if z.b != 0:
                return {"equation_result": "inconsistent constant coordinate", "in_domain": False}
        else:
            solution = Fraction(-z.b, z.a)
            if candidate is not None and candidate != solution:
                return {"equation_result": "inconsistent coordinate roots", "in_domain": False}
            candidate = solution
    if candidate is None:
        return {"equation_result": "identity", "in_domain": True}
    return {"equation_result": "unique rational root", "root": str(candidate),
            "in_domain": domain.contains(candidate)}


def complete(name, p, rows, domain):
    generated = moves(p, domain)
    actual = {q for _, q in generated}
    expected = set(rows)
    assert len(expected) == len(rows), name + ": repeated listed affine identity"
    assert actual == expected, name + ": incomplete or extra listed children"
    counts = {}
    roots = []
    for i, j in itertools.combinations(range(len(rows)), 2):
        result = collision(rows[i], rows[j], domain)
        assert not result["in_domain"], (name, i, j, result)
        key = result["equation_result"]
        counts[key] = counts.get(key, 0) + 1
        if "root" in result:
            roots.append({"rows": [i+1, j+1], **result})
    mapping = [{"row": i+1, "child": show(q),
                "move_types": [m for m, target in generated if target == q]}
               for i, q in enumerate(rows)]
    OBS["option_sets"].append({"family": name, "parent": show(p), "domain": domain.text(),
                               "formal_move_count": len(generated), "distinct_child_count": len(actual),
                               "pairwise_equations_solved": len(rows)*(len(rows)-1)//2,
                               "collision_result_counts": counts, "out_of_domain_roots": roots,
                               "mapping": mapping})


def legal(label, parent, target, domain):
    matching = [m for m, q in moves(parent, domain) if q == target]
    assert matching, label + ": not a one-step legal target"
    OBS["one_step_replies"].append({"claim": label, "parent": show(parent, domain.name),
                                    "target": show(target, domain.name), "domain": domain.text(),
                                    "matching_moves": matching})


@dataclass(frozen=True)
class Fact:
    p: tuple
    domain: Domain
    exact: int | None = None
    lower: int | None = None
    excluded: int | None = None
    source: str = ""

    def excludes_two(self):
        return ((self.exact is not None and self.exact != 2)
                or (self.lower is not None and self.lower >= 3) or self.excluded == 2)


def imported(label, p, domain, *, exact=None, excluded=None, parameter=None, minimum=None, parity=None):
    detail = {"source_contract": label, "position": show(p), "source_is_assumed_theorem": True,
              "use_domain": domain.text(), "exact": exact, "excluded": excluded}
    if parameter is not None:
        actual_min = domain.minimum_of(parameter)
        actual_parity = parameter.at(domain.parity) % 2
        assert actual_min >= minimum and actual_parity == parity
        detail.update(parameter=parameter.text(), observed_parameter_minimum=actual_min,
                      required_minimum=minimum, observed_parameter_parity=actual_parity,
                      required_parity=parity)
    OBS["imported_domain_contracts"].append(detail)
    return Fact(p, domain, exact=exact, excluded=excluded, source=label)


def specialize(fact, domain, substitution=d):
    assert domain.minimum_of(substitution) >= fact.domain.minimum
    assert substitution.at(domain.parity) % 2 == fact.domain.parity
    return Fact(tuple(x.substitute(substitution) for x in fact.p), domain,
                exact=fact.exact, lower=fact.lower, excluded=fact.excluded, source=fact.source)


def reply(label, parent, target_fact, domain):
    assert target_fact.exact == 2
    target_fact = specialize(target_fact, domain)
    legal(label, parent, target_fact.p, domain)
    return Fact(parent, domain, excluded=2, source="one-step reply to " + target_fact.source)


def settle(name, p, rows, evidence, domain):
    complete(name, p, rows, domain)
    assert [f.p for f in evidence] == rows
    assert all(f.excludes_two() for f in evidence)
    zero = [i+1 for i, f in enumerate(evidence) if f.exact == 0]
    one = [i+1 for i, f in enumerate(evidence) if f.exact == 1]
    assert zero and one
    OBS["mex_certificates"].append({"family": name, "zero_rows": zero, "one_rows": one,
                                    "no_two_rows": list(range(1, len(rows)+1)),
                                    "child_evidence": [{"row": i+1, "exact": f.exact,
                                                        "lower": f.lower, "excluded": f.excluded,
                                                        "source": f.source} for i, f in enumerate(evidence)],
                                    "deduced_mex": 2})
    return Fact(p, domain, exact=2, source=name + " complete symbolic mex")


def word(p):
    assert all(x.a == 0 and x.b >= 0 for x in p)
    return "".join("E" * x.b + "N" for x in p)


def run(state, letters):
    states = [state]
    for letter in letters:
        state = TRANSITIONS[state][0 if letter == "E" else 1]
        states.append(state)
    return state, states


def dfa_zero(label, p, domain, expected_prefix, seed, expected_run, expected_final):
    indices = [i for i, x in enumerate(p) if x.a]
    assert len(indices) == 1
    i = indices[0]
    power = p[i]
    prefix = word(p[:i])
    suffix = "N" + word(p[i+1:])
    minimum = domain.minimum_of(power)
    assert minimum >= seed and (minimum-seed) % 2 == 0 and power.a >= 0
    prefix_state, prefix_chain = run(0, prefix)
    run_state, seed_chain = run(prefix_state, "E"*seed)
    loop_state, loop_chain = run(run_state, "EE")
    final_state, suffix_chain = run(run_state, suffix)
    assert prefix_state == expected_prefix and run_state == expected_run
    assert loop_state == run_state and final_state == expected_final and final_state in ACCEPTING
    OBS["dfa_identities"].append({"claim": label, "position": show(p), "domain": domain.text(),
                                 "prefix_word": prefix, "prefix_chain": prefix_chain,
                                 "run_power": power.text(), "minimum_run_length": minimum,
                                 "seed_length": seed, "seed_chain": seed_chain,
                                 "EE_loop_chain": loop_chain, "suffix_word": suffix,
                                 "suffix_chain": suffix_chain, "observed_accepting_state": final_state,
                                 "uniform_reason": "run length = seed + 2*k with integer k>=0; EE fixes seed state"})
    return Fact(p, domain, exact=0, source="DFA seed/EE identity: " + label)


def hash_bytes(blob, expected, source):
    actual = hashlib.sha256(blob).hexdigest()
    assert actual == expected, f"Hash mismatch: {source}: {actual} != {expected}"
    OBS["input_hashes"][source] = {"expected": expected, "observed": actual, "match": True}
    return blob.decode("utf-8")


def load_inputs(repo, draft_dir):
    documents = {}
    for role, (scratch_name, repo_name, expected) in NEW.items():
        candidates = ([draft_dir/scratch_name] if draft_dir else [])
        candidates += [Path(__file__).parent/scratch_name, repo.parent/scratch_name,
                       repo.parent/"scratch"/scratch_name, repo/repo_name]
        chosen = next((p for p in candidates if p.is_file()), None)
        assert chosen is not None, "Missing manuscript: " + role
        documents[role] = hash_bytes(chosen.read_bytes(), expected, str(chosen.resolve()))
    old = {}
    for name, expected in OLD.items():
        blob = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{name}"])
        old[name] = hash_bytes(blob, expected, BASE + ":" + name)
    backup = repo.parent / "q_second_zero_final_before_heading.md"
    if backup.exists():
        prior = hash_bytes(backup.read_bytes(),
                           "180d53c76dbe4b50070108dd266fac11857b59de7aa05b5546bc2fc94fbafbb3", str(backup))
        before, after = "## 2. A short three-zero helper", "## 2. A short two-zero helper"
        assert prior.count(before) == 1
        assert prior.replace(before, after, 1) == documents["second"]
        OBS["heading_only_revision"] = {"verified": True, "old_heading": before, "new_heading": after,
                                         "all_other_bytes_identical": True}
    table_source = old["research/crim4_family_automaton_check.py"]
    assignments = {n.targets[0].id: n.value for n in ast.parse(table_source).body
                   if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
    global TRANSITIONS, ACCEPTING
    TRANSITIONS = ast.literal_eval(assignments["TRANSITIONS"])
    accept_node = assignments["ACCEPTING"]
    assert isinstance(accept_node, ast.Call) and isinstance(accept_node.func, ast.Name)
    assert accept_node.func.id == "frozenset"
    ACCEPTING = frozenset(ast.literal_eval(accept_node.args[0]))
    assert len(TRANSITIONS) == 17 and ACCEPTING == {0, 1, 2, 4, 10, 14, 16}
    OBS["dfa_source"] = {"method": "AST literal extraction only; source module never imported/executed",
                         "transition_table": TRANSITIONS, "accepting": sorted(ACCEPTING)}


def main_checks():
    controls = [(pos(1,d), pos(1,3), True), (pos(1,d), pos(1,4), False),
                (pos(d,d), pos(3,5), False), (pos(1,d), pos(1,d), True)]
    OBS["collision_solver_controls"] = []
    for p, q, expected in controls:
        result = collision(p, q, ODD3)
        assert result["in_domain"] == expected
        OBS["collision_solver_controls"].append({"left":show(p), "right":show(q),
                                                  "domain":ODD3.text(), "observed":result})
    # Contracts were independently checked against the locked old text, by full tuple and domain.
    Vodd = imported("Support 2.2: (1,0,0,c,1)=1 for positive odd c", pos(1,0,0,d,1), ODD3,
                    exact=1, parameter=d, minimum=1, parity=1)
    Veven = imported("Support 2.2: (1,0,0,c,1)=2 for positive even c", pos(1,0,0,d-1,1), ODD3,
                     exact=2, parameter=d-1, minimum=2, parity=0)
    Modd = imported("Four I.6: (2,0,0,c)=3 for positive odd c", pos(2,0,0,d), ODD3,
                    exact=3, parameter=d, minimum=1, parity=1)
    Meven = imported("Four I.6: (2,0,0,c)=0 for positive even c", pos(2,0,0,d+1), ODD3,
                     exact=0, parameter=d+1, minimum=2, parity=0)
    Drows = [pos(1,0,0,d,1), pos(2,0,0,d-1,1), pos(2,0,0,d,0),
             pos(2,0,d,1), pos(2,0,0,d+1), pos(2,0,0,d)]
    Devidence = [Vodd, reply("D central child", Drows[1], Veven, ODD3),
                 dfa_zero("D protected child", Drows[2], ODD3, 5, 1, 8, 2),
                 dfa_zero("D zero-block merge child", Drows[3], ODD3, 2, 1, 4, 2), Meven, Modd]
    D = settle("D", pos(2,0,0,d,1), Drows, Devidence, ODD3)
    length = sum(Drows[2], aff(0)) + len(Drows[2])
    assert length == d+7 and length.at(ODD3.parity) % 2 == 0
    initial_ee = Drows[2][0].a == 0 and Drows[2][0].b >= 2
    final_nn = Drows[2][-1] == aff(0)
    assert initial_ee and final_nn
    OBS["protected_ends_crosscheck"] = {"child": show(Drows[2]), "length": length.text(),
                                        "even_on_domain": length.at(ODD3.parity) % 2 == 0,
                                        "initial_EE": initial_ee, "final_NN": final_nn}

    Uparent = pos(1,0,1,d,1)
    U0 = dfa_zero("U final decrement", pos(1,0,1,d,0), ODD3, 5, 1, 8, 2)
    U1 = imported("S2 2.1: (1,c,1)=1 for positive odd c", pos(1,d,1), ODD3,
                  exact=1, parameter=d, minimum=1, parity=1)
    U2 = imported("Four II.2: (1,0,1,c)=2 for positive odd c", pos(1,0,1,d), ODD3,
                  exact=2, parameter=d, minimum=1, parity=1)
    for f in [U0,U1,U2]:
        legal("U witness value " + str(f.exact), Uparent, f.p, ODD3)
    assert {U0.exact,U1.exact,U2.exact} == {0,1,2}
    U = Fact(Uparent, ODD3, lower=3, source="U three legal witnesses 0,1,2")
    OBS["lower_bound_certificates"].append({"family":"U", "witness_values":[0,1,2], "deduced_lower_bound":3})

    Crect = imported("Four I.6: (1,1,0,0,d,0)=2 for odd d>=3", pos(1,1,0,0,d,0), ODD3,
                     exact=2, parameter=d, minimum=3, parity=1)
    Eodd = imported("Interface equation 1: E_d=1 for positive odd d", pos(1,1,1,d,1), ODD3,
                    exact=1, parameter=d, minimum=1, parity=1)
    EvenE = imported("Interface equation 1: E_c=2 for even c>=2", pos(1,1,1,d-1,1), ODD3,
                     exact=2, parameter=d-1, minimum=2, parity=0)
    Zeven = imported("Four II.2: (1,1,0,1,c)=1 for positive even c", pos(1,1,0,1,d+1), ODD3,
                     exact=1, parameter=d+1, minimum=2, parity=0)
    Bbase = imported("Four II.2 actual base: (1,1,0,1)=2", pos(1,1,0,1), ODD3, exact=2)
    Brows = [Uparent, pos(1,0,0,1,d,1), pos(1,1,0,0,d,1), pos(1,1,0,1,d-1,1),
             pos(1,1,0,1,d,0), pos(2,0,1,d,1), pos(1,1,1,d,1), pos(1,1,0,d+1,1),
             pos(1,1,0,1,d+1), pos(1,1,0,1,d)]
    Bevidence = [U, dfa_zero("KB decrement second 1", Brows[1], ODD3, 10, 3, 4, 2),
                 dfa_zero("KB decrement isolated 1", Brows[2], ODD3, 10, 3, 4, 2),
                 dfa_zero("KB decrement d", Brows[3], ODD3, 12, 2, 12, 14),
                 reply("KB final-decrement child", Brows[4], Crect, ODD3),
                 reply("KB first-merge child", Brows[5], D, ODD3), Eodd,
                 dfa_zero("KB merge isolated 1 with d", Brows[7], ODD3, 13, 2, 12, 14),
                 Zeven, reply("KB final-deletion child", Brows[9], Bbase, ODD3)]
    KB = settle("K_B", pos(1,1,0,1,d,1), Brows, Bevidence, ODD3)
    B = reply("B terminal deletion", pos(1,1,0,1,d,1,1), KB, ODD3)
    V = dfa_zero("B rejected penultimate-decrement candidate", pos(1,1,0,1,d,0,1), ODD3, 12, 1, 15, 14)
    legal("B penultimate decrement to P", B.p, V.p, ODD3)

    Aodd = imported("Interface 2 equation 6: (2,d,1)=2 for positive odd d", pos(2,d,1), ODD3,
                    exact=2, parameter=d, minimum=1, parity=1)
    Lbase = imported("S2 2.2 even row at c=2: (1,1,2)=2", pos(1,1,2), ODD3, exact=2)
    Lrows = [pos(1,2,d,1), pos(1,0,2,d,1), Eodd.p, pos(1,1,2,d-1,1),
             pos(1,1,2,d,0), pos(2,2,d,1), pos(1,3,d,1), pos(1,1,d+2,1),
             pos(1,1,2,d+1), pos(1,1,2,d)]
    Levidence = [reply("L leading-decrement child", Lrows[0], Aodd, ODD3),
                 dfa_zero("L decrement second 1", Lrows[1], ODD3, 2, 1, 4, 2), Eodd,
                 reply("L central-decrement child", Lrows[3], EvenE, ODD3),
                 dfa_zero("L decrement final 1", Lrows[4], ODD3, 5, 1, 8, 2),
                 dfa_zero("L merge first two 1s", Lrows[5], ODD3, 2, 1, 4, 2),
                 dfa_zero("L merge second 1 and 2", Lrows[6], ODD3, 14, 1, 16, 14),
                 dfa_zero("L merge 2 and d", Lrows[7], ODD3, 10, 3, 4, 2),
                 dfa_zero("L merge d and final 1", Lrows[8], ODD3, 5, 0, 5, 2),
                 reply("L final-deletion child", Lrows[9], Lbase, ODD3)]
    L = settle("L (K_M)", pos(1,1,2,d,1), Lrows, Levidence, ODD3)
    M = reply("M terminal deletion", pos(1,1,2,d,1,1), L, ODD3)

    # The first paper is a separate new input, not misrepresented as an old lemma.
    KA = imported("NEW first paper equation 1: K_A=2; separate independent verification", pos(1,0,1,1,d,1), ODD3,
                  exact=2, parameter=d, minimum=3, parity=1)
    A = reply("A terminal deletion", pos(1,0,1,1,d,1,1), KA, ODD3)
    reply("A alternative candidate has K_A option", pos(1,0,1,1,d,0,1), KA, ODD3)
    oldC = imported("Old C-reply equation 2: (1,1,1,0,d,1,1)!=2", pos(1,1,1,0,d,1,1), ODD5,
                    excluded=2, parameter=d, minimum=3, parity=1)
    center = imported("Closure 7.3: X_c(4,2)!=2, even c>=4", pos(1,1,1,1,d-1,1,1), ODD5,
                      excluded=2, parameter=d-1, minimum=4, parity=0)
    F = imported("Closure 7.1: (1^4,c,1^q,0,1)=2, even c>=4, q=0", pos(1,1,1,1,d-1,0,1), ODD5,
                 exact=2, parameter=d-1, minimum=4, parity=0)
    one = imported("Old Theorem 3: OAE S4 meld Y_d(1)=1, odd d>=3", pos(1,1,1,1,d,1,0), ODD5,
                   exact=1, parameter=d, minimum=3, parity=1)
    assert word(pos(1,1,1,1)) == "ENEN"*2
    firstmerge = imported("First-merge equation 1: (2,1,1,d,1,1)=1, odd d>=3", pos(2,1,1,d,1,1), ODD5,
                          exact=1, parameter=d, minimum=3, parity=1)
    terminal = imported("Terminal-two 7: (1,2,1,d,2)=2, odd d>=3", pos(1,2,1,d,2), ODD5,
                        exact=2, parameter=d, minimum=3, parity=1)
    leftinterface = imported("Interface equation 2: X_c(3,2)!=2, even c>=2", pos(1,1,1,d+1,1,1), ODD5,
                            excluded=2, parameter=d+1, minimum=2, parity=0)
    rightinterface = imported("Closure 7.3: X_c(4,1)!=2, even c>=4", pos(1,1,1,1,d+1,1), ODD5,
                             excluded=2, parameter=d+1, minimum=4, parity=0)
    Xrows = [pos(1,1,1,d,1,1), A.p, B.p, oldC.p, center.p, pos(1,1,1,1,d,0,1), one.p,
             firstmerge.p, pos(1,2,1,d,1,1), M.p, leftinterface.p, rightinterface.p,
             pos(1,1,1,1,d,2), pos(1,1,1,1,d,1)]
    Xevidence = [dfa_zero("X first decrement, odd-spike P", Xrows[0], ODD5, 3, 3, 11, 14),
                 specialize(A,ODD5), specialize(B,ODD5), oldC, center,
                 reply("X penultimate decrement child", Xrows[5], F, ODD5), one, firstmerge,
                 reply("X middle-left-merge child", Xrows[8], terminal, ODD5),
                 reply("X last-left-merge child", Xrows[9], L, ODD5), leftinterface, rightinterface,
                 reply("X final-right-merge child", Xrows[12], terminal, ODD5),
                 dfa_zero("X final deletion, odd-spike P", Xrows[13], ODD5, 10, 3, 4, 2)]
    X = settle("X_d(4,2)", pos(1,1,1,1,d,1,1), Xrows, Xevidence, ODD5)
    corollary_target = specialize(X, EVEN4, d+1)
    corollary_parent = pos(1,1,1,1,1,d,1,1)
    legal("X_c(5,2) corollary", corollary_parent, corollary_target.p, EVEN4)
    OBS["response_corollary"] = {"parent": show(corollary_parent,"c"), "domain": EVEN4.text(),
                                  "target": show(corollary_target.p,"c"), "target_exact_value":2,
                                  "target_parameter_minimum":5, "deduced_parent_excludes":2,
                                  "Q(5,2)": "c=4 is included; no exact positive parent value inferred"}

    for endpoint in (3,5):
        gates = {"d-1>=2 (Support/Interface)": endpoint-1>=2,
                 "d+1 positive even": endpoint+1>=2 and (endpoint+1)%2==0,
                 "d>=3 (new D/K_B/L)": endpoint>=3,
                 "d-1>=4 (quoted Closure 7.1/7.3 use)": endpoint-1>=4}
        OBS["boundary_gates"].append({"d": endpoint, "gates": gates,
                                      "note": "arithmetic endpoint/domain check only; no SG evaluation"})
    assert OBS["boundary_gates"][0]["gates"]["d-1>=4 (quoted Closure 7.1/7.3 use)"] is False
    assert all(OBS["boundary_gates"][1]["gates"].values())
    OBS["d3_scope"] = "D,K_B,L proved at d=3. X proof as written uses the c>=4 Closure contracts, so no d=3 extension is certified. Closure's separate c=2 fixed base is not silently generalized."

    dependencies = {"old_inputs": [], "first_K_A_import": ["old_inputs"], "D": ["old_inputs"],
                    "U": ["old_inputs"], "K_B": ["old_inputs","D","U"], "L": ["old_inputs"],
                    "A_exclusion": ["first_K_A_import"], "B_exclusion": ["K_B"],
                    "M_exclusion": ["L"], "X_d(4,2)": ["old_inputs","A_exclusion","B_exclusion","M_exclusion"],
                    "X_c(5,2)_exclusion": ["X_d(4,2)"]}
    pending = {k:set(v) for k,v in dependencies.items()}
    order = []
    while pending:
        ready = sorted(k for k,v in pending.items() if v <= set(order))
        assert ready, "Dependency cycle"
        order.extend(ready)
        for k in ready:
            del pending[k]
    assert dependencies["L"] == ["old_inputs"]
    OBS["dependency_check"] = {"edges":dependencies, "observed_topological_order":order,
                                "L_independent_of_both_new_zero_notes_and_X":True,
                                "old_sources_are_frozen_leaves_not_current_worktree_files":True}
    OBS["limitations"] = ["Old positive-value proofs and the adopted DFA theorem are inputs, not re-proved here.",
                          "The first new K_A theorem is a separately reviewed input; its whole mex is not redundantly certified here.",
                          "The new D/K_B/L and combined X mexes are checked from complete symbolic move lists and explicit evidence contracts.",
                          "No exact values are inferred for A,B,M,Q or rejecting DFA states.",
                          "No recursive SG computation, parameter sweep, old certificate execution, or formal proof assistant certification."]


def main():
    parser = argparse.ArgumentParser()
    repo_candidates = [Path(__file__).parent/"open-math-research", Path.cwd(), Path(__file__).parent.parent]
    default_repo = next((p for p in repo_candidates if (p/".git").exists()), repo_candidates[0])
    parser.add_argument("--repo", type=Path, default=default_repo)
    parser.add_argument("--draft-dir", type=Path)
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("q_four_left_base_observations.json"))
    args = parser.parse_args()
    load_inputs(args.repo.resolve(), args.draft_dir.resolve() if args.draft_dir else None)
    main_checks()
    OBS["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    OBS["summary"] = {"complete_mex_families": len(OBS["mex_certificates"]),
                      "affine_pair_equations": sum(x["pairwise_equations_solved"] for x in OBS["option_sets"]),
                      "dfa_seed_loop_certificates": len(OBS["dfa_identities"]),
                      "explicit_one_step_checks": len(OBS["one_step_replies"]),
                      "imported_contract_checks": len(OBS["imported_domain_contracts"]),
                      "affine_input_domain_substitutions": sum("parameter" in x for x in OBS["imported_domain_contracts"]),
                      "all_runtime_assertions_passed": True}
    args.out.write_text(json.dumps(OBS, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output":str(args.out.resolve()), "summary":OBS["summary"],
                      "output_sha256":hashlib.sha256(args.out.read_bytes()).hexdigest()}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
