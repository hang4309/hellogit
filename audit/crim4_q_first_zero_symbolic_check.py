#!/usr/bin/env python3
"""Fresh single-step transcription check; no SG recursion or parameter sweep.

d = 3 + 2*t, t >= 0, throughout. Old inputs are read and hash-checked from
BASE_COMMIT git objects. The old checker is never imported or executed:
only its DELTA and ACCEPTING literal assignments are parsed with ast.
The positive-SG lemmas and the adopted P/N theorem remain proof inputs.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys

BASE_COMMIT = "a38867595284c3eb0d2bc1a6f8de761e0f88ddef"
PROOF_SHA256 = "329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a"
PROOF_WITHOUT_STATUS_SHA256 = "80db0ea362a3b231ca93e3052a3760e6390c7bf3356acce3c24b7b76ae437659"
INPUT_HASHES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "research/crim4_q_child_automaton_check.py": "e47d9dd2e1ea8b844c1c2bebb1f2f7e8cd7ff1b77d70fced4a0b3f2f37829431",
    "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "f372313ae5f9dacf1de56876a5b4fc9cb4a540261b386740a023ed13ad64dede",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md": "47e5bd4e5096f4c563df7714b1e19d59af1118631ac19615b00f1a115fe1f78a",
    "research/CRIM4_Q_LEFT_ZERO_C_REPLY.md": "0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


# An affine coordinate (a,b) means a*t+b. No sampled parameter values.
def coord(token):
    token = str(token).strip()
    if token.startswith("d"):
        return (2, 3 + (int(token[1:]) if token[1:] else 0))
    return (0, int(token))


def pos(*tokens):
    return tuple(coord(x) for x in tokens)


def parse_pos(text):
    match = re.search(r"\(((?:\d+|d(?:[+-]\d+)?)(?:,(?:\d+|d(?:[+-]\d+)?))*)\)", text)
    require(match is not None, "missing increment tuple: " + text)
    return pos(*match.group(1).split(","))


def display(p):
    def one(c):
        a, b = c
        if a == 0:
            return str(b)
        if a == 2:
            k = b - 3
            return "d" + (f"{k:+d}" if k else "")
        return f"{a}*t+{b}"
    return "(" + ",".join(one(c) for c in p) + ")"


def moves(p):
    require(p and p[0][1] >= 1, "noncanonical initial increment")
    require(all(a >= 0 and b >= 0 for a, b in p), "unsupported sign-dependent coordinate")
    result = []
    for i, (a, b) in enumerate(p):
        if (a, b) == (0, 0):
            continue
        require(b >= 1, "positivity must hold throughout t>=0")
        q = list(p)
        q[i] = (a, b - 1)
        while q and q[0] == (0, 0):
            q.pop(0)
        result.append((f"decrement[{i}]", tuple(q)))
    for i in range(len(p) - 1):
        joined = tuple(x + y for x, y in zip(p[i], p[i + 1]))
        result.append((f"merge[{i},{i+1}]", p[:i] + (joined,) + p[i + 2:]))
    result.append(("delete_last", p[:-1]))
    return result


def collision_parameter(p, q):
    """Solve all coordinate equalities exactly over integral t>=0."""
    if len(p) != len(q):
        return None
    root = None
    for (a, b), (c, e) in zip(p, q):
        if a == c:
            if b != e:
                return None
        else:
            candidate = Fraction(e - b, a - c)
            if root is not None and root != candidate:
                return None
            root = candidate
    if root is None:
        return "all"
    return int(root) if root.denominator == 1 and root >= 0 else None


def word(p):
    require(all(a == 0 for a, _ in p), "word expansion only allowed for fixed tuples")
    return "".join("E" * b + "N" for _, b in p)


def split_word(p):
    indices = [i for i, (a, _) in enumerate(p) if a]
    require(len(indices) == 1, "expected one symbolic E-run")
    i = indices[0]
    return word(p[:i]), p[i], "N" + word(p[i + 1:])


def reply_record(source, target):
    labels = [label for label, q in moves(source) if q == target]
    require(labels, f"illegal reply {display(source)} -> {display(target)}")
    return {"source": display(source), "target": display(target), "legal_moves": labels}


def find_repo():
    here = Path(__file__).resolve().parent
    for candidate in (here / "open-math-research", here.parent, Path.cwd()):
        if (candidate / ".git").exists():
            return candidate
    raise RuntimeError("pass --repo with the repository path")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--proof", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("q_first_zero_observations.json"))
    args = parser.parse_args()
    repo = (args.repo or find_repo()).resolve()
    proof_path = (args.proof or repo / "research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md").resolve()
    proof_bytes = proof_path.read_bytes()
    proof_hash = sha(proof_bytes)
    require(proof_hash == PROOF_SHA256, "proof handoff SHA256 mismatch")
    normalized = re.sub(rb"(?m)^\*\*Status:\*\*[^\n]*", b"**Status:** <STATUS>", proof_bytes)
    require(sha(normalized) == PROOF_WITHOUT_STATUS_SHA256, "non-Status proof content changed")
    proof = proof_bytes.decode()
    inputs = {}
    for path, expected in INPUT_HASHES.items():
        data = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE_COMMIT}:{path}"])
        require(sha(data) == expected, "fixed git object SHA256 mismatch: " + path)
        inputs[path] = data.decode()

    # Extract literal table data without importing or running the old module.
    literals = {}
    tree = ast.parse(inputs["research/crim4_q_child_automaton_check.py"])
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"DELTA", "ACCEPTING"}:
                    literals[target.id] = ast.literal_eval(node.value)
    delta, accepting = literals["DELTA"], literals["ACCEPTING"]
    require(len(delta) == 17 and accepting == {0, 1, 2, 4, 10, 14, 16}, "unexpected DFA")

    def run(state, letters):
        trace = [state]
        for letter in letters:
            require(letter in "EN", "invalid DFA letter")
            state = delta[state][0 if letter == "E" else 1]
            trace.append(state)
        return trace

    k = pos(1, 0, 1, 1, "d", 1)
    a = pos(1, 0, 1, 1, "d", 1, 1)
    astar = pos(1, 0, 1, 1, "d", 0, 1)
    table = proof.split("## 2.", 1)[1].split("## 3.", 1)[0]
    children = [parse_pos(line.split("|")[2]) for line in table.splitlines()
                if line.startswith("|") and "(" in line.split("|")[2]]
    generated = moves(k)
    require(len(generated) == 11 and len(children) == 10, "wrong formal/table move count")
    require(set(children) == {q for _, q in generated}, "complete child table mismatch")
    require(all(collision_parameter(p, q) is None for p, q in itertools.combinations(children, 2)),
            "two table children coincide at a permitted parameter")
    classes = [{"child": display(q), "moves": [s for s, r in generated if r == q]} for q in children]
    duplicates = [row for row in classes if len(row["moves"]) > 1]
    require(len(duplicates) == 1 and duplicates[0]["moves"] == ["merge[0,1]", "merge[1,2]"],
            "unexpected multiplicity")

    replies = [reply_record(children[3], pos(1, 1, 1, "d-1", 1)),
               reply_record(children[7], pos(1, "d+1", 1)),
               reply_record(children[9], pos(1, 0, 1, 1))]
    consequences = [reply_record(a, k), reply_record(a, astar), reply_record(astar, k)]
    prefixes = [(pos(1, 1), "ENEN", 10), (pos(1, 0, 0, 1), "ENNNEN", 10),
                (pos(1, 0, 1, 0), "ENNENN", 2), (pos(1, 0, 1, 1), "ENNENEN", 5),
                (pos(1, 0, 2), "ENNEEN", 2)]
    prefix_records = []
    for p, letters, expected in prefixes:
        trace = run(0, word(p))
        require(word(p) == letters and trace[-1] == expected, "prefix identity failed")
        prefix_records.append({"prefix": display(p), "word": letters, "trace": trace})
    identities = [(10, "EEE", 4), (4, "EE", 4), (2, "E", 4),
                  (5, "E", 8), (8, "EE", 8), (5, "EE", 5),
                  (4, "NEN", 2), (8, "NN", 2), (5, "N", 2)]
    identity_records = []
    for state, letters, expected in identities:
        trace = run(state, letters)
        require(trace[-1] == expected, "DFA identity failed")
        identity_records.append({"start": state, "word": letters, "trace": trace, "end": expected})

    # An anchor E-run followed by an exact EE fixed point proves all t>=0.
    anchors = {(10, 3): (3, 4), (2, 3): (1, 4), (5, 3): (1, 8), (5, 4): (2, 5)}
    zero_records = []
    for index in (0, 1, 2, 4, 6, 8):
        prefix, exponent, suffix = split_word(children[index])
        start = run(0, prefix)[-1]
        anchor_length, after_run = anchors[(start, exponent[1])]
        require(exponent[0] == 2 and exponent[1] >= anchor_length
                and (exponent[1] - anchor_length) % 2 == 0, "invalid unbounded run decomposition")
        require(run(start, "E" * anchor_length)[-1] == after_run
                and run(after_run, "EE")[-1] == after_run, "missing EE fixed point")
        final = run(after_run, suffix)[-1]
        require(final == 2 and final in accepting, "zero child not accepted")
        zero_records.append({"child": display(children[index]), "prefix_word": prefix,
                             "prefix_state": start, "E_exponent": list(exponent),
                             "anchor_length": anchor_length, "EE_repetitions": [1, (exponent[1]-anchor_length)//2],
                             "after_E_run": after_run, "suffix": suffix, "final_state": final})

    pi = pos(1, 0, 1, 1)
    pi_word = word(pi)
    conjugate_word = pi_word[::-1].translate(str.maketrans("EN", "NE"))
    require(pi_word == "ENNENEN" and conjugate_word == word(pos(1, 1, 2)) == "ENENEEN",
            "conjugation word mismatch")
    rows = list(itertools.accumulate(b for _, b in pi))
    columns = sorted(sum(r >= j for r in rows) for j in range(1, rows[-1] + 1))
    increments = tuple(x - y for x, y in zip(columns, [0] + columns[:-1]))
    require(increments == (1, 1, 2), "partition conjugation mismatch")

    domains = []
    for name, parameter, parity, minimum, value, source in [
        ("E_d", coord("d"), 1, 1, 1, "Interface statement"),
        ("E_(d-1)", coord("d-1"), 0, 2, 2, "Interface statement"),
        ("(1,d+1,1)", coord("d+1"), 0, 2, 2, "S2 Section 2.1"),
        ("conjugate Pi=(1,1,2)", coord(2), 0, 2, 2, "S2 Section 2.2")]:
        slope, intercept = parameter
        require(slope >= 0 and slope % 2 == 0 and intercept % 2 == parity and intercept >= minimum,
                "positive-value input used outside its domain")
        domains.append({"position": name, "parameter": list(parameter), "minimum_attained": intercept,
                        "required_minimum": minimum, "parity": parity, "input_SG": value, "source": source})
    require(len(zero_records) + 1 + len(replies) == len(children), "mex classification incomplete")
    require(children[5] == pos(1, 1, 1, "d", 1), "SG-1 option is not E_d")

    parent = pos(1, 1, 1, 1, 5, 1, 1)
    parent_options = {q for _, q in moves(parent)}
    baseline = {pos(1, 0, 1, 1, 5, 1, 1), pos(1, 1, 0, 1, 5, 1, 1), pos(1, 1, 2, 5, 1, 1)}
    frozen_scope = inputs["research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"].split("## 13.", 1)[1].split("## 14.", 1)[0]
    baseline_block = frozen_scope.split(r"\mathcal R_{\mathrm{new}}=", 1)[1].split("$$", 1)[0]
    parsed_baseline = {pos(*t.split(",")) for t in re.findall(r"\(([0-9,]+)\)", baseline_block)}
    require(parsed_baseline == baseline and len(parent_options) == 14 and baseline <= parent_options,
            "fixed checkpoint remaining set mismatch")
    a5 = tuple((0, b + a * 1) for a, b in a)  # t=1 is d=5, only for the stated fixed parent.
    remaining = baseline - {a5}
    conclusion = proof.split("## 4.", 1)[1]
    claimed_remaining = {pos(*t.split(",")) for t in re.findall(r"G\(([0-9,]+)\)\\ne2", conclusion)}
    require(claimed_remaining == remaining and len(remaining) == 2, "remaining boundary overclaim")

    observation = {
        "result": "PASS", "scope": "new affine one-step and DFA transcription checks; not a new SG evaluator or automaton proof",
        "base_commit": BASE_COMMIT, "proof_path": str(proof_path), "proof_sha256": proof_hash,
        "proof_without_status_sha256": sha(normalized), "script_sha256": sha(Path(__file__).read_bytes()),
        "old_inputs": {p: {"git_object": BASE_COMMIT + ":" + p, "sha256": h} for p, h in INPUT_HASHES.items()},
        "parameterization": "d=3+2*t, integer t>=0; affine pairs are [coefficient_of_t,constant]",
        "complete_K_options": {"formal_moves": len(generated), "distinct_children": len(children),
                               "universal_pairwise_distinctness": "exact affine equality systems have no integral t>=0 solution",
                               "rows": classes, "duplicate_classes": duplicates},
        "SG_2_replies": replies, "consequence_moves": consequences,
        "DFA_prefixes": prefix_records, "DFA_anchor_cycle_suffix_identities": identity_records,
        "uniform_zero_children": zero_records,
        "conjugation": {"word": pi_word, "reverse_exchange_word": conjugate_word,
                        "bottom_to_top_rows": rows, "conjugate_bottom_to_top_rows": columns,
                        "conjugate_increments": increments},
        "cited_positive_domains": domains,
        "d_equals_3_boundary": {"children": [[b for _, b in q] for q in children],
                               "central_reply": [1, 1, 1, 2, 1], "left_interface_reply": [1, 4, 1],
                               "all_ten_children_distinct": len({tuple(b for _, b in q) for q in children}) == 10},
        "mex_constraints": {"zero_children": 6, "one_children_from_input": 1,
                            "other_children_with_SG_2_reply": 3, "every_child_avoids_2": True,
                            "option_values_include": [0, 1], "forced_mex": 2},
        "fixed_X5_4_2_scope": {"distinct_children": 14, "previously_excluded_from_2_as_input": 11,
                              "now_excluded_from_2": 12, "remaining": sorted(display(p) for p in remaining)},
        "not_performed": ["SG recursion", "parameter sweep", "execution or import of old tests",
                          "reproof of adopted DFA theorem", "reproof of cited positive lemmas",
                          "proof of either remaining X5 child exclusion", "repository mutation"],
    }
    require(observation["d_equals_3_boundary"]["all_ten_children_distinct"], "d=3 child collision")
    args.output.write_text(json.dumps(observation, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"result": observation["result"], "proof_sha256": proof_hash,
                      "formal_moves": len(generated), "distinct_children": len(children),
                      "zero_final_states": [row["final_state"] for row in zero_records],
                      "reply_targets": [row["target"] for row in replies],
                      "remaining": observation["fixed_X5_4_2_scope"]["remaining"],
                      "output": str(args.output.resolve())}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
