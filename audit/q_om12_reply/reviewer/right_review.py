#!/usr/bin/env python3
"""Independent O-M12 right-support symbolic review. No author code is read.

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
MANUSCRIPT_SHA="2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b"
SOURCE_HASHES={
 "CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
 "CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md":"1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973",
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
    parser.add_argument("--proof-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/draft_om12_right"))
    parser.add_argument("--manuscript",type=Path)
    parser.add_argument("--output-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/reviewer_om12/right_review"))
    args=parser.parse_args()
    assert git(args.repo,"rev-parse","HEAD").decode().strip()==PIN
    path=args.manuscript or args.proof_dir/"CRIM4_Q_O_M12_RIGHT_SUPPORT.md"
    raw=path.read_bytes(); assert digest(raw)==MANUSCRIPT_SHA
    manuscript=raw.decode()
    sources={}
    for name,expected in SOURCE_HASHES.items():
        raw=git(args.repo,"show",f"{PIN}:research/{name}")
        assert digest(raw)==expected and (args.repo/"research"/name).read_bytes()==raw
        assert expected in manuscript
        sources[name]=raw.decode()
    source=sources["CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md"]
    wj=source.split("### 4.2 Wj:",1)[1].split("### 4.3",1)[0]
    assert "`(2,1,0,0,d,1)`" in wj and "Domain: odd d>=3." in wj
    assert "G(Wv_d)=G(Wj_d)=G(Wp_d)=1\\quad(d\\ge3\\text{ odd})" in source
    transitions,accepting=literals(sources["crim4_family_automaton_check.py"])
    definitions={"R":pos("2,0,0,1,d,0,0"),"U":pos("2,1,0,0,1,d,0,0")}
    counts={"R":(10,6),"U":(12,8)}
    tables={}; profiles={}; raw_tables={}
    total_pairs=0
    for name,p in definitions.items():
        raw=moves(p,3); distinct=grouped(raw)
        assert (len(raw),len(distinct))==counts[name]
        section=2 if name=="R" else 3
        body=manuscript.split(f"## {section}.",1)[1].split(f"## {section+1}.",1)[0]
        assert read_table(body)==distinct
        pairs=[{"left":text_pos(a),"right":text_pos(b),**collision(a,b,3)} for a,b in itertools.combinations(distinct,2)]
        total_pairs+=len(pairs)
        rows=[]
        for child,labels in distinct.items():
            prof=profile(child,3,transitions,accepting)
            profiles[(name,",".join(labels))]=prof
            rows.append({"child":text_pos(child),"operations":labels,"actual_d3_child":endpoint(child,3),"DFA":prof})
        tables[name]={"parent":text_pos(p),"domain":"odd d>=3","raw":len(raw),"distinct":len(distinct),
                      "rows":rows,"exact_all_domain_collision_certificates":pairs}
        raw_tables[name]=raw
    assert total_pairs==43 and len(profiles)==14

    name=None; seen=set()
    for line in manuscript.split("## 4.",1)[1].split("## 5.",1)[0].splitlines():
        heading=re.match(r"### ([RU]) children",line)
        if heading:
            name=heading[1]
        if not re.match(r"\| (D\d|M\d|drop)",line):
            continue
        labels,u,q,seed,r,ee,v,final=[x.strip().strip("`") for x in line.strip("|").split("|")]
        prof=profiles[(name,labels)]
        assert [u,int(q),int(seed),int(r),int(ee),v,int(final)]==[prof["u"],prof["q"],prof["minimum_exponent"],prof["seed"],prof["EE_image"],prof["v"],prof["final_state"]]
        seen.add((name,labels))
    assert seen==set(profiles)
    assert {p["minimum_exponent"] for p in profiles.values()}=={2,3,4}

    assert all(row["DFA"]["zero"] for row in tables["R"]["rows"])
    nonzero=[row for row in tables["U"]["rows"] if not row["DFA"]["zero"]]
    assert len(nonzero)==1 and nonzero[0]["operations"]==["D1"] and nonzero[0]["DFA"]["final_state"]==9
    z=raw_tables["U"]["D1"]
    assert moves(z,3)["M12"]==definitions["R"]
    support_edge={"source":text_pos(z),"move":"M12","target":text_pos(definitions["R"]),"target_value":1}
    # Complete mex obligations: R has exactly zero options, U has seven zero
    # children and one child with an actual value-one option, so no child is one.
    mex={"R":{"complete_child_certificates":[0]*6,"conclusion":1},
         "U":{"complete_child_certificates":["!=1 via checked R reply"]+[0]*7,"conclusion":1}}

    e=pos("2,1,0,0,1,d,0,1")
    f=pos("2,1,0,0,1,c,1")
    wj_target=pos("2,1,0,0,c+1,1")
    assert moves(e,3)["D8"]==definitions["U"]
    assert moves(f,4)["M56"]==wj_target
    assert endpoint(wj_target,4)==(2,1,0,0,5,1)
    # For c=4+2n, t=c+1=5+2n is odd >=5, hence in the old odd>=3 contract.
    argument=(1,1)
    assert lower_value(argument,4)==5 and at(argument,4)%2==1 and 5>=3
    proof_edges=[support_edge,
                 {"source":text_pos(e),"domain":"odd d>=3","move":"D8","target":text_pos(definitions["U"]),"target_value":1},
                 {"source":text_pos(f),"domain":"even c>=4","move":"M56","target":text_pos(wj_target),"target_value":1}]
    parent=pos("2,1,0,0,1,d,1,1")
    parent_raw=moves(parent,3)
    assert parent_raw["D7"]==e
    shifted_f=substitute("2,1,0,0,1,x,1",(1,1))
    assert parent_raw["M67"]==shifted_f
    assert moves(shifted_f,3)["M56"]==pos("2,1,0,0,d+2,1")
    parent_edges=[{"source":text_pos(parent),"move":"D7","target":text_pos(e)},
                  {"source":text_pos(parent),"move":"M67","target":text_pos(shifted_f),"parameter":"c=d+1>=4 even"}]
    out={"kind":"independent symbolic reconstruction, no SG evaluation","pin":PIN,"manuscript_sha256":MANUSCRIPT_SHA,
         "source_sha256":SOURCE_HASHES,"tables":tables,"profiles":14,"raw_total":22,"summed_distinct_rows":14,
         "all_domain_pairs":43,"proof_reply_edges":proof_edges,"parent_identification_edges":parent_edges,
         "Wj_application":{"source_domain":"even c>=4","target_parameter":"c+1","minimum":5,"parity":"odd","old_required_minimum":3,"exact_target":text_pos(wj_target)},
         "complete_mex_certificates":mex,"dependency_order":["Game and DFA","R=1","Z has R=1 option","U=1","E!=1"],
         "separate_F_chain":["old Wj odd>=3 =1","F_c M56 to Wj_(c+1)","F_even>=4 !=1"],
         "no_induction":True,"SG_evaluations":0,"parameter_sweeps":0,
         "accepted_claims":["R odd>=3 =1","U odd>=3 =1","E odd>=3 !=1","F even>=4 !=1"],
         "scope":"No exact P value, O-M12 closure, O equality or original-parent theorem from this support alone"}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/"observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent O-M12 right-support review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("2 complete tables: 22 raw operations, 14 summed distinct rows, 43 exact full-domain pair exclusions")
    print("14 exact DFA seed/EE/suffix profiles; R all zero, U D1 uniquely nonzero with checked R reply")
    print("3 proof reply edges; 2 actual parent-identification edges; old Wj called at odd c+1>=5")
    print("Accepted R=U=1 odd>=3, E!=1 odd>=3, F!=1 even>=4; no P or O closure")


if __name__=="__main__":
    main()


