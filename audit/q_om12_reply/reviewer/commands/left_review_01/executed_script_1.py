#!/usr/bin/env python3
"""Independent O-M12 left-support symbolic review. No author code is read.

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
MANUSCRIPT_SHA="5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c"
SOURCE_HASHES={
 "CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
 "CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md":"c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055",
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
    parser.add_argument("--output-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/reviewer_om12/left_review"))
    args=parser.parse_args()
    assert git(args.repo,"rev-parse","HEAD").decode().strip()==PIN
    path=args.manuscript or args.proof_dir/"CRIM4_Q_O_M12_LEFT_SUPPORT.md"
    raw=path.read_bytes(); assert digest(raw)==MANUSCRIPT_SHA
    manuscript=raw.decode()
    sources={}
    for name,expected in SOURCE_HASHES.items():
        raw=git(args.repo,"show",f"{PIN}:research/{name}")
        assert digest(raw)==expected and (args.repo/"research"/name).read_bytes()==raw
        assert expected in manuscript
        sources[name]=raw.decode()
    old=sources["CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md"].split("## 6.",1)[1].split("## 7.",1)[0]
    assert "T_d=(1,1,0,0,0,d,1,0), odd d>=3" in old
    assert "G(T_d)=2\\quad(d\\ge3\\text{ odd})" in old
    transitions,accepting=literals(sources["crim4_family_automaton_check.py"])
    parent=pos("2,1,0,0,0,d,1,0")
    raw=moves(parent,3); distinct=grouped(raw)
    assert (len(raw),len(distinct))==(12,8)
    table=manuscript.split("## 2.",1)[1].split("## 3.",1)[0]
    assert read_table(table)==distinct
    pairs=[{"left":text_pos(a),"right":text_pos(b),**collision(a,b,3)} for a,b in itertools.combinations(distinct,2)]
    assert len(pairs)==28
    rows=[]; profiles={}
    for child,labels in distinct.items():
        prof=profile(child,3,transitions,accepting)
        profiles[",".join(labels)]=prof
        rows.append({"operations":labels,"child":text_pos(child),"actual_d3":endpoint(child,3),"DFA":prof})
    seen=set()
    for line in manuscript.split("## 3.",1)[1].split("## 4.",1)[0].splitlines():
        if not re.match(r"\| (D\d|M\d|drop)",line):
            continue
        labels,u,q,e,r,ee,v,s=[x.strip().strip("`") for x in line.strip("|").split("|")]
        p=profiles[labels]
        assert [u,int(q),int(e),int(r),int(ee),v,int(s)]==[p["u"],p["q"],p["minimum_exponent"],p["seed"],p["EE_image"],p["v"],p["final_state"]]
        seen.add(labels)
    assert seen==set(profiles) and len(seen)==8
    assert raw["D1"]==pos("1,1,0,0,0,d,1,0")
    assert profiles["D1"]["final_state"]==9 and not profiles["D1"]["zero"]
    assert all(p["zero"] and p["final_state"]==2 for key,p in profiles.items() if key!="D1")
    option_values=[2,0,0,0,0,0,0,0]
    assert len(option_values)==len(distinct) and set(option_values)=={0,2}
    assert 0 in option_values and 1 not in option_values
    for row,value in zip(rows,option_values):
        row["exact_value"]=value
        row["value_source"]="old T identity substitution at same odd d>=3" if value else "whole-domain DFA"
    j=pos("2,1,0,0,0,d,1,1")
    assert moves(j,3)["D8"]==parent
    p=pos("2,1,0,0,1,d,1,1")
    assert moves(p,3)["D5"]==j
    edges=[{"source":text_pos(j),"move":"D8","target":text_pos(parent),"target_value":1,"role":"single no-one reply from J"},
           {"source":text_pos(p),"move":"D5","target":text_pos(j),"role":"parent identification only"}]
    out={"kind":"independent symbolic review, no SG evaluation","pin":PIN,"manuscript_sha256":MANUSCRIPT_SHA,
         "source_sha256":SOURCE_HASHES,"parent":text_pos(parent),"domain":"odd d>=3",
         "raw_operations":12,"distinct_children":8,"rows":rows,"all_domain_collision_certificates":pairs,
         "whole_domain_profiles":8,"exact_contract_application":{"source":"Old T §6(12)","tuple":text_pos(raw["D1"]),"parameter_substitution":"d -> d","minimum":3,"parity":"odd","value":2},
         "complete_option_value_set":[0,2],"complete_mex_conclusion":1,"literal_edges":edges,
         "new_induction":False,"SG_evaluations":0,"parameter_sweeps":0,
         "accepted_claims":["(2,1,0,0,0,d,1,0)=1 odd>=3","(2,1,0,0,0,d,1,1)!=1 odd>=3"],
         "scope":"No exact J/P value or O-row closure from this support alone","left_v1_read_or_executed":False}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/"observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent O-M12 left-support review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("12 raw operations; 8 distinct children; 28 exact all-domain pair exclusions; 8 EE-fixed profiles")
    print("Actual d3 covered; unchanged old T tuple and domain give unique value-two child; remaining seven are zero")
    print("Complete option-value set {0,2} yields Z=1; J D8->Z and P D5->J are distinct checked edges")
    print("Accepted Z=1 and J!=1 odd>=3; no exact P value or O closure")


if __name__=="__main__":
    main()


