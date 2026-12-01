#!/usr/bin/env python3
"""Independent, nonrecursive symbolic verification of the frozen O-M89 package.

Only seven explicitly named new one-layer tables, two inherited tables,
literal edges, affine domains/equalities, and DFA seed/EE identities are used.
There is no SG evaluator, game-tree expansion, parameter sweep, or execution
or import of repository Python. Old mathematical contracts are explicit inputs.
"""
import argparse
import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

COMMIT = "714b1451054e5e84dd2c3aa5712091d54ca929b8"
PROOFS = {
    "CRIM4_Q_O_M89_FIXED_ENDPOINTS.md": (
        "e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b",
        "om89_fixed_endpoints/CRIM4_Q_O_M89_FIXED_ENDPOINTS.md"),
    "CRIM4_Q_O_M89_EVEN_SUPPORT.md": (
        "c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0",
        "om89_draft/m23_candidate/CRIM4_Q_O_M89_EVEN_SUPPORT.md"),
    "CRIM4_Q_O_M89_REPLY_TWO.md": (
        "e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c",
        "om89_draft/CRIM4_Q_O_M89_REPLY_TWO.md"),
}

def need(condition, detail):
    if not condition:
        raise AssertionError(detail)

def aff(token):
    token = str(token).replace(" ", "").replace("c", "x").replace("d", "x")
    if "x" not in token:
        return (0, int(token))
    need(re.fullmatch(r"x(?:[+-]\d+)?", token), ("bad affine token", token))
    return (1, int(token[1:] or "0"))

def pos(text):
    return tuple(aff(t) for t in text.strip("() ").split(","))

def fmt(p):
    def one(z):
        a, b = z
        if a == 0:
            return str(b)
        return ("x" if a == 1 else str(a) + "x") + (f"{b:+d}" if b else "")
    return "(" + ",".join(one(z) for z in p) + ")"

def substitute(p, parameter):
    u, v = parameter
    return tuple((a*u, a*v+b) for a, b in p)

def at(p, x):
    return tuple(a*x+b for a, b in p)

def move(p, label, minimum):
    q = list(p)
    if label.startswith("D"):
        i = int(label[1:])-1
        a, b = q[i]
        need(a >= 0 and a*minimum+b > 0, ("illegal decrement", fmt(p), label))
        q[i] = (a, b-1)
        while q and q[0] == (0, 0):
            q.pop(0)
        need(not q or q[0][0]*minimum+q[0][1] > 0,
             ("endpoint-dependent leading trimming", fmt(p), label))
    elif label.startswith("M"):
        i, j = int(label[1])-1, int(label[2])-1
        need(j == i+1 and j < len(q), ("nonadjacent merge", label))
        q[i:j+1] = [(q[i][0]+q[j][0], q[i][1]+q[j][1])]
    else:
        need(label == "drop" and q, ("illegal drop", label))
        q.pop()
    return tuple(q)

def options(p, minimum):
    result = {}
    for i, (a, b) in enumerate(p, 1):
        need(a >= 0 and a*minimum+b >= 0, ("invalid source", fmt(p)))
        if a*minimum+b > 0:
            result[f"D{i}"] = move(p, f"D{i}", minimum)
        else:
            need((a, b) == (0, 0), "positive-operation domain must be split")
    for i in range(1, len(p)):
        label = f"M{i}{i+1}"
        result[label] = move(p, label, minimum)
    result["drop"] = move(p, "drop", minimum)
    return result

def possible_equality(p, q, minimum, fixed):
    if len(p) != len(q):
        return False
    candidate = None
    for (a, b), (c, d) in zip(p, q):
        if a == c:
            if b != d:
                return False
        else:
            v = Fraction(d-b, a-c)
            if candidate is not None and candidate != v:
                return False
            candidate = v
    if candidate is None:
        return True
    return (candidate == 0 if fixed else
            candidate.denominator == 1 and candidate >= minimum and
            (candidate-minimum) % 2 == 0)

def section(text, start, end=None):
    i = text.index(start)
    return text[i:text.index(end, i+len(start))] if end else text[i:]

