#!/usr/bin/env python3
"""Independent Reviewer reconstruction of the frozen terminal candidate note.

No author code/output is read, no SG evaluator or recursive tree is present,
and no numeric parameter sweep, old mathematical program, or CI is run.
One affine parameter c ranges over even c>=2; A-table t is exactly c+1.
Actual A1 and fixed deletion target are checked by two conjugation methods.
"""
from __future__ import annotations
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

PIN = "40ef6b9aef3663d4e1efbb1dd70541d7291ef0de"
MANUSCRIPT_SHA = "ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3"
COMPANION_SHA = "e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_TERMINAL_TWO_SUPPORT.md": "63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
    "CRIM4_Q_D4_U1_OBSTRUCTION.md": "144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0",
    "CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md": "dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def subtract(x, y):
    return (x[0] - y[0], x[1] - y[1])


def affine(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return (0, node.value)
    if isinstance(node, ast.Name) and node.id in {"c", "t"}:
        return (1, 0 if node.id == "c" else 1)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        f = add if isinstance(node.op, ast.Add) else subtract
        return f(affine(node.left), affine(node.right))
    raise AssertionError(f"Not an allowed affine expression: {ast.dump(node)}")


def position(text):
    return tuple(affine(ast.parse(s.strip(), mode="eval").body)
                 for s in text.strip("() ").split(","))


def show_term(t):
    a, b = t
    if a == 0:
        return str(b)
    return ("c" if a == 1 else f"{a}*c") + (f"+{b}" if b > 0 else str(b) if b < 0 else "")


def show(p):
    return "(" + ",".join(map(show_term, p)) + ")"


def minimum(t):
    assert t[0] >= 0
    return 2 * t[0] + t[1]


def trim(p):
    while p and p[0] == (0, 0):
        p = p[1:]
    assert not p or minimum(p[0]) > 0
    return p


def operations(p):
    assert minimum(p[0]) > 0 and all(minimum(t) >= 0 for t in p)
    out = {}
    for i, term in enumerate(p):
        if minimum(term) > 0:
            child = p[:i] + (subtract(term, (0, 1)),) + p[i+1:]
            out[f"D{i+1}"] = trim(child)
        else:
            assert term == (0, 0), "Would require a separate boundary cell"
    for i in range(len(p)-1):
        out[f"M{i+1}{i+2}"] = p[:i] + (add(p[i], p[i+1]),) + p[i+2:]
    out["drop"] = p[:-1]
    return out


def groups(raw):
    out = {}
    for label, p in raw.items():
        out.setdefault(p, []).append(label)
    return out


def collision(p, q):
    if len(p) != len(q):
        return {"impossible": "different lengths", "lengths": [len(p), len(q)]}
    equations = [subtract(x, y) for x, y in zip(p, q)]
    nonzero_constants = [(i+1, b) for i, (a, b) in enumerate(equations) if not a and b]
    if nonzero_constants:
        return {"impossible": "nonzero constant coordinate", "witness": nonzero_constants[0]}
    variable = [(a, b) for a, b in equations if a]
    if not variable:
        raise AssertionError("An unmerged identical row remains")
    candidate = Fraction(-variable[0][1], variable[0][0])
    if any(a*candidate+b for a, b in equations):
        return {"impossible": "inconsistent affine equations", "candidate": str(candidate)}
    in_domain = candidate.denominator == 1 and candidate >= 2 and candidate.numerator % 2 == 0
    assert not in_domain, (show(p), show(q), candidate)
    return {"impossible": "unique solution outside even c>=2", "candidate": str(candidate)}


def table_from_manuscript(section):
    result = {}
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        if not re.match(r"^(D\d|M\d|drop)", fields[0]):
            continue
        labels = re.findall(r"D\d+|M\d+|drop", fields[0])
        tuples = re.findall(r"\(([^()]*,[^()]*)\)", fields[1])
        assert len(tuples) == 1, fields
        p = position(tuples[0])
        assert p not in result
        result[p] = labels
    return result


def load_dfa(text):
    assignments = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "TRANSITIONS":
                assignments[name] = ast.literal_eval(node.value)
            if name == "ACCEPTING":
                assert isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                assert node.value.func.id == "frozenset" and len(node.value.args) == 1
                assignments[name] = frozenset(ast.literal_eval(node.value.args[0]))
    transitions, accepting = assignments["TRANSITIONS"], assignments["ACCEPTING"]
    assert len(transitions) == 17 and all(len(row) == 2 for row in transitions)
    assert accepting == {0, 1, 2, 4, 10, 14, 16}
    return transitions, accepting


def walk(transitions, state, word):
    for letter in word:
        assert letter in "EN"
        state = transitions[state][letter == "N"]
    return state


def constant_word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return "".join("E"*b + "N" for a, b in p)


def profile(p, transitions, accepting):
    variable = [i for i, t in enumerate(p) if t[0]]
    assert len(variable) == 1
    i = variable[0]
    assert p[i][0] == 1
    u, v = constant_word(p[:i]), "N"+constant_word(p[i+1:])
    q = walk(transitions, 0, u)
    exponent = minimum(p[i])
    state = walk(transitions, q, "E"*exponent)
    orbit = []
    while state not in orbit:
        orbit.append(state)
        state = walk(transitions, state, "EE")
    cycle_start = orbit.index(state)
    assert cycle_start <= 1 and len(orbit)-cycle_start == 1
    final = [walk(transitions, s, v) for s in orbit]
    return {"u": u, "prefix_state": q, "initial_exponent": exponent,
            "run_states": orbit, "EE_cycle_starts": cycle_start,
            "EE_image_of_seed": walk(transitions, orbit[0], "EE"), "v": v,
            "final_states": final, "zero_by_orbit": [s in accepting for s in final]}


def instantiate(p, c):
    return tuple(a*c+b for a, b in p)


def transpose_increment(p):
    cumulative = list(itertools.accumulate(p))
    columns = [sum(r >= j for r in cumulative) for j in range(1, cumulative[-1]+1)]
    bottom_to_top = list(reversed(columns))
    return tuple(b-a for a, b in zip([0]+bottom_to_top, bottom_to_top))


def conjugation_check(p, expected):
    assert transpose_increment(p) == expected
    word = constant_word(tuple((0, n) for n in p))
    conjugate = word[::-1].translate(str.maketrans("EN", "NE"))
    assert conjugate == constant_word(tuple((0, n) for n in expected))
    return {"source": p, "target": expected, "word": word, "conjugate_word": conjugate}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("/workspace/scratch/41e6a1a96562/open-math-research"))
    parser.add_argument("--proof-dir", type=Path, default=Path("/workspace/scratch/41e6a1a96562/om67_frozen_inputs"))
    parser.add_argument("--manuscript", type=Path)
    parser.add_argument("--companion", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("/workspace/scratch/41e6a1a96562/reviewer_om67/terminal_candidates_run"))
    args = parser.parse_args()
    manuscript_path = args.manuscript or args.proof_dir/"CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md"
    companion_path = args.companion or args.proof_dir/"CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md"
    assert git(args.repo, "rev-parse", "HEAD").decode().strip() == PIN
    raw = manuscript_path.read_bytes()
    assert digest(raw) == MANUSCRIPT_SHA
    manuscript = raw.decode()
    raw = companion_path.read_bytes()
    assert digest(raw) == COMPANION_SHA
    companion = raw.decode()
    assert COMPANION_SHA in manuscript
    sources = {}
    for name, expected in SOURCE_HASHES.items():
        raw = git(args.repo, "show", f"{PIN}:research/{name}")
        assert digest(raw) == expected and (args.repo/"research"/name).read_bytes() == raw
        assert expected in manuscript
        sources[name] = raw.decode()
    s2 = sources["CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md"]
    assert "For odd c>=3, the bare position $(c,2)$ has SG 2" in s2
    assert "G(1,1,c,2)=2\\quad(c\\ge3\\text{ odd})" in s2
    assert "G(V_c)=1\\ (c\\text{ odd})" in sources["CRIM4_Q_TERMINAL_TWO_SUPPORT.md"]
    assert "G(F_4(c))=1\\ (c\\text{ odd})" in sources["CRIM4_Q_D4_U1_OBSTRUCTION.md"]
    t4 = sources["CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md"]
    assert "Let c>=2 be even and put `A_c=(1,0,0,0,0,c,2)`." in t4
    assert "G(A_c)=1\\quad(c\\ge2\\text{ even})" in t4
    assert "G(T_{2,c})=1\\quad(c\\ge2\\text{ even})" in companion

    transitions, accepting = load_dfa(sources["crim4_family_automaton_check.py"])
    definitions = {"A": position("1,0,1,0,0,t,1"), "B": position("1,0,1,0,0,c,2")}
    tables, profiles = {}, {}
    for name, parent in definitions.items():
        raw = operations(parent)
        grouped = groups(raw)
        assert (len(raw),len(grouped)) == (11,8)
        section = 3 if name == "A" else 4
        body = manuscript.split(f"## {section}.",1)[1].split(f"## {section+1}.",1)[0]
        assert table_from_manuscript(body) == grouped
        collisions = [{"left":show(p), "right":show(q), **collision(p,q)} for p,q in itertools.combinations(grouped,2)]
        assert len(collisions) == 28
        rows = []
        for p, labels in grouped.items():
            prof = profile(p, transitions, accepting)
            assert prof["EE_cycle_starts"] == 0 and len(prof["run_states"]) == 1
            profiles[name+" "+",".join(labels)] = prof
            rows.append({"operations":labels, "child":show(p), "actual_first_induction_or_even_endpoint":instantiate(p,2), "DFA":prof})
        tables[name] = {"parent":show(parent), "parameter_mapping":"t=c+1, odd t>=3" if name=="A" else "c even>=2",
                        "raw":11, "distinct":8, "rows":rows, "all_affine_collision_certificates":collisions}
    observed = set()
    for line in manuscript.split("## 7.",1)[1].split("## 8.",1)[0].splitlines():
        if not re.match(r"\| [AB] ",line):
            continue
        key,u,q,e,r,v,final = [x.strip().strip("`") for x in line.strip("|").split("|")]
        prof=profiles[key]
        assert [u,int(q),int(e),int(r),v,int(final)] == [prof["u"],prof["prefix_state"],prof["initial_exponent"],prof["run_states"][0],prof["v"],prof["final_states"][0]]
        observed.add(key)
    assert observed == set(profiles) and len(observed) == 16
    assert min(profiles[key]["initial_exponent"] for key in profiles if key.startswith("A ")) == 2
    assert min(profiles[key]["initial_exponent"] for key in profiles if key.startswith("B ")) == 1

    # The actual A1 base and fixed drop target are not aliases of t=0 rows.
    actual_a1 = (1,0,1,0,0,1,1)
    qstar = (1,0,1,0,0)
    conjugations = [conjugation_check(actual_a1,(1,1,3,2)), conjugation_check(qstar,(3,2))]
    assert [x["word"] for x in conjugations] == ["ENNENNNENEN","ENNENNN"]
    assert [x["conjugate_word"] for x in conjugations] == ["ENENEEENEEN","EEENEEN"]
    base_contracts = [{"target":(1,1,3,2),"source":"S2 §2.4", "parameter":3,"minimum":3,"parity":"odd","value":2},
                      {"target":(3,2),"source":"S2 §2.4", "parameter":3,"minimum":3,"parity":"odd","value":2}]

    replies=[]
    raw_a=operations(definitions["A"])
    raw_b=operations(definitions["B"])
    a_predecessor=position("1,0,1,0,0,t-2,1")
    assert operations(raw_a["D6"])["D6"] == a_predecessor
    assert instantiate(a_predecessor,2) == actual_a1
    current_parameter=(1,1)
    target_parameter=(1,-1)
    assert subtract(current_parameter,target_parameter)==(0,2)
    assert minimum(target_parameter)==1 and minimum(target_parameter)%2==1
    rank_now=(Fraction(1,2),Fraction(0))  # (t-1)/2 with t=c+1
    rank_next=(Fraction(1,2),Fraction(-1))
    assert subtract(rank_now,rank_next)==(0,1)
    replies.append({"row":"A D6","child":show(raw_a["D6"]),"move":"D6","target":show(a_predecessor),
                    "reason":"strict induction", "target_parameter_minimum":1,"actual_t3_target":actual_a1,
                    "rank":"(t-1)/2", "rank_drop":1})
    assert operations(raw_a["drop"])["drop"] == tuple((0,n) for n in qstar)
    replies.append({"row":"A drop","child":show(raw_a["drop"]),"move":"drop","target":qstar,"target_value":2})
    even_a=position("1,0,1,0,0,c,1")
    odd_a=position("1,0,1,0,0,c-1,1")
    assert raw_b["D7"] == even_a
    assert operations(even_a)["D6"] == odd_a
    assert instantiate(odd_a,2)==actual_a1
    replies.append({"row":"B D7 and secondary even-A exclusion", "child":show(even_a),"move":"D6",
                    "target":show(odd_a),"target_parameter_minimum":1,"target_parity":"odd","target_value":2})

    # Four exact positive imports within complete tables; their tuple equality
    # and parameter domains are checked independently, not inferred from DFA.
    contracts = [
        ("A","D1","1,0,0,t,1","F2 odd",1,1),
        ("A","D3","1,0,0,0,0,t,1","F4 odd",1,1),
        ("B","D1","1,0,0,c,2","new independently reviewed T2",2,0),
        ("B","D3","1,0,0,0,0,c,2","old T4 even",2,0),
    ]
    imported_rows={}
    contract_records=[]
    for family,label,target,contract,lower,parity in contracts:
        p=operations(definitions[family])[label]
        assert p==position(target)
        argument=(1,1) if family=="A" else (1,0)
        assert minimum(argument)>=lower and minimum(argument)%2==parity
        imported_rows[(family,p)]=1
        contract_records.append({"family":family,"row":label,"target":show(p),"contract":contract,
                                 "argument":show_term(argument),"minimum":minimum(argument),"required_minimum":lower,
                                 "parity":"odd" if parity else "even","value":1})

    excluded={("A",raw_a["D6"]),("A",raw_a["drop"]),("B",raw_b["D7"])}
    mex_certificates={}
    for family,parent in definitions.items():
        witnesses=set()
        records=[]
        for p,labels in groups(operations(parent)).items():
            prof=profiles[family+" "+",".join(labels)]
            if prof["zero_by_orbit"]==[True]:
                cert={"exact_value":0,"reason":"whole-domain DFA"}; witnesses.add(0)
            elif (family,p) in imported_rows:
                cert={"exact_value":1,"reason":"exact positive contract"}; witnesses.add(1)
            else:
                assert (family,p) in excluded
                cert={"excluded_value":2,"reason":"checked reply to 2; induction hypothesis only for A central row"}
            records.append({"child":show(p),"operations":labels,**cert})
        assert witnesses=={0,1} and all(x.get("exact_value")!=2 for x in records)
        mex_certificates[family]={"known_values":sorted(witnesses),"conclusion":2,"complete_rows":records}

    # Candidate claims live on even c>=4, a subdomain of the B proof. These
    # paths have two edges from V; only the second excludes each candidate.
    v=position("1,1,1,0,0,c,1,1")
    candidate_specs=[("M67","1,1,1,0,0,c+1,1","1,0,1,0,0,c+1,1","A odd",5),
                     ("M78","1,1,1,0,0,c,2","1,0,1,0,0,c,2","B even",4)]
    candidate_edges=[]
    for move,candidate_text,target_text,theorem,minimum_on_relevant_domain in candidate_specs:
        candidate=position(candidate_text); target=position(target_text)
        assert operations(v)[move]==candidate
        assert operations(candidate)["D2"]==target
        target_param=target[5]
        assert 4*target_param[0]+target_param[1]==minimum_on_relevant_domain
        candidate_edges.extend([
            {"source":show(v),"move":move,"target":show(candidate),"edge_role":"V to candidate"},
            {"source":show(candidate),"move":"D2","target":show(target),"edge_role":"single exclusion reply from candidate",
             "contract":theorem,"minimum_parameter_on_c>=4":minimum_on_relevant_domain,"target_value":2}])
    out={"kind":"independent symbolic review, no SG calculation","pin":PIN,"manuscript_sha256":MANUSCRIPT_SHA,
         "companion_sha256":COMPANION_SHA,"companion_acceptance":"Separate Reviewer terminal-two proof already accepted",
         "source_sha256":SOURCE_HASHES,"affine_domain":"c even>=2; A table uses t=c+1",
         "tables":tables,"total_raw_operations":22,"distinct_sum":16,"all_domain_pair_comparisons":56,
         "whole_domain_profiles":16,"new_induction":"A on (t-1)/2; actual t1 base and rank decreases exactly one",
         "actual_conjugations":conjugations,"fixed_base_contracts":base_contracts,"exact_contract_calls":contract_records,
         "child_reply_edges":replies,"complete_mex_certificates":mex_certificates,"candidate_chain_edges":candidate_edges,
         "accepted_claims":["A odd t>=1 =2","A even c>=2 !=2","B even c>=2 =2",
                            "V local M67 candidate !=2 for even c>=4","V local M78 candidate !=2 for even c>=4"],
         "scope":"No V exclusion or O row closure follows from these two-edge paths",
         "SG_evaluations":0,"numeric_parameter_sweeps":0}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/"terminal_candidates_observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent terminal-candidate symbolic review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("22 raw operations; 16 summed distinct children; 56 whole-domain affine pairs")
    print("16 exact EE-fixed profiles; 2 fixed conjugations; actual A1 and strict rank descent")
    print("3 support reply edges; 4 candidate-chain edges; 4 table contracts and 2 fixed base contracts")
    print("Accepted odd A=2, even A!=2, even B=2 and two terminal candidate inequalities; no V or O closure")


if __name__=="__main__":
    main()


