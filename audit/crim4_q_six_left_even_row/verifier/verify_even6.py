#!/usr/bin/env python3
"""Independent Q-only verification: explicit named one-step and affine checks.

No SG evaluator, recursive game traversal, parameter samples, old-program imports,
certificates or CI are used. Fixed positive values are theorem inputs. DFA rejection
is recorded only as nonzero and never establishes a particular positive value.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import subprocess
from fractions import Fraction
from itertools import combinations
from pathlib import Path

COMMIT = "9061df7a0679e423c644145caa33c061f113dff5"
BASE_SHA = "37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725"
MAIN_SHA = "0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba"
SOURCES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "research/CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md": "73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74",
    "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "5e418237d37a1f1d899cff9fe8df60951827fa96d5fac6da18dcab459793638f",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_SIX_LEFT_B6_REDUCTION.md": "adbb79d1a85e9b8f75732b2770ff14184aadc0f066a7ad3a4b6121c57d387d55",
    "research/CRIM4_Q_SIX_LEFT_BOUNDARY.md": "d5c28dd3c6d39ba680cad74fd7e11a1e3b47633c606b2cd237e2292a7d615e2b",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, name, observed=None):
    if not condition:
        raise AssertionError(f"{name}: {observed!r}")


def normalize(seq):
    result = list(seq)
    while result and result[0] == 0:
        result.pop(0)
    return tuple(result)


def move(seq, kind, index=None):
    seq = tuple(seq)
    if kind == "D":
        require(0 <= index < len(seq) and seq[index] > 0, "legal decrement", (seq,index))
        return normalize(seq[:index] + (seq[index]-1,) + seq[index+1:])
    if kind == "M":
        require(0 <= index < len(seq)-1, "legal adjacent merge", (seq,index))
        return seq[:index] + (seq[index]+seq[index+1],) + seq[index+2:]
    if kind == "F":
        require(bool(seq), "legal final deletion", seq)
        return seq[:-1]
    raise ValueError(kind)


def immediate(seq):
    # A single named position only. Never recurse into children.
    ans = {f"D{i+1}": move(seq,"D",i) for i,x in enumerate(seq) if x>0}
    ans.update({f"M{i+1}{i+2}": move(seq,"M",i) for i in range(len(seq)-1)})
    ans["F"] = move(seq,"F")
    return ans


def boundary(seq):
    require(not seq or seq[0]>0, "canonical increment sequence", seq)
    require(all(x>=0 for x in seq), "nonnegative increments", seq)
    return "".join("E"*x+"N" for x in seq)


def from_boundary(word):
    word=word.lstrip("N").rstrip("E")
    if not word:
        return ()
    result=[]
    width=0
    for letter in word:
        if letter=="E":
            width+=1
        else:
            result.append(width)
            width=0
    return tuple(result)


def transpose(seq):
    return from_boundary(boundary(seq)[::-1].translate(str.maketrans("EN","NE")))


def parse_dfa(blob):
    # Literal AST extraction only; never execute/import any old code.
    values={}
    for node in ast.parse(blob).body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            name=node.targets[0].id
            if name=="TRANSITIONS":
                values[name]=ast.literal_eval(node.value)
            elif name=="ACCEPTING":
                require(isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=="frozenset", "accepting literal syntax")
                values[name]=frozenset(ast.literal_eval(node.value.args[0]))
    require(len(values["TRANSITIONS"])==17,"DFA size")
    require(values["ACCEPTING"]=={0,1,2,4,10,14,16},"accepting literal")
    return values["TRANSITIONS"],values["ACCEPTING"]


def read_fixed_sources(repo):
    blobs={}
    manifest={"commit":COMMIT,"sources":[]}
    for path,expected in SOURCES.items():
        data=subprocess.check_output(["git","-C",str(repo),"show",f"{COMMIT}:{path}"])
        observed=sha(data)
        require(observed==expected,"fixed source hash",(path,expected,observed))
        blobs[path]=data.decode()
        oid=subprocess.check_output(["git","-C",str(repo),"rev-parse",f"{COMMIT}:{path}"],text=True).strip()
        manifest["sources"].append({"path":path,"git_blob":oid,"sha256":observed})
    return blobs,manifest


def verify_base(run,accepting):
    helpers={"E":(2,0,1,1,0),"C":(2,2,1,1,0),"D":(2,1,1,2,0),"A":(2,1,0,1,1,0)}
    initial={"E":(1,0,1,1,0),"C":(1,2,1,1,0),"D":(1,1,1,2,0),"A":(1,1,0,1,1,0)}
    helper_records=[]
    for name,seq in helpers.items():
        word=boundary(seq)
        require(word.startswith("EEN") and word.endswith("ENN"),"exact two-letter boundary runs",name)
        require(len(word)%2==1,"odd helper boundary length",name)
        letters=[]
        targets=set()
        for index,letter in enumerate(word):
            raw=word[:index]+word[index+1:]
            child=from_boundary(raw)
            targets.add(child)
            if index<2:
                kind="initial E"
                require(child==initial[name],"initial-E exceptional target",(name,index,child))
            elif index>=len(word)-2:
                kind="final N"
                require(child==seq[:-1],"final-N exceptional target",(name,index,child))
                require(run(boundary(child))==2,"explicit final-N zero option",(name,child))
            else:
                kind="protected"
                require(raw==boundary(child),"no internal canonical trimming",(name,index))
                require(raw.startswith("EE") and raw.endswith("NN") and len(raw)%2==0,"protected-ends input domain",(name,index))
                # Applying the imported protected-ends theorem; the DFA check is
                # additional exact literal corroboration of these named words.
                require(run(raw) in accepting,"helper protected zero child",(name,index))
            letters.append({"index":index+1,"deleted":letter,"class":kind,"child":child,"dfa_state":run(boundary(child))})
        ops=immediate(seq)
        require(set(ops.values())==targets,"letter/composition move exhaustiveness",name)
        require(run(boundary(initial["E"]))==2,"E initial exception is zero")
        helper_records.append({"helper":name,"position":seq,"boundary":word,"boundary_length":len(word),"raw_composition_operations":len(ops),"distinct_children":len(targets),"letter_deletions":letters})
    require(move(initial["A"],"M",0)==helpers["E"],"A initial exception has E reply")

    K=(2,1,1,1,1,1)
    expected={
        "D1":(1,1,1,1,1,1),"D2":(2,0,1,1,1,1),"D3":(2,1,0,1,1,1),
        "D4":(2,1,1,0,1,1),"D5":(2,1,1,1,0,1),"D6":(2,1,1,1,1,0),
        "M12":(3,1,1,1,1),"M23":(2,2,1,1,1),"M34":(2,1,2,1,1),
        "M45":(2,1,1,2,1),"M56":(2,1,1,1,2),"F":(2,1,1,1,1)}
    states={"D1":10,"D2":2,"D3":8,"D4":2,"D5":8,"D6":2,"M12":8,"M23":8,"M34":2,"M45":8,"M56":2,"F":5}
    require(immediate(K)==expected,"complete K first-move table")
    require(len(set(expected.values()))==12,"twelve distinct K children")
    zeros={"D1","D2","D4","D6","M34","M56"}
    reply_targets={"D3":helpers["A"],"D5":(2,1,1,1,0,0),"M12":(3,1,1,1,0),"M23":helpers["C"],"M45":helpers["D"]}
    old_y=(3,1,1,1,0)
    require(transpose(reply_targets["D5"])==old_y,"D5 reply conjugacy")
    require(old_y==(3,)+(1,)*3+(0,),"Old Lemma 2 domain d=n=3")
    rows=[]
    for label,child in expected.items():
        state=run(boundary(child))
        require(state==states[label],"K DFA state",(label,state))
        if label in zeros:
            require(state in accepting,"K zero classification",label)
            reason={"kind":"SG 0 via DFA"}
        elif label in reply_targets:
            reply=move(child,"D",len(child)-1)
            require(reply==reply_targets[label],"K literal SG-1 reply",(label,reply))
            reason={"kind":"one-step reply to established SG 1","reply":reply}
        else:
            require(label=="F" and child==(2,1,1,1,1),"fixed final-drop endpoint P0")
            reason={"kind":"fixed Endpoint Section 4 lower bound >=3"}
        rows.append({"operation":label,"child":child,"dfa_state":state,**reason})
    require(set(expected)==zeros|set(reply_targets)|{"F"},"K zero-present / one-absent coverage")
    S7=(1,)*7
    X2=(1,)*6+(2,)
    require(move(X2,"D",6)==S7 and move(S7,"M",0)==K,"user's exact c=2 two-edge chain")

    # Only new dependency edges are traversed. Accepted theorem internals are
    # not re-proved or re-run. Their actual source dependencies were read.
    deps={"E":set(),"C":set(),"D":set(),"A":{"E"},"K":{"A","C","D"},"S7_not1":{"K"}}
    order=[]
    pending=dict(deps)
    while pending:
        ready=[x for x,d in pending.items() if d<=set(order)]
        require(bool(ready),"new base dependency DAG is acyclic",pending)
        for x in ready:
            order.append(x)
            pending.pop(x)
    return {"scope":"K=1; no X2 value assumed","helpers":helper_records,"K_children":rows,"zero_children":sorted(zeros),"reply_children":sorted(reply_targets),"dependency_order":order,"c2_chain":[X2,S7,K],"mex_contract":{"zero_present":True,"one_absent_for_every_child":True,"conclusion":"G(K)=1"}}


# Affine arithmetic: (a,b) denotes a*h+b for every integer h>=0.
# The single symbolic parameter is c=2+2*h. No h values are sampled.
C=(2,2)
CM1=(2,1)
CM2=(2,0)
CP1=(2,3)


def sym(seq):
    return tuple((0,x) if isinstance(x,int) else x for x in seq)


def smove(seq,kind,index=None):
    if kind=="D":
        require(seq[index][0]>=0 and seq[index][1]>=1,"uniformly legal affine decrement",(seq,index))
        a,b=seq[index]
        out=seq[:index]+((a,b-1),)+seq[index+1:]
        while out and out[0]==(0,0):
            out=out[1:]
        return out
    if kind=="M":
        require(index+1<len(seq),"uniformly legal affine merge")
        a,b=seq[index]; d,e=seq[index+1]
        return seq[:index]+((a+d,b+e),)+seq[index+2:]
    if kind=="F":
        return seq[:-1]
    raise ValueError(kind)


def simmediate(seq):
    ans={}
    for i,(a,b) in enumerate(seq):
        if (a,b)!=(0,0):
            require(a>=0 and b>=1,"positive increment throughout c>=2",(seq,i))
            ans[f"D{i+1}"]=smove(seq,"D",i)
    ans.update({f"M{i+1}{i+2}":smove(seq,"M",i) for i in range(len(seq)-1)})
    ans["F"]=smove(seq,"F")
    return ans


def display(seq):
    def term(pair):
        a,b=pair
        if a==0:
            return b
        require(a==2,"only one variable coordinate",pair)
        return "c" if b==2 else f"c{b-2:+d}"
    return [term(x) for x in seq]


def collision(left,right):
    """Exact solution of all coordinate equalities over integers h>=0."""
    if len(left)!=len(right):
        return "none"
    root=None
    for (a,b),(d,e) in zip(left,right):
        slope=a-d; constant=b-e
        if slope==0:
            if constant:
                return "none"
        else:
            candidate=Fraction(-constant,slope)
            if root is not None and candidate!=root:
                return "none"
            root=candidate
    if root is None:
        return "all"
    return f"h={root}" if root>=0 and root.denominator==1 else "none"


def orbit_certificate(seq,run):
    variables=[i for i,(a,b) in enumerate(seq) if a]
    require(len(variables)<=1,"one affine E block per child",seq)
    if not variables:
        word=boundary(tuple(b for a,b in seq))
        state=run(word)
        return {"fixed_state":state,"states":[state]}
    i=variables[0]
    a,b=seq[i]
    require(a==2 and b>=0,"nonnegative even-step variable exponent",seq)
    prefix=boundary(tuple(y for x,y in seq[:i]))
    suffix="N"+boundary(tuple(y for x,y in seq[i+1:]))
    before=run(prefix)
    state=run("E"*b,before)
    seen={}; orbit=[]
    while state not in seen:
        seen[state]=len(orbit)
        orbit.append(state)
        state=run("EE",state)
    entry=seen[state]
    # This closes a finite deterministic transition orbit. Every h>=0 is
    # covered by the initial segment and repeated cycle; it is not a sweep.
    require(len(orbit)<=17,"exact DFA finite-state closure bound")
    final_states=[run(suffix,x) for x in orbit]
    return {"prefix_state":before,"E_base":b,"repeat":"EE","orbit":orbit,"cycle_entry":entry,"suffix":suffix,"output_states":final_states,"states":sorted(set(final_states))}


def check_affine_table(name,parent,expected,states,zero_labels,run,accepting,duplicate_groups):
    parent=sym(parent)
    actual=simmediate(parent)
    expected={label:sym(seq) for label,seq in expected.items()}
    require(actual==expected,"complete affine first-move table",name)
    universal=[]
    for (label,left),(other,right) in combinations(actual.items(),2):
        outcome=collision(left,right)
        require(outcome in {"all","none"},"no exceptional parameter collision",(name,label,other,outcome))
        if outcome=="all":
            universal.append(sorted([label,other]))
    require(sorted(universal)==sorted([sorted(x) for x in duplicate_groups]),"only declared duplicate operations",(name,universal))
    groups={}
    for label,seq in actual.items():
        groups.setdefault(seq,[]).append(label)
    rows=[]
    for child,labels in groups.items():
        certificate=orbit_certificate(child,run)
        required=states.get(labels[0])
        if required is not None:
            required={required} if isinstance(required,int) else set(required)
            require(set(certificate["states"])==required,"all-c claimed DFA state",(name,labels,certificate))
        is_zero=any(label in zero_labels for label in labels)
        if is_zero:
            require(set(certificate["states"])<=accepting,"all-c zero theorem application",(name,labels))
        rows.append({"operations":labels,"child":display(child),"zero_claim":is_zero,"dfa":certificate})
    return actual,{"parent":display(parent),"domain":"c=2+2*h, h an arbitrary nonnegative integer","raw_operations":len(actual),"distinct_children":len(groups),"duplicate_pairs":universal,"all_other_pairwise_affine_collision_equations":"no nonnegative integer solution","rows":rows}


def verify_main(run,accepting):
    templates={"V":(2,0,1,1,C),"U":(2,1,1,0,C),"R":(3,1,1,1,C),"W":(5,1,C),"S":(1,1,3,1,C),"T":(2,0,1,1,1,C),"J":(2,1,1,0,1,C),"X":(1,1,1,1,1,1,C)}
    expected={
      "V":{"D1":(1,0,1,1,C),"D3":(2,0,0,1,C),"D4":(2,0,1,0,C),"D5":(2,0,1,1,CM1),"M12":(2,1,1,C),"M23":(2,1,1,C),"M34":(2,0,2,C),"M45":(2,0,1,CP1),"F":(2,0,1,1)},
      "U":{"D1":(1,1,1,0,C),"D2":(2,0,1,0,C),"D3":(2,1,0,0,C),"D5":(2,1,1,0,CM1),"M12":(3,1,0,C),"M23":(2,2,0,C),"M34":(2,1,1,C),"M45":(2,1,1,C),"F":(2,1,1,0)},
      "R":{"D1":(2,1,1,1,C),"D2":(3,0,1,1,C),"D3":(3,1,0,1,C),"D4":(3,1,1,0,C),"D5":(3,1,1,1,CM1),"M12":(4,1,1,C),"M23":(3,2,1,C),"M34":(3,1,2,C),"M45":(3,1,1,CP1),"F":(3,1,1,1)},
      "W":{"D1":(4,1,C),"D2":(5,0,C),"D3":(5,1,CM1),"M12":(6,C),"M23":(5,CP1),"F":(5,1)},
      "S":{"D1":(1,3,1,C),"D2":(1,0,3,1,C),"D3":(1,1,2,1,C),"D4":(1,1,3,0,C),"D5":(1,1,3,1,CM1),"M12":(2,3,1,C),"M23":(1,4,1,C),"M34":(1,1,4,C),"M45":(1,1,3,CP1),"F":(1,1,3,1)},
      "T":{"D1":(1,0,1,1,1,C),"D3":(2,0,0,1,1,C),"D4":(2,0,1,0,1,C),"D5":(2,0,1,1,0,C),"D6":(2,0,1,1,1,CM1),"M12":(2,1,1,1,C),"M23":(2,1,1,1,C),"M34":(2,0,2,1,C),"M45":(2,0,1,2,C),"M56":(2,0,1,1,CP1),"F":(2,0,1,1,1)},
      "J":{"D1":(1,1,1,0,1,C),"D2":(2,0,1,0,1,C),"D3":(2,1,0,0,1,C),"D5":(2,1,1,0,0,C),"D6":(2,1,1,0,1,CM1),"M12":(3,1,0,1,C),"M23":(2,2,0,1,C),"M34":(2,1,1,1,C),"M45":(2,1,1,1,C),"M56":(2,1,1,0,CP1),"F":(2,1,1,0,1)},
      "X":{"D1":(1,1,1,1,1,C),"D2":(1,0,1,1,1,1,C),"D3":(1,1,0,1,1,1,C),"D4":(1,1,1,0,1,1,C),"D5":(1,1,1,1,0,1,C),"D6":(1,1,1,1,1,0,C),"D7":(1,1,1,1,1,1,CM1),"M12":(2,1,1,1,1,C),"M23":(1,2,1,1,1,C),"M34":(1,1,2,1,1,C),"M45":(1,1,1,2,1,C),"M56":(1,1,1,1,2,C),"M67":(1,1,1,1,1,CP1),"F":(1,1,1,1,1,1)}
    }
    central={"V":"D5","U":"D5","R":"D5","W":"D3"}
    positive={name:{central[name]} for name in central}
    positive.update({"S":{"D1","D5","M23"},"T":{"M56","F"},"J":{"M56","F"},"X":{"D1","D3","D5","D7","M23","M45"}})
    zero_labels={name:set(rows)-positive[name] for name,rows in expected.items()}
    duplicates={"V":[["M12","M23"]],"U":[["M34","M45"]],"R":[],"W":[],"S":[],"T":[["M12","M23"]],"J":[["M34","M45"]],"X":[]}
    state_maps={name:{label:2 for label in zero_labels[name]} for name in expected}
    state_maps["S"].update({"D1":12,"D5":8,"M23":9})
    state_maps["T"].update({"M56":8,"F":8})
    state_maps["J"].update({"M56":8,"F":8})
    state_maps["X"].update({"D1":12,"D3":9,"D5":9,"D7":{3,8},"M23":9,"M45":9,"M67":14,"F":10})
    actual={}; tables={}
    for name in templates:
        actual[name],tables[name]=check_affine_table(name,templates[name],expected[name],state_maps[name],zero_labels[name],run,accepting,duplicates[name])
    require({name:t["distinct_children"] for name,t in tables.items()}=={"V":8,"U":8,"R":10,"W":6,"S":10,"T":10,"J":10,"X":14},"all stated distinct-child counts")

    # Exact fixed bases: domain applications, with no SG computation.
    require(transpose((2,1,1,0,0))==(3,1,1,0),"U0 conjugacy to Four III.4 at d=1")
    require((3,1,1,1,0)==(3,)+(1,)*3+(0,),"R0 Old Y_3(3)")
    require((5,1,0)==(5,)+(1,)*1+(0,),"W0 Old Y_5(1)")
    for d,n in [(3,3),(5,1),(3,1)]:
        require(d>=3 and d%2==1 and n>=1 and n%2==1,"Old Y suffix input domain",(d,n))
    prefix=(1,1)
    bottom=[]; width=0
    for increment in prefix:
        width+=increment; bottom.append(width)
    descending=bottom[::-1]
    columns=[sum(row>=j for row in descending) for j in range(1,width+1)]
    require(all(x%2==0 for x in descending[::2]+columns[::2]),"S2 prefix is OAE")
    require((1,1,3,1,0)==prefix+(3,1,0),"S0 exact terminal-zero lifted suffix")
    bases={"V0":{"position":[2,0,1,1,0],"input":"New Base E=1"},"U0":{"position":[2,1,1,0,0],"conjugate":[3,1,1,0],"input":"Four III.4 (4.1), positive odd d=1"},"R0":{"position":[3,1,1,1,0],"input":"Old Lemma 2, (d,n)=(3,3)"},"W0":{"position":[5,1,0],"input":"Old Lemma 2, (d,n)=(5,1)"},"S0":{"position":[1,1,3,1,0],"input":"Old Section 3.3, Theorem 3; S2 OAE, suffix Y_3(1)","prefix_rows":descending,"prefix_columns":columns}}

    replies=[]; covered={name:set(zero_labels[name]) for name in templates}
    def reply(name,label,kind,index,target,source,domain="c even >=2"):
        target=sym(target)
        observed=smove(actual[name][label],kind,index)
        require(observed==target,"literal affine SG-1 reply",(name,label,display(observed),display(target)))
        replies.append({"parent_family":name,"first_operation":label,"reply_operation":kind,"reply_index_one_based":None if index is None else index+1,"target":display(target),"SG1_source":source,"domain":domain})
        covered[name].add(label)
    for name,label in central.items():
        target=templates[name][:-1]+(CM2,)
        reply(name,label,"D",len(templates[name])-1,target,f"{name} at c-2 by induction from exact c=0 base")
        require(CM2[1]>=0 and CM2[0]%2==CM2[1]%2==0,"helper predecessor remains even >=0")
    reply("S","D1","D",0,(3,1,C),"Four III.4: G(3,1,c)=1 for even c>=2")
    reply("S","D5","D",4,(1,1,3,1,CM2),"S at c-2 by induction from S0")
    reply("S","M23","M",0,templates["W"],"W_c already established")
    reply("T","M56","D",4,templates["V"],"V_c already established")
    reply("J","M56","D",4,templates["U"],"U_c already established")
    require(transpose((2,0,1,1,1))==(1,1,1,2,0),"T final-drop conjugacy")
    require(transpose((2,1,1,0,1))==(1,2,1,1,0),"J final-drop conjugacy")
    covered["T"].add("F"); covered["J"].add("F")
    reply("X","D1","F",None,(1,)*5,"Four II.1: S5=1")
    reply("X","D3","M",0,templates["T"],"T_c already established")
    reply("X","D5","M",0,templates["J"],"J_c already established")
    reply("X","M23","M",0,templates["R"],"R_c already established")
    reply("X","M45","M",2,templates["S"],"S_c already established")
    reply("X","D7","D",6,(1,)*6+(CM2,),"X at c-2 by induction from c=2",domain="c even >=4, equivalently h>=1")
    require(CM2[0]*1+CM2[1]>=2,"main predecessor remains even >=2 when h>=1")
    require((CM2[0]-C[0],CM2[1]-C[1])==(0,-2),"strict decrease by two")
    X2=(1,)*6+(2,); S7=(1,)*7; K=(2,1,1,1,1,1)
    require(move(X2,"D",6)==S7 and move(S7,"M",0)==K,"c2 special central reply")
    central_cert=next(row["dfa"] for row in tables["X"]["rows"] if row["operations"]==["D7"])
    require(central_cert["output_states"][0]==3 and central_cert["cycle_entry"]==1 and central_cert["output_states"][1:]==[8],"exact c2-versus-later D7 state distinction",central_cert)
    for name in templates:
        require(bool(zero_labels[name]) and covered[name]==set(expected[name]),"complete zero-present/one-absent mex coverage",name)

    L2=(1,1,0,0,1,1,2)
    Lchild=move(L2,"D",6)
    require(transpose(Lchild)==(1,1,1,3,1),"invalid alternate L2 reply counterexample")
    require(3>=1 and 3%2==1,"fixed Interface E3 odd domain")

    deps={"E":set(),"C_base":set(),"D_base":set(),"A_base":{"E"},"K":{"A_base","C_base","D_base"},"V":{"E"},"U":set(),"R":set(),"W":set(),"S":{"W"},"T":{"V"},"J":{"U"},"X":{"K","R","S","T","J"}}
    todo=dict(deps); order=[]
    while todo:
        ready=[x for x,v in todo.items() if v<=set(order)]
        require(bool(ready),"combined nonrecursive dependency DAG",todo)
        for x in ready:
            order.append(x); todo.pop(x)
    inductive={name:{"measure":"c","step":-2,"base_c":0} for name in ["V","U","R","W","S"]}
    inductive["X"]={"measure":"c","step":-2,"base_c":2}
    for name,contract in inductive.items():
        require(contract["step"]<0 and contract["base_c"] in [0,2],"well-founded induction measure",name)

    old_open={"D4","D5","D6","D7","M12","M23","M34"}
    remaining=old_open-{"D7"}
    require(remaining=={"D4","D5","D6","M12","M23","M34"},"exact parent obligation set update")
    require(move((1,)*6+(5,),"D",6)==(1,)*6+(4,),"selected parent's SG1 D7 child")
    odd_parent=sym((1,)*6+((2,3),))
    require(smove(odd_parent,"D",6)==sym(templates["X"]),"all odd d>=3 have established even SG1 child")
    require(smove(odd_parent,"F")==sym((1,)*6),"all odd d>=3 have S6 zero child")
    require(6>=0 and 6%2==0,"named V6 consequence lies within even V domain")
    consequences={"X5_6_0":{"new_one_witness":"D7=X4(6,0)=1","zero_witness":"final deletion S6=0","new_no_two_rows":["D7"],"remaining_no_two_rows":sorted(remaining),"parent_exact_value":"not proved","available_lower_bound":2,"exact_mex_equivalence":"parent=2 iff all six remaining rows avoid 2"},"odd_spike":"G(X_d(6,0))>=2 for every odd d>=3; no exact odd value","local_test":"V6=1 implies B6>=3 by the accepted B6 conditional supplement; other five direct-D3 obligations remain open"}
    return {"tables":tables,"exact_c0_bases":bases,"literal_affine_replies":replies,"T_J_terminal_inputs":{"T":"Interface Section 4.2 at c=2 gives conjugate >=3","J":"Endpoint equation (1) gives conjugate 2"},"c2_central_reply":[X2,S7,K],"c2_state_exception":central_cert,"alternate_L2_counterexample":{"child":Lchild,"conjugate":transpose(Lchild),"SG1_input":"Interface (1), positive odd parameter 3"},"dependency_order":order,"induction_contracts":inductive,"mex_conclusions":{"V_U_R_W_S":"SG 1 for even c>=0","T_J_X":"SG 1 for even c>=2"},"parent_consequences":consequences}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",required=True,type=Path)
    p.add_argument("--base-draft",required=True,type=Path)
    p.add_argument("--main-draft",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    args=p.parse_args()
    data=args.base_draft.read_bytes()
    require(sha(data)==BASE_SHA,"base handoff hash before content use")
    main_data=args.main_draft.read_bytes()
    require(sha(main_data)==MAIN_SHA,"main handoff hash before content use")
    blobs,manifest=read_fixed_sources(args.repo)
    transitions,accepting=parse_dfa(blobs["research/crim4_family_automaton_check.py"])
    def run(word,state=0):
        for letter in word:
            state=transitions[state][0 if letter=="E" else 1]
        return state
    results={"status":"PASS","role":"fresh-context independent verifier","commit":COMMIT,"drafts":{"base":{"path":str(args.base_draft.resolve()),"sha256":sha(data)},"main":{"path":str(args.main_draft.resolve()),"sha256":sha(main_data)}},"base":verify_base(run,accepting),"main":verify_main(run,accepting),"method_limits":["No SG evaluator or SG recursion","No game-tree expansion or search","No parameter sampling or sweeps","No old checker/test/certificate/CI execution","Old automaton file is only an AST literal-data input","No particular positive SG value follows from DFA rejection","Accepted source proofs are used, not re-proved"]}
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/"source_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    (args.out/"result.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps({"status":results["status"],"draft_sha256":{"base":sha(data),"main":sha(main_data)},"fixed_sources":len(manifest["sources"]),"base_helper_lengths":{x["helper"]:x["boundary_length"] for x in results["base"]["helpers"]},"K_distinct_children":len(results["base"]["K_children"]),"K_zero_children":results["base"]["zero_children"],"K_reply_children":results["base"]["reply_children"],"all_c_move_counts":{name:{"raw":t["raw_operations"],"distinct":t["distinct_children"]} for name,t in results["main"]["tables"].items()},"X_D7_c2_vs_later":results["main"]["c2_state_exception"],"dependency_order":results["main"]["dependency_order"],"parent_consequences":results["main"]["parent_consequences"]},indent=2))


if __name__=="__main__":
    main()