def operation_names(label):
    names = re.findall(r"D\d+|M\d\d|drop", label)
    if not names and "Delete final" in label:
        names = ["drop"]
    return names

def markdown_rows(text):
    out = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        names = operation_names(cells[0])
        if names:
            out.append((tuple(names), cells))
    return out

def tuple_in_cell(cell):
    for found in re.findall(r"\(([^()]*,[^()]*)\)", cell):
        if re.fullmatch(r"[0-9cdx,+\-\s]+", found):
            return pos(found)
    raise AssertionError(("no complete tuple", cell))

def canonical(p):
    need(all(a == 0 and b >= 0 for a, b in p), "fixed word expected")
    return "".join("E"*b+"N" for a, b in p)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--proof-dir", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    base, output = Path(args.proof_dir), Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    docs, bindings, old = {}, {}, {}
    for name, (digest, relative) in PROOFS.items():
        paths = [base/name, base/relative]
        path = next((p for p in paths if p.is_file()), None)
        need(path is not None, ("missing frozen proof", name))
        data = path.read_bytes()
        need(sha256(data).hexdigest() == digest, ("frozen hash mismatch", name))
        bindings[name] = digest
        docs[name] = data.decode()

    def source(name):
        need(re.fullmatch(r"[A-Za-z0-9_]+\.(?:md|py)", name), "bad source basename")
        if name not in old:
            data = subprocess.check_output(
                ["git", "-C", args.repo, "show", COMMIT+":research/"+name])
            bindings["research/"+name] = sha256(data).hexdigest()
            old[name] = data.decode()
        return old[name]

    # Every source hash publicly tabulated in either frozen manuscript is checked.
    hash_claims = 0
    for document in docs.values():
        for line in document.splitlines():
            m = re.search(r"\|\s*`?(CRIM4_[A-Z0-9_]+\.md|crim4_family_automaton_check\.py)`?\s*\|\s*`?([0-9a-f]{64})", line)
            if m:
                name, digest = m.groups()
                if name not in PROOFS:
                    source(name)
                key = name if name in PROOFS else "research/"+name
                need(bindings[key] == digest, ("public source hash mismatch", name))
                hash_claims += 1

    dfa_source = source("crim4_family_automaton_check.py")
    trans = ast.literal_eval(re.search(r"(?ms)^TRANSITIONS = (\(.*?^\))", dfa_source)[1])
    accepting = ast.literal_eval(re.search(r"(?m)^ACCEPTING = frozenset\((\{[^\n]+\})\)", dfa_source)[1])
    need(len(trans) == 17 and accepting == {0,1,2,4,10,14,16}, "DFA dimensions/set")

    def delta(state, word):
        for ch in word:
            need(ch in "EN", "invalid letter")
            state = trans[state][ch == "N"]
        return state

    endpoints, even, main_doc = (docs[n] for n in PROOFS)
    specs = {
        "Q2": ("2,0,0,2,2", 0, endpoints, "## 2.", "## 3.", None),
        "R1": ("2,0,0,0,1,2", 0, endpoints, "## 3.", "## 4.", None),
        "H": ("3,0,0,0,x,2", 2, even, "## 2.", "## 3.", "### H_c="),
        "L": ("1,2,0,0,0,x,2", 2, even, "## 3.", "### 3.1", "### L_c="),
        "S": ("3,0,0,1,x,2", 3, main_doc, "## 2.", "## 3.", "### S="),
        "W": ("1,2,0,0,1,x,2", 3, main_doc, "## 3.", "## 4.", "### W="),
        "V": ("1,1,1,0,0,1,x,2", 3, main_doc, "## 4.", "## 5.", "### V="),
    }
    tables, table_results = {}, {}
    for name, (parent, minimum, document, start, end, profile_heading) in specs.items():
        p = pos(parent)
        raw = options(p, minimum)
        grouped = defaultdict(list)
        for label, child in raw.items():
            grouped[child].append(label)
        claimed_rows = markdown_rows(section(document, start, end))
        claimed = {tuple(sorted(labels)): tuple_in_cell(cells[1]) for labels, cells in claimed_rows}
        actual = {tuple(sorted(labels)): child for child, labels in grouped.items()}
        need(claimed == actual, ("table mismatch", name, claimed, actual))
        pairs = list(combinations(grouped, 2))
        need(not any(possible_equality(p, q, minimum, minimum == 0) for p, q in pairs),
             ("unlisted whole-domain collision", name))
        profiles = {}
        if profile_heading:
            block = section(document, profile_heading)
            next_heading = re.search(r"\n#{2,3} ", block[len(profile_heading):])
            if next_heading:
                block = block[:len(profile_heading)+next_heading.start()]
            for labels, cells in markdown_rows(block):
                profiles[tuple(sorted(labels))] = cells[1:]
            need(set(profiles) == set(actual), ("profile coverage", name))
        row_results = []
        for child, labels in grouped.items():
            key = tuple(sorted(labels))
            if profile_heading:
                indices = [i for i, (a, b) in enumerate(child) if a]
                need(len(indices) == 1 and child[indices[0]][0] == 1, "one affine E run")
                i = indices[0]
                u, v = canonical(child[:i]), "N"+canonical(child[i+1:])
                seed = minimum+child[i][1]
                need(seed >= 0, "negative seed exponent")
                q, r = delta(0, u), delta(delta(0, u), "E"*seed)
                ee, final = delta(r, "EE"), delta(r, v)
                need(r == ee, ("EE transient", name, labels, r, ee))
                observed = [u, str(q), str(seed), str(r), str(ee), v, str(final)]
                need(profiles[key] == observed, ("profile mismatch", name, labels, profiles[key], observed))
                profile = dict(zip(["u","q","seed","r","EE(r)","v","final"], observed))
            else:
                word = canonical(child)
                final = delta(0, word)
                cells = next(cells for labs, cells in claimed_rows if tuple(sorted(labs)) == key)
                need(cells[2] == word and int(cells[3]) == final, ("fixed DFA row", name, labels))
                profile = {"word": word, "final": final}
            row_results.append({"operations": labels, "child": fmt(child), "dfa": profile})
        tables[name] = {"parent": p, "minimum": minimum, "raw": raw, "grouped": grouped}
        table_results[name] = {"parent": fmt(p), "minimum": minimum,
                               "step": 0 if minimum == 0 else 2,
                               "raw_operations": len(raw), "rows": len(grouped),
                               "affine_pairs": len(pairs), "extra_collisions": [], "children": row_results}

    contracts = {}
    contract_records = []
    domain_calls, edges, mexes = [], [], []

    def contract(name, tuple_text, value, minimum, parity, source_name=None, location=None, anchors=()):
        if source_name:
            text = source(source_name)
            for anchor in anchors:
                need(re.sub(r"\s+", "", anchor) in re.sub(r"\s+", "", text),
                     ("old contract anchor missing", name, anchor))
        item = {"tuple": pos(tuple_text), "value": value, "minimum": minimum, "parity": parity,
                "source": source_name, "location": location}
        contracts[name] = item
        contract_records.append({**item, "name": name, "tuple": fmt(item["tuple"])})

    contract("T2", "1,0,0,x,2", 1, 2, 0, "CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md", "§2 (2)",
             [r"G(T_{2,c})=1\quad(c\ge2\text{ even})"])
    contract("oldL2", "2,0,0,2,1", 1, None, None, "CRIM4_Q_O_M23_M67_SHARED_REPLY.md", "§2 (4)", ["G(L_2)=1"])
    contract("Jodd", "2,0,0,0,x", 1, 1, 1, "CRIM4_Q_D4_CGAP_OBSTRUCTION.md", "§2 (5)",
             [r"G(J_d)=1\quad(d\ge1\text{ odd})"])
    contract("oldQ", "2,0,0,x,2", 2, 4, 0, "CRIM4_Q_O_M23_M67_SHARED_REPLY.md", "§6.2 (12)",
             [r"G(Q_c)=2\quad(c\ge4\text{ even})"])
    contract("oldR", "2,0,0,0,x,2", 2, 3, 1, "CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md", "§2 (2)",
             [r"G(R_d)=2\quad(d\ge3\text{ odd})"])
    contract("Ezero", "3,0,0,0,x,0", 1, 2, 0, "CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md", "§3 (3), c=d-1",
             ["E_d=(3,0,0,0,d-1,0)", r"G(E_d)=1\quad(d\ge3\text{ odd})"])
    contract("T3", "1,0,0,0,x,2", 2, 2, 0, "CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md", "§3 (3)",
             [r"G(T_{3,c})=2\quad(c\ge2\text{ even})"])
    contract("Modd", "1,2,0,0,0,x,1", 2, 1, 1, "CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md", "§5 (5)-(6)",
             ["M_1=(1,2,0,0,0,1,1)", r"G(M_d)=2\quad(d\ge1\text{ odd})"])
    contract("shortR", "2,0,0,0,x", 2, 2, 0, "CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md", "§2 (2)",
             [r"G(R_c)=2,\qquad G(L_c)=1\qquad(c\ge2\text{ even})"])
    contract("Jtwo", "1,0,0,1,x,2", 2, 3, 1, "CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md", "§2 (2)",
             ["J_d&=(1,0,0,1,d,2)", r"G(J_d)=2\quad(d\ge3\text{ odd})"])
    contract("Ftwo", "1,2,0,1,x", 2, 3, 1, "CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md", "§4.2 (7)",
             [r"G(F_d)=2\qquad(d\ge3\text{ odd})"])
    contract("Zone", "3,0,0,1,x,0", 1, 3, 1, "CRIM4_Q_D4_O_TERMINAL_REPLY.md", "§2.2 (3)",
             [r"G(Z^1_d)=1\qquad(d\ge3\text{ odd})"])
    contract("Ktwo", "1,1,0,0,0,1,x,1", 2, 3, 1, "CRIM4_Q_D4_O_D3_REPLY.md", "§5 and (1)",
             ["K^{O3}_d=(1,1,0,0,0,1,d,1)", "G(K^{O3}_d)=2"])
    contract("Bterm", "1,0,1,0,0,x,2", 2, 2, 0, "CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md", "§4 (5)",
             [r"G(B_c)=2\quad(c\ge2\text{ even})"])
    contract("Bshort", "2,1,0,0,1,x", 2, 3, 1, "CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md", "§4 and (1)",
             ["B_d=(2,1,0,0,1,d)", "G(B_d)=2"])

    def apply_contract(p, cname, parameter, minimum, context):
        c = contracts[cname]
        need(substitute(c["tuple"], parameter) == p, ("contract tuple mismatch", context, cname, fmt(p)))
        a, b = parameter
        image_min = a*minimum+b
        if c["minimum"] is not None:
            need(a >= 0 and image_min >= c["minimum"] and image_min % 2 == c["parity"],
                 ("contract outside exact domain", context, cname, parameter, minimum))
            domain_calls.append({"context": context, "contract": cname, "parameter": [a,b],
                                 "source_minimum": minimum, "image_minimum": image_min,
                                 "image_step": 0 if minimum == 0 else 2*a,
                                 "required_minimum": c["minimum"], "required_parity": c["parity"]})
        return c["value"]

    def edge(p, operation, target, minimum, context, group):
        actual = move(p, operation, minimum)
        need(actual == target, ("wrong reply", context, operation, fmt(actual), fmt(target)))
        edges.append({"context": context, "group": group, "source": fmt(p),
                      "operation": operation, "target": fmt(target), "minimum": minimum})
        return actual

    def assess(name, goal, evidence, group, prove=True):
        t = tables[name]
        exact_values, unique_twos = set(), []
        for result, (p, labels) in zip(table_results[name]["children"], t["grouped"].items()):
            label, minimum = labels[0], t["minimum"]
            final = int(result["dfa"]["final"])
            if label not in evidence:
                need(final in accepting, ("unjustified row", name, label, final))
                result["proof"] = {"kind": "DFA_zero", "exact_value": 0}
                exact_values.add(0)
                continue
            kind, cname, parameter, *reply = evidence[label]
            target = substitute(contracts[cname]["tuple"], parameter)
            if kind == "reply":
                edge(p, reply[0], target, minimum, name+" "+label, group)
                value = apply_contract(target, cname, parameter, minimum, name+" "+label)
                need(value == goal, ("wrong excluded value", name, label, value))
                result["proof"] = {"kind": "legal_reply", "contract": cname, "parameter": parameter,
                                   "reply": reply[0], "target": fmt(target), "excluded_value": value}
            else:
                need(kind == "exact", ("bad evidence type", kind))
                value = apply_contract(p, cname, parameter, minimum, name+" "+label)
                need(value == 0 or final not in accepting, ("positive/P inconsistency", name, label))
                result["proof"] = {"kind": "exact_contract", "contract": cname,
                                   "parameter": parameter, "exact_value": value}
                exact_values.add(value)
                if value == 2:
                    unique_twos.append(label)
                need(not prove or value != goal, ("mex value occurs", name, label))
        need(set(evidence) <= {labels[0] for labels in t["grouped"].values()}, "unused justification")
        if prove:
            need(set(range(goal)) <= exact_values, ("missing mex witness", name, exact_values))
            mexes.append({"family": name, "value": goal, "exact_witness_values": sorted(exact_values),
                          "all_options_exclude": goal})
            contract(name, fmt(t["parent"]), goal, None if t["minimum"] == 0 else t["minimum"],
                     None if t["minimum"] == 0 else t["minimum"] % 2, location="new complete mex")
        else:
            need(name == "V" and unique_twos == ["M23"], ("unique two claim", unique_twos))

    X = (1,0)
    assess("Q2", 2, {"D1":("exact","T2",(0,2)), "D5":("exact","oldL2",(0,0))}, "fixed")
    assess("R1", 2, {"M56":("exact","Jodd",(0,3)), "drop":("exact","Jodd",(0,1))}, "fixed")
    assemblies = []
    for new, endpoint, inherited, first in [("Qeven","Q2","oldQ",2), ("Rodd","R1","oldR",1)]:
        template = contracts[inherited]["tuple"]
        need(substitute(template, (0,first)) == contracts[endpoint]["tuple"], "endpoint assembly tuple")
        need(contracts[inherited]["minimum"] == first+2, "gap in assembled progression")
        need(contracts[inherited]["parity"] == first % 2, "assembly parity")
        need(contracts[endpoint]["value"] == contracts[inherited]["value"] == 2, "assembly value")
        contract(new, fmt(template), 2, first, first % 2, location="disjoint actual endpoint / unchanged old range")
        assemblies.append({"name": new, "endpoint": first, "endpoint_contract": endpoint,
                           "old_range_minimum": first+2, "old_contract": inherited,
                           "coverage": "x=first+2n: n=0 or integer n>=1"})
    assess("H", 1, {"D6":("reply","Ezero",X,"D6")}, "even")
    assess("L", 2, {"D2":("reply","T3",X,"D1"), "D6":("reply","Rodd",(1,-1),"D1"),
        "D7":("reply","Modd",(1,-1),"D6"), "M12":("exact","H",X),
        "M23":("reply","Qeven",X,"D1"), "M67":("reply","shortR",(1,2),"D1"),
        "drop":("reply","shortR",X,"D1")}, "even")
    edge(pos("1,2,0,0,1,x,2"), "D5", tables["L"]["parent"], 2, "C_even -> L", "even")
    apply_contract(tables["L"]["parent"], "L", X, 2, "C_even application")
    assess("S", 1, {"D6":("reply","Zone",X,"D6")}, "main")
    assess("W", 2, {"D2":("reply","Jtwo",X,"D1"), "D5":("reply","oldR",X,"D1"),
        "D6":("reply","L",(1,-1),"D5"), "D7":("reply","Modd",X,"D5"),
        "M12":("exact","S",X), "M23":("reply","Ftwo",X,"drop"),
        "M56":("reply","oldQ",(1,1),"D1"), "M67":("reply","Ftwo",(1,2),"M34"),
        "drop":("reply","Ftwo",X,"M34")}, "main")
    assess("V", 2, {"D1":("reply","Jtwo",X,"D1"), "D3":("reply","Ktwo",X,"D8"),
        "M23":("exact","W",X), "M67":("reply","Bterm",(1,1),"D2"),
        "M78":("reply","Bshort",(1,2),"M12"), "drop":("reply","Bshort",X,"M12")}, "main", prove=False)
    edge(tables["V"]["parent"], "M23", tables["W"]["parent"], 3, "V -> W", "main")

    # Reconstruct inherited tables separately: not added to seven new tables.
    inherited = {}
    O, P = pos("1,1,1,0,0,1,x,1,1"), pos("1,1,1,1,1,1,x,1,1")
    for name, p, filename in [("O",O,"CRIM4_Q_D4_O_TWO_REDUCTION.md"),
                              ("parent",P,"CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md")]:
        text = source(filename)
        claimed = {tuple(sorted(labels)): tuple_in_cell(cells[1])
                   for labels, cells in markdown_rows(section(text,"## 2.","## 3."))}
        raw = options(p,3)
        groups = defaultdict(list)
        for label, child in raw.items():
            groups[child].append(label)
        need(claimed == {tuple(sorted(labels)): child for child,labels in groups.items()}, "inherited table mismatch")
        need(not any(possible_equality(a,b,3,False) for a,b in combinations(groups,2)), "inherited collision")
        inherited[name] = {"raw_operations":len(raw),"rows":len(groups),"not_new_table":True}
    O1 = substitute(O,(0,1))
    conjugate = pos("1,1,1,1,3,1,1")
    word = canonical(O1)
    need(word[::-1].translate(str.maketrans("EN","NE")) == canonical(conjugate), "actual O1 conjugation")
    need("G(O_1)=2" in source("CRIM4_Q_D4_O_TWO_REDUCTION.md"), "old actual O1 equality")
    B = move(O,"D7",3)
    edge(B,"D7",substitute(O,(1,-2)),3,"central B -> O_(d-2)","main")
    predecessor = (1,-2)
    need(predecessor[0] >= 0 and predecessor[0]*3+predecessor[1] == 1,
         "induction predecessor lower endpoint")
    need((2*predecessor[0]) % 2 == 0, "induction predecessor parity")
    rank = (Fraction(1,2),Fraction(-1,2))
    predecessor_rank = (rank[0]*predecessor[0], rank[0]*predecessor[1]+rank[1])
    rank_difference = tuple(a-b for a,b in zip(rank,predecessor_rank))
    need(rank_difference == (0,1), "induction rank not strictly decreasing")
    edge(O,"M89",tables["V"]["parent"],3,"O -> V","main")
    for first,reply in [("D4","D5"),("D5","D4")]:
        child = move(P,first,3)
        edge(P,first,child,3,"parent -> "+first,"main")
        edge(child,reply,O,3,"parent "+first+" -> O","main")
    old_summary = section(source("CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"),"### 36.3","### 36.4")
    need(r"G(O_d)=2\iff" in old_summary and r"G(B_d)\ne2" in old_summary and r"G(V_d)\ne2" in old_summary,
         "old pointwise criterion missing")
    need("D3,D4,D5,M23,M45 open" in old_summary and "d=3 also retains original D7" in old_summary,
         "old ledger contract missing")
    induction = {"old_O1":fmt(O1),"conjugate":fmt(conjugate),"source":"CRIM4_Q_D4_O_TWO_REDUCTION.md §5 (4)",
                 "criterion":"O_d=2 iff B_d!=2 and V_d!=2, fixed source Q §36.3",
                 "base_d":1,"step_domain":"d=3+2n, n>=0","reply_target_parameter":"d-2=1+2n",
                 "rank":"(d-1)/2","rank_difference_affine":[str(z) for z in rank_difference],
                 "rank_decrease":1,"independent_noncentral_exclusion":"V != 2 via W=2"}
    ledger = {}
    for label, old_open in [("odd d>=5",{"D3","D4","D5","M23","M45"}),
                            ("d=3",{"D3","D4","D5","D7","M23","M45"})]:
        residual = old_open-{"D4","D5"}
        ledger[label] = {"old_closed":18-len(old_open),"newly_closed":["D4","D5"],
                         "closed":18-len(residual),"denominator":18,"remaining":sorted(residual),
                         "complete_remaining_tuples":{
                             r:fmt(substitute(move(P,r,3),(0,3)) if label == "d=3" else move(P,r,3))
                             for r in sorted(residual)}}
    residual_block = section(main_doc,"| Operation | Complete child whose exclusion from two remains open |","## 7.")
    claimed_residual = {labels[0]:tuple_in_cell(cells[1]) for labels,cells in markdown_rows(residual_block)}
    expected_residual = {label:move(P,label,3) for label in ("D3","M23","M45")}
    expected_residual["D7"] = substitute(move(P,"D7",3),(0,3))
    need(claimed_residual == expected_residual, "public residual full tuples")
    # Domain checks are algebraic: source = m+2n, n>=0; no parameter samples.
    totals = {"new_tables":len(tables),"raw_operations":sum(t["raw_operations"] for t in table_results.values()),
              "within_table_rows":sum(t["rows"] for t in table_results.values()),
              "new_direct_mexes":len(mexes),
              "variable_EE_profiles":sum(t["rows"] for t in table_results.values() if t["minimum"] > 0),
              "fixed_word_profiles":sum(t["rows"] for t in table_results.values() if t["minimum"] == 0),
              "new_table_row_pairs":sum(t["affine_pairs"] for t in table_results.values()),
              "specified_even_edges":sum(e["group"]=="even" for e in edges),
              "specified_main_edges":sum(e["group"]=="main" for e in edges),
              "domain_applications":len(domain_calls),
              "even_support_domain_inclusions":sum(c["context"].startswith(("H ","L ","C_even")) for c in domain_calls),
              "public_hash_claims":hash_claims}
    need([totals[k] for k in ("new_tables","raw_operations","within_table_rows","new_direct_mexes")] == [7,73,56,6], "public aggregate counts")
    need(totals["specified_even_edges"] == 8 and totals["specified_main_edges"] == 21, "specified edge counts")
    need(totals["even_support_domain_inclusions"] == 9, "even public inclusion count")
    need(totals["variable_EE_profiles"] == 44 and totals["fixed_word_profiles"] == 12, "DFA profile counts")
    need(sum(table_results[k]["affine_pairs"] for k in ("H","L")) == 43, "even affine count")
    need(sum(table_results[k]["affine_pairs"] for k in ("S","W","V")) == 139, "main affine count")
    need(ledger["odd d>=5"]["closed"] == 15 and ledger["d=3"]["closed"] == 14, "updated ledger counts")
    result = {"verdict":"PASS within the explicitly stated mathematical scope, relative to fixed old inputs",
              "source_commit":COMMIT,"frozen_input_hashes":bindings,"script_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
              "totals":totals,"new_tables":table_results,"old_contracts_and_new_proved_contracts":contract_records,
              "assembled_domains":assemblies,"exact_domain_applications":domain_calls,"literal_edges":edges,
              "complete_mexes":mexes,"inherited_tables_separately_checked":inherited,"O_induction":induction,
              "parent_ledger":ledger,"limitations":["Old accepted theorems and the P/N theorem are inputs, not reproved here.",
              "No exact V value, original-parent equality, general Q, staircase formula, or Lean result is certified.",
              "No author/reviewer implementation or result was an input; repository programs were not run."]}
    (output/"verification.json").write_text(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    (output/"input_hashes.json").write_text(json.dumps({"source_commit":COMMIT,"sha256":bindings},indent=2,sort_keys=True)+"\n")
    print(json.dumps({"verdict":result["verdict"],"totals":totals,"parent_ledger":ledger},ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
