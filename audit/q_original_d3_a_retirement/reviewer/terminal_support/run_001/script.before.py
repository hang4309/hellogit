#!/usr/bin/env python3
"""Independent two-table check; literal DFA data only, no SG evaluator."""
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
PROOF = "57547ae68363096547abf7863a68acbce818ecedbcdbc942b1e43e045a13bd7e"
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tuple_of(text):
    out = []
    for x in text.strip("()").split(","):
        x = x.strip()
        if x.isdigit():
            out.append((0, int(x)))
        else:
            m = re.fullmatch(r"d(?:([+-])(\d+))?", x)
            check(m is not None, "unknown coordinate")
            out.append((1, 0 if m[1] is None else int(m[2]) * (1 if m[1] == "+" else -1)))
    return tuple(out)


def act(source, op):
    x = list(source)
    if op == "drop":
        return tuple(x[:-1])
    if op.startswith("D"):
        i = int(op[1:]) - 1
        a, b = x[i]
        check(a >= 0 and 3 * a + b > 0, "illegal decrement on odd d>=3")
        x[i] = a, b - 1
        while x and x[0] == (0, 0):
            x.pop(0)
        return tuple(x)
    i, j = int(op[1]) - 1, int(op[2]) - 1
    check(j == i + 1 and 0 <= i < j < len(x), "merge indices")
    x[i:j + 1] = [(x[i][0] + x[j][0], x[i][1] + x[j][1])]
    return tuple(x)


def moves(source):
    raw = {}
    for i, (a, b) in enumerate(source, 1):
        if a >= 0 and 3 * a + b > 0:
            op = "D" + str(i)
            raw[op] = act(source, op)
        else:
            check((a, b) == (0, 0), "nonuniform legality")
    for i in range(1, len(source)):
        op = "M" + str(i) + str(i + 1)
        raw[op] = act(source, op)
    raw["drop"] = act(source, "drop")
    return raw


def distinct(left, right):
    if len(left) != len(right):
        return {"reason": "different lengths"}
    value = None
    for (a, b), (c, e) in zip(left, right):
        if a == c:
            if b != e:
                return {"reason": "constant contradiction"}
        else:
            candidate = Fraction(e - b, a - c)
            if value is not None and value != candidate:
                return {"reason": "inconsistent affine equations"}
            value = candidate
    check(value is not None, "identical rows not grouped")
    check(value.denominator != 1 or value < 3 or int(value) % 2 == 0, "collision in domain")
    return {"reason": "only solution outside odd d>=3", "solution": str(value)}


def fixed_word(source):
    check(all(a == 0 and b >= 0 for a, b in source), "nonconstant word part")
    return "".join("E" * b + "N" for a, b in source)


def rows_after(text, header):
    section = text.split(header, 1)[1].split("\n\n", 1)[0]
    return [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in section.splitlines() if line.startswith("|") and not line.startswith("|---")]


