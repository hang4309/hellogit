#!/usr/bin/env python3
"""Independent final Y/H-star/Z/parent symbolic verification.
Previously sealed B/LU/GW/K mathematics is not rerun. Shared pure symbolic
primitives were copied from this verifier's own earlier checker; no old
program is imported or executed. No SG/mex evaluator or parameter sweep.
"""
import argparse, ast, hashlib, json, re, subprocess
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path

def need(ok,msg):
    if not ok: raise AssertionError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()

@dataclass(frozen=True)
class A:
    k:int
    b:int
    def __add__(self,o): return A(self.k+o.k,self.b+o.b)
    def __sub__(self,o): return A(self.k-o.k,self.b-o.b)
    def __str__(self): return str(self.b) if not self.k else f"{self.k}h{self.b:+}"
ZERO,ONE=A(0,0),A(0,1)
def expr(s,env):
    def read(n):
        if isinstance(n,ast.Constant) and type(n.value) is int:return A(0,n.value)
        if isinstance(n,ast.Name) and n.id in env:return env[n.id]
        if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Add,ast.Sub)):
            a,b=read(n.left),read(n.right)
            return a+b if isinstance(n.op,ast.Add) else a-b
        raise ValueError("Nonaffine expression: "+s)
    return read(ast.parse(s.strip(),mode="eval").body)
def p(s,env=None):return tuple(expr(x,env or {}) for x in s.strip("()").split(","))
def fmt(x):return "("+",".join(map(str,x))+")"
def norm(x):
    x=list(x)
    while x and x[0]==ZERO:x.pop(0)
    need(all(t.k>=0 and t.b>=0 for t in x),"Uniform nonnegative coordinates")
    need(not x or x[0].b>0,"Leading normalization must not change at a boundary")
    return tuple(x)
def op(x,label):
    x=list(x)
    if label=="drop":
        need(bool(x),"Nonempty deletion");return norm(x[:-1])
    if label.startswith("D"):
        i=int(label[1:])-1
        need(0<=i<len(x) and x[i].b>0 and x[i].k>=0,"Legal decrement "+label)
        x[i]=x[i]-ONE;return norm(x)
    m=re.fullmatch(r"M([1-9])([1-9])",label);need(m is not None,"Merge syntax")
    i,j=[int(t)-1 for t in m.groups()]
    need(j==i+1 and 0<=i<j<len(x),"Adjacent merge")
    return norm(x[:i]+[x[i]+x[j]]+x[j+1:])
def moves(x):
    out={}
    for i,t in enumerate(x,1):
        if t!=ZERO:
            need(t.b>0 and t.k>=0,"Positive-coordinate split")
            out[f"D{i}"]=op(x,f"D{i}")
    for i in range(1,len(x)):out[f"M{i}{i+1}"]=op(x,f"M{i}{i+1}")
    out["drop"]=op(x,"drop");return out
def locus(x,y):
    if len(x)!=len(y):return {"kind":"none","reason":"different lengths"}
    root=None
    for i,(a,b) in enumerate(zip(x,y),1):
        z=a-b
        if not z.k:
            if z.b:return {"kind":"none","reason":f"coordinate {i}: constant difference {z.b}"}
        else:
            q=Fraction(-z.b,z.k)
            if root is not None and q!=root:return {"kind":"none","reason":"inconsistent coordinate roots"}
            root=q
    if root is None:return {"kind":"identical"}
    if root<0 or root.denominator!=1:return {"kind":"none","reason":f"only algebraic root {root} outside nonnegative integers"}
    return {"kind":"isolated","h":int(root)}
def collisions(ms,expected):
    seen=set();obs=[]
    for (a,x),(b,y) in combinations(ms.items(),2):
        q=locus(x,y);obs.append({"pair":[a,b],**q})
        need(q["kind"]!="isolated",f"Unexpected isolated collision {a}/{b}")
        if q["kind"]=="identical":seen.add(frozenset((a,b)))
    need(seen=={frozenset(z) for z in expected},"Exact duplicate list")
    return obs
