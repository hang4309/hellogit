#!/usr/bin/env python3
"""Author-only affine/DFA transcription of H and the conditional U table."""
import ast
import hashlib
import itertools
import json
import subprocess
from fractions import Fraction

PIN="afde3ffa4f9a7a2ece4b8443ca409950665c5148"
REPO="/workspace/scratch/41e6a1a96562/open-math-research"
SOURCES={
"research/CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
"research/crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
"research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md":"9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
"research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md":"0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583",
}
raw={}
for p,h in SOURCES.items():
    raw[p]=subprocess.check_output(["git","show",PIN+":"+p],cwd=REPO)
    assert hashlib.sha256(raw[p]).hexdigest()==h
lit={}
for n in ast.parse(raw["research/crim4_family_automaton_check.py"]).body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        key=n.targets[0].id
        if key=="TRANSITIONS":lit[key]=ast.literal_eval(n.value)
        elif key=="ACCEPTING":
            assert isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=="frozenset"
            lit[key]=frozenset(ast.literal_eval(n.value.args[0]))
T=lit["TRANSITIONS"];AC=lit["ACCEPTING"]
def af(a):return {"d":(1,0),"d-1":(1,-1),"d+1":(1,1)}[a] if isinstance(a,str) else (0,a)
def P(*x):return tuple(map(af,x))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def norm(x):
    while x and x[0]==(0,0):x=x[1:]
    return x
def legal(x):
    out=[]
    for i,a in enumerate(x):
        assert a[0]>=0 and 3*a[0]+a[1]>=0
        if 3*a[0]+a[1]>0:out.append(("D"+str(i+1),norm(x[:i]+(add(a,(0,-1)),)+x[i+1:])))
        else:assert a==(0,0)
    for i in range(len(x)-1):out.append(("M"+str(i+1)+str(i+2),x[:i]+(add(x[i],x[i+1]),)+x[i+2:]))
    out.append(("drop",x[:-1]))
    return out
def delta(q,w):
    for a in w:q=T[q][0 if a=="E" else 1]
    return q
def profile(x):
    inds=[i for i,a in enumerate(x) if a[0]];assert len(inds)==1
    i=inds[0];assert x[i][0]==1
    u="".join("E"*a[1]+"N" for a in x[:i]);v="N"+"".join("E"*a[1]+"N" for a in x[i+1:])
    q=delta(0,u);m=3+x[i][1];r=delta(q,"E"*m);assert delta(r,"EE")==r
    s=delta(r,v)
    return {"u":u,"offset":x[i][1],"v":v,"q":q,"least_exponent":m,"r":r,"EE_r":delta(r,"EE"),"final":s,"zero":s in AC}
def separated(x,y):
    if len(x)!=len(y):return "length"
    root=None
    for a,b in zip(x,y):
        s=a[0]-b[0];c=a[1]-b[1]
        if not s:
            if c:return "constant contradiction"
        else:
            z=Fraction(-c,s)
            if root is not None and root!=z:return "root contradiction"
            root=z
    assert root is not None
    assert root.denominator!=1 or root<3 or root.numerator%2==0
    return "root outside domain "+str(root)
