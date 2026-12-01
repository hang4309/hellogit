#!/usr/bin/env python3
"""Independent one-table symbolic verification; no SG evaluation or sweeps."""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

PIN = "6154612f14970fc488489487e0212fc006cff3ec"
PROOF_SHA256 = "47116e5f112176bca88926ba468ab972e66340105c1f9c7c4caf4bf795e97f49"
OLD = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_D4_U2_OBSTRUCTION.md": "20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975",
    "CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md": "033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876",
}


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class L:
    slope: int
    offset: int

    def value(self, d):
        return self.slope * d + self.offset

    def shifted(self, amount):
        return L(self.slope, self.offset + self.slope * amount)


def pos(source):
    out = []
    for token in source.strip("()").split(","):
        token = token.strip()
        if re.fullmatch(r"\d+", token):
            out.append(L(0, int(token)))
        else:
            m = re.fullmatch(r"d(?:([+-])(\d+))?", token)
            need(m is not None, "unexpected coordinate: " + token)
            out.append(L(1, 0 if m[1] is None else int(m[2]) * (1 if m[1] == "+" else -1)))
    return tuple(out)


def pair_data(obj):
    if isinstance(obj, L):
        return [obj.slope, obj.offset]
    raise TypeError(type(obj).__name__)


def at(source, d):
    return tuple(L(0, x.value(d)) for x in source)


def shift(source, amount):
    return tuple(x.shifted(amount) for x in source)


def action(source, label, lower=3):
    out = list(source)
    if label == "drop":
        need(len(out) > 0, "empty drop")
        return tuple(out[:-1])
    if label[0] == "D":
        i = int(label[1:]) - 1
        need(0 <= i < len(out), "decrement index")
        c = out[i]
        need(c.slope >= 0 and c.value(lower) > 0, "decrement not positive on entire domain")
        out[i] = L(c.slope, c.offset - 1)
        while out and out[0] == L(0, 0):
            out.pop(0)
        return tuple(out)
    need(re.fullmatch(r"M[1-8][2-9]", label) is not None, "invalid merge label")
    i, j = int(label[1]) - 1, int(label[2]) - 1
    need(j == i + 1 and j < len(out), "merge indices")
    out[i:j + 1] = [L(out[i].slope + out[j].slope, out[i].offset + out[j].offset)]
    return tuple(out)


def enumerate_f(source):
    raw = {}
    for i, coordinate in enumerate(source, 1):
        if coordinate.value(3) > 0 and coordinate.slope >= 0:
            op = "D" + str(i)
            raw[op] = action(source, op)
        else:
            need(coordinate == L(0, 0), "nonuniform move domain")
    for i in range(1, len(source)):
        op = "M" + str(i) + str(i + 1)
        raw[op] = action(source, op)
    raw["drop"] = action(source, "drop")
    return raw


def equation_result(left, right):
    if len(left) != len(right):
        return {"reason": "length mismatch"}
    candidate = None
    for x, y in zip(left, right):
        a, b = x.slope - y.slope, x.offset - y.offset
        if a == 0:
            if b:
                return {"reason": "constant-coordinate contradiction"}
        else:
            q = Fraction(-b, a)
            if candidate is not None and candidate != q:
                return {"reason": "incompatible affine equations"}
            candidate = q
    need(candidate is not None, "duplicate nominally distinct rows")
    need(candidate.denominator != 1 or candidate < 3 or int(candidate) % 2 == 0,
         "collision at odd d>=3: " + str(candidate))
    return {"reason": "only affine solution outside the domain", "candidate": str(candidate)}


def word(source):
    need(all(c.slope == 0 and c.offset >= 0 for c in source), "nonconstant word request")
    return "".join("E" * c.offset + "N" for c in source)


