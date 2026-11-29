#!/usr/bin/env python3
"""Independent, one-step symbolic verification of the frozen C_d note.

This script does NOT evaluate Sprague--Grundy values, recurse through a game
tree, import or execute an existing checker, or scan parameter values.  All
compositions are polynomials in a single formal d, restricted to odd d >= 3.
The finite DFA checks prove an E^2 identity, so they apply to an unbounded
parameter domain.  Imported positive SG claims remain named theorem inputs.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import subprocess
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path


BASE_COMMIT = "515f55df522f636b5b9543ab1c022d0f5902e399"
DRAFT_SHA256 = "0ba69ccd1952ed958d328f470f10e089278ca2a5ab73fd6d6d0d8f36c0313921"
PROOF_SHA256 = "0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055"
PUBLISHED_PROOF_PATH = "research/CRIM4_Q_LEFT_ZERO_C_REPLY.md"
INPUT_HASHES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "research/CRIM4_Q_FIRST_LEFT_MERGE.md": "8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617",
    "research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md": "1bbc1afc79d0ce1acc5e6e6691e2c081e5d17b44677a9890f1676b67018f14d6",
    "audit/crim4_q_boundary_replies_symbolic_check.py": "e324d768b79d5f6503e26b931bd53a36f5e66f1d383f2257d84ff92e78a09803",
}

# The already-adopted DFA is copied as data, then independently compared to
# the pinned existing data with ast.literal_eval. No old script is imported.
DELTA = (
    (1, 0), (2, 3), (4, 5), (6, 7), (2, 8), (8, 2),
    (9, 10), (8, 3), (5, 5), (11, 12), (1, 13), (9, 14),
    (15, 9), (15, 10), (16, 12), (12, 12), (14, 9),
)
ACCEPTING = {0, 1, 2, 4, 10, 14, 16}


@dataclass(frozen=True, order=True)
class Linear:
    """Exact a*d+b; no concrete parameter is substituted by move generation."""

    a: int = 0
    b: int = 0

    def __add__(self, other):
        other = lin(other)
        return Linear(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        other = lin(other)
        return Linear(self.a - other.a, self.b - other.b)

    def minimum(self):
        assert self.a >= 0, "A negative slope needs a separate domain proof"
        return 3 * self.a + self.b

    def __str__(self):
        if self.a == 0:
            return str(self.b)
        stem = "d" if self.a == 1 else f"{self.a}d"
        return stem + (f"{self.b:+d}" if self.b else "")


def lin(x):
    return x if isinstance(x, Linear) else Linear(0, x)


d = Linear(1, 0)


def p(*xs):
    return tuple(map(lin, xs))


def show(pos):
    return "(" + ",".join(map(str, pos)) + ")"


def trim(pos):
    first = 0
    while first < len(pos) and pos[first] == lin(0):
        first += 1
    return pos[first:]


def one_step(pos):
    """Generate exactly the three game-rule move classes, once, with labels."""
    assert pos and pos[0].minimum() > 0
    out = []
    for i, value in enumerate(pos):
        if value == lin(0):
            continue
        assert value.minimum() > 0, "Positivity is not uniform on the domain"
        out.append((f"decrement[{i + 1}]", trim(pos[:i] + (value - 1,) + pos[i + 1:])))
    for i in range(len(pos) - 1):
        out.append((f"merge[{i + 1},{i + 2}]", pos[:i] + (pos[i] + pos[i + 1],) + pos[i + 2:]))
    out.append((f"delete_final[{len(pos)}]", pos[:-1]))
    return out


def collision(pos, other):
    """Solve all affine equality constraints, rather than sampling d values."""
    if len(pos) != len(other):
        return {"collision": False, "reason": "different lengths"}
    root = None
    for i, (x, y) in enumerate(zip(pos, other)):
        a, b = x.a - y.a, x.b - y.b
        if a == 0:
            if b != 0:
                return {"collision": False, "reason": f"coordinate {i + 1} differs by nonzero constant {b}"}
        else:
            this_root = Fraction(-b, a)
            if root is not None and root != this_root:
                return {"collision": False, "reason": "inconsistent affine equality roots"}
            root = this_root
    if root is None:
        return {"collision": True, "reason": "identical affine compositions"}
    admissible = root.denominator == 1 and root >= 3 and root.numerator % 2 == 1
    return {"collision": admissible, "only_possible_root": str(root), "domain": "odd integer d >= 3"}


T = p(1, 0, 1, 0, d, 0)
H = p(1, 1, 1, 0, d, 0, 0)
C = p(1, 1, 1, 0, d, 0, 1)
Z = p(1, 1, 1, 0, d, 1, 1)

TABLES = {
    "T": (T, [
        p(1, 0, d, 0), p(1, 0, 0, 0, d, 0), p(1, 0, 1, 0, d - 1, 0),
        p(1, 1, 0, d, 0), p(1, 0, 1, d, 0), p(1, 0, 1, 0, d),
    ]),
    "H": (H, [
        p(1, 1, 0, d, 0, 0), p(1, 0, 1, 0, d, 0, 0), p(1, 1, 0, 0, d, 0, 0),
        p(1, 1, 1, 0, d - 1, 0, 0), p(2, 1, 0, d, 0, 0), p(1, 2, 0, d, 0, 0),
        p(1, 1, 1, d, 0, 0), p(1, 1, 1, 0, d, 0),
    ]),
    "C": (C, [
        p(1, 1, 0, d, 0, 1), p(1, 0, 1, 0, d, 0, 1), p(1, 1, 0, 0, d, 0, 1),
        p(1, 1, 1, 0, d - 1, 0, 1), H, p(2, 1, 0, d, 0, 1),
        p(1, 2, 0, d, 0, 1), p(1, 1, 1, d, 0, 1), p(1, 1, 1, 0, d, 1),
        p(1, 1, 1, 0, d, 0),
    ]),
}

REPLIES = [
    ("T.6", TABLES["T"][1][5], p(1, 1, 0, d), 2, "Four I.6 / III.2"),
    ("H.1", TABLES["H"][1][0], p(1, 1, 0, d, 0), 1, "Four III.2 (2.4)"),
    ("H.6", TABLES["H"][1][5], p(3, 0, d, 0, 0), 1, "Old Corollary 1.1"),
    ("H.7", TABLES["H"][1][6], p(2, 1, d, 0, 0), 1, "First 3.1, auxiliary L_d"),
    ("C.2", TABLES["C"][1][1], T, 2, "Current Section 2"),
    ("C.3", TABLES["C"][1][2], p(1, 1, 0, 0, d, 0), 2, "Four I.6"),
    ("C.4", TABLES["C"][1][3], p(1, 1, 0, 0, d - 1, 0, 1), 2, "Four I.7 for d>=5; Closure 3.6 for d=3"),
    ("C.6", TABLES["C"][1][5], p(3, 0, d, 0, 1), 2, "Four I.4.3"),
    ("C.7", TABLES["C"][1][6], p(3, 0, d, 0, 1), 2, "Four I.4.3"),
    ("C.8", TABLES["C"][1][7], p(1, 1, d + 1, 0, 1), 2, "S2 Section 3, c=d+1>=4 even"),
    ("Z to C", Z, C, 2, "Current Section 4"),
]


def fixed_word(pos):
    assert all(x.a == 0 and x.b >= 0 for x in pos)
    return "".join("E" * x.b + "N" for x in pos)


def path(state, word):
    states = [state]
    for letter in word:
        assert letter in "EN"
        state = DELTA[state][letter == "N"]
        states.append(state)
    return states


def run(state, word):
    return path(state, word)[-1]


P_ROWS = [
    ("T.1", TABLES["T"][1][0], 2), ("T.2", TABLES["T"][1][1], 2),
    ("T.3", TABLES["T"][1][2], 2), ("T.5", TABLES["T"][1][4], 2),
    ("H.2", TABLES["H"][1][1], 2), ("H.3", TABLES["H"][1][2], 2),
    ("H.4", TABLES["H"][1][3], 2), ("H.5", TABLES["H"][1][4], 2),
    ("H.8 / C.10", TABLES["H"][1][7], 2), ("C.1", TABLES["C"][1][0], 14),
]


def symbolic_p_row(label, pos, expected):
    indices = [i for i, x in enumerate(pos) if x.a]
    assert len(indices) == 1
    i = indices[0]
    power = pos[i]
    assert power.a == 1 and power.minimum() > 0
    prefix, suffix = fixed_word(pos[:i]), "N" + fixed_word(pos[i + 1:])
    start = run(0, prefix)
    # d=3+2k, k>=0, so E^(d+b)=E^(3+b) (EE)^k. A fixed EE
    # endpoint proves the complete unbounded family, not several test values.
    initial_exponent = power.minimum()
    middle = run(start, "E" * initial_exponent)
    cycle = path(middle, "EE")
    assert cycle[-1] == middle
    final = run(middle, suffix)
    assert final == expected and final in ACCEPTING
    return {
        "label": label, "composition": show(pos), "prefix": prefix,
        "prefix_state": start, "formal_exponent": str(power),
        "identity": f"E^({power}) = E^{initial_exponent} (EE)^k, d=3+2k, k>=0",
        "base_run_path": path(start, "E" * initial_exponent),
        "EE_cycle": cycle, "suffix": suffix, "suffix_path": path(middle, suffix),
        "accepting_final_state": final,
    }


def verify(repo, artifact):
    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
    assert digest == PROOF_SHA256, ("proof hash mismatch", digest, PROOF_SHA256)
    # Read the exact established checkpoint, not later status updates in the
    # worktree. Every original input hash is still enforced unchanged.
    hashes, input_bytes = {}, {}
    for name, expected in INPUT_HASHES.items():
        data = subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{BASE_COMMIT}:{name}"]
        )
        digest_input = hashlib.sha256(data).hexdigest()
        assert digest_input == expected, (name, digest_input, expected)
        hashes[name] = digest_input
        input_bytes[name] = data

    source = ast.parse(input_bytes["audit/crim4_q_boundary_replies_symbolic_check.py"])
    old_constants = {}
    for node in source.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"DELTA", "ACCEPTING"}:
                    old_constants[target.id] = ast.literal_eval(node.value)
    assert DELTA == old_constants["DELTA"] and ACCEPTING == old_constants["ACCEPTING"]

    result = {
        "scope": "One-step affine identities and DFA E^2 cycles only; no SG evaluator, recursive game traversal, parameter sweep, or execution/import of old tests.",
        "base_commit": BASE_COMMIT,
        "original_draft_sha256": DRAFT_SHA256,
        "proof_artifact": str(artifact.resolve()), "proof_sha256": digest,
        "pinned_input_hashes": hashes,
        "input_source": "git objects at BASE_COMMIT; original hashes enforced",
        "positive_SG_values": "Named established inputs reviewed in the accompanying report; this script never computes SG values.",
    }

    option_observations = []
    for name, (parent, declared) in TABLES.items():
        moves = one_step(parent)
        by_child = defaultdict(list)
        for move, child in moves:
            by_child[child].append(move)
        assert set(by_child) == set(declared) and len(declared) == len(set(declared))
        collision_records = []
        for (i, left), (j, right) in combinations(enumerate(declared, 1), 2):
            evidence = collision(left, right)
            assert not evidence["collision"], (name, i, j, evidence)
            collision_records.append({"rows": [i, j], **evidence})
        option_observations.append({
            "family": name, "parent": show(parent), "raw_move_count": len(moves),
            "distinct_option_count": len(by_child), "covers_entire_domain": "all odd d>=3, including d=3",
            "rows": [{"row": i, "child": show(child), "all_generating_moves": by_child[child]}
                     for i, child in enumerate(declared, 1)],
            "pairwise_affine_noncollision_certificates": collision_records,
        })
    result["complete_option_sets"] = option_observations

    result["one_step_replies"] = []
    for label, source_pos, target_pos, value, theorem in REPLIES:
        witnesses = [move for move, child in one_step(source_pos) if child == target_pos]
        assert witnesses, (label, show(source_pos), show(target_pos))
        result["one_step_replies"].append({
            "label": label, "source": show(source_pos), "target": show(target_pos),
            "legal_moves": witnesses, "target_SG_input": value, "source_of_value": theorem,
        })

    prefix_claims = [(p(1, 0), 7), (p(1, 0, 0, 0), 7), (p(1, 0, 1), 5),
                     (p(1, 0, 1, 0), 2), (p(1, 1, 0), 13), (p(1, 1, 0, 0), 10),
                     (p(1, 1, 1, 0), 7), (p(2, 1, 0), 2)]
    result["fixed_prefix_states"] = []
    for prefix, expected in prefix_claims:
        word = fixed_word(prefix)
        observed = run(0, word)
        assert observed == expected
        result["fixed_prefix_states"].append({"prefix": show(prefix), "word": word, "path": path(0, word), "state": observed})

    # These are the seven stated run identities, with a finite anchor and a
    # proved EE cycle. Domain c=2+2k covers every positive even c.
    run_claims = [(7, 1, 8, "d odd>=3"), (5, 1, 8, "d odd>=3"),
                  (2, 1, 4, "d odd>=3"), (10, 3, 4, "d odd>=3"),
                  (13, 1, 15, "d odd>=3"), (2, 2, 2, "c positive even"),
                  (7, 2, 5, "c positive even")]
    result["unbounded_run_identities"] = []
    for start, anchor, expected, domain in run_claims:
        base_path, cycle_path = path(start, "E" * anchor), path(expected, "EE")
        assert base_path[-1] == expected and cycle_path[-1] == expected
        result["unbounded_run_identities"].append({"start": start, "anchor_exponent": anchor,
            "anchor_path": base_path, "EE_cycle": cycle_path, "run_output": expected, "domain": domain})
    result["fixed_suffix_identities"] = []
    for start, word, expected in [(8, "NN", 2), (2, "NN", 2), (4, "NNN", 2), (5, "NNN", 2), (15, "NNEN", 14)]:
        actual = path(start, word)
        assert actual[-1] == expected
        result["fixed_suffix_identities"].append({"start": start, "suffix": word, "path": actual, "final": expected})
    result["uniform_P_rows"] = [symbolic_p_row(*row) for row in P_ROWS]

    protected = p(3, 0, d, 0, 0)
    length = sum(protected, lin(0)) + len(protected)
    assert length == d + 8 and length.minimum() % 2 == 1
    assert protected[0].minimum() >= 3 and protected[-2:] == p(0, 0)
    result["protected_word_input"] = {"position": show(protected), "boundary_length": str(length),
        "length_parity": "odd for every odd d", "initial_run": "EEE", "terminal_run": "NNN",
        "applied_theorem": "Old Corollary 1.1", "SG_input": 1}

    assert (d + 1).minimum() == 4 and (d - 1).minimum() == 2
    result["input_domain_checks"] = [
        {"reply": "(1,1,d+1,0,1)", "parameter": "c=d+1", "parity": "even", "minimum": 4,
         "theorem_domain": "S2 Section 3: even c>=4, q=0", "d3_covered": True},
        {"reply": "(1,1,0,0,d-1,0,1)", "parameter": "c=d-1", "parity": "even",
         "partition": ["d=3 gives the literal Closure 3.6 base (1,1,0,0,2,0,1)",
                       "odd d>3 implies d>=5, so even c>=4 and Four I.7 applies"],
         "no_unproved_extension_to_c2": True},
        {"reply": "(3,0,d,0,1)", "theorem_domain": "Four I.4.3: odd d>=3; its auxiliary parameter d-1 is even>=2", "d3_covered": True},
        {"reply": "(1,1,0,d), (1,1,0,d,0), (1,1,0,0,d,0)", "theorem_domains": "Four I.6 and III.2 include odd d>=3", "d3_covered": True},
        {"reply": "(2,1,d,0,0)", "theorem_domain": "First 3.1 auxiliary L_d: odd d>=3", "d3_covered": True},
        {"child": "(1,1,1,0,d,1)", "theorem_domain": "Zero Section 4: odd d>=3", "bound": ">=3", "independent_of_Z_exclusion": True},
    ]

    # These are proof-obligation summaries, not calculated SG tables.
    # Every P certificate and reply edge is verified above; positive theorem
    # inputs are explicitly named. Unknown option values remain unknown.
    certificates = {
        "T": {"target": 2, "exact_rows": {1: 0, 2: 0, 3: 0, 4: 1, 5: 0}, "reply_rows": {6: 2}, "lower_rows": {}},
        "H": {"target": 1, "exact_rows": {2: 0, 3: 0, 4: 0, 5: 0, 8: 0}, "reply_rows": {1: 1, 6: 1, 7: 1}, "lower_rows": {}},
        "C": {"target": 2, "exact_rows": {1: 0, 5: 1, 10: 0}, "reply_rows": {2: 2, 3: 2, 4: 2, 6: 2, 7: 2, 8: 2}, "lower_rows": {9: 3}},
    }
    result["mex_obligations"] = []
    for name, data in certificates.items():
        target = data["target"]
        exact, replies, lower = data["exact_rows"], data["reply_rows"], data["lower_rows"]
        row_sets = [set(exact), set(replies), set(lower)]
        assert sum(map(len, row_sets)) == len(set().union(*row_sets))
        assert set().union(*row_sets) == set(range(1, len(TABLES[name][1]) + 1))
        assert all(value != target for value in exact.values())
        assert all(value == target for value in replies.values())
        assert all(value > target for value in lower.values())
        assert set(range(target)).issubset(set(exact.values()))
        result["mex_obligations"].append({"family": name, **data,
            "logic": "All options avoid target; every smaller nonnegative value has an explicit exact witness.",
            "coverage": "every distinct option, with no exact SG asserted for reply-excluded children"})

    result["verification_result"] = "All declared symbolic identities and coverage obligations matched. Positive SG imports and DFA correctness remain the stated established inputs, not results computed by this script."
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--proof", "--artifact", type=Path, dest="proof",
                        help="Defaults to the published proof path inside --repo")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    observed = verify(args.repo, args.proof or args.repo / PUBLISHED_PROOF_PATH)
    args.output.write_text(json.dumps(observed, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"proof_sha256": observed["proof_sha256"],
        "raw_moves": {x["family"]: x["raw_move_count"] for x in observed["complete_option_sets"]},
        "distinct_options": {x["family"]: x["distinct_option_count"] for x in observed["complete_option_sets"]},
        "symbolic_noncollision_pairs": sum(len(x["pairwise_affine_noncollision_certificates"]) for x in observed["complete_option_sets"]),
        "one_step_replies": len(observed["one_step_replies"]),
        "unbounded_DFA_run_identities": len(observed["unbounded_run_identities"]),
        "uniform_P_rows": len(observed["uniform_P_rows"]),
        "mex_obligations": [x["family"] for x in observed["mex_obligations"]],
        "output": str(args.output), "scope": observed["scope"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