H=P(1,0,0,1,0,0,"d",1,0)
U=P(1,0,0,1,1,1,"d",1,0)
J=P(1,0,0,2,1,"d",1,0)
E=P(1,0,0,1,1,"d+1",1,0)
TABLES={
"H":(H,[
(["D1"],P(1,0,0,"d",1,0),"reply_old_bare_Y"),
(["D4"],P(1,0,0,0,0,0,"d",1,0),"zero"),
(["D7"],P(1,0,0,1,0,0,"d-1",1,0),"zero"),
(["D8"],P(1,0,0,1,0,0,"d",0,0),"zero"),
(["M12","M23","M34"],P(1,0,1,0,0,"d",1,0),"zero"),
(["M45","M56","M67"],P(1,0,0,1,0,"d",1,0),"reply_old_V"),
(["M78"],P(1,0,0,1,0,0,"d+1",0),"zero"),
(["M89","drop"],P(1,0,0,1,0,0,"d",1),"zero"),
]),
"U":(U,[
(["D1"],P(1,1,1,"d",1,0),"reply_old_S2_Y"),
(["D4"],P(1,0,0,0,1,1,"d",1,0),"zero"),
(["D5"],P(1,0,0,1,0,1,"d",1,0),"reply_H"),
(["D6"],P(1,0,0,1,1,0,"d",1,0),"zero"),
(["D7"],P(1,0,0,1,1,1,"d-1",1,0),"zero"),
(["D8"],P(1,0,0,1,1,1,"d",0,0),"zero"),
(["M12","M23","M34"],P(1,0,1,1,1,"d",1,0),"zero"),
(["M45"],J,"OPEN_ne_one"),
(["M56"],P(1,0,0,1,2,"d",1,0),"zero"),
(["M67"],E,"OPEN_ne_one"),
(["M78"],P(1,0,0,1,1,1,"d+1",0),"zero"),
(["M89","drop"],P(1,0,0,1,1,1,"d",1),"zero"),
])}
replies={
"reply_old_bare_Y":("D1",P("d",1,0),"Old Lemma 2, odd d>=3, n=1"),
"reply_old_V":("M12",P(1,0,1,0,"d",1,0),"D6 terminal supports Section 3, odd d>=3"),
"reply_old_S2_Y":("D1",P(1,1,"d",1,0),"Old Theorem 3, OAE prefix (1,1), odd d>=3, n=1"),
"reply_H":("D6",H,"earlier H proof, unchanged odd d>=3"),
}
def prescribed(x,label):
    if label.startswith("D"):
        i=int(label[1:])-1;assert 3*x[i][0]+x[i][1]>0
        return norm(x[:i]+(add(x[i],(0,-1)),)+x[i+1:])
    assert label=="M12"
    return (add(x[0],x[1]),)+x[2:]
ledger={"pin":PIN,"source_sha256":SOURCES,"domain":"d=3+2n; n>=0 integer","tables":{},"replies":[]}
counts={"tables":0,"raw_operations":0,"rows_within_tables":0,"affine_pairs":0,"EE_profiles":0,"prescribed_reply_edges":0,"orientation_edges":1,"complete_positive_mexes":1,"conditional_mex_reductions":1}
for name,(parent,rows) in TABLES.items():
    actual=legal(parent);stated=[(m,c) for ms,c,tag in rows for m in ms]
    assert sorted(actual)==sorted(stated)
    output=[]
    for ms,c,tag in rows:
        p=profile(c)
        if tag=="zero":assert p["zero"]
        else:assert not p["zero"]
        if tag in replies:
            move,target,contract=replies[tag];assert prescribed(c,move)==target
            ledger["replies"].append({"source":c,"move":move,"target":target,"contract":contract})
            counts["prescribed_reply_edges"]+=1
        output.append({"operations":ms,"tuple":c,"profile":p,"mathematical_status":tag})
    pairproofs=[{"i":i,"j":j,"reason":separated(rows[i][1],rows[j][1])} for i,j in itertools.combinations(range(len(rows)),2)]
    ledger["tables"][name]={"source":parent,"raw_count":len(actual),"rows":output,"collision_proofs":pairproofs}
    counts["tables"]+=1;counts["raw_operations"]+=len(actual);counts["rows_within_tables"]+=len(rows)
    counts["affine_pairs"]+=len(pairproofs);counts["EE_profiles"]+=len(rows)
assert [r[1] for r in TABLES["U"][1] if r[2]=="OPEN_ne_one"]==[J,E]
R=P(1,1,0,1,1,1,"d",1,0);assert prescribed(R,"D2")==U
ledger["orientation"]={"source":R,"move":"D2","target":U}
ledger["OAE_S2"]={"top_to_bottom_rows":[2,1],"left_to_right_columns":[2,1],"word":"ENEN"}
ledger["counts"]=counts
canonical=json.dumps(ledger,sort_keys=True,separators=(",",":"))
print(json.dumps({"scope":"author evidence only; U equality conditional; no independent grade","semantic_sha256":hashlib.sha256(canonical.encode()).hexdigest(),"ledger":ledger},indent=2))