def table_after(text, header):
    block = text.split(header, 1)[1].split("\n\n", 1)[0]
    rows = []
    for line in block.splitlines():
        if line.startswith("|") and not line.startswith("|---"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--proof", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    out = Path(args.output)
    need(not out.exists(), "output already exists")
    proof_bytes = Path(args.proof).read_bytes()
    need(sha(proof_bytes) == PROOF_SHA256, "proof digest")
    proof = proof_bytes.decode()
    need(PIN in proof, "fixed pin in proof")
    sources = {}
    for name, digest in OLD.items():
        blob = subprocess.check_output(["git", "-C", args.repo, "show", PIN + ":research/" + name])
        need(sha(blob) == digest and digest in proof, "source byte binding: " + name)
        sources[name] = blob.decode()

    transition = None
    accept = None
    for node in ast.parse(sources["crim4_family_automaton_check.py"]).body:
        if isinstance(node, ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, ast.Name)]
            if "TRANSITIONS" in names:
                transition = ast.literal_eval(node.value)
            if "ACCEPTING" in names:
                need(isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                     and node.value.func.id == "frozenset" and len(node.value.args) == 1,
                     "literal accepting data")
                accept = set(ast.literal_eval(node.value.args[0]))
    need(len(transition) == 17 and accept == {0, 1, 2, 4, 10, 14, 16}, "DFA constants")

    def walk(text, start=0):
        q = start
        for ch in text:
            need(ch in "EN", "word alphabet")
            q = transition[q]["EN".index(ch)]
        return q

    F = pos("1,0,0,0,1,1,d,1")
    raw = enumerate_f(F)
    grouped = {}
    for op, child in raw.items():
        grouped.setdefault(child, []).append(op)
    need(len(raw) == 13 and len(grouped) == 10, "generated full table counts")
    need([ops for ops in grouped.values() if len(ops) > 1] == [["M12", "M23", "M34", "M45"]], "only duplicate group")
    printed = {}
    for row in table_after(proof, "| Operation(s) in F | Complete child | DFA state | Exact value or actual reply excluding two |"):
        need(len(row) == 4, "F printed columns")
        ops = re.findall(r"D\d+|M\d+|drop", row[0])
        ts = [x for x in re.findall(r"\(([^()]*)\)", row[1]) if "," in x]
        need(len(ts) == 1, "printed tuple extraction")
        child = pos(ts[0])
        need(child in grouped and grouped[child] == ops, "complete child/group mismatch")
        need(child not in printed, "duplicate printed row")
        printed[child] = int(row[2])
    need(set(printed) == set(grouped), "printed table incomplete")
    pairs = [{"left": grouped[x], "right": grouped[y], **equation_result(x, y)}
             for x, y in combinations(grouped, 2)]
    need(len(pairs) == 45, "pair count")

    published_profiles = {}
    for row in table_after(proof, "| F operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |"):
        need(len(row) == 8, "profile columns")
        published_profiles[row[0]] = row
    profiles = []
    zero_rows = []
    for child, ops in grouped.items():
        variable = [i for i, c in enumerate(child) if c.slope]
        need(len(variable) == 1 and child[variable[0]].slope == 1, "single affine run")
        i = variable[0]
        u, v = word(child[:i]), "N" + word(child[i + 1:])
        exponent = child[i].value(3)
        need(exponent >= 0, "least exponent")
        q = walk(u)
        seed = walk("E" * exponent, q)
        ee = walk("EE", seed)
        final = walk(v, seed)
        need(ee == seed, "EE fixed point fails")
        row = [",".join(ops), "`" + u + "`", str(q), str(exponent), str(seed), str(ee), "`" + v + "`", str(final)]
        need(published_profiles[row[0]] == row and printed[child] == final, "published profile/state mismatch")
        if final in accept:
            zero_rows.append(ops[0])
        profiles.append({"operations": ops, "tuple": child, "u": u, "q": q,
                         "least_exponent": exponent, "seed": seed, "EE": ee,
                         "v": v, "final": final, "P": final in accept})
    need(len(profiles) == len(published_profiles) == 10, "profile inventory")
    need(zero_rows == ["D1", "D5", "D6", "D8", "M56", "M78"], "six zero rows")

    # Exact old assertions were read directly; guards below bind the statements,
    # not just their filenames. No transitive old checker is run.
    part_ii = sources["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"].split("## Part II.", 1)[1].split("## Part III.", 1)[0]
    statement = part_ii.split("### Statement", 1)[1].split("### Dependencies", 1)[0]
    need("For every positive c, put A_c=(1,1,1,1,c)." in statement
         and "G(A_c)=2\\quad(c\\text{ even})" in statement and "\\tag" not in statement,
         "actual unnumbered Four Part II Statement")
    obstruction = sources["CRIM4_Q_D4_U2_OBSTRUCTION.md"]
    for text in ["B^{gap}_d&=(1,0,0,1,1,d,1)", "G(B^{gap}_d)=1", "d\\ge3\\text{ odd}",
                 "G(1,0,0,0,1,c,1)=1\\quad(c\\ge2\\text{ even})", "E(c)=(1,0,0,0,1,c)",
                 "At c=1 the option values are exactly `(0,0,0,1,0,3)`, whose mex is 2.",
                 "G(E(c))=2\\ (c\\text{ odd})"]:
        need(text in obstruction, "old positive contract text: " + text)

    F1 = at(F, 1)
    lengths = []
    total = 0
    for x in F1:
        total += x.offset
        lengths.append(total)
    need(lengths == [1, 1, 1, 1, 2, 3, 4, 5], "actual F1 rows")
    heights = [sum(row >= j for row in lengths) for j in range(1, total + 1)]
    conjugate_rows = list(reversed(heights))
    increments = [conjugate_rows[0]] + [b - a for a, b in zip(conjugate_rows, conjugate_rows[1:])]
    conjugate = tuple(L(0, x) for x in increments)
    need(conjugate_rows == [1, 2, 3, 4, 8] and conjugate == pos("1,1,1,1,4"), "actual conjugate increments")
    fw, cw = word(F1), word(conjugate)
    need(fw[::-1].translate(str.maketrans("EN", "NE")) == cw, "fixed word conjugacy")
    need(fw in proof and cw in proof, "printed fixed words")
    need(increments[-1] > 0 and increments[-1] % 2 == 0, "Four positive-even domain")

    bgap = pos("1,0,0,1,1,d,1")
    even_target = pos("1,0,0,0,1,d+1,1")
    E1 = pos("1,0,0,0,1,1")
    need(raw["M12"] == bgap and raw["M67"] == even_target, "two exact one rows")
    # Exact affine image of d=3+2n has the displayed minimum and parity.
    domains = [
        {"contract": "Four Part II Statement", "parameter": "fixed c=4", "minimum": 4, "parity": "even", "value": 2},
        {"contract": "Bgap equation (1)", "parameter": "d", "minimum": 3, "parity": "odd", "value": 1},
        {"contract": "V equation (2)", "parameter": "d+1", "minimum": 4, "parity": "even", "old_lower_bound": 2, "value": 1},
        {"contract": "E equation (3) actual c=1", "parameter": "fixed c=1", "minimum": 1, "parity": "odd", "value": 2},
    ]
    need(bgap[5].slope == 1 and bgap[5].value(3) == 3, "Bgap domain")
    need(even_target[5].slope == 1 and even_target[5].value(3) == 4 and 4 >= 2, "V domain")

    A, U = pos("1,1,0,0,1,1,d,1,1"), pos("1,0,0,0,1,1,d,1,1")
    edges = []
    for label, source, op, target, purpose in [
        ("A-local D2", A, "D2", U, "identify A residual source"),
        ("actual U reply", U, "drop", F, "same odd d>=3, new established F=2"),
        ("central F reply", raw["D7"], "D7", shift(F, -2), "strictly smaller positive odd F parameter"),
        ("terminal F reply", raw["drop"], "drop", E1, "fixed actual old E(1)=2"),
    ]:
        need(action(source, op) == target, "specified edge mismatch: " + label)
        edges.append({"label": label, "source": source, "operation": op, "target": target, "purpose": purpose})
    need(len(edges) == 4, "specified edges count")
    need(raw["D7"][6].value(3) == 2 and shift(F, -2)[6].value(3) == 1, "d=3 central endpoint")
    need(at(shift(F, -2), 3) == F1, "first induction target is actual F1")
    rank, smaller = (Fraction(1, 2), Fraction(-1, 2)), (Fraction(1, 2), Fraction(-3, 2))
    need(rank[0] == smaller[0] and rank[1] - smaller[1] == 1 and sum(rank) == 0, "rank/base identity")
    exact_one_rows = ["M12,M23,M34,M45", "M67"]
    excluded_by_reply = ["D7", "drop"]
    need(len(zero_rows) + len(exact_one_rows) + len(excluded_by_reply) == len(grouped), "complete induction mex partition")

    old_a = sources["CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md"]
    old_named = re.search(r"\\mathcal N_d=\\\{([^}]*)\\\}", old_a)
    need(old_named is not None, "accepted noncentral set")
    names = old_named[1].split(",")
    need(names == ["U2_d", "U6_d", "U8_d", "V12_d", "V56_d", "V67_d", "V78_d", "V89_d"], "old eight names")
    old_d2 = [row for row in table_after(old_a, "| A operation(s) | Complete child | DFA state | Exact information relevant to exclusion of two |") if row[0] == "D2"]
    need(len(old_d2) == 1 and "U2_d=(1,0,0,0,1,1,d,1,1)" == old_d2[0][1], "accepted actual A D2 identity")
    remaining = ["D6", "D7", "D8", "M12", "M56", "M67", "M78", "M89"]
    noncentral = [op for op in remaining if op != "D7"]
    need("`" + ", ".join(remaining) + "`" in proof, "printed eight residuals")
    need(len(names) - 1 == len(noncentral) == 7 and len(remaining) == 8, "9 to 8 / 8 to 7 accounting")
    AC2 = pos("1,1,0,0,1,1,2,1,1")
    need(AC2 != at(raw["D7"], 3) and len(AC2) == 9 and len(at(raw["D7"], 3)) == 8,
         "A boundary confused with F central child")
    need("15/18" in old_a and "14/18" in old_a, "inherited parent ledger")

    result = {
        "status": "PASS bounded structural checks; induction and scope reviewed separately in report",
        "fixed_commit": PIN, "proof_basename": Path(args.proof).name, "proof_sha256": PROOF_SHA256,
        "script_sha256": sha(Path(__file__).read_bytes()), "source_sha256": OLD,
        "counts": {"new_complete_tables": 1, "raw_operations": len(raw), "rows": len(grouped),
                   "affine_pairs": len(pairs), "EE_profiles": len(profiles), "specified_edges": len(edges),
                   "fixed_conjugacies": 1, "new_exact_families": 1, "new_original_parent_closures": 0},
        "profiles": profiles, "pair_equations": pairs, "specified_edges": edges,
        "positive_contract_calls": domains,
        "F1": {"tuple": F1, "bottom_to_top_rows": lengths, "conjugate_bottom_to_top_rows": conjugate_rows,
               "conjugate_tuple": conjugate, "word": fw, "conjugate_word": cw, "value": 2},
        "induction": {"domain": "all positive odd d", "table_domain": "odd d>=3", "base": "actual F1=2 by Four(c=4)",
                      "rank": [str(x) for x in rank], "target_rank": [str(x) for x in smaller], "decrease": 1,
                      "central_at_d3": at(raw["D7"], 3), "first_target": F1,
                      "zeros": zero_rows, "ones": exact_one_rows, "exclusions_by_value_two_reply": excluded_by_reply,
                      "conclusion": "0 and 1 are actual option values; all ten rows avoid 2; F=2"},
        "A_application": {"source": A, "child": U, "new_closed_row": "D2", "U_domain": "odd d>=3",
                          "U_conclusion": "U!=2 only", "pointwise_remaining": remaining,
                          "whole_domain_noncentral_remaining": noncentral, "unchanged_fixed_boundary": AC2,
                          "parent_ledger": {"odd_d_ge5": "15/18", "d3": "14/18"}, "parent_increment": 0},
        "limits": ["No U exact value or U table", "No A=2", "No original D3 closure", "No SG evaluation",
                   "No recursive tree or parameter sweep", "No author/fresh program or observations",
                   "No old checker or CI", "No new F1 table or fixed mex"],
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=pair_data) + "\n")
    print(json.dumps({"status": result["status"], "counts": result["counts"],
                      "result_sha256": sha(out.read_bytes())}, sort_keys=True))


if __name__ == "__main__":
    main()
