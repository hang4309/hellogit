#!/usr/bin/env python3
"""Independent, bounded structural review of one frozen A reduction.

Only literal old DFA data are parsed. No SG recursion, parameter sweep,
author program, old executable checker, or fresh-verifier artifact is used.
Logical equivalences additionally require the separate human-readable review.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess


PIN = "ee122279bf7c7bce1fcaefb3719df269100e0562"
PROOF_SHA = "033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_ORIGINAL_D4_REDUCTION.md": "4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8",
    "CRIM4_Q_D4_O_D3_REPLY.md": "cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806",
    "CRIM4_Q_FOUR_LEFT_BASE_D3.md": "d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd",
    "CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md": "e6877709bc1a9375f060bace5948c084d076a6ff908dcd7494ab291996b0e86b",
    "CRIM4_Q_O_M89_REPLY_TWO.md": "e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c",
    "CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md": "75a0fd27aed04f1a5e29475d3c447eb7737306546963f5161821dfd39c3730e2",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def coord(token):
    token = token.strip()
    if re.fullmatch(r"[0-9]+", token):
        return (0, int(token))
    match = re.fullmatch(r"d(?:([+-])([0-9]+))?", token)
    require(match is not None, "unexpected affine coordinate: " + token)
    return (1, 0 if match[1] is None else int(match[2]) * (1 if match[1] == "+" else -1))


def position(text):
    return tuple(coord(part) for part in text.strip("()").split(","))


def replace_parameter(source, offset):
    return tuple((a, b + a * offset) for a, b in source)


def at(source, value):
    return tuple((0, a * value + b) for a, b in source)


def trim(source):
    out = list(source)
    while out and out[0] == (0, 0):
        out.pop(0)
    return tuple(out)


def positive(coordinate, least):
    a, b = coordinate
    return a >= 0 and a * least + b > 0


def move(source, operation, least=3):
    out = list(source)
    if operation == "drop":
        require(bool(out), "drop from empty position")
        return tuple(out[:-1])
    if operation.startswith("D"):
        index = int(operation[1:]) - 1
        require(0 <= index < len(out) and positive(out[index], least), "illegal decrement")
        a, b = out[index]
        out[index] = (a, b - 1)
        return trim(out)
    require(re.fullmatch(r"M[1-8][2-9]", operation) is not None, "unexpected merge")
    left, right = int(operation[1]) - 1, int(operation[2]) - 1
    require(right == left + 1 and right < len(out), "illegal merge")
    out[left:right + 1] = [(out[left][0] + out[right][0], out[left][1] + out[right][1])]
    return tuple(out)


def all_moves(source):
    output = {}
    for index, c in enumerate(source, 1):
        if positive(c, 3):
            output["D" + str(index)] = move(source, "D" + str(index))
        else:
            require(c == (0, 0), "a coordinate changes legality over the domain")
    for index in range(1, len(source)):
        op = "M" + str(index) + str(index + 1)
        output[op] = move(source, op)
    output["drop"] = move(source, "drop")
    return output


def no_collision(left, right):
    if len(left) != len(right):
        return {"reason": "different lengths"}
    candidate = None
    for (a, b), (c, e) in zip(left, right):
        da, db = a - c, b - e
        if da == 0:
            if db != 0:
                return {"reason": "incompatible constant coordinate"}
        else:
            current = Fraction(-db, da)
            if candidate is not None and candidate != current:
                return {"reason": "incompatible affine coordinate equations"}
            candidate = current
    require(candidate is not None, "duplicate rows were not grouped")
    require(candidate.denominator != 1 or candidate < 3 or int(candidate) % 2 == 0,
            "collision in odd d>=3 at " + str(candidate))
    return {"reason": "unique solution outside odd d>=3", "solution": str(candidate)}


def constant_word(source):
    require(all(a == 0 and b >= 0 for a, b in source), "not a nonnegative fixed tuple")
    return "".join("E" * b + "N" for a, b in source)


def cells(line):
    return [part.strip() for part in line.strip().strip("|").split("|")]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--proof", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    require(not output.exists(), "refusing to replace output")
    proof_bytes = Path(args.proof).read_bytes()
    require(digest(proof_bytes) == PROOF_SHA, "proof digest mismatch")
    proof = proof_bytes.decode()
    require(PIN in proof, "wrong fixed pin in manuscript")
    sources = {}
    for name, expected in SOURCE_HASHES.items():
        data = subprocess.check_output(["git", "-C", args.repo, "show", PIN + ":research/" + name])
        require(digest(data) == expected, "source digest mismatch: " + name)
        require(expected in proof, "source hash not bound in manuscript appendix")
        sources[name] = data.decode()

    literals = {}
    for statement in ast.parse(sources["crim4_family_automaton_check.py"]).body:
        if isinstance(statement, ast.Assign):
            for target in statement.targets:
                if isinstance(target, ast.Name) and target.id == "TRANSITIONS":
                    literals[target.id] = ast.literal_eval(statement.value)
                if isinstance(target, ast.Name) and target.id == "ACCEPTING":
                    node = statement.value
                    require(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                            and node.func.id == "frozenset" and len(node.args) == 1,
                            "unexpected accepting-set syntax")
                    literals[target.id] = frozenset(ast.literal_eval(node.args[0]))
    transitions = literals["TRANSITIONS"]
    accepting = literals["ACCEPTING"]
    require(len(transitions) == 17 and accepting == {0, 1, 2, 4, 10, 14, 16}, "DFA dimensions")

    def state(word, initial=0):
        result = initial
        for letter in word:
            require(letter in "EN", "invalid word")
            result = transitions[result][0 if letter == "E" else 1]
        return result

    A = position("1,1,0,0,1,1,d,1,1")
    raw = all_moves(A)
    groups = {}
    for op, child in raw.items():
        groups.setdefault(child, []).append(op)
    require(len(raw) == 16 and len(groups) == 14, "complete generated counts")
    require([ops for ops in groups.values() if len(ops) > 1] == [["M23", "M34", "M45"]], "collision grouping")
    table = proof.split("| A operation(s) |", 1)[1].split("\n\n", 1)[0]
    printed = {}
    named = {}
    for line in table.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        columns = cells(line)
        require(len(columns) == 4, "malformed A table row")
        ops = tuple(re.findall(r"D\d+|M\d+|drop", columns[0]))
        tuple_texts = [t for t in re.findall(r"\(([^()]*)\)", columns[1]) if "," in t]
        require(len(tuple_texts) == 1, "ambiguous displayed child")
        child = position(tuple_texts[0])
        require(child in groups and tuple(groups[child]) == ops, "generated/displayed row mismatch")
        require(child not in printed, "duplicate displayed row")
        printed[child] = {"ops": list(ops), "state": int(columns[2]), "information": columns[3]}
        name = re.match(r"([UV][0-9]+)_d=", columns[1])
        if name:
            named[name[1]] = child
    require(set(printed) == set(groups), "incomplete displayed table")

    comparisons = []
    for left, right in combinations(groups, 2):
        comparisons.append({"left": groups[left], "right": groups[right], **no_collision(left, right)})
    require(len(comparisons) == 91, "pair count")

    profile_block = proof.split("| Operations | u | q | Seed exponent | r | EE(r) | v | Final |", 1)[1].split("\n\n", 1)[0]
    profile_rows = {}
    for line in profile_block.splitlines():
        if line.startswith("|") and not line.startswith("|---"):
            row = cells(line)
            require(len(row) == 8, "malformed profile")
            profile_rows[tuple(row[0].split(","))] = row
    profiles = []
    zero_ops = []
    for child, ops in groups.items():
        variable = [i for i, (a, b) in enumerate(child) if a != 0]
        require(len(variable) == 1 and child[variable[0]][0] == 1, "not one affine E run")
        index = variable[0]
        u = constant_word(child[:index])
        v = "N" + constant_word(child[index + 1:])
        seed = 3 + child[index][1]
        require(seed >= 0, "negative seed")
        q0 = state(u)
        r0 = state("E" * seed, q0)
        ee = state("EE", r0)
        final = state(v, r0)
        require(ee == r0, "seed is not EE fixed")
        observed = [",".join(ops), "`" + u + "`", str(q0), str(seed), str(r0), str(ee), "`" + v + "`", str(final)]
        require(profile_rows[tuple(ops)] == observed, "printed profile mismatch")
        require(printed[child]["state"] == final, "table state mismatch")
        if final in accepting:
            zero_ops += ops
        profiles.append({"ops": ops, "tuple_affine": child, "u": u, "q": q0,
                         "least_exponent": seed, "r": r0, "EE": ee, "v": v,
                         "final": final, "is_P": final in accepting})
    require(len(profiles) == 14 and len(profile_rows) == 14, "profile completeness")
    require(zero_ops == ["D1", "drop"], "P-row inventory")

    # The exact old positive assertions were read independently before these
    # narrow source-text guards; these guards are not substitutes for proofs.
    source_guards = {
        "CRIM4_COMPOSITION_GAME.md": ["Decrease any positive increment by one, trimming leading zeros", "Merge any adjacent pair of increments", "Delete the last increment"],
        "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": ["Y_d(n)=(d,1^n,0)", "If $\\mu$ is OAE", "G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1", "d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd}"],
        "CRIM4_Q_ORIGINAL_D4_REDUCTION.md": ["mu=(1,1,0,0,1,1)", "(4,3,2,2,2,1)", "(6,5,2,1)", "(1,1,0,0,1,1,d,1,0)"],
        "CRIM4_Q_D4_O_D3_REPLY.md": ["K^{O3}_d=(1,1,0,0,0,1,d,1)", "G(K^{O3}_d)=2", "d\\ge3\\text{ odd}"],
        "CRIM4_Q_FOUR_LEFT_BASE_D3.md": ["G(X_3(4,2))=2", "G(X_d(4,2))=2\\quad(d\\ge3\\text{ odd})"],
        "CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md": ["I_d=(1,1,1,1,1,d,1)", "G(I_d)\\ge2", "G(I_3)=2\\iff"],
        "CRIM4_Q_O_M89_REPLY_TWO.md": ["G(O_d)=2\\quad\\text{for every odd }d\\ge3", "O_1=(1,1,1,0,0,1,1,1,1)"],
        "CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md": ["| D3 | (1,1,0,1,1,1,d,1,1)", "15/18", "14/18"],
    }
    for name, snippets in source_guards.items():
        for snippet in snippets:
            require(snippet in sources[name], "old contract text guard: " + name + " / " + snippet)

    prefix = position("1,1,0,0,1,1")
    running = 0
    bottom_rows = []
    for a, b in prefix:
        require(a == 0, "nonfixed OAE prefix")
        running += b
        bottom_rows.append(running)
    top_rows = list(reversed(bottom_rows))
    heights = [sum(length >= column for length in top_rows) for column in range(1, max(top_rows) + 1)]
    require(top_rows == [4, 3, 2, 2, 2, 1] and heights == [6, 5, 2, 1], "exact prefix partition")
    require(all(x % 2 == 0 for x in top_rows[::2] + heights[::2]), "prefix not OAE")
    terminal = prefix + position("d,1,0")
    require(raw["D9"] == terminal, "one witness is not exact OAE suffix")
    # d=3+2n, n>=0: both old two-reply targets use unchanged d.
    K = position("1,1,0,0,0,1,d,1")
    four_left = position("1,1,1,1,d,1,1")
    edges = []

    def edge(label, source, operation, target, least, target_contract):
        require(move(source, operation, least) == target, "edge target mismatch: " + label)
        edges.append({"label": label, "source": source, "operation": operation,
                      "target": target, "source_least_parameter": least, "contract": target_contract})

    edge("original D3 candidate", position("1,1,0,1,1,1,d,1,1"), "D4", A, 3, "candidate only")
    edge("A D5 child reply", raw["D5"], "drop", K, 3, "K^(O3)(d)=2, unchanged odd d>=3")
    edge("A grouped merge child reply", raw["M23"], "M23", four_left, 3, "X_d(4,2)=2, unchanged odd d>=3")
    central = replace_parameter(A, -1)
    require(raw["D7"] == central, "central tuple")
    edge("central reply for d>=5", central, "D7", replace_parameter(A, -2), 5,
         "conditional A_(d-2)=2; d-2 is odd and >=3")
    C2 = at(central, 3)
    A1 = at(A, 1)
    edge("actual fixed C2 reply", C2, "D7", A1, 0, "only lower bound A1>=2 is available")
    require(len(edges) == 5, "specified edge count")
    require(5 - 1 >= 4 and 5 - 2 >= 3 and (5 - 2) % 2 == 1, "central target domain")
    rank = (Fraction(1, 2), Fraction(-3, 2))
    smaller_rank = (rank[0], rank[1] - 2 * rank[0])
    require(rank[0] - smaller_rank[0] == 0 and rank[1] - smaller_rank[1] == 1,
            "rank does not decrease identically by one")
    require(rank[0] * 3 + rank[1] == 0, "rank base")
    require(at(central, 3) == position("1,1,0,0,1,1,2,1,1"), "actual C2 boundary")

    I3 = position("1,1,1,1,1,3,1")
    a1_word = constant_word(A1)
    i3_word = constant_word(I3)
    conjugate = a1_word[::-1].translate(str.maketrans("EN", "NE"))
    require(conjugate == i3_word, "A1 conjugacy")
    require(a1_word in proof and i3_word in proof, "printed fixed words")
    require(I3 != position("1,1,1,1,3,1,1"), "I3 confused with accepted O1 conjugate")

    settled = {raw["D1"], raw["drop"], raw["D9"], raw["D5"], raw["M23"]}
    residual = set(groups) - settled
    expected_names = ["U2", "U6", "U8", "V12", "V56", "V67", "V78", "V89"]
    require(set(named) == set(expected_names), "noncentral named set")
    require(residual == {central} | set(named.values()) and len(residual) == 9, "nine residual conditions")
    require("\\mathcal N_d=\\{U2_d,U6_d,U8_d,V12_d,V56_d,V67_d,V78_d,V89_d\\}" in proof, "printed noncentral set")
    # Structural impossibility of a literal O_t target: no second-level
    # move generation is necessary or performed.
    require(all(len(child) in (8, 9) for child in groups), "length invariant")
    require(all(child[2] == (0, 0) for child in groups if len(child) == 9), "third-coordinate invariant")
    O = position("1,1,1,0,0,1,d,1,1")
    require(len(O) == 9 and O[2] == (0, 1), "literal O invariant")

    result = {
        "status": "PASS structural checks; logical equivalences assessed in independent review report",
        "fixed_source_commit": PIN,
        "script_sha256": digest(Path(__file__).read_bytes()),
        "proof": {"basename": Path(args.proof).name, "sha256": PROOF_SHA},
        "source_sha256": SOURCE_HASHES,
        "counts": {"complete_tables": 1, "raw_operations": len(raw), "table_rows": len(groups),
                   "affine_pairs": len(comparisons), "EE_profiles": len(profiles),
                   "specified_edges": len(edges), "actual_OAE_prefixes": 1, "actual_A1_conjugacies": 1,
                   "new_exact_positive_families": 0, "new_complete_mex_equalities": 0},
        "full_domain": "d=3+2n, n>=0; every EE seed fixed; every row pair solved as affine equations",
        "profiles": profiles,
        "pair_comparisons": comparisons,
        "specified_edges": edges,
        "OAE": {"increment_prefix": prefix, "word": constant_word(prefix), "top_rows": top_rows,
                "column_heights": heights, "odd_indexed_even": True,
                "suffix": position("d,1,0"), "source_domain": "odd d>=3 and fixed odd n=1", "value": 1},
        "A1": {"word": a1_word, "conjugate_word": i3_word, "conjugate_tuple": I3,
               "old_contract": "I3>=2 only; exact I3=2 remains conditional"},
        "pointwise": {"zero_rows": ["D1", "drop"], "one_row": "D9",
                      "other_settled_rows": ["D5", "M23,M34,M45"],
                      "central": central, "noncentral_names": expected_names,
                      "residual_count": 9, "A_lower_bound": 2,
                      "criterion": "A_d=2 iff all nine residual values differ from 2"},
        "global_equivalence_hypotheses": {"fixed_boundary": C2, "base_parameter": 3,
                         "central_call_domain": "odd d>=5", "target": replace_parameter(A, -2),
                         "rank_coefficients": [str(x) for x in rank],
                         "smaller_rank_coefficients": [str(x) for x in smaller_rank], "rank_difference": 1,
                         "unproved_clauses": "C2!=2 plus all eight noncentral exclusions for every odd d>=3"},
        "literal_O_obstruction": {"lengths": sorted({len(child) for child in groups}),
                         "all_nine_coordinate_children_have_third_zero": True,
                         "O_length": 9, "O_third_coordinate": 1,
                         "reason": "moves never increase length; a length-preserving reply is a decrement and cannot increase third zero"},
        "ledger_unchanged": {"odd_d_ge5": "15/18; D3,M23,M45 open", "d3": "14/18; D3,D7,M23,M45 open"},
        "limits": ["No exact A value proved", "No original D3 closure", "No U2 table expanded",
                   "No SG evaluation, recursion, parameter sweep, old checker, author program, fresh program, or CI"],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": result["counts"],
                      "result_sha256": digest(output.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
