#!/usr/bin/env python3
"""Independent O-M12 main value-one symbolic review. No author code is read.

All families are exact affine one-layer objects; no SG evaluator, recursive
search, parameter sweep, old mathematics program, or CI is used.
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

PIN="30f25b37b1f39a9080e8f2e5ce915bb01853c821"
MANUSCRIPT_SHA="f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c"
COMPANION_HASHES={
 "CRIM4_Q_O_M12_LEFT_SUPPORT.md":"5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c",
 "CRIM4_Q_O_M12_RIGHT_SUPPORT.md":"2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b",
}
SOURCE_HASHES={
 "CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
 "CRIM4_Q_D4_CGAP_OBSTRUCTION.md":"b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1",
 "CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md":"1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973",
 "CRIM4_Q_D4_O_TWO_REDUCTION.md":"55e4c50257f9207a2e55a88b04bd3267098439d2cb88cabc4208a9be5fdb2ce8",
 "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md":"211440b84b4be42336a7360ccadd6919f4d75b6151dff1b61e5c15fc4491003a",
}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def plus(a,b):
    return (a[0]+b[0],a[1]+b[1])


def minus(a,b):
    return (a[0]-b[0],a[1]-b[1])


def parse_term(node):
    if isinstance(node,ast.Constant) and type(node.value) is int:
        return (0,node.value)
    if isinstance(node,ast.Name) and node.id in {"x","c","t","d"}:
        return (1,0)
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        return (plus if isinstance(node.op,ast.Add) else minus)(parse_term(node.left),parse_term(node.right))
    raise AssertionError(ast.dump(node))


def pos(text):
    return tuple(parse_term(ast.parse(s.strip(),mode="eval").body) for s in text.strip("() ").split(","))


def term_text(t):
    a,b=t
    if not a:
        return str(b)
    return ("x" if a==1 else f"{a}*x")+(f"+{b}" if b>0 else str(b) if b<0 else "")


def text_pos(p):
    return "("+",".join(term_text(t) for t in p)+")"


def at(t,x):
    return t[0]*x+t[1]


def endpoint(p,lower):
    return tuple(at(t,lower) for t in p)


def lower_value(t,lower):
    assert t[0]>=0
    return at(t,lower)


def normalize(p,lower):
    while p and p[0]==(0,0):
        p=p[1:]
    assert not p or lower_value(p[0],lower)>0
    return p


def moves(p,lower):
    assert lower_value(p[0],lower)>0
    assert all(lower_value(t,lower)>=0 for t in p)
    out={}
    for i,t in enumerate(p):
        if lower_value(t,lower)>0:
            out[f"D{i+1}"]=normalize(p[:i]+(minus(t,(0,1)),)+p[i+1:],lower)
        else:
            assert t==(0,0), "A parent boundary needs separate move legality cells"
    for i in range(len(p)-1):
        out[f"M{i+1}{i+2}"]=p[:i]+(plus(p[i],p[i+1]),)+p[i+2:]
    out["drop"]=p[:-1]
    return out


def grouped(raw):
    out={}
    for label,p in raw.items():
        out.setdefault(p,[]).append(label)
    return out


def collision(left,right,lower):
    if len(left)!=len(right):
        return {"impossible":"different lengths","lengths":[len(left),len(right)]}
    eqs=[minus(a,b) for a,b in zip(left,right)]
    for i,(a,b) in enumerate(eqs):
        if a==0 and b!=0:
            return {"impossible":"unequal constant coordinate","coordinate":i+1,"difference":b}
    varying=[(a,b) for a,b in eqs if a]
    assert varying, "Identical rows were not merged"
    candidate=Fraction(-varying[0][1],varying[0][0])
    if any(a*candidate+b for a,b in eqs):
        return {"impossible":"inconsistent affine system","candidate":str(candidate)}
    in_domain=candidate.denominator==1 and candidate>=lower and candidate.numerator%2==lower%2
    assert not in_domain,(text_pos(left),text_pos(right),candidate,lower)
    return {"impossible":"unique solution outside domain","candidate":str(candidate),"minimum":lower,"parity":lower%2}


def read_table(section):
    out={}
    for line in section.splitlines():
        if not re.match(r"\| (D\d|M\d|drop)",line):
            continue
        fields=[s.strip() for s in line.strip("|").split("|")]
        labels=re.findall(r"D\d+|M\d+|drop",fields[0])
        tuples=re.findall(r"\(([^()]*,[^()]*)\)",fields[1])
        assert len(tuples)==1,fields
        p=pos(tuples[0]); assert p not in out
        out[p]=labels
    return out


def literals(source):
    result={}
    for node in ast.parse(source).body:
        if not isinstance(node,ast.Assign) or len(node.targets)!=1 or not isinstance(node.targets[0],ast.Name):
            continue
        name=node.targets[0].id
        if name=="TRANSITIONS":
            result[name]=ast.literal_eval(node.value)
        if name=="ACCEPTING":
            assert isinstance(node.value,ast.Call) and node.value.func.id=="frozenset"
            result[name]=frozenset(ast.literal_eval(node.value.args[0]))
    assert len(result["TRANSITIONS"])==17 and result["ACCEPTING"]=={0,1,2,4,10,14,16}
    return result["TRANSITIONS"],result["ACCEPTING"]


def walk(transitions,state,word):
    for letter in word:
        assert letter in "EN"
        state=transitions[state][letter=="N"]
    return state


def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return "".join("E"*b+"N" for a,b in p)


def profile(p,lower,transitions,accepting):
    variable=[i for i,(a,b) in enumerate(p) if a]
    if not variable:
        w=word(p); state=walk(transitions,0,w)
        return {"kind":"fixed","word":w,"final_state":state,"zero":state in accepting}
    assert len(variable)==1
    i=variable[0]; assert p[i][0]==1
    u,v=word(p[:i]),"N"+word(p[i+1:])
    q=walk(transitions,0,u)
    exponent=lower_value(p[i],lower); assert exponent>=0
    seed=walk(transitions,q,"E"*exponent)
    ee=walk(transitions,seed,"EE")
    assert ee==seed,(text_pos(p),lower,seed,ee)
    final=walk(transitions,seed,v)
    return {"kind":"variable","u":u,"q":q,"minimum_exponent":exponent,"seed":seed,"EE_image":ee,
            "v":v,"final_state":final,"zero":final in accepting}


def conjugation(p,target):
    cumulative=list(itertools.accumulate(p))
    columns=[sum(r>=j for r in cumulative) for j in range(1,cumulative[-1]+1)]
    transposed_rows=list(reversed(columns))
    increments=tuple(b-a for a,b in zip([0]+transposed_rows,transposed_rows))
    assert increments==target
    w=word(tuple((0,n) for n in p)); target_word=word(tuple((0,n) for n in target))
    assert w[::-1].translate(str.maketrans("EN","NE"))==target_word
    return {"source":p,"source_rows_bottom_to_top":cumulative,"target":target,
            "target_rows_bottom_to_top":transposed_rows,"source_word":w,"target_word":target_word}


def substitute(template,argument):
    return tuple((a*argument[0],a*argument[1]+b) for a,b in pos(template))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=Path("/workspace/scratch/41e6a1a96562/open-math-research"))
    parser.add_argument("--proof-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/om12_frozen_inputs"))
    parser.add_argument("--manuscript",type=Path)
    parser.add_argument("--left-companion",type=Path)
    parser.add_argument("--right-companion",type=Path)
    parser.add_argument("--output-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/reviewer_om12/main_review"))
    args=parser.parse_args()
    assert git(args.repo,"rev-parse","HEAD").decode().strip()==PIN
    path=args.manuscript or args.proof_dir/"CRIM4_Q_O_M12_VALUE_ONE.md"
    raw=path.read_bytes(); assert digest(raw)==MANUSCRIPT_SHA
    manuscript=raw.decode()
    companions={}
    for name,expected in COMPANION_HASHES.items():
        override=args.left_companion if "LEFT" in name else args.right_companion
        path=override or args.proof_dir/name
        raw=path.read_bytes(); assert digest(raw)==expected
        assert expected in manuscript
        companions[name]=raw.decode()
    assert "G(Z_d)=1" in companions["CRIM4_Q_O_M12_LEFT_SUPPORT.md"]
    assert "Z_d=(2,1,0,0,0,d,1,0)" in companions["CRIM4_Q_O_M12_LEFT_SUPPORT.md"]
    right=companions["CRIM4_Q_O_M12_RIGHT_SUPPORT.md"]
    assert "\\mathcal U_d=(2,1,0,0,1,d,0,0)" in right
    assert "G(2,1,0,0,1,d,0,0)=1\\quad(d\\ge3\\text{ odd})" in right
    sources={}
    for name,expected in SOURCE_HASHES.items():
        raw=git(args.repo,"show",f"{PIN}:research/{name}")
        assert digest(raw)==expected and (args.repo/"research"/name).read_bytes()==raw
        assert expected in manuscript
        sources[name]=raw.decode()
    cgap=sources["CRIM4_Q_D4_CGAP_OBSTRUCTION.md"]
    assert "For odd integers d>=3" in cgap
    assert "C_d=(1,1,0,0,1,d,1)" in cgap and "G(C_d)=1" in cgap
    wj=sources["CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md"]
    assert "G(Wv_d)=G(Wj_d)=G(Wp_d)=1\\quad(d\\ge3\\text{ odd})" in wj
    wj_section=wj.split("### 4.2 Wj:",1)[1].split("### 4.3",1)[0]
    assert "`(2,1,0,0,d,1)`" in wj_section and "Domain: odd d>=3." in wj_section
    transitions,accepting=literals(sources["crim4_family_automaton_check.py"])

    v=pos("2,1,0,0,1,d,1,1")
    raw=moves(v,3); distinct=grouped(raw)
    assert (len(raw),len(distinct))==(14,12)
    body=manuscript.split("## 2.",1)[1].split("## 3.",1)[0]
    assert read_table(body)==distinct
    collisions=[{"left":text_pos(p),"right":text_pos(q),**collision(p,q,3)} for p,q in itertools.combinations(distinct,2)]
    assert len(collisions)==66
    rows=[]; profiles={}
    for child,labels in distinct.items():
        prof=profile(child,3,transitions,accepting)
        profiles[",".join(labels)]=prof
        rows.append({"operations":labels,"child":text_pos(child),"actual_d3":endpoint(child,3),"DFA":prof})
    seen=set()
    for line in manuscript.split("## 4.",1)[1].split("## 5.",1)[0].splitlines():
        if not re.match(r"\| (D\d|M\d|drop)",line):
            continue
        labels,u,q,e,r,ee,vword,s=[x.strip().strip("`") for x in line.strip("|").split("|")]
        p=profiles[labels]
        assert [u,int(q),int(e),int(r),int(ee),vword,int(s)]==[p["u"],p["q"],p["minimum_exponent"],p["seed"],p["EE_image"],p["v"],p["final_state"]]
        seen.add(labels)
    assert seen==set(profiles) and len(seen)==12
    assert {p["minimum_exponent"] for p in profiles.values()}=={2,3,4}
    nonzero={key for key,p in profiles.items() if not p["zero"]}
    assert nonzero=={"D5","D7","M67","drop"}
    assert profiles["D1"]["final_state"]==14
    assert sum(p["zero"] for p in profiles.values())==8

    # All four non-P rows receive a separate, actual, legal value-one reply.
    replies=[
        ("D5","D8","2,1,0,0,0,d,1,0","independently reviewed left Z",(1,0)),
        ("D7","D8","2,1,0,0,1,d,0,0","independently reviewed right U",(1,0)),
        ("M67","M56","2,1,0,0,d+2,1","old Wj",(1,2)),
        ("drop","D1","1,1,0,0,1,d,1","old Cgap",(1,0)),
    ]
    edge_records=[]
    for first,reply,target,contract,argument in replies:
        child=raw[first]; expected=pos(target)
        assert moves(child,3)[reply]==expected
        assert lower_value(argument,3)>=3 and at(argument,3)%2==1
        edge_records.append({"V12_operation":first,"source_child":text_pos(child),"local_reply":reply,
                             "target":text_pos(expected),"exact_target_value":1,"contract":contract,
                             "parameter":term_text(argument),"minimum":at(argument,3),"parity":"odd",
                             "actual_d3_source":endpoint(child,3),"actual_d3_target":endpoint(expected,3)})
    assert {record["V12_operation"] for record in edge_records}==nonzero
    certificates=[]
    for row in rows:
        key=",".join(row["operations"])
        if row["DFA"]["zero"]:
            cert={"exact_value":0,"reason":"whole-domain DFA"}
        else:
            assert key in nonzero
            cert={"excluded_value":1,"reason":"one checked reply to exact value one"}
        certificates.append({"child":row["child"],"operations":row["operations"],**cert})
    assert any(x.get("exact_value")==0 for x in certificates)
    assert all(x.get("exact_value")!=1 for x in certificates)

    # Scope is checked against pinned accepted O and original-parent ledgers.
    o=pos("1,1,1,0,0,1,d,1,1"); oraw=moves(o,3); odistinct=grouped(oraw)
    assert len(oraw)==16 and len(odistinct)==14
    assert oraw["M12"]==v
    old_o=sources["CRIM4_Q_D4_O_TWO_REDUCTION.md"]
    assert read_table(old_o.split("## 2.",1)[1].split("## 3.",1)[0])==odistinct
    opairs=[{"left":text_pos(p),"right":text_pos(q),**collision(p,q,3)} for p,q in itertools.combinations(odistinct,2)]
    assert len(opairs)==91
    current_header=old_o.split("**Current update (even-gap continuation)",1)[0]
    assert "D2,D8,M12,M89" in current_header and "**four** rows" in current_header
    baseline={"D2","D8","M12","M89"}; remaining=baseline-{"M12"}
    expected_remaining={oraw[label]:[label] for label in ("D2","D8","M89")}
    assert read_table(manuscript.split("## 5.",1)[1].split("## 6.",1)[0])==expected_remaining
    central=oraw["D7"]
    smaller=pos("1,1,1,0,0,1,d-2,1,1")
    assert moves(central,3)["D7"]==smaller
    assert endpoint(smaller,3)==(1,1,1,0,0,1,1,1,1)
    base_conjugation=conjugation((1,1,1,0,0,1,1,1,1),(1,1,1,1,3,1,1))
    assert "G(O_1)=2" in old_o
    rank_now=(Fraction(1,2),Fraction(-1,2)); rank_smaller=(Fraction(1,2),Fraction(-3,2))
    assert minus(rank_now,rank_smaller)==(0,1)
    ledger=sources["CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"]
    current_q=ledger.split("## 33.",1)[1].split("## 34.",1)[0]
    assert "13/18 closed for odd d>=5" in current_q and "hence 12/18" in current_q
    assert "D3,D4,D5,M23,M45 open" in current_q
    original=moves(pos("1,1,1,1,1,1,d,1,1"),3)
    assert len(original)==len(grouped(original))==18
    original_pairs=[collision(p,q,3) for p,q in itertools.combinations(original.values(),2)]
    assert len(original_pairs)==153
    scope={"baseline_noncentral":sorted(baseline),"closed_here":["M12"],"remaining_noncentral":sorted(remaining),
           "remaining_literals":{label:text_pos(oraw[label]) for label in sorted(remaining)},
           "pointwise_conditions_general":4,"pointwise_conditions_at_d3":3,
           "central_reply":{"source":text_pos(central),"move":"D7","target":text_pos(smaller),
                            "requires":"O_(d-2)=2","actual_d3_target":"O1","rank":"(d-1)/2","rank_drop":1},
           "actual_old_O1_conjugation":base_conjugation,
           "universal_equivalence":"all odd d>=3 O_d=2 iff all three noncentral exclusions hold on that whole domain; neither side proved",
           "original_parent_counts_unchanged":{"odd d>=5":"13/18","d=3":"12/18"},
           "original_parent_open_odd_ge5":["D3","D4","D5","M23","M45"],"additional_original_open_at_d3":"D7",
           "original_M12_already_closed":True}
    out={"kind":"independent symbolic review, no SG evaluation","pin":PIN,"manuscript_sha256":MANUSCRIPT_SHA,
         "companion_sha256":COMPANION_HASHES,"companion_acceptance":"Both supports independently reconstructed and executed by this Reviewer before use; not inferred from author claims",
         "source_sha256":SOURCE_HASHES,"target":text_pos(v),"domain":"odd d>=3","raw_operations":14,
         "distinct_children":12,"rows":rows,"all_domain_collision_certificates":collisions,"whole_domain_profiles":12,
         "child_reply_edges":edge_records,"complete_mex_certificates":certificates,"complete_mex_conclusion":1,
         "actual_O_identification":{"source":text_pos(o),"move":"M12","target":text_pos(v),"target_value":1,"hence_target_avoids_two":True},
         "supplemental_O_inventory":{"raw":16,"distinct":14,"all_domain_pair_certificates":opairs},
         "supplemental_original_parent_inventory":{"raw":18,"distinct":18,"exact_pair_count":len(original_pairs)},
         "scope":scope,"dependency_order":["old sources","left Z and right R/U independent proofs","V12=1","O-local M12 exclusion"],
         "new_induction":False,"SG_evaluations":0,"parameter_sweeps":0,
         "accepted_new_claim":"V12_d=(2,1,0,0,1,d,1,1)=1 for odd d>=3; exactly O-local M12 closes"}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/"observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent O-M12 main value-one review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("14 raw operations; 12 distinct children; 66 exact all-domain pairs; 12 seed/EE/suffix profiles")
    print("8 zero rows and 4 actual value-one reply exclusions; all four source domains include d3")
    print("Both bound companions had independent prior acceptance; no support checker rerun or author code used")
    print("O M12 -> V12=1 closes exactly one O row; residual D2,D8,M89 plus conditional central row")
    print("Actual old O1 conjugation and strict d-2 rank checked; original 13/18 and 12/18 unchanged")


if __name__=="__main__":
    main()