def sec(t,a,b):return t.split(a,1)[1].split(b,1)[0]
def compare_table(t,env,ms):
    rows=[];seen={}
    for line in t.splitlines():
        if not line.startswith("|"):continue
        c=[s.strip() for s in line.strip("|").split("|")]
        labels=re.findall(r"D[1-9]|M[1-9][1-9]",c[0])
        if re.search(r"\b(drop|delete|final deletion)\b",c[0],re.I):labels.append("drop")
        if not labels:continue
        m=re.search(r"\(([^()]+)\)",c[1])
        named=re.fullmatch(r"(T|A|J|H-star|Z)_\(([^)]+)\)",c[1])
        if named:
            templates={"T":"2,2,0,0,u","A":"2,3,0,u","J":"4,1,0,u","H-star":"1,0,2,0,0,u","Z":"1,1,2,1,0,u"}
            child=p(templates[named.group(1)],{"u":expr(named.group(2),env)})
        else:
            need(m is not None,"Frozen child must be literal or declared P_(c-1)")
            child=p(m.group(1),env)
        for label in labels:
            need(label not in seen and ms.get(label)==child,"Frozen table operation "+label)
            seen[label]=child
        rows.append({"ops":labels,"child":child,"cells":c})
    need(seen==ms,"Complete operation coverage")
    need(len({r["child"] for r in rows})==len(rows),"Displayed child rows are distinct")
    return rows
def literal_dfa(text):
    defs={}
    for n in ast.parse(text).body:
        if isinstance(n,ast.Assign):
            for t in n.targets:
                if isinstance(t,ast.Name):defs[t.id]=n.value
    tr=ast.literal_eval(defs["TRANSITIONS"]);wrapper=defs["ACCEPTING"]
    need(isinstance(wrapper,ast.Call) and isinstance(wrapper.func,ast.Name) and wrapper.func.id=="frozenset" and len(wrapper.args)==1 and not wrapper.keywords,"Unevaluated literal accepting wrapper")
    ac=set(ast.literal_eval(wrapper.args[0]))
    need(len(tr)==17 and all(len(r)==2 for r in tr) and ac=={0,1,2,4,10,14,16},"Fixed DFA constants")
    return tr,ac
def word(x):
    need(all(t.k==0 and t.b>=0 for t in x),"Literal boundary word")
    return "".join("E"*t.b+"N" for t in x)
def read(tr,w,s=0):
    for ch in w:s=tr[s][0 if ch=="E" else 1]
    return s
def orbit(tr,x):
    if all(t.k==0 for t in x):return {"kind":"constant","state":read(tr,word(x))}
    need(all(t.k==0 for t in x[:-1]) and x[-1].k==2,"Only constant-prefix + E^(b+2h)N")
    start=read(tr,word(x[:-1]));s=read(tr,"E"*x[-1].b,start);s2=read(tr,"EE",s)
    need(s==s2,"EE fixed point failed")
    return {"kind":"EE_fixed_for_all_h","b":x[-1].b,"prefix_state":start,"before_N":s,"after_EE":s2,"state":read(tr,"N",s)}
def protected(x):
    w=word(x);need(w.startswith("EE") and w.endswith("NN") and len(w)%2==0,"Old protected-end theorem domain")
    return {"tuple":fmt(x),"word":w,"length":len(w)}
def conjugate(x,y):
    w=word(x);rev=w[::-1].translate(str.maketrans({"E":"N","N":"E"}))
    need(rev==word(y),"Literal conjugate identity")
    return {"from":fmt(x),"word":w,"reverse_swap":rev,"to":fmt(y)}
def anchor(text,file,needle):
    need(needle in text,"Missing source anchor: "+needle)
    i=text.index(needle);return {"file":file,"line":text[:i].count("\n")+1,"text":needle}

