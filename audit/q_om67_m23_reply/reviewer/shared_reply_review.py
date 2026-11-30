#!/usr/bin/env python3
"""Independent Reviewer proof-object reconstruction for the shared A reply.

No author checker/observations are read. No SG evaluator, recursive game tree,
parameter sweep, old mathematics program, or CI is used. Literal DFA data is
parsed from pinned inert source AST; every affine domain is checked exactly.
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
MANUSCRIPT_SHA = "aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155"
COMPANION_SHA = "e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e"
SOURCE_HASHES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "CRIM4_Q_TERMINAL_TWO_SUPPORT.md": "63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md": "8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1",
    "CRIM4_Q_ORIGINAL_D4_REDUCTION.md": "4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8",
    "CRIM4_Q_SECOND_ZERO_LAST_REPLY.md": "ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd",
    "CRIM4_Q_THREE_TWO_ZERO_ROW.md": "220a1035590dbbceccd2982e535a727a2b5aeed763586dece1ed5cddc0e27d73",
    "CRIM4_Q_LEFT_ZERO_BOUNDARY.md": "417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c",
}
SCOPE_HASHES = {
    "CRIM4_Q_D4_O_TWO_REDUCTION.md": "04b742e5e4b7a846a7f11d65b3360bbf2b3077b12db3c5eeaf9d937d328405a8",
    "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "d74d3c34e46f2e85a2b13797eba62714806a74f36fc497dc422c57bb450266f9",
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
    if isinstance(node,ast.Name) and node.id in {"x","c","t"}:
        return (1,0)
    if isinstance(node,ast.Name) and node.id=="d":
        return (1,-1)  # used only for supplemental O scope: d=x-1, x even>=4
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
    parser.add_argument("--proof-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/om67_frozen_inputs"))
    parser.add_argument("--manuscript",type=Path)
    parser.add_argument("--companion",type=Path)
    parser.add_argument("--output-dir",type=Path,default=Path("/workspace/scratch/41e6a1a96562/reviewer_om67/shared_reply_run"))
    args=parser.parse_args()
    assert git(args.repo,"rev-parse","HEAD").decode().strip()==PIN
    manuscript_path=args.manuscript or args.proof_dir/"CRIM4_Q_O_M23_M67_SHARED_REPLY.md"
    companion_path=args.companion or args.proof_dir/"CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md"
    raw=manuscript_path.read_bytes(); assert digest(raw)==MANUSCRIPT_SHA
    manuscript=raw.decode()
    raw=companion_path.read_bytes(); assert digest(raw)==COMPANION_SHA
    companion=raw.decode(); assert COMPANION_SHA in manuscript
    sources={}
    for name,expected in {**SOURCE_HASHES,**SCOPE_HASHES}.items():
        raw=git(args.repo,"show",f"{PIN}:research/{name}")
        assert digest(raw)==expected and (args.repo/"research"/name).read_bytes()==raw
        if name in SOURCE_HASHES:
            assert expected in manuscript
        sources[name]=raw.decode()

    # Exact accepted statements and domains, including the old EvenL >=4
    # restriction which the manuscript supplements by an actual new L2 proof.
    terminal=sources["CRIM4_Q_TERMINAL_TWO_SUPPORT.md"]
    assert "G(U_c)=1\\ (c\\text{ even})" in terminal and "G(V_c)=2\\ (c\\text{ even})" in terminal
    four=sources["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"]
    for exact in ("G(M_c)=3 for odd c and 0 for even c", "G(B_c)=1\\ (c\\text{ even})",
                  "U_c=(3,0,c,1)", "for even c>=2", "W_e=(3,0,e,0,1), for odd e>=3",
                  "G(W_e)=2 for every odd e>=3", "(c even >=4,k=1)",
                  "Hence both restricted C-prefix F families are SG 2 for every q>=0."):
        assert exact in four,exact
    s2=sources["CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md"]
    assert "G(C^*_c)=2\\ (c\\ge3\\text{ odd})" in s2
    old_l=sources["CRIM4_Q_ORIGINAL_D4_REDUCTION.md"].split("## 7.",1)[1].split("## 8.",1)[0]
    assert "L_c=(2,0,0,c,1),\\quad c\\ge4\\text{ even}" in old_l
    assert "We prove G(L_c)=1" in old_l and "No claim at c=2" in old_l
    dold=sources["CRIM4_Q_SECOND_ZERO_LAST_REPLY.md"].split("## 2.",1)[1].split("## 3.",1)[0]
    assert "For odd d>=3" in dold and "D_d=(2,0,0,d,1)" in dold and "G(D_d)=2" in dold
    three=sources["CRIM4_Q_THREE_TWO_ZERO_ROW.md"]
    assert "For positive integers c" in three and "L_c=(3,0,0,c)" in three and "G(L_c)=2\\ (c\\text{ odd})" in three
    mone=sources["CRIM4_Q_LEFT_ZERO_BOUNDARY.md"].split("## 3.",1)[1].split("## 4.",1)[0]
    assert "G(1,2,0,d,1)=2\\quad(d\\ge3\\text{ odd})" in mone
    assert "G(T_{2,c})=1\\quad(c\\ge2\\text{ even})" in companion

    transitions,accepting=literals(sources["crim4_family_automaton_check.py"])
    definitions={
        "L2":("2,0,0,2,1",2,(8,6)),
        "S":("3,0,0,x,1,0",1,(9,6)),
        "T":("3,0,0,x,0,0",2,(8,4)),
        "B_even":("3,0,0,x,1,1",2,(10,8)),
        "R_odd":("3,0,0,x,2",3,(8,6)),
        "B_odd":("3,0,0,x,1,1",3,(10,8)),
        "I":("2,0,0,x,1,0",4,(9,6)),
        "Q":("2,0,0,x,2",4,(8,6)),
        "A":("1,2,0,0,x,1,1",4,(12,10)),
    }
    sections={n:manuscript.split(f"## {n}.",1)[1].split(f"## {n+1}.",1)[0] for n in range(2,8)}
    table_blocks={
        "L2":sections[2],
        "S":sections[3].split("### 3.1",1)[1].split("### 3.2",1)[0],
        "T":sections[3].split("### 3.2",1)[1],
        "B_even":sections[4],
        "R_odd":sections[5].split("Now the complete table",1)[0],
        "B_odd":sections[5].split("Now the complete table",1)[1],
        "I":sections[6].split("### 6.1",1)[1].split("### 6.2",1)[0],
        "Q":sections[6].split("### 6.2",1)[1],
        "A":sections[7],
    }
    tables={}; profile_lookup={}; raw_by_table={}
    raw_total=distinct_total=pairs_total=0
    for name,(parent_text,lower,expected_counts) in definitions.items():
        parent=pos(parent_text); raw=moves(parent,lower); distinct=grouped(raw)
        assert (len(raw),len(distinct))==expected_counts
        assert read_table(table_blocks[name])==distinct,name
        pairs=[{"left":text_pos(p),"right":text_pos(q),**collision(p,q,lower)} for p,q in itertools.combinations(distinct,2)]
        rows=[]
        for p,labels in distinct.items():
            prof=profile(p,lower,transitions,accepting)
            profile_lookup[(name,",".join(labels))]=prof
            rows.append({"operations":labels,"child":text_pos(p),"actual_minimum_child":endpoint(p,lower),"DFA":prof})
        tables[name]={"parent":text_pos(parent),"minimum":lower,"parity":lower%2,"fixed":name=="L2",
                      "raw":len(raw),"distinct":len(distinct),"rows":rows,"all_affine_collision_certificates":pairs}
        raw_by_table[name]=raw
        raw_total+=len(raw); distinct_total+=len(distinct); pairs_total+=len(pairs)
    assert (raw_total,distinct_total,pairs_total)==(82,60,182)

    # Independently compare every complete fixed or variable word profile.
    seen=set(); name=None
    appendix=manuscript.split("### Complete canonical-word profiles",1)[1].split("### Author proof-object accounting",1)[0]
    for line in appendix.splitlines():
        heading=re.match(r"#### (L2|S|T|B_even|R_odd|B_odd|I|Q|A)$",line)
        if heading:
            name=heading[1]
        if not re.match(r"\| (D\d|M\d|drop)",line):
            continue
        fields=[x.strip().strip("`") for x in line.strip("|").split("|")]
        prof=profile_lookup[(name,fields[0])]
        if name=="L2":
            assert fields[1]==prof["word"] and int(fields[2])==prof["final_state"]
        else:
            labels,u,q,e,r,ee,v,final=fields
            assert [u,int(q),int(e),int(r),int(ee),v,int(final)]==[prof["u"],prof["q"],prof["minimum_exponent"],prof["seed"],prof["EE_image"],prof["v"],prof["final_state"]]
        seen.add((name,fields[0]))
    assert seen==set(profile_lookup) and len(seen)==60
    assert sum(p["kind"]=="fixed" for p in profile_lookup.values())==6
    assert profile_lookup[("S","D4")]["minimum_exponent"]==0
    assert endpoint(raw_by_table["S"]["D4"],1)==(3,0,0,0,1,0)
    assert profile_lookup[("S","D4")]["seed"]==profile_lookup[("S","D4")]["EE_image"]==2

    actual_conjugation=conjugation((2,0,0,1,1),(1,1,3,0))
    assert actual_conjugation["source_word"]=="EENNNENEN" and actual_conjugation["target_word"]=="ENENEEENN"
    assert actual_conjugation["source_rows_bottom_to_top"]==[2,2,2,3,4]
    assert actual_conjugation["target_rows_bottom_to_top"]==[1,2,5,5]

    # A theorem registry contains ONLY the explicitly named fixed premises and
    # complete new formulas, with literal tuple patterns and exact source domains.
    # It is not an evaluator for arbitrary game positions.
    contracts={
        "F2":("1,0,0,x,1",1,0,2,"old Terminal §2(6)"),
        "F1":("1,0,x,1",1,0,1,"old Terminal §2(6)"),
        "R2":("1,0,0,x,0",1,0,1,"Four III.2(2.3)"),
        "Mrow":("2,0,0,x",1,1,3,"Four I.6"),
        "S2rectangle":("1,1,x,0",3,1,2,"S2 §2.3"),
        "EvenL":("2,0,0,x,1",4,0,1,"old Original D4 §7"),
        "Dold":("2,0,0,x,1",3,1,2,"Second zero last reply §2"),
        "Uold":("3,0,x,1",2,0,2,"Four I.4.1"),
        "Wold":("3,0,x,0,1",3,1,2,"Four I.4.3"),
        "ThreeRow":("3,0,0,x",1,1,2,"Three two-zero row (1)"),
        "CF":("1,1,0,0,x,0,1",4,0,2,"Four I.7, q0 k1"),
        "Mone":("1,2,0,x,1",3,1,2,"Left-zero §3(4)"),
        "T2companion":("1,0,0,x,2",2,0,1,"independently reviewed T2 companion"),
        "newL":("2,0,0,x,1",2,0,1,"actual L2 plus old EvenL"),
        "newS":("3,0,0,x,1,0",1,1,1,"new S complete mex"),
        "newT":("3,0,0,x,0,0",2,0,1,"new T complete mex"),
        "newBeven":("3,0,0,x,1,1",2,0,1,"new B_even complete mex"),
        "newRodd":("3,0,0,x,2",3,1,1,"new R_odd complete mex"),
        "newBodd":("3,0,0,x,1,1",3,1,2,"new B_odd complete mex"),
        "newI":("2,0,0,x,1,0",4,0,2,"new I complete mex"),
        "newQ":("2,0,0,x,2",4,0,2,"new Q complete mex"),
        "newA":("1,2,0,0,x,1,1",4,0,2,"new A complete mex"),
    }
    domain_calls=[]; new_dependencies={name:set() for name in definitions}
    dependency_owner={"newL":"L2","newS":"S","newT":"T","newBeven":"B_even","newRodd":"R_odd","newBodd":"B_odd","newI":"I","newQ":"Q","newA":"A"}
    def theorem_call(name,argument,source_minimum,target,context):
        pattern,minimum,parity,value,source=contracts[name]
        assert target==substitute(pattern,argument),(name,text_pos(target))
        assert lower_value(argument,source_minimum)>=minimum
        assert at(argument,source_minimum)%2==parity and (2*argument[0])%2==0
        record={"context":context,"contract":name,"source":source,"target":text_pos(target),
                "argument":term_text(argument),"minimum_argument":at(argument,source_minimum),"source_domain_minimum":source_minimum,
                "required_minimum":minimum,"required_parity":parity,"value":value,"fixed_argument":argument[0]==0}
        if name=="newL":
            record["complete_domain_split"]="parameter 2 uses actual L2; every remaining even parameter is >=4 and uses unchanged EvenL"
        domain_calls.append(record)
        family=context.split(" ",1)[0]
        if name in dependency_owner and family in new_dependencies:
            new_dependencies[family].add(dependency_owner[name])
        return value

    # Fixed imported values used in actual L2.
    fixed_z_value=theorem_call("S2rectangle",(0,3),2,pos("1,1,3,0"),"L2 conjugation")
    assert fixed_z_value==2
    direct_specs=[
        ("L2","D1","F2",(0,2)),("L2","M45","Mrow",(0,3)),
        ("R_odd","M45","ThreeRow",(1,2)),("R_odd","drop","ThreeRow",(1,0)),
        ("B_odd","D4","newBeven",(1,-1)),("B_odd","D6","newS",(1,0)),("B_odd","M56","newRodd",(1,0)),
        ("I","M56","EvenL",(1,0)),("Q","D1","T2companion",(1,0)),("Q","D5","EvenL",(1,0)),
        ("A","M12","newBeven",(1,0)),
    ]
    exact_rows={("L2",raw_by_table["L2"]["D4"]):2}
    for family,label,contract,argument in direct_specs:
        p=raw_by_table[family][label]
        exact_rows[(family,p)]=theorem_call(contract,argument,definitions[family][1],p,family+" "+label)

    reply_specs=[
        ("L2","D5","D1","R2",(0,2)),("L2","M12","D1","F1",(0,2)),
        ("B_even","D4","D6","newS",(1,-1)),("B_even","D5","D6","newT",(1,0)),("B_even","drop","D1","newL",(1,0)),
        ("B_odd","D1","drop","Dold",(1,0)),("B_odd","D5","M12","Wold",(1,0)),
        ("B_odd","M12","D4","Wold",(1,0)),("B_odd","M45","M12","Uold",(1,1)),
        ("I","D1","drop","F2",(1,0)),
        ("A","D2","D6","CF",(1,0)),("A","D5","M12","newBodd",(1,-1)),
        ("A","D6","D2","CF",(1,0)),("A","D7","D1","newI",(1,0)),
        ("A","M23","M45","Mone",(1,1)),("A","M56","D1","Dold",(1,1)),("A","M67","D1","newQ",(1,0)),
    ]
    child_edges=[]; excluded_rows={}
    for family,label,reply,contract,argument in reply_specs:
        lower=definitions[family][1]; child=raw_by_table[family][label]
        target=moves(child,lower)[reply]
        value=theorem_call(contract,argument,lower,target,family+" "+label+" reply")
        excluded_rows[(family,child)]=value
        child_edges.append({"family":family,"first_operation":label,"source_child":text_pos(child),"reply":reply,
                            "target":text_pos(target),"value":value,"contract":contract,
                            "actual_minimum_source":endpoint(child,lower),"actual_minimum_target":endpoint(target,lower)})
    assert len(child_edges)==17

    # Explicit acyclic dependency graph. NewL is the established disjoint
    # assembly {2} + even>=4, not an invocation of an out-of-domain old theorem.
    order=list(definitions)
    rank={name:i for i,name in enumerate(order)}
    for family,dependencies in new_dependencies.items():
        assert all(rank[source]<rank[family] for source in dependencies),(family,dependencies)
    assert new_dependencies["B_even"]=={"S","T","L2"}
    assert new_dependencies["B_odd"]=={"S","R_odd","B_even"}
    assert new_dependencies["A"]=={"B_even","B_odd","I","Q"}

    conclusions={"L2":1,"S":1,"T":1,"B_even":1,"R_odd":1,"B_odd":2,"I":2,"Q":2,"A":2}
    mex_certificates={}
    for family,(parent_text,lower,_) in definitions.items():
        target_value=conclusions[family]; witnessed=set(); rows=[]
        for p,labels in grouped(raw_by_table[family]).items():
            prof=profile_lookup[(family,",".join(labels))]
            if prof["zero"]:
                cert={"exact_value":0,"reason":"whole-domain DFA or actual fixed word"}; witnessed.add(0)
                assert (family,p) not in exact_rows or exact_rows[(family,p)]==0
            elif (family,p) in exact_rows:
                value=exact_rows[(family,p)]; assert value!=0
                cert={"exact_value":value,"reason":"exact imported or earlier new theorem / fixed conjugation"}; witnessed.add(value)
            else:
                assert excluded_rows[(family,p)]==target_value,(family,text_pos(p))
                cert={"excluded_value":target_value,"reason":"checked single reply to that exact value"}
            assert cert.get("exact_value")!=target_value
            rows.append({"child":text_pos(p),"operations":labels,**cert})
        assert set(range(target_value))<=witnessed
        mex_certificates[family]={"conclusion":target_value,"known_present_values":sorted(witnessed),"complete_rows":rows}
    assert mex_certificates["R_odd"]["known_present_values"]==[0,2]
    assert all(x["exact_value"]==0 for x in mex_certificates["S"]["complete_rows"])
    assert all(x["exact_value"]==0 for x in mex_certificates["T"]["complete_rows"])

    # Actual smallest chain: A4's central-child merge reaches B3; the latter
    # has actual B2 as its central option; B2's drop child replies to actual L2.
    a_central=raw_by_table["A"]["D5"]
    assert endpoint(moves(a_central,4)["M12"],4)==(3,0,0,3,1,1)
    assert endpoint(raw_by_table["B_odd"]["D4"],3)==(3,0,0,2,1,1)
    assert endpoint(moves(raw_by_table["B_even"]["drop"],2)["D1"],2)==(2,0,0,2,1)
    boundary_chain={"A4_central_reply":(3,0,0,3,1,1),"B3_central_option":(3,0,0,2,1,1),
                    "B2_drop_child_reply":(2,0,0,2,1),"L2_value":1,"B2_value":1,"B3_value":2,"A4_value":2}

    # Exact source->child and child->A edges; no two-edge source path is
    # mistaken for a single option of O. Here d=x-1, x even>=4.
    o=pos("1,1,1,0,0,1,x-1,1,1"); o_moves=moves(o,4)
    p=pos("1,2,0,0,1,x-1,1,1"); v=pos("1,1,1,0,0,x,1,1")
    a=pos("1,2,0,0,x,1,1")
    assert o_moves["M23"]==p and o_moves["M67"]==v
    frontier=[]
    for first,child,reply in (("M23",p,"M56"),("M67",v,"M23")):
        assert moves(child,4)[reply]==a
        theorem_call("newA",(1,0),4,a,"frontier "+first)
        frontier.extend([{"source":text_pos(o),"move":first,"target":text_pos(child),"role":"O to child"},
                         {"source":text_pos(child),"move":reply,"target":text_pos(a),"target_value":2,"role":"single reply from O child"}])
    assert len(frontier)==4 and len(child_edges)+len(frontier)==21
    old_o=sources["CRIM4_Q_D4_O_TWO_REDUCTION.md"]
    assert read_table(old_o.split("## 2.",1)[1].split("## 3.",1)[0])==grouped(o_moves)
    assert len(o_moves)==16 and len(grouped(o_moves))==14
    baseline={"D2","D8","M12","M23","M67","M89"}
    assert "D2,D8,M12,M23,M67,M89" in old_o.split("**Current update (1 December",1)[0]
    residual=baseline-{"M23","M67"}; assert residual=={"D2","D8","M12","M89"}
    central=o_moves["D7"]
    assert moves(central,4)["D7"]==pos("1,1,1,0,0,1,x-3,1,1")
    assert endpoint(moves(central,4)["D7"],4)==(1,1,1,0,0,1,1,1,1)
    scope_text=sources["CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"].split("### 32.5",1)[1].split("## 33.",1)[0]
    assert "13/18 closed for odd d>=5" in scope_text and "12/18" in scope_text
    original=moves(pos("1,1,1,1,1,1,x-1,1,1"),4)
    assert len(original)==len(grouped(original))==18

    out={"kind":"independent symbolic reconstruction, no SG calculation","pin":PIN,
         "manuscript_sha256":MANUSCRIPT_SHA,"companion_sha256":COMPANION_SHA,
         "companion_acceptance":"T2 independently reviewed before this proof; T3 is not used",
         "source_sha256":SOURCE_HASHES,"scope_source_sha256":SCOPE_HASHES,
         "tables":tables,"counts":{"raw":raw_total,"distinct_within_tables_sum":distinct_total,"all_pair_comparisons":pairs_total,
                                    "variable_profiles":54,"fixed_profiles":6,"child_reply_edges":17,"frontier_edges":4,
                                    "individual_contract_uses_including_fixed":len(domain_calls)},
         "actual_fixed_conjugation":actual_conjugation,"all_contract_calls":domain_calls,
         "new_dependency_order":order,"new_dependency_edges":{k:sorted(v) for k,v in new_dependencies.items()},
         "L_domain_assembly":{"actual_2":"new complete L2 mex","even_>=4":"unchanged old EvenL theorem"},
         "complete_mex_certificates":mex_certificates,"child_reply_edges":child_edges,"boundary_chain":boundary_chain,
         "frontier_edges":frontier,"residual_noncentral_O_rows":sorted(residual),
         "pointwise_conditions_including_central":5,"pointwise_at_d3":4,
         "central_scope":"actual O1 reply at d3; otherwise requires established O_(d-2)=2",
         "original_parent_closed_counts_unchanged":{"odd d>=5":"13/18","d=3":"12/18"},
         "no_new_induction":True,"no_unproved_B1":True,"no_A_c2_claim":True,"no_O_value":True,
         "SG_evaluations":0,"numeric_parameter_sweeps":0}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/"shared_reply_observations.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print("Independent shared-A / O-M23+M67 symbolic review PASS")
    print(f"Frozen manuscript SHA256 {MANUSCRIPT_SHA}")
    print("9 complete tables: 82 raw; 60 summed distinct; 182 all-domain pairs")
    print("54 EE-fixed variable profiles; 6 actual fixed words; S1 central exponent zero checked")
    print("Actual L2 conjugation and complete mex; explicit L2->B2->B3->A4 boundary chain")
    print(f"17 child replies + 4 frontier edges; {len(domain_calls)} individually checked contract uses including fixed calls")
    print("A even>=4 =2; O-M23 and O-M67 closed; four noncentral residuals; original counts unchanged")


if __name__=="__main__":
    main()
