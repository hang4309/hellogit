#!/usr/bin/env python3
"""Independent symbolic reconstruction of R/S/V; no SG or game-tree code."""
import argparse
import ast
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

PIN = "afde3ffa4f9a7a2ece4b8443ca409950665c5148"
PROOF_SHA = "5aad37e2ef36bcbd9b7bdb6ba6a0f5bdec3b7208c6a7fd4afd1a84745176203e"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_D4_ODD_GAP_REPLIES.md": "b81aeccb9f767acdef5331b9fafb0f8c40769166770dade2556af50975469e44",
    "CRIM4_Q_D4_CGAP_OBSTRUCTION.md": "b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1",
    "CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md": "75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a",
    "CRIM4_Q_SIX_LEFT_D4_ODD_B.md": "98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f",
    "CRIM4_Q_D4_O_D3_REPLY.md": "cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806",
    "CRIM4_Q_LEFT_ZERO_BOUNDARY.md": "417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c",
    "CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md": "033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876",
}


def need(value, message):
    if not value:
        raise AssertionError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def P(text):
    out = []
    for token in text.strip("()").split(","):
        token = token.strip()
        if token.isdigit():
            out.append((0, int(token)))
        else:
            m = re.fullmatch(r"d(?:([+-])(\d+))?", token)
            need(m is not None, "unexpected affine token " + token)
            out.append((1, 0 if m[1] is None else int(m[2]) * (1 if m[1] == "+" else -1)))
    return tuple(out)


def substitute(source, a=1, b=0):
    return tuple((x * a, x * b + y) for x, y in source)


def perform(source, op, lower):
    data = list(source)
    if op == "drop":
        need(bool(data), "empty drop")
        return tuple(data[:-1])
    if op.startswith("D"):
        i = int(op[1:]) - 1
        need(0 <= i < len(data), "decrement index")
        a, b = data[i]
        need(a >= 0 and a * lower + b > 0, "illegal full-domain decrement")
        data[i] = a, b - 1
        while data and data[0] == (0, 0):
            data.pop(0)
        return tuple(data)
    need(re.fullmatch(r"M[1-8][2-9]", op) is not None, "merge label")
    i, j = int(op[1]) - 1, int(op[2]) - 1
    need(j == i + 1 and j < len(data), "adjacent merge index")
    data[i:j + 1] = [(data[i][0] + data[j][0], data[i][1] + data[j][1])]
    return tuple(data)


def reconstruct(source, lower):
    raw = {}
    for i, (a, b) in enumerate(source, 1):
        if a >= 0 and a * lower + b > 0:
            op = "D" + str(i)
            raw[op] = perform(source, op, lower)
        else:
            need((a, b) == (0, 0), "coordinate changes legality")
    for i in range(1, len(source)):
        op = "M" + str(i) + str(i + 1)
        raw[op] = perform(source, op, lower)
    raw["drop"] = perform(source, "drop", lower)
    return raw


def solve_pair(x, y, lower):
    if len(x) != len(y):
        return {"reason": "length mismatch"}
    solution = None
    for (a, b), (c, e) in zip(x, y):
        if a == c:
            if b != e:
                return {"reason": "constant contradiction"}
        else:
            candidate = Fraction(e - b, a - c)
            if solution is not None and solution != candidate:
                return {"reason": "inconsistent coordinate equations"}
            solution = candidate
    need(solution is not None, "identical rows left ungrouped")
    need(solution.denominator != 1 or solution < lower or int(solution) % 2 == 0, "collision inside declared domain")
    return {"reason": "unique solution outside declared odd domain", "solution": str(solution), "lower": lower}


def fixed_word(source):
    need(all(a == 0 and b >= 0 for a, b in source), "nonconstant fixed word")
    return "".join("E" * b + "N" for a, b in source)


def rows_after(text, header):
    part = text.split(header, 1)[1].split("\n\n", 1)[0]
    return [[v.strip() for v in line.strip().strip("|").split("|")]
            for line in part.splitlines() if line.startswith("|") and not line.startswith("|---")]