COMMIT="f03275461ca53370cce7fc7686566c8dbeb6a59d"
NOTES={
 "Y":("odd_y_author/CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md","50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1",12082),
 "H":("merge_trio_author/CRIM4_Q_SIX_LEFT_H_STAR_SUPPORT.md","88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b",7702),
 "Z":("merge_trio_author/CRIM4_Q_SIX_LEFT_M34_Z_RESPONSE.md","dae5ba5426645fa28ece99ac21e97fd1a6094dc5d97cfd0202d505e0c4d0e9e4",9565),
 "P":("odd_parent_author/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md","eedf9e9b717d1a9d04884d037ece8662b549df4827a1933c98a4951ae22a4fcb",7902),
 "B":("odd_b_author/CRIM4_Q_SIX_LEFT_D4_ODD_B.md","754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8",9810),
 "L":("d5_d6_author/CRIM4_Q_THREE_TWO_ZERO_ROW.md","7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4",3180),
 "U":("odd_u_author/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md","9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83",6295),
 "K":("odd_k_author/CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md","f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f",8844),
 "G":("merge_trio_author/CRIM4_Q_SIX_LEFT_G_RESPONSE.md","d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b",8787),
 "W":("d5_d6_author/CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md","b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2",12782),
}
OLD={
 "research/CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md":"2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
 "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md":"9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
 "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md":"ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
 "research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md":"6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e",
 "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md":"262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb",
 "research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md":"39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
 "research/CRIM4_Q_SIX_LEFT_BOUNDARY.md":"9c354909b47a3339521ee4a0df08256c6ce86a9daec1589035ee5dd50a7b3129",
 "research/crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",type=Path,required=True);ap.add_argument("--notes-root",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    texts={};manifest={"commit":COMMIT,"notes":[],"old_sources":[]}
    for name,(rel,digest,size) in NOTES.items():
        data=(args.notes_root/rel).read_bytes();need(sha(data)==digest and len(data)==size,"Frozen note "+name)
        manifest["notes"].append({"name":name,"path":rel,"sha256":sha(data),"bytes":len(data),"role":"newly verified" if name in ("Y","H","Z","P") else "previously sealed theorem hash only"})
        if name in ("Y","H","Z","P"):texts[name]=data.decode()
        print("FROZEN",name,len(data),sha(data))
    sources={}
    for name,digest in OLD.items():
        data=subprocess.check_output(["git","-C",str(args.repo),"show",f"{COMMIT}:{name}"])
        need(sha(data)==digest,"Fixed source hash "+name);sources[name]=data.decode()
        manifest["old_sources"].append({"path":name,"sha256":sha(data),"bytes":len(data)});print("FIXED SOURCE",name,sha(data))
    rule_n,four_n,old_n,closure_n,even_n,q_n,interface_n,boundary_n,dfa_n=OLD.keys()
    four,old,closure,qtext,interface=[sources[n] for n in (four_n,old_n,closure_n,q_n,interface_n)]
    anchors=[]
    for name,text,needles in [
        (rule_n,sources[rule_n],["1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.","2. Merge any adjacent pair of increments by replacing them with their sum.","3. Delete the last increment."]),
        (four_n,four,["with values 2,2,2,3,3,0, hence G(E)=1.","Since (1,1,1,0) is conjugate to C, it also has value 2.","M_c=(2,0,0,c)&3&0","All four hold for positive c.","For every positive c, put A_c=(1,1,1,1,c).","\\boxed{G(A_c)=1\\quad(c\\text{ odd}),\\qquad\nG(A_c)=2\\quad(c\\text{ even}).}"]),
        (old_n,old,["For odd $d\\ge3$ and odd $n\\ge1$, define","Y_d(n)=(d,1^n,0).","G(Y_d(n))=1,","G(F_{d,k}(q))=2\n\\quad(d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd}).","**Lemma 1.** If a canonical boundary word begins with EE and ends with\nNN, it is P if and only if its length is even.","**Corollary 1.1.** An odd-length canonical word beginning with EEE\nand ending with NNN has SG 1.","G(1^u,5,1^{v-1},0)=1\n\\quad(u\\ge0\\text{ even},\\ v\\ge2\\text{ even})."]),
        (closure_n,closure,["First, $(4,0,2)$ has value 1.","$(1,0,1,0,0,1)$ | Drop final 1 to $(1,0,1,0,0)$, conjugate to $(3,2)$, SG 2","$(1,0,2,0,0,0)$ | Conjugate to $(4,0,2)$, just proved SG 1","$(1,0,2,0,1)$ | Drop final 1 to $(1,0,2,0)$, SG 2","### 4A.3 $Z=(1,1,2,1,0,1)$ has value 2"]),
        (even_n,sources[even_n],["\\boxed{G(X_c(6,0))=G(1,1,1,1,1,1,c)=1\n\\qquad(c\\ge2\\text{ even}).}"]),
        (q_n,qtext,["**Lemma.** If `d>=3` is odd and `a+b` is odd, then `X_d(a,b)` is a P-position.","When $v=0$, $u=m$ is even, so the even-staircase theorem proves"]),
        (interface_n,interface,["E_c=(1,1,1,c,1)\\qquad(c\\ge1).","### 6.1 The even step: c>=2","The complete mex gives $G(E_c)=2$."]),
        (boundary_n,sources[boundary_n],["Fixed Interface Section 6 proves G(1,1,1,2,1)=2."]),
    ]:anchors.extend(anchor(text,name,s) for s in needles)
    # Confirm the old Z base's exact equality lies in its own source section.
    old_z=sec(closure,"### 4A.3","\\tag{4A.4}")
    need("\\boxed{G(Z)=2.}" in old_z and "\\tag{4A.3}" in old_z,"Fixed exact Z1 base")
    for note,inputs in {"Y":["L","U","K"],"H":["L"],"Z":["H","U","K","Y","L"],"P":["B","W","G","Z"]}.items():
        for input_name in inputs:need(NOTES[input_name][1] in texts[note],"Explicit frozen dependency "+note+" -> "+input_name)
    y,h,z,parent=texts["Y"],texts["H"],texts["Z"],texts["P"]
    blocks={
        "E":sec(y,"Put E=(2,2,1,0).","All six displayed tuples"),
        "T0":sec(y,"At c=0 the complete distinct children of T0", "These are seven operations"),
        "A0":sec(y,"A0=(2,3,0,0)","The two conjugations"),
        "Te":sec(y,"### 3.2","### 3.3"),"Ae":sec(y,"### 3.3","The zero-parameter tables"),
        "Je":sec(y,"## 4.","First prove the even part"),"Jo":sec(y,"## 4.","First prove the even part"),
        "Y":sec(y,"## 5.","Three children are zero"),
        "He":sec(h,"## 3.","Induct on nonnegative"),"Ho":sec(h,"## 4.","Each displayed reply"),
        "Z":sec(z,"## 2.","Coordinate 5 is zero"),"P":sec(parent,"## 2.","The D2--D7 children"),
    }
    definitions={
        "E":("2,2,1,0",None,None,7,6),"T0":("2,2,0,0,0",None,None,7,4),"A0":("2,3,0,0",None,None,6,4),
        "Te":("2,2,0,0,c","c",2,8,6),"Ae":("2,3,0,c","c",2,7,6),
        "Je":("4,1,0,t","t",2,7,6),"Jo":("4,1,0,t","t",3,7,6),
        "Y":("2,2,1,0,d","d",3,9,8),"He":("1,0,2,0,0,c","c",2,9,6),"Ho":("1,0,2,0,0,d","d",3,9,6),
        "Z":("1,1,2,1,0,d","d",3,11,10),"P":("1,1,1,1,1,1,d","d",3,14,14),
    }
    ms={};tables={};envs={}
    for name,(shape,var,lower,nop,nchild) in definitions.items():
        envs[name]={} if var is None else {var:A(2,lower)}
        ms[name]=moves(p(shape,envs[name]));tables[name]=compare_table(blocks[name],envs[name],ms[name])
        need((len(ms[name]),len(tables[name]))==(nop,nchild),"Operation/distinct count "+name)
        print(f"COMPLETE {name}: {nop} operations / {nchild} different children")
        for r in tables[name]:print("TABLE",name,"=".join(r["ops"]),fmt(r["child"]))
    compare_table(sec(h,"## 2.","There is no other decrement"),{"t":A(2,2)},ms["He"])
    compare_table(sec(z,"## 3.","All seven displayed replies"),envs["Z"],ms["Z"])
    groups={"E":[["M34","drop"]],"T0":[["M23","M34","M45","drop"]],"A0":[["M23","M34","drop"]],
            "Te":[["M23","M34","M45"]],"Ae":[["M23","M34"]],"Je":[["M23","M34"]],
            "Y":[["M34","M45"]],"He":[["M12","M23"],["M34","M45","M56"]],"Z":[["M45","M56"]],"P":[]}
    collision_observations={}
    for name,gs in groups.items():
        shape,var,_,_,_=definitions[name]
        check_ms=moves(p(shape,{var:A(1,2)})) if name in ("Je","He") else ms[name]
        pairs=[pair for group in gs for pair in combinations(group,2)]
        collision_observations[name]=collisions(check_ms,pairs)
    print("PAIR COUNTS",{name:len(rows) for name,rows in collision_observations.items()})
    need(sum(map(len,collision_observations.values()))==345,"Complete exact affine/constant pair count")
    print("COLLISIONS: 345 exact pair systems; zero-base merge/drop groups preserved; no extra collisions")
    tr,accept=literal_dfa(sources[dfa_n]);zero_sets={
        "E":["D2","D3","M12","M23"],"T0":["D2","M12","M23"],"A0":["D2","M12","M23"],
        "Te":["D2","M12","M23","drop"],"Ae":["D2","M12","M23","drop"],"Je":["D1","D2","M12","M23","drop"],"Jo":["drop"],
        "Y":["D1","D5","M34"],"He":["D1","D3","M34","drop"],"Ho":["drop"],"Z":["D1","drop"],"P":["D1","drop"]}
    inventory={name:{} for name in definitions};orbits={}
    for name,labels in zero_sets.items():
        for label in labels:
            o=orbit(tr,ms[name][label]);print("ZERO ORBIT",name,label,o)
            need(o["state"] in accept,"Zero assertion failed: "+name+" "+label)
            orbits[name+" "+label]={"tuple":fmt(ms[name][label]),**o};inventory[name][label]="0"
    y_orbit_map={"T_even D2":("Te","D2"),"T_even M12":("Te","M12"),"T_even zero-adjacent merges":("Te","M23"),
        "A_even D2":("Ae","D2"),"A_even M12":("Ae","M12"),"A_even zero-adjacent merges":("Ae","M23"),
        "J_even D1":("Je","D1"),"J_even D2":("Je","D2"),"J_even M12":("Je","M12"),"J_even zero-adjacent merges":("Je","M23"),
        "Y_odd D1":("Y","D1"),"Y_odd central child":("Y","D5"),"Y_odd zero-adjacent merges":("Y","M34")}
    observed=set()
    for line in sec(y,"## 6.","All constants declared P").splitlines():
        if not line.startswith("|"):continue
        cells=[x.strip() for x in line.strip("|").split("|")]
        if cells[0] not in y_orbit_map:continue
        name,label=y_orbit_map[cells[0]];o=orbits[name+" "+label]
        need(p(cells[1])==ms[name][label][:-1],"Y stated constant prefix")
        need(list(map(int,cells[2:]))==[o["b"],o["before_N"],o["after_EE"],o["state"]],"Y stated finite orbit "+cells[0]);observed.add(cells[0])
    need(observed==set(y_orbit_map),"All thirteen Y orbit rows")
    h_map={"word(2,0,0)":"D1","word(1,0,1,0,0)":"D3","word(1,0,2,0)":"M34"};observed=set()
    for line in sec(h,"## 5.","State 2 is accepting").splitlines():
        if not line.startswith("|"):continue
        cells=[x.strip() for x in line.strip("|").split("|")]
        if cells[0] not in h_map:continue
        o=orbits["He "+h_map[cells[0]]]
        need(list(map(int,cells[1:]))==[o["prefix_state"],o["before_N"],o["after_EE"],o["state"]],"H finite orbit");observed.add(cells[0])
    need(observed==set(h_map),"All three H orbit rows")
    need([orbits["Z D1"][k] for k in ("prefix_state","b","before_N","after_EE","state")]==[9,3,11,11,14],"Z explicit whole-domain zero orbit")
    need(orbits["Z drop"]["state"]==2,"Z constant drop")
    protected_observations=[]
    for name in ("E","T0","A0"):
        for label in zero_sets[name]:protected_observations.append(protected(ms[name][label]))
    for name,label in (("Te","drop"),("Ae","drop"),("Je","drop")):protected_observations.append(protected(ms[name][label]))
    conjugacies=[
        conjugate(p("1,2,0,0,0"),p("4,0,1")),conjugate(p("1,3,0,0"),p("3,0,0,1")),
        conjugate(p("1,0,2,0,0,0"),p("4,0,2")),conjugate(p("1,0,1,0,0"),p("3,2")),
        conjugate(p("1,0,1,1,1,1"),p("1,1,1,1,2")),conjugate(p("1,1,0,1,1,1"),p("1,1,1,2,1")),
    ]
    j0=p("4,1,0,0");jword=word(j0);need(jword.startswith("EEE") and jword.endswith("NNN") and len(jword)%2==1,"Old Corollary 1.1 actual J0 domain")
    old_F_bases=[]
    for spike,k,q in ((4,1,0),(3,2,0)):
        need(spike>=3 and k>=1 and q>=0 and (spike+k)%2==1,"Old F base domain")
        old_F_bases.append({"parameters":[spike,k,q],"tuple":fmt(tuple(A(0,n) for n in [spike]+[1]*q+[0]*k+[1]))})
    # Typed exact-value facts are the old/previously sealed/newly proved input contracts.
    facts={
        "L_even":("3,0,0,u",1,2,0),"L_odd":("3,0,0,u",2,1,1),"Pi_even":("4,0,u",1,2,0),"Pi_odd":("4,0,u",2,1,1),
        "U":("2,1,1,0,u",2,3,1),"K":("1,1,2,0,u",2,3,1),"B":("1,1,0,1,1,u",2,3,1),"G":("2,1,1,1,0,u",2,3,1),"W":("1,2,1,0,1,u",2,3,1),
        "M_odd":("2,0,0,u",3,1,1),"oldY31":("3,1,0",1,None,None),"shortC":("1,1,1,0",2,None,None),"shortE":("2,2,1",1,None,None),
        "T0_D1":("1,2,0,0,0",2,None,None),"A0_D1":("1,3,0,0",2,None,None),"Hshort":("1,0,1,0,0",2,None,None),"Hshort2":("1,0,2,0",2,None,None),
        "A_four_odd":("1,1,1,1,u",1,1,1),"A_four_even":("1,1,1,1,u",2,2,0),"Interface":("1,1,1,2,1",2,None,None),"Interface_conj":("1,1,0,1,1,1",2,None,None),"D2_two_conj":("1,0,1,1,1,1",2,None,None),
        "X_even":("1,1,1,1,1,1,u",1,2,0),
        "E":("2,2,1,0",2,None,None),"T_even":("2,2,0,0,u",1,0,0),"A_even":("2,3,0,u",1,0,0),"J_even":("4,1,0,u",1,0,0),"J_odd":("4,1,0,u",2,3,1),
        "Y":("2,2,1,0,u",1,3,1),"H_even":("1,0,2,0,0,u",1,0,0),"H_odd":("1,0,2,0,0,u",2,3,1),
        "Z_prev":("1,1,2,1,0,u",2,1,1),"Z":("1,1,2,1,0,u",2,3,1),"Parent":("1,1,1,1,1,1,u",2,3,1),
    }
    calls=[]
    def bind(target,fact,parameter,where):
        shape,value,minimum,parity=facts[fact];env={}
        if minimum is not None:
            need(parameter is not None and parameter.k>=0 and parameter.b>=minimum and parameter.k%2==0 and parameter.b%2==parity,"Source domain "+fact+" at "+where);env={"u":parameter}
        need(target==p(shape,env),"Exact tuple/source binding "+fact+" at "+where)
        calls.append({"where":where,"fact":fact,"tuple":fmt(target),"value":value,"parameter":None if parameter is None else str(parameter),"minimum":minimum,"parity":parity});return value
    def par(name,s):return None if s is None else expr(s,envs[name])
    # N is only a lower bound from three named literal witnesses.
    n=p("1,2,1,0");nz=op(n,"D1");protected(nz);bind(op(n,"M12"),"oldY31",None,"N one witness");bind(op(n,"D2"),"shortC",None,"N two witness")
    lower_bounds=[{"position":"N=(1,2,1,0)","zero":["D1",fmt(nz)],"one":["M12",fmt(op(n,"M12"))],"two":["D2",fmt(op(n,"D2"))],"conclusion":">=3 only"}]
    inventory["E"]["D1"]=">=3"
    exact_specs=[("E","M34","shortE",None),("T0","D1","T0_D1",None),("A0","D1","A0_D1",None),
        ("Jo","D4","J_even","t-1"),("Y","D2","U","d"),("Y","M12","J_odd","d"),("Y","drop","E",None),
        ("Ho","D1","M_odd","d"),("Ho","D6","H_even","d-1"),("Z","M12","Y","d"),("P","D7","X_even","d-1")]
    for name,label,fact,parameter in exact_specs:
        value=bind(ms[name][label],fact,par(name,parameter),name+" "+label+" exact");need(label not in inventory[name],"Unique exact certificate");inventory[name][label]=str(value)
    reply_specs=[
        ("Te","D1","M12","L_even","c"),("Te","D5","D5","T_even","c-2"),
        ("Ae","D1","M12","Pi_even","c"),("Ae","D4","D4","A_even","c-2"),
        ("Je","D4","D4","J_even","t-2"),
        ("Jo","D1","D2","L_odd","t"),("Jo","D2","M12","Pi_odd","t"),("Jo","M12","D1","Pi_odd","t"),("Jo","M23","D2","Pi_odd","t"),
        ("Y","D3","D5","T_even","d-1"),("Y","M23","D4","A_even","d-1"),
        ("He","D6","D6","H_even","c-2"),("He","M12","M12","L_even","c"),
        ("Ho","D3","drop","Hshort",None),("Ho","M12","M12","L_odd","d"),("Ho","M34","drop","Hshort2",None),
        ("Z","D2","D4","H_odd","d"),("Z","D3","M12","U","d"),("Z","D4","M45","K","d"),("Z","D6","D6","Z_prev","d-2"),
        ("Z","M23","M12","J_odd","d"),("Z","M34","D3","K","d"),("Z","M45","D4","K","d"),
        ("P","D3","drop","Interface_conj",None),("P","D4","D1","B","d"),("P","D5","M23","W","d"),("P","D6","M12","G","d"),
        ("P","M12","D5","G","d"),("P","M23","D4","W","d"),("P","M34","D5","Z","d"),("P","M45","drop","Interface",None),
    ]
    replies=[]
    for name,label,operation,fact,parameter in reply_specs:
        start=ms[name][label];target=op(start,operation);value=bind(target,fact,par(name,parameter),name+" "+label+" reply")
        need(label not in inventory[name],"Unique reply certificate");inventory[name][label]="reply_to_"+str(value)
        obs={"family":name,"child":label,"from":fmt(start),"operation":operation,"target":fmt(target),"value":value,"source":fact};replies.append(obs);print("ACTUAL REPLY",obs)
    d=envs["P"]["d"];x5=p("1,1,1,1,1,d",{"d":d})
    # All three old d=5 lower-bound rows are checked over d=3+2h, not sampled.
    bound_specs=[("D2","M12","D1","A_four_odd","d","drop","D2_two_conj",None),
                 ("M56","D5","M56","A_four_odd","d+2","drop","A_four_even","2"),
                 ("M67","D6","M56","A_four_odd","d+2","D1","A_four_even","d+1")]
    for label,zero_op,one_op,one_fact,one_param,two_op,two_fact,two_param in bound_specs:
        start=ms["P"][label];zero=op(start,zero_op);need(zero==x5,"Odd-spike odd-total zero identity")
        need(d.b>=3 and d.k%2==0 and d.b%2==1 and (5+0)%2==1,"Fixed odd-spike zero domain")
        one=op(start,one_op);two=op(start,two_op);bind(one,one_fact,par("P",one_param),"parent "+label+" one witness");bind(two,two_fact,par("P",two_param),"parent "+label+" two witness")
        obs={"position":"parent "+label,"from":fmt(start),"zero":[zero_op,fmt(zero)],"one":[one_op,fmt(one)],"two":[two_op,fmt(two)],"conclusion":">=3 only"};lower_bounds.append(obs);inventory["P"][label]=">=3";print("ALL-PARAMETER LOWER BOUND",obs)
    goals={"E":2,"T0":1,"A0":1,"Te":1,"Ae":1,"Je":1,"Jo":2,"Y":1,"He":1,"Ho":2,"Z":2,"P":2}
    for name,certs in inventory.items():
        need(set(certs)=={r["ops"][0] for r in tables[name]},"Every different child certified "+name)
        allowed={"0","2","3","reply_to_1",">=3"} if goals[name]==1 else {"0","1","3","reply_to_2",">=3"}
        need(set(certs.values())<=allowed and "0" in certs.values() and (goals[name]==1 or "1" in certs.values()),"Complete logical mex obligations "+name)
    # No mex computation: the preceding check validates a source-backed proof inventory.
    induction=[]
    for name,var in (("Te","c"),("Ae","c"),("Je","t"),("He","c"),("Z","d")):
        current=envs[name][var];previous=current-A(0,2);minimum=1 if name=="Z" else 0
        need(previous.b>=minimum and current-previous==A(0,2),"Induction strictly descends by two")
        induction.append({"family":name,"current":str(current),"previous":str(previous),"lowest_previous":minimum,"least_step_target":previous.b})
    # Literal use of new one witness, M34 reply, Q consequences and next two witnesses.
    need(op(p("1,1,2,1,0,d",{"d":d}),"M12")==p("2,2,1,0,d",{"d":d}),"Z -> Y exact one witness")
    need(op(ms["P"]["M34"],"D5")==p("1,1,2,1,0,d",{"d":d}),"Actual parent M34 -> Z")
    selected=p("1,1,1,1,1,1,5")
    q70=p("1,1,1,1,1,1,1,4");q61=p("1,1,1,1,1,1,4,1")
    need(op(q70,"M78")==selected and op(q61,"M78")==selected,"Two exact Q merge consequences")
    bind(selected,"Parent",A(0,5),"selected X5(6,0)")
    next_parent=p("1,1,1,1,1,1,5,1,1");next_zero=op(next_parent,"drop");next_one=op(next_parent,"D9")
    need(next_zero==p("1,1,1,1,1,1,5,1") and next_one==p("1,1,1,1,1,1,5,1,0"),"Next boundary literal moves")
    u,v=6,2;need(u>=0 and u%2==0 and v>=2 and v%2==0,"Old Corollary 3.1 source domain")
    need(next_one==tuple(A(0,n) for n in [1]*u+[5]+[1]*(v-1)+[0]),"Old Corollary 3.1 exact tuple")
    need(5>=3 and 5%2==1 and (6+1)%2==1,"Next zero odd-spike theorem domain")
    need(read(tr,word(next_zero)) in accept,"Next fixed zero agrees with DFA")
    consequences={"Q(7,0)":{"tuple":fmt(q70),"move":"M78","target":fmt(selected),"conclusion":"SG != 2 only"},"Q(6,1)":{"tuple":fmt(q61),"move":"M78","target":fmt(selected),"conclusion":"SG != 2 only"},"X5(6,2)":{"tuple":fmt(next_parent),"zero":["drop",fmt(next_zero)],"one":["D9",fmt(next_one)],"exact_value_assigned":False,"open_task":"complete no-two condition"}}
    dependency={"E_fixed_new":["fixed_old_inputs","N_three_witness_bound"],"T0_A0":["fixed_F_bases","fixed_P_rule"],
        "T_even_A_even":["T0_A0","reviewed_L_Pi","smaller_even_parameter_by_two"],"J_even":["fixed_old_Cor1.1","smaller_even_parameter_by_two"],"J_odd":["J_even","reviewed_L_Pi"],
        "Y":["E_fixed_new","T_even_A_even","J_odd","reviewed_U"],"H_even":["fixed_Closure_H0","reviewed_L","smaller_even_parameter_by_two"],"H_odd":["H_even","reviewed_L","fixed_short_twos"],
        "Z":["Y","J_odd","H_odd","reviewed_U_K_R2","fixed_Closure_Z1","smaller_odd_Z_by_two"],"Parent":["Z","reviewed_B_W_G","fixed_even_X","fixed_Four_Interface_and_zero_rules"],"Q_consequences":["Parent"]}
    order={name:i for i,name in enumerate(dependency)}
    for name,deps in dependency.items():
        for dep in deps:
            if dep in order:need(order[dep]<order[name],"Acyclic new dependency order")
    endpoints={"T_A_J_H_even_start":0,"their_c2_reply":0,"Y_d3_calls":["T2","A2","J3","U3"],"Z_d3_calls":["H3","U3","K3","Y3","J3"],"Z_d3_inductive_reply":"Z2 -> old Z1","parent_d3_one":"X2(6,0)=1","parent_Four_parameters":{"odd":["d>=3","d+2>=5"],"even":["2","d+1>=4"]}}
    print("BASE CONJUGACIES",conjugacies);print("ENDPOINTS",endpoints);print("DIRECT CONSEQUENCES",consequences)
    print("RESULT: all four new frozen arguments verified relative to pinned old inputs and separately sealed supports")
    print("PARENT: G(X_d(6,0))=2 for every odd d>=3; selected X5(6,0)=2")
    print("LIMITS: Q(7,0),Q(6,1) only exclude 2; no exact X5(6,2), general Q=3, or staircase conclusion")
    result={"verdict":"VERIFIED: Y/H-star/Z/parent relative to pinned and separately sealed inputs","prohibited_computations_performed":[],
        "source_anchors":anchors,"complete_tables":{n:[{"operations":r["ops"],"tuple":fmt(r["child"])} for r in rows] for n,rows in tables.items()},"affine_collision_systems":collision_observations,"finite_DFA_zero_orbits":orbits,"protected_zero_words":protected_observations,
        "literal_conjugacies":conjugacies,"old_F_base_domains":old_F_bases,"J0_old_corollary_domain":{"word":jword,"length":len(jword)},"three_value_lower_bounds":lower_bounds,"actual_replies":replies,"exact_source_calls":calls,"certificate_inventory":inventory,"strict_induction_steps":induction,"endpoint_domains":endpoints,"dependency_order":dependency,"parent_conclusion":"G(X_d(6,0))=2 for every odd d>=3","direct_consequences":consequences,"old_or_sealed_mathematics_rerun":False}
    (args.out/"source_hashes.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    (args.out/"verification_results.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")

if __name__=="__main__":main()

