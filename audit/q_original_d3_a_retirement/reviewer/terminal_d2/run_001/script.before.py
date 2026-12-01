#!/usr/bin/env python3
"""Independent H theorem / U conditional reduction, no SG evaluation."""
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
PROOF_SHA = "90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f"
OLD = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md": "0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583",
}


def need(ok, why):
    if not ok:
        raise AssertionError(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def P(text):
    result = []
    for token in text.strip("()").split(","):
        token = token.strip()
        if token.isdigit():
            result.append((0, int(token)))
        else:
            m = re.fullmatch(r"d(?:([+-])(\d+))?", token)
            need(m is not None, "affine coordinate")
            result.append((1, 0 if m[1] is None else int(m[2]) * (1 if m[1] == "+" else -1)))
    return tuple(result)


def move(source, op):
    data = list(source)
    if op == "drop":
        return tuple(data[:-1])
    if op.startswith("D"):
        i = int(op[1:]) - 1
        need(0 <= i < len(data), "decrement index")
        a, b = data[i]
        need(a >= 0 and 3 * a + b > 0, "full-domain decrement positivity")
        data[i] = a, b - 1
        while data and data[0] == (0, 0):
            data.pop(0)
        return tuple(data)
    i, j = int(op[1]) - 1, int(op[2]) - 1
    need(j == i + 1 and j < len(data), "adjacent merge")
    data[i:j + 1] = [(data[i][0] + data[j][0], data[i][1] + data[j][1])]
    return tuple(data)


def complete(source):
    raw = {}
    for i, (a, b) in enumerate(source, 1):
        if a >= 0 and 3 * a + b > 0:
            op = "D" + str(i)
            raw[op] = move(source, op)
        else:
            need((a, b) == (0, 0), "varying legality")
    for i in range(1, len(source)):
        op = "M" + str(i) + str(i + 1)
        raw[op] = move(source, op)
    raw["drop"] = move(source, "drop")
    return raw


def disjoint(left, right):
    if len(left) != len(right):
        return {"reason": "different lengths"}
    candidate = None
    for (a, b), (c, e) in zip(left, right):
        if a == c:
            if b != e:
                return {"reason": "constant coordinate conflict"}
        else:
            value = Fraction(e - b, a - c)
            if candidate is not None and candidate != value:
                return {"reason": "inconsistent coordinate equations"}
            candidate = value
    need(candidate is not None, "unmerged identical rows")
    need(candidate.denominator != 1 or candidate < 3 or int(candidate) % 2 == 0, "collision inside odd d>=3")
    return {"reason": "sole candidate outside domain", "candidate": str(candidate)}


def word(source):
    need(all(a == 0 and b >= 0 for a, b in source), "fixed word input")
    return "".join("E" * b + "N" for a, b in source)


def read_rows(text, header):
    block = text.split(header, 1)[1].split("\n\n", 1)[0]
    return [[x.strip() for x in line.strip().strip("|").split("|")]
            for line in block.splitlines() if line.startswith("|") and not line.startswith("|---")]


def main():
    parser = argparse.ArgumentParser()
    for name in ["repo", "proof", "output"]:
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    target = Path(args.output)
    need(not target.exists(), "existing output")
    data = Path(args.proof).read_bytes()
    need(sha(data) == PROOF_SHA, "frozen mathematical input")
    text = data.decode()
    need(PIN in text, "proof fixed pin")
    sources = {}
    for name, expected in OLD.items():
        blob = subprocess.check_output(["git", "-C", args.repo, "show", PIN + ":research/" + name])
        need(sha(blob) == expected and expected in text, "fixed source bytes")
        sources[name] = blob.decode()
    transitions = accept = None
    for node in ast.parse(sources["crim4_family_automaton_check.py"]).body:
        if isinstance(node, ast.Assign):
            names = [x.id for x in node.targets if isinstance(x, ast.Name)]
            if "TRANSITIONS" in names:
                transitions = ast.literal_eval(node.value)
            if "ACCEPTING" in names:
                need(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                     and node.value.func.id == "frozenset" and len(node.value.args) == 1, "accepting-set literal")
                accept = set(ast.literal_eval(node.value.args[0]))
    need(len(transitions) == 17 and accept == {0, 1, 2, 4, 10, 14, 16}, "DFA data")

    def walk(letters, start=0):
        q = start
        for ch in letters:
            q = transitions[q]["EN".index(ch)]
        return q

    H = P("1,0,0,1,0,0,d,1,0")
    U = P("1,0,0,1,1,1,d,1,0")
    J = P("1,0,0,2,1,d,1,0")
    E = P("1,0,0,1,1,d+1,1,0")
    configs = {"H": (H, 13, 8, [["M12", "M23", "M34"], ["M45", "M56", "M67"], ["M89", "drop"]]),
               "U": (U, 15, 12, [["M12", "M23", "M34"], ["M89", "drop"]])}
    raw_tables, tables = {}, {}
    for name, (source, op_count, row_count, duplicates) in configs.items():
        raw = complete(source)
        grouped = {}
        for op, child in raw.items():
            grouped.setdefault(child, []).append(op)
        need(len(raw) == op_count and len(grouped) == row_count, "full table counts")
        need([ops for ops in grouped.values() if len(ops) > 1] == duplicates, "duplicate groups")
        info = "Exact value or one-move exclusion of one" if name == "H" else "Information relevant to exclusion of one"
        printed = read_rows(text, "| " + name + " operation(s) | Complete child | " + info + " |")
        seen = set()
        for row in printed:
            need(len(row) == 3, "printed table columns")
            ops = re.findall(r"D\d+|M\d+|drop", row[0])
            candidates = [s for s in re.findall(r"\(([^()]*)\)", row[1]) if "," in s]
            need(len(candidates) == 1, "printed child")
            child = P(candidates[0])
            need(child in grouped and grouped[child] == ops and child not in seen, "printed row mismatch")
            seen.add(child)
        need(seen == set(grouped), "all generated options displayed")
        pairs = [{"left": grouped[x], "right": grouped[y], **disjoint(x, y)} for x, y in combinations(grouped, 2)]
        section = text.split("### " + name + "\n", 1)[1]
        profile_rows = read_rows(section, "| Operation(s) | u | q | e | r=delta(r,EE) | v | s |")
        lookup = {row[0]: row for row in profile_rows}
        profiles, zeros = [], []
        for child, ops in grouped.items():
            variables = [i for i, (a, b) in enumerate(child) if a]
            need(len(variables) == 1 and child[variables[0]][0] == 1, "one variable E run")
            i = variables[0]
            u, v, exponent = word(child[:i]), "N" + word(child[i + 1:]), 3 + child[i][1]
            q = walk(u)
            r = walk("E" * exponent, q)
            final = walk(v, r)
            need(walk("EE", r) == r, "EE fixed seed")
            need(lookup[",".join(ops)] == [",".join(ops), u, str(q), str(exponent), str(r), v, str(final)], "profile identity mismatch")
            profiles.append({"operations": ops, "tuple": child, "u": u, "q": q, "least_exponent": exponent,
                             "r": r, "EE": walk("EE", r), "v": v, "final": final, "P": final in accept})
            if final in accept:
                zeros.append(ops[0])
        need(len(profiles) == len(lookup) == row_count, "profile completeness")
        expected_zero = {"H": ["D4", "D7", "D8", "M12", "M78", "M89"],
                         "U": ["D4", "D6", "D7", "D8", "M12", "M56", "M78", "M89"]}
        need(zeros == expected_zero[name], "exact zero inventory")
        tables[name] = {"source": source, "domain": "odd d>=3", "raw_count": len(raw), "row_count": len(grouped),
                        "pairs": pairs, "profiles": profiles, "zero_row_representatives": zeros}
        raw_tables[name] = raw

    aux = sources["CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md"]
    for fragment in ["Y_d(n)=(d,1^n,0)", "G(Y_d(n))=1", "If $\\mu$ is OAE", "G\\bigl(\\mu\\diamond Y_d(n)\\bigr)=1",
                     "d\\ge3\\text{ odd},\\ n\\ge1\\text{ odd}"]:
        need(fragment in aux, "exact BareY/S2Y source contract")
    old_v = sources["CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md"]
    need("V_d&=(1,0,1,0,d,1,0)" in old_v and "G(V_d)=G(J_d)=G(P3_d)=G(P4_d)" in old_v
         and "=G(T1_d)=G(T2_d)=G(T3_d)=G(T4_d)=1" in old_v and "d\\ge3\\text{ odd}" in old_v,
         "old exact V and its domain")
    prefix = P("1,1")
    bottom, total = [], 0
    for a, b in prefix:
        need(a == 0, "fixed OAE prefix")
        total += b
        bottom.append(total)
    top = list(reversed(bottom))
    columns = [sum(x >= i for x in top) for i in range(1, total + 1)]
    need(top == columns == [2, 1] and all(v % 2 == 0 for v in top[::2] + columns[::2]), "literal prefix OAE")
    need(word(prefix) == "ENEN", "exact prefix word")
    BareY, S2Y, OldV = P("d,1,0"), P("1,1,d,1,0"), P("1,0,1,0,d,1,0")
    need(prefix + BareY == S2Y, "exact prefix/suffix concatenation")
    edges = []
    for family, row, op, dest, reason in [
        ("H", "D1", "D1", BareY, "Old Lemma 2, unchanged odd d>=3, n=1"),
        ("H", "M45", "M12", OldV, "Old D6 terminal V, unchanged odd d>=3"),
        ("U", "D1", "D1", S2Y, "Old Theorem 3, exact OAE (1,1), n=1"),
        ("U", "D5", "D6", H, "new complete H=1, unchanged odd d>=3"),
    ]:
        source = raw_tables[family][row]
        need(move(source, op) == dest, "specified response identity")
        variable = [c for c in dest if c[0]]
        need(variable == [(1, 0)], "positive target domain unchanged")
        edges.append({"kind": "response", "family": family, "row": row, "source": source,
                      "operation": op, "target": dest, "target_value": 1, "justification": reason})
    R = P("1,1,0,1,1,1,d,1,0")
    need(move(R, "D2") == U, "R D2 orientation")
    edges.append({"kind": "orientation", "source": R, "operation": "D2", "target": U})
    need(raw_tables["U"]["M45"] == J and raw_tables["U"]["M67"] == E and J != E, "two exact residual tuples")
    Hcovered = {raw_tables["H"][op] for op in tables["H"]["zero_row_representatives"] + ["D1", "M45"]}
    Usettled = {raw_tables["U"][op] for op in tables["U"]["zero_row_representatives"] + ["D1", "D5"]}
    need(len(Hcovered) == tables["H"]["row_count"], "complete H mex partition")
    need(set(raw_tables["U"].values()) - Usettled == {J, E} and len(Usettled) == 10, "exact U residual partition")

    counts = {"complete_tables": 2, "positive_mex_proofs": 1, "conditional_mex_reductions": 1,
              "raw_operations": sum(t["raw_count"] for t in tables.values()),
              "within_table_rows": sum(t["row_count"] for t in tables.values()),
              "affine_pairs": sum(len(t["pairs"]) for t in tables.values()),
              "EE_profiles": sum(len(t["profiles"]) for t in tables.values()),
              "response_edges": 4, "orientation_edges": 1, "original_parent_increment": 0}
    need(counts["raw_operations"] == 28 and counts["within_table_rows"] == 20 and counts["affine_pairs"] == 94
         and counts["EE_profiles"] == 20 and len(edges) == 5, "scope counts")
    result = {
        "status": "PASS structural obligations; H mex and both directions of U equivalence reviewed in report",
        "fixed_commit": PIN, "proof_basename": Path(args.proof).name, "proof_sha256": PROOF_SHA,
        "script_sha256": sha(Path(__file__).read_bytes()), "source_sha256": OLD,
        "counts": counts, "tables": tables, "edges": edges,
        "S2Y_prefix": {"increments": prefix, "top_rows": top, "columns": columns, "word": word(prefix), "OAE": True,
                        "suffix": BareY, "parameter_domain": "unchanged odd d>=3 and fixed odd n=1"},
        "logical_partition": {"H": "six zeros plus two children with actual one-valued replies, so H=1",
                              "U": "eight zeros plus two children with actual one-valued replies, leaving exactly J and E",
                              "J": J, "E": E, "criterion": "U_d=1 iff J_d!=1 and E_d!=1, pointwise odd d>=3",
                              "negation": "U_d!=1 iff J_d=1 or E_d=1",
                              "uniform_scope": "U=1 on the entire domain requires both residual exclusions on that domain"},
        "nonclaims": ["U=1", "U!=2", "R=2", "exact J or E", "original D3 closure", "full R/Y table", "R2/Z3 or six-reply exploration"],
        "limits": ["No induction or parameter-one premise", "No SG evaluator, recursion, parameter sweep, old checker or CI",
                   "No author or fresh program/record input", "Previous B/T and main-obstruction acceptance not modified"],
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": counts, "result_sha256": sha(target.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