def main():
    parser = argparse.ArgumentParser()
    for name in ["repo", "proof", "output"]:
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    output = Path(args.output)
    need(not output.exists(), "refusing existing output")
    proof_bytes = Path(args.proof).read_bytes()
    need(digest(proof_bytes) == PROOF_SHA, "frozen proof hash")
    proof = proof_bytes.decode()
    need(PIN in proof, "pin in proof")
    old = {}
    for file, expected in SOURCE_HASHES.items():
        data = subprocess.check_output(["git", "-C", args.repo, "show", PIN + ":research/" + file])
        need(digest(data) == expected and expected in proof, "old source byte binding " + file)
        old[file] = data.decode()
    transition = accept = None
    for node in ast.parse(old["crim4_family_automaton_check.py"]).body:
        if isinstance(node, ast.Assign):
            names = [x.id for x in node.targets if isinstance(x, ast.Name)]
            if "TRANSITIONS" in names:
                transition = ast.literal_eval(node.value)
            if "ACCEPTING" in names:
                need(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                     and node.value.func.id == "frozenset" and len(node.value.args) == 1, "accepting-set literal")
                accept = set(ast.literal_eval(node.value.args[0]))
    need(len(transition) == 17 and accept == {0, 1, 2, 4, 10, 14, 16}, "DFA data")

    def walk(word, initial=0):
        q = initial
        for ch in word:
            q = transition[q]["EN".index(ch)]
        return q

    R, S, V = P("2,0,0,1,0,d"), P("1,1,0,0,1,1,d"), P("1,1,0,0,1,1,d,2")
    families = {"R": (R, 5, 9, 6), "S": (S, 3, 12, 10), "V": (V, 3, 14, 12)}
    expected_duplicates = {"R": [["M12", "M23", "M34"], ["M45", "M56"]],
                           "S": [["M23", "M34", "M45"]], "V": [["M23", "M34", "M45"]]}
    raw_by_family, tables = {}, {}
    for name, (source, lower, raw_count, row_count) in families.items():
        raw = reconstruct(source, lower)
        grouped = {}
        for operation, child in raw.items():
            grouped.setdefault(child, []).append(operation)
        need(len(raw) == raw_count and len(grouped) == row_count, "complete table counts " + name)
        need([ops for ops in grouped.values() if len(ops) > 1] == expected_duplicates[name], "duplicates " + name)
        title = "Complete reason the child is not one" if name in ("R", "S") else "Exact value or actual reply excluding two"
        printed_rows = rows_after(proof, "| " + name + " operation(s) | Complete child | DFA state | " + title + " |")
        declared = {}
        for row in printed_rows:
            need(len(row) == 4, "table columns")
            operations = re.findall(r"D\d+|M\d+|drop", row[0])
            tuples = [x for x in re.findall(r"\(([^()]*)\)", row[1]) if "," in x]
            need(len(tuples) == 1, "displayed tuple")
            child = P(tuples[0])
            need(child in grouped and grouped[child] == operations and child not in declared, "table tuple/group mismatch")
            declared[child] = int(row[2])
        need(set(declared) == set(grouped), "manuscript table completeness")
        comparisons = [{"left": grouped[x], "right": grouped[y], **solve_pair(x, y, lower)}
                       for x, y in combinations(grouped, 2)]
        profiles_printed = rows_after(proof, "| " + name + " row | u | q | Seed exponent | r | EE(r) | v | Final |")
        profile_lookup = {row[0]: row for row in profiles_printed}
        variable_profiles, fixed_children, zero_rows = [], [], []
        for child, ops in grouped.items():
            indices = [i for i, (a, b) in enumerate(child) if a]
            if indices:
                need(len(indices) == 1 and child[indices[0]][0] == 1, "single variable E run")
                i = indices[0]
                u, v = fixed_word(child[:i]), "N" + fixed_word(child[i + 1:])
                exponent = lower + child[i][1]
                need(exponent >= 0, "least exponent")
                q = walk(u)
                seed = walk("E" * exponent, q)
                ee = walk("EE", seed)
                final = walk(v, seed)
                need(ee == seed, "EE identity")
                observed = [",".join(ops), "`" + u + "`", str(q), str(exponent), str(seed), str(ee), "`" + v + "`", str(final)]
                need(profile_lookup[observed[0]] == observed, "printed profile mismatch")
                variable_profiles.append({"operations": ops, "tuple": child, "u": u, "q": q,
                                          "least_exponent": exponent, "seed": seed, "EE": ee,
                                          "v": v, "final": final, "P": final in accept})
            else:
                word = fixed_word(child)
                final = walk(word)
                need("The fixed " + name + " drop word is `" + word + "`, whose final state is " + str(final) + "." in proof,
                     "fixed child text")
                fixed_children.append({"operations": ops, "tuple": child, "word": word, "final": final, "P": final in accept})
            need(declared[child] == final, "table final state")
            if final in accept:
                zero_rows.append(ops[0])
        need(len(profile_lookup) == len(variable_profiles), "profile completeness")
        expected_zeros = {"R": ["drop"], "S": ["D1", "drop"], "V": ["D2", "D6", "D7", "D8", "M12", "M56"]}
        need(zero_rows == expected_zeros[name], "zero-row inventory " + name)
        tables[name] = {"source": source, "lower_odd_parameter": lower, "raw_count": len(raw), "row_count": len(grouped),
                        "pairs": comparisons, "profiles": variable_profiles, "fixed_children": fixed_children, "zero_rows": zero_rows}
        raw_by_family[name] = raw

    # These guards bind independently read old statements, not author verdicts.
    guards = {
        "CRIM4_Q_D4_ODD_GAP_REPLIES.md": ["W_d=(1,0,0,2,d,0)", "G(J_d)=G(W_d)=1", "d\\ge3\\text{ odd}"],
        "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": ["H_c=(1,0,0,1,c)", "G(H_c)=1\\ (c\\text{ odd})", "A_c=C meld (c)=(1,1,0,0,c)", "G(C meld (c))=1 for odd c"],
        "CRIM4_Q_D4_CGAP_OBSTRUCTION.md": ["J_d=(2,0,0,0,d)", "G(J_d)=1\\quad(d\\ge1\\text{ odd})", "C_1=(1,1,0,0,1,1,1)", "G(C_1)=1"],
        "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": ["R^*_c=\\widehat{(c)}=(1,1,c)", "G(R^*_c)=1\\ (c\\text{ odd})", "G(1,1,c,2)=2\\quad(c\\ge3\\text{ odd})"],
        "CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md": ["L_c=(1,1,0,0,0,c)", "G(L_c)=1\\qquad(c\\ge2\\text{ even})"],
        "CRIM4_Q_SIX_LEFT_D4_ODD_B.md": ["B_d=(1,1,0,1,1,d)", "G(B_d)=2\\qquad(d\\ge3\\text{ odd})"],
        "CRIM4_Q_D4_O_D3_REPLY.md": ["K^{O3}_d=(1,1,0,0,0,1,d,1)", "G(K^{O3}_d)=2", "d\\ge3\\text{ odd}"],
        "CRIM4_Q_LEFT_ZERO_BOUNDARY.md": ["G(1,1,0,0,d,2)=2\\qquad(d\\ge3\\text{ odd})", "establishing (6) independently"],
        "CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md": ["A_d=(1,1,0,0,1,1,d,1,1)", "G(A_d)\\ge2\\quad(d\\ge3\\text{ odd})", "V89_d=(1,1,0,0,1,1,d,2)"],
    }
    for name, fragments in guards.items():
        for fragment in fragments:
            need(fragment in old[name], "old source statement guard " + name + " / " + fragment)

    contracts = {
        "Wodd": (P("1,0,0,2,d,0"), 1, 3, 1),
        "FourH": (P("1,0,0,1,d"), 1, 1, 1),
        "Jodd": (P("2,0,0,0,d"), 1, 1, 1),
        "S2row": (P("1,1,d"), 1, 1, 1),
        "ShortLeven": (P("1,1,0,0,0,d"), 1, 2, 0),
        "Crow": (P("1,1,0,0,d"), 1, 1, 1),
        "OldB": (P("1,1,0,1,1,d"), 2, 3, 1),
        "S2two": (P("1,1,d,2"), 2, 3, 1),
        "KO3": (P("1,1,0,0,0,1,d,1"), 2, 3, 1),
        "LeftZeroTwo": (P("1,1,0,0,d,2"), 2, 3, 1),
        "newR": (R, 1, 3, 1), "newS": (S, 1, 1, 1), "newV": (V, 2, 3, 1),
    }
    domains = []

    def call(name, target, source_lower, a=1, b=0, use=""):
        template, value, lower, parity = contracts[name]
        need(substitute(template, a, b) == target, "full target tuple " + name)
        minimum = a * source_lower + b
        need(a >= 0 and minimum >= lower and minimum % 2 == parity and (2 * a) % 2 == 0, "whole-domain inclusion " + name)
        domains.append({"use": use, "contract": name, "target": target, "value": value,
                        "parameter_affine": [a, b], "source_lower": source_lower, "image_minimum": minimum,
                        "target_lower": lower, "target_parity": parity})
        return value

    conjugacies = []
    for name, fixed, expected, actual_rows, conjugate_rows in [
        ("new R3 base", substitute(R, 0, 3), P("1,0,0,2,3,0"), [2, 2, 2, 3, 3, 6], [1, 1, 1, 3, 6, 6]),
        ("old S1 identity", substitute(S, 0, 1), P("1,1,1,3,1"), [1, 2, 2, 2, 3, 4, 5], [1, 2, 3, 6, 7]),
    ]:
        lengths, total = [], 0
        for a, b in fixed:
            need(a == 0, "fixed conjugacy")
            total += b
            lengths.append(total)
        heights = [sum(x >= j for x in lengths) for j in range(1, total + 1)]
        bottom = list(reversed(heights))
        inc = [bottom[0]] + [y - x for x, y in zip(bottom, bottom[1:])]
        rebuilt = tuple((0, x) for x in inc)
        need(lengths == actual_rows and bottom == conjugate_rows and rebuilt == expected, "actual partition conjugacy")
        w, z = fixed_word(fixed), fixed_word(expected)
        need(w[::-1].translate(str.maketrans("EN", "NE")) == z and w in proof and z in proof, "actual word conjugacy")
        conjugacies.append({"name": name, "tuple": fixed, "rows": lengths, "conjugate_rows": bottom,
                            "conjugate": expected, "word": w, "conjugate_word": z})
    call("Wodd", conjugacies[0]["conjugate"], 3, 0, 3, "actual R3 base")
    need(substitute(S, 0, 1) == P("1,1,0,0,1,1,1"), "literal old C1=S1")

    edges = []

    def reply(family, row, op, contract, a=1, b=0):
        source = raw_by_family[family][row]
        lower = families[family][1]
        dest = perform(source, op, lower)
        value = call(contract, dest, lower, a, b, family + "." + row + " reply")
        edges.append({"family": family, "row": row, "source": source, "operation": op,
                      "target": dest, "target_value": value, "contract": contract})

    for row, op, contract, b in [("D1", "M45", "FourH", 0), ("D4", "M12", "Jodd", 0),
                                 ("D6", "D6", "newR", -2), ("M12", "D3", "Jodd", 0),
                                 ("M45", "D4", "Jodd", 0)]:
        reply("R", row, op, contract, 1, b)
    for row, op, contract, b in [("D2", "D1", "S2row", 0), ("D5", "M67", "ShortLeven", 1),
                                 ("D6", "M12", "newR", 0), ("D7", "D7", "newS", -2),
                                 ("M12", "D5", "newR", 0), ("M56", "M56", "Crow", 2),
                                 ("M67", "M56", "Crow", 2)]:
        reply("S", row, op, contract, 1, b)
    for row, op, contract, b in [("D1", "D1", "S2two", 0), ("D5", "D8", "KO3", 0),
                                 ("M23", "drop", "OldB", 0), ("M67", "M56", "LeftZeroTwo", 2)]:
        reply("V", row, op, contract, 1, b)
    A = P("1,1,0,0,1,1,d,1,1")
    need(perform(A, "M89", 3) == V, "actual A obstruction edge")
    edges.append({"family": "A", "source": A, "operation": "M89", "target": V, "target_value": 2, "contract": "newV"})
    need(len(edges) == 17, "specified edge count")
    call("OldB", raw_by_family["S"]["M23"], 3, use="S direct exact two row")
    call("newS", raw_by_family["V"]["M78"], 3, 1, 2, "V direct one at d+2")
    call("newS", raw_by_family["V"]["drop"], 3, use="V direct one at d")

    induction = []
    for name, base, start, central_op in [("R", 3, 5, "D6"), ("S", 1, 3, "D7")]:
        family = families[name][0]
        rank = (Fraction(1, 2), Fraction(-base, 2))
        predecessor = (rank[0], rank[1] - 2 * rank[0])
        need(rank[0] == predecessor[0] and rank[1] - predecessor[1] == 1, "strict affine rank decrease")
        need(rank[0] * base + rank[1] == 0 and start - 2 == base, "actual induction endpoint")
        central = raw_by_family[name][central_op]
        dest = perform(central, central_op, start)
        need(substitute(dest, 0, start) == substitute(family, 0, base), "first step reaches actual base")
        induction.append({"family": name, "base_parameter": base, "table_starts": start,
                          "rank": [str(x) for x in rank], "target_rank": [str(x) for x in predecessor],
                          "rank_difference": 1, "first_central_child": substitute(central, 0, start),
                          "first_target": substitute(family, 0, base)})

    # Complete symbolic mex obligations, not positive SG evaluation.
    roles = {
        "R": {"zero": ["drop"], "reply_to_one": ["D1", "D4", "D6", "M12", "M45"]},
        "S": {"zero": ["D1", "drop"], "exact_two": ["M23"],
              "reply_to_one": ["D2", "D5", "D6", "D7", "M12", "M56", "M67"]},
        "V": {"zero": ["D2", "D6", "D7", "D8", "M12", "M56"], "exact_one": ["M78", "drop"],
              "reply_to_two": ["D1", "D5", "M23", "M67"]},
    }
    for name, categories in roles.items():
        concrete = [raw_by_family[name][op] for ops in categories.values() for op in ops]
        need(len(concrete) == len(set(concrete)) == tables[name]["row_count"], "mex partition does not cover every row exactly once")
    need("\\mathcal N_d=\\{U2_d,U6_d,U8_d,V12_d,V56_d,V67_d,V78_d,V89_d\\}" in old["CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md"],
         "V89 belongs to accepted noncentral conjunction")

    counts = {"tables": len(tables), "raw_operations": sum(x["raw_count"] for x in tables.values()),
              "within_table_rows": sum(x["row_count"] for x in tables.values()),
              "affine_pairs": sum(len(x["pairs"]) for x in tables.values()),
              "variable_EE_profiles": sum(len(x["profiles"]) for x in tables.values()),
              "fixed_child_words": sum(len(x["fixed_children"]) for x in tables.values()),
              "specified_edges": len(edges), "fixed_conjugacies": len(conjugacies),
              "new_complete_mex_proofs": 3, "original_parent_increment": 0}
    need(counts == {"tables": 3, "raw_operations": 35, "within_table_rows": 28, "affine_pairs": 126,
                    "variable_EE_profiles": 26, "fixed_child_words": 2, "specified_edges": 17,
                    "fixed_conjugacies": 2, "new_complete_mex_proofs": 3, "original_parent_increment": 0}, "actual scope totals")
    result = {
        "status": "PASS symbolic obligations; mathematical inductions and route retirement reviewed in report",
        "fixed_commit": PIN, "proof_basename": Path(args.proof).name, "proof_sha256": PROOF_SHA,
        "script_sha256": digest(Path(__file__).read_bytes()), "source_sha256": SOURCE_HASHES,
        "counts": counts, "tables": tables, "conjugacies": conjugacies, "edges": edges,
        "positive_domain_applications": domains, "inductions": induction, "mex_partition": roles,
        "accepted_conclusions": ["R_d=1 for odd d>=3", "S_d=1 for positive odd d", "V_d=2 for odd d>=3",
                                 "A_d>=3 for odd d>=3; A=2 witness route ruled out on this entire domain"],
        "retirement_logic": "accepted A options include 0 and 1; actual M89 adds V=2; old conditional iff remains valid with a false V89 exclusion",
        "nonclaims": ["exact A=4", "exact U", "exact original D3", "A1=2", "A fixed C2 value", "alternative parent reply equals two", "original parent closure"],
        "limits": ["No issue finite SG value is an input", "No SG recursion, parameter sweep, old checker or CI",
                   "No author/fresh code or observations", "No R table at d=3", "No R1 assumption", "No new fixed mex table",
                   "No full original-D3/Y/terminal-candidate table or six-reply exploration"],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": counts, "result_sha256": digest(output.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
