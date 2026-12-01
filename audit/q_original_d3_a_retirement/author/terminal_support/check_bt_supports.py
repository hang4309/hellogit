#!/usr/bin/env python3
"""Author transcription only: two named one-layer tables, no SG evaluation."""
import ast
import hashlib
import itertools
import json
import subprocess
from fractions import Fraction

PIN = "afde3ffa4f9a7a2ece4b8443ca409950665c5148"
REPO = "/workspace/scratch/41e6a1a96562/open-math-research"
SOURCES = {
    "research/CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}
raw_sources = {}
for path, expected in SOURCES.items():
    raw = subprocess.check_output(["git", "show", PIN+":"+path], cwd=REPO)
    assert hashlib.sha256(raw).hexdigest() == expected
    raw_sources[path] = raw

# Parse only two literal assignments. Never import or execute the old checker.
literal = {}
for node in ast.parse(raw_sources["research/crim4_family_automaton_check.py"]).body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        name = node.targets[0].id
        if name == "TRANSITIONS":
            literal[name] = ast.literal_eval(node.value)
        elif name == "ACCEPTING":
            assert isinstance(node.value, ast.Call)
            assert isinstance(node.value.func, ast.Name) and node.value.func.id == "frozenset"
            literal[name] = frozenset(ast.literal_eval(node.value.args[0]))
TRANSITIONS = literal["TRANSITIONS"]
ACCEPTING = literal["ACCEPTING"]
assert len(TRANSITIONS) == 17 and ACCEPTING == {0,1,2,4,10,14,16}

def af(x):
    return {"d": (1,0), "d-1": (1,-1), "d+1": (1,1)}[x] if isinstance(x,str) else (0,x)
def position(*x): return tuple(map(af,x))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def normalize(x):
    x = tuple(x)
    while x and x[0] == (0,0): x = x[1:]
    return x
def minimum(x): return 3*x[0]+x[1]
def one_step(x):
    out = []
    for i,c in enumerate(x):
        assert c[0] >= 0 and minimum(c) >= 0
        if minimum(c) > 0:
            out.append(("D"+str(i+1), normalize(x[:i]+(add(c,(0,-1)),)+x[i+1:])))
        else: assert c == (0,0)
    for i in range(len(x)-1):
        out.append(("M"+str(i+1)+str(i+2),x[:i]+(add(x[i],x[i+1]),)+x[i+2:]))
    out.append(("drop",x[:-1]))
    return out
def delta(q,word):
    for c in word: q=TRANSITIONS[q][0 if c=="E" else 1]
    return q
def profile(x):
    variable = [i for i,c in enumerate(x) if c[0]]
    assert len(variable)==1
    i=variable[0]
    assert x[i][0]==1
    u="".join("E"*c[1]+"N" for c in x[:i])
    v="N"+"".join("E"*c[1]+"N" for c in x[i+1:])
    q=delta(0,u); exponent=minimum(x[i]); r=delta(q,"E"*exponent)
    assert delta(r,"EE")==r
    s=delta(r,v)
    return {"u":u,"offset":x[i][1],"v":v,"prefix_state":q,
            "least_exponent":exponent,"seed_state":r,"EE_seed_state":delta(r,"EE"),
            "final_state":s,"accepting":s in ACCEPTING}
def no_collision(x,y):
    if len(x)!=len(y): return "different lengths"
    root=None
    for a,b in zip(x,y):
        slope=a[0]-b[0]; constant=a[1]-b[1]
        if slope==0:
            if constant: return "inconsistent constant"
        else:
            candidate=Fraction(-constant,slope)
            if root is not None and root!=candidate: return "inconsistent roots"
            root=candidate
    assert root is not None, "unlisted identity"
    assert root.denominator!=1 or root<3 or root.numerator%2==0, (x,y,root)
    return "unique root outside odd d>=3: "+str(root)

B=position(2,0,1,1,1,"d",0)
T=position(2,0,1,1,1,"d",1,0)
TABLES = {
"B": (B, [
    (["D1"], position(1,0,1,1,1,"d",0)),
    (["D3"], position(2,0,0,1,1,"d",0)),
    (["D4"], position(2,0,1,0,1,"d",0)),
    (["D5"], position(2,0,1,1,0,"d",0)),
    (["D6"], position(2,0,1,1,1,"d-1",0)),
    (["M12","M23"], position(2,1,1,1,"d",0)),
    (["M34"], position(2,0,2,1,"d",0)),
    (["M45"], position(2,0,1,2,"d",0)),
    (["M56"], position(2,0,1,1,"d+1",0)),
    (["M67","drop"], position(2,0,1,1,1,"d")),
]),
"T": (T, [
    (["D1"], position(1,0,1,1,1,"d",1,0)),
    (["D3"], position(2,0,0,1,1,"d",1,0)),
    (["D4"], position(2,0,1,0,1,"d",1,0)),
    (["D5"], position(2,0,1,1,0,"d",1,0)),
    (["D6"], position(2,0,1,1,1,"d-1",1,0)),
    (["D7"], position(2,0,1,1,1,"d",0,0)),
    (["M12","M23"], position(2,1,1,1,"d",1,0)),
    (["M34"], position(2,0,2,1,"d",1,0)),
    (["M45"], position(2,0,1,2,"d",1,0)),
    (["M56"], position(2,0,1,1,"d+1",1,0)),
    (["M67"], position(2,0,1,1,1,"d+1",0)),
    (["M78","drop"], position(2,0,1,1,1,"d",1)),
]),
}
ledger={"pin":PIN,"source_sha256":SOURCES,"domain":"d=3+2n, n>=0 integer", "tables":{}}
totals={"complete_tables":0,"raw_operations":0,"within_table_distinct_rows":0,"affine_pairs":0,"EE_profiles":0,"reply_edges":1,"application_edges":2}
for name,(parent,listed) in TABLES.items():
    actual=one_step(parent)
    claimed=[(label,child) for labels,child in listed for label in labels]
    assert sorted(actual)==sorted(claimed)
    checked=[]
    for labels,child in listed:
        p=profile(child)
        if name=="B" or labels!=["M78","drop"]: assert p["accepting"]
        else:
            assert not p["accepting"]
            # Prescribed single reply, not a generated child game tree.
            assert len(child)==7 and child[6]==(0,1)
            reply=child[:6]+((0,0),)
            assert reply==B
        checked.append({"operations":labels,"tuple_affine":child,"profile":p})
    pair_proofs=[]
    for i,j in itertools.combinations(range(len(listed)),2):
        pair_proofs.append({"i":i,"j":j,"reason":no_collision(listed[i][1],listed[j][1])})
    ledger["tables"][name]={"parent":parent,"raw_operations":len(actual),"rows":checked,"pair_proofs":pair_proofs}
    totals["complete_tables"]+=1;totals["raw_operations"]+=len(actual)
    totals["within_table_distinct_rows"]+=len(listed);totals["affine_pairs"]+=len(pair_proofs)
    totals["EE_profiles"]+=len(listed)

Y=position(1,1,0,1,1,1,"d",1,1)
R=position(1,1,0,1,1,1,"d",1,0)
assert Y[:-1]+((0,0),)==R
assert (add(R[0],R[1]),)+R[2:]==T
ledger["literal_edges"]=[
    {"source":position(2,0,1,1,1,"d",1),"move":"D7","target":B},
    {"source":Y,"move":"D9","target":R},
    {"source":R,"move":"M12","target":T},
]
ledger["counts"]=totals
semantic=json.dumps(ledger,sort_keys=True,separators=(",",":"))
print(json.dumps({"scope":"author transcription, not independent acceptance", "semantic_sha256":hashlib.sha256(semantic.encode()).hexdigest(),"ledger":ledger},indent=2))