def main():
    p = argparse.ArgumentParser()
    for name in ["repo", "proof", "output"]:
        p.add_argument("--" + name, required=True)
    args = p.parse_args()
    target = Path(args.output)
    check(not target.exists(), "output exists")
    data = Path(args.proof).read_bytes()
    check(sha(data) == PROOF, "frozen proof hash")
    text = data.decode()
    old = {}
    for name, digest in SOURCES.items():
        b = subprocess.check_output(["git", "-C", args.repo, "show", PIN + ":research/" + name])
        check(sha(b) == digest and digest in text, "fixed source binding")
        old[name] = b.decode()
    transitions = accepting = None
    for node in ast.parse(old["crim4_family_automaton_check.py"]).body:
        if isinstance(node, ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, ast.Name)]
            if "TRANSITIONS" in names:
                transitions = ast.literal_eval(node.value)
            if "ACCEPTING" in names:
                check(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                      and node.value.func.id == "frozenset" and len(node.value.args) == 1, "accepting literal")
                accepting = set(ast.literal_eval(node.value.args[0]))
    check(len(transitions) == 17 and accepting == {0, 1, 2, 4, 10, 14, 16}, "DFA")
    embedded = text.split("```text", 1)[1].split("```", 1)[0].strip()
    check(ast.literal_eval(embedded) == transitions, "printed DFA is exact literal old data")

    def walk(word, start=0):
        q = start
        for letter in word:
            q = transitions[q]["EN".index(letter)]
        return q

    families = {"B": tuple_of("2,0,1,1,1,d,0"), "T": tuple_of("2,0,1,1,1,d,1,0")}
    expected = {"B": (12, 10, 45), "T": (14, 12, 66)}
    tables = {}
    generated = {}
    for name, source in families.items():
        raw = moves(source)
        grouped = {}
        for op, child in raw.items():
            grouped.setdefault(child, []).append(op)
        check((len(raw), len(grouped)) == expected[name][:2], "complete operation/row count")
        expected_dups = [["M12", "M23"], ["M67", "drop"]] if name == "B" else [["M12", "M23"], ["M78", "drop"]]
        check([ops for ops in grouped.values() if len(ops) > 1] == expected_dups, "only named duplicate groups")
        end_header = "Exact value" if name == "B" else "Exclusion of value one"
        printed = rows_after(text, "| " + name + " operation(s) | Complete child | " + end_header + " |")
        seen = set()
        for row in printed:
            check(len(row) == 3, "printed table columns")
            ops = re.findall(r"D\d+|M\d+|drop", row[0])
            candidates = [s for s in re.findall(r"\(([^()]*)\)", row[1]) if "," in s]
            check(len(candidates) == 1, "printed child")
            child = tuple_of(candidates[0])
            check(child in grouped and grouped[child] == ops and child not in seen, "printed/generated table mismatch")
            seen.add(child)
            if name == "B":
                check(row[2] == "0", "B claimed child value")
            elif ops[0] != "M78":
                check(row[2] == "Value 0", "T claimed zero row")
            else:
                check(row[2] == "D7 reaches B_d=1", "T nonzero row has specified reply")
        check(seen == set(grouped), "incomplete manuscript table")
        pairs = [{"left": grouped[x], "right": grouped[y], **distinct(x, y)} for x, y in combinations(grouped, 2)]
        check(len(pairs) == expected[name][2], "pair comparisons")
        profile_section = text.split("### " + name + " profiles", 1)[1]
        printed_profiles = rows_after(profile_section, "| Operation(s) | u | q | e | r=delta(r,EE) | v | s |")
        lookup = {row[0]: row for row in printed_profiles}
        profiles = []
        for child, ops in grouped.items():
            variable = [i for i, (a, b) in enumerate(child) if a]
            check(len(variable) == 1 and child[variable[0]][0] == 1, "one affine E run")
            i = variable[0]
            u, v = fixed_word(child[:i]), "N" + fixed_word(child[i + 1:])
            e = 3 + child[i][1]
            q, r = walk(u), walk("E" * e, walk(u))
            check(walk("EE", r) == r, "EE fixed identity")
            final = walk(v, r)
            check(lookup[",".join(ops)] == [",".join(ops), u, str(q), str(e), str(r), v, str(final)], "profile text mismatch")
            profiles.append({"operations": ops, "tuple": child, "u": u, "q": q, "least_exponent": e,
                             "r": r, "EE": walk("EE", r), "v": v, "final": final, "P": final in accepting})
        check(len(profiles) == len(lookup) == len(grouped), "all profiles covered")
        if name == "B":
            check(all(x["P"] for x in profiles), "B all-zero option proof")
        else:
            check([x["operations"] for x in profiles if not x["P"]] == [["M78", "drop"]], "sole T nonzero row")
        generated[name] = raw
        tables[name] = {"source": source, "domain": "odd d>=3", "raw_count": len(raw), "row_count": len(grouped),
                        "pair_comparisons": pairs, "profiles": profiles,
                        "proof": "all option values zero, hence B=1" if name == "B" else "eleven zero rows and H has option B=1, hence T=1"}

    Y = tuple_of("1,1,0,1,1,1,d,1,1")
    R = tuple_of("1,1,0,1,1,1,d,1,0")
    H = generated["T"]["drop"]
    edge_data = []
    for kind, source, operation, dest in [
        ("support reply", H, "D7", families["B"]),
        ("orientation", Y, "D9", R),
        ("orientation", R, "M12", families["T"]),
    ]:
        check(act(source, operation) == dest, "specified actual edge")
        edge_data.append({"kind": kind, "source": source, "operation": operation, "target": dest})
    check(H[-1] == (0, 1) and families["B"][-1] == (0, 0), "terminal zero retained in support reply")
    result = {
        "status": "PASS independent two-table structural checks; see report for mex logic and scope",
        "fixed_commit": PIN, "proof_basename": Path(args.proof).name, "proof_sha256": PROOF,
        "script_sha256": sha(Path(__file__).read_bytes()), "source_sha256": SOURCES,
        "tables": tables, "edges": edge_data,
        "counts": {"new_complete_tables": 2, "new_complete_mex_arguments": 2, "raw_operations": 26,
                   "within_table_rows": 22, "affine_pairs": 111, "EE_profiles": 22,
                   "support_reply_edges": 1, "orientation_edges": 2, "original_parent_increment": 0},
        "accepted_claims": ["B_d=1 and T_d=1 for odd d>=3", "R's M12 child is T=1 and therefore avoids two"],
        "nonclaims": ["R=2", "R!=2", "exact Y", "original D3 closure", "R full table", "any R2/Z3 exploration"],
        "limits": ["No old positive value input", "No induction or B1/T1 base", "No SG, recursion, parameter sweep, old checker, CI",
                   "No author or fresh program/record input"],
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "counts": result["counts"], "result_sha256": sha(target.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
