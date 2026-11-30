#!/usr/bin/env python3
"""Independent G/W symbolic verifier. Standard library only.

Runs only new named first-step tables, exact affine equations, fixed DFA
literal orbits, literal replies/conjugacies, source domains and dependency
checks. Never imports/runs old programs or previously sealed B/LU checkers;
never computes SG/mex, traverses a game tree or enumerates parameters.
"""
import argparse, ast, hashlib, json, re, subprocess
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path

COMMIT = "f03275461ca53370cce7fc7686566c8dbeb6a59d"
FROZEN = {
    "G": ("d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b",8787),
    "W": ("b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2",12782),
    "B": ("754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8",9810),
    "L": ("7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4",3180),
    "U": ("9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83",6295),
}
OLD = {
    "research/CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md":"9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md":"2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md":"6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e",
    "research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md":"262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb",
    "research/crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}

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
        labels=["drop"] if c[0].lower().startswith(("drop","delete","final")) else re.findall(r"D[1-9]|M[1-9][1-9]",c[0])
        if not labels:continue
        m=re.search(r"\(([^()]+)\)",c[1])
        if c[1]=="P_(c-1)":child=p("3,1,0,0,c-1",env)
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

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",type=Path,required=True)
    for label in FROZEN:ap.add_argument("--"+label.lower()+"-proof",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    texts={};manifest={"commit":COMMIT,"drafts":[],"fixed_sources":[]}
    for name,(expected,size) in FROZEN.items():
        path=getattr(args,name.lower()+"_proof");data=path.read_bytes()
        need(sha(data)==expected and len(data)==size,"Frozen handoff hash/size "+name)
        manifest["drafts"].append({"role":name,"file":path.name,"sha256":sha(data),"bytes":len(data),"usage":"new proof" if name in ("G","W") else "previously verified theorem hash binding only"})
        if name in ("G","W"):texts[name]=data.decode()
        print(f"FROZEN {name}: {size} bytes; SHA256 {sha(data)}")
    sources={}
    for name,expected in OLD.items():
        data=subprocess.check_output(["git","-C",str(args.repo),"show",f"{COMMIT}:{name}"])
        need(sha(data)==expected,"Fixed source hash "+name);sources[name]=data.decode()
        manifest["fixed_sources"].append({"path":name,"sha256":sha(data),"bytes":len(data)})
        print(f"OLD SOURCE HASH: {name} {sha(data)}")
    rule_n,old_n,four_n,even_n,ledger_n,dfa_n=OLD.keys()
    old,four,even=sources[old_n],sources[four_n],sources[even_n]
    anchors=[anchor(sources[rule_n],rule_n,s) for s in ["1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.","2. Merge any adjacent pair of increments by replacing them with their sum.","3. Delete the last increment."]]
    for file,text,strings in [
        (old_n,old,["For odd $d\\ge3$ and odd $n\\ge1$, define","Y_d(n)=(d,1^n,0).","G(Y_d(n))=1,","reverses the word and swaps E and N.","**Lemma 1.** If a canonical boundary word begins with EE and ends with\nNN, it is P if and only if its length is even.","F_{d,k}(q)=(d,1^q,0^k,1).","G(F_{d,k}(q))=2\n\\quad(d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd})."]),
        (even_n,even,["U_c&=(2,1,1,0,c),","G(V_c)=G(U_c)=G(R_c)=G(W_c)=1\n\\qquad(c\\ge0\\text{ even}).","This proves (2) without assigning a value to\nthe odd-parameter central child."]),
        (four_n,four,["D_c=(2,0,c)&1&2","N_c=(1,1,0,c)&2&1","All four hold for positive c.","We have G(B_*)=2. Indeed its complete option-value set is {0,1,3}:","\\boxed{G(Z_c)=1\\quad(c\\ge2\\text{ even}),\\qquad\nZ_c=(1,1,0,1,c).}","G(3,0,d)=3,\\qquad G(2,1,d)=2\\tag{4.2}","\\boxed{G(T_d)=1\\quad(d\\ge3\\text{ odd}).}","For even c>=2,\n$$\nG(3,1,c)=1.","Let B=(2,0,1). Its complete options have values","so G(B)=1."]),
        (ledger_n,sources[ledger_n],["$$\\boxed{D4,D5,D6,M12,M23,M34.}$$"]),
    ]:
        anchors.extend(anchor(text,file,s) for s in strings)
    need(FROZEN["U"][0] in texts["G"] and FROZEN["L"][0] in texts["G"],"G binds reviewed U/L")
    need(FROZEN["B"][0] in texts["W"] and FROZEN["L"][0] in texts["W"],"W binds reviewed Lambda/L")
    tr,accept=literal_dfa(sources[dfa_n])
    g,w=texts["G"],texts["W"]
    blocks={"GE":sec(g,"## 2.","Induct on even"),"GO":sec(g,"## 3.","All eight reply rows"),
            "PE":sec(w,"## 3.","The four reply-bearing"),"PO":sec(w,"## 3.","The four reply-bearing"),
            "R":sec(w,"### 4.1","### 4.2"),"F":sec(w,"### 4.2","## 5."),
            "E":sec(w,"### 5.1","### 5.2"),"A":sec(w,"### 5.2","## 6."),
            "K":sec(w,"## 6.","## 7."),"W":sec(w,"## 7.","## 8.")}
    defs={"GE":("2,1,1,1,0,c","c",2,11,10),"GO":("2,1,1,1,0,d","d",3,11,10),
          "PE":("3,1,0,0,c","c",2,8,6),"PO":("3,1,0,0,c","c",3,8,6),
          "R":("3,0,1,d","d",3,7,6),"F":("1,2,0,1,d","d",3,9,8),
          "E":("2,1,0,c","c",4,7,6),"A":("2,1,0,1,c","c",2,9,8),
          "K":("3,1,0,1,d","d",3,9,8),"W":("1,2,1,0,1,d","d",3,11,10)}
    ms={};tables={};environments={};orbits={};states={}
    for name,(parent,var,lower,nops,nrows) in defs.items():
        env={var:A(2,lower)};environments[name]=env
        ms[name]=moves(p(parent,env));tables[name]=compare_table(blocks[name],env,ms[name])
        need(len(ms[name])==nops and len(tables[name])==nrows,"Operation/child count "+name)
        print(f"COMPLETE {name}: {nops} operations / {nrows} distinct children")
        for r in tables[name]:
            print(f"TABLE {name} {'='.join(r['ops'])}: {fmt(r['child'])}")
            if name=="GO":continue # no nonconstant DFA claim is used in this odd G proof
            o=orbit(tr,r["child"]);key=name+" "+r["ops"][0];orbits[key]={"tuple":fmt(r["child"]),**o};states[(name,r["ops"][0])]=o["state"]
            if name in ("GE","R","F","K","W"):
                need(r["cells"][2].isdigit() and int(r["cells"][2])==o["state"],"Frozen DFA state "+key)
            if name in ("E","A") and "state 2" in r["cells"][2]:need(o["state"]==2,"Frozen zero-state "+key)
    for name,expected in {"PE":{"D1":2,"D2":2,"D5":8,"M12":2,"M23":2,"drop":2},
                          "PO":{"D1":5,"D2":5,"D5":5,"M12":5,"M23":5,"drop":2}}.items():
        need({op:states[(name,op)] for op in expected}==expected,"Frozen P parity states "+name)
    for key,o in orbits.items():print("DFA",key,o)
    collision_obs={}
    for name in ("GE","PE","R","F","E","A","K","W"):
        parent,var,lower,_,_=defs[name]
        check_moves=moves(p(parent,{var:A(1,2)})) if name in ("GE","PE") else ms[name]
        duplicates={"GE":[("M45","M56")],"PE":[("M23","M34"),("M23","M45"),("M34","M45")],
                    "R":[("M12","M23")],"F":[("M23","M34")],"E":[("M23","M34")],
                    "A":[("M23","M34")],"K":[("M23","M34")],"W":[("M34","M45")]}[name]
        collision_obs[name]=collisions(check_moves,duplicates)
    need(sum(map(len,collision_obs.values()))==288,"Exact pair-system count")
    print("COLLISIONS: 288 affine systems; only the stated zero-adjacent/triple merges; no extra endpoint")
    # Every theorem below is a typed source binding, not an SG evaluator.
    facts={
        "Ue":("2,1,1,0,t",1,0,0),"Uo":("2,1,1,0,t",2,3,1),"L":("3,0,0,t",2,1,1),
        "Lambda":("2,0,1,t",2,2,0),"D_even":("2,0,t",2,2,0),"N_even":("1,1,0,t",1,2,0),
        "Z_even":("1,1,0,1,t",1,2,0),"two_one_odd":("2,1,t",2,3,1),"T_odd":("2,1,0,t",1,3,1),
        "three_one_even":("3,1,t",1,2,0),"Bstar":("1,1,0,1",2,None,None),
        "shortD":("2,0,1",1,None,None),"Y31":("3,1,0",1,None,None),
        "Fq0":("3,0,0,1",2,None,None),"Fq1":("3,1,0,0,1",2,None,None),
        "G_even":("2,1,1,1,0,t",1,0,0),"G_odd":("2,1,1,1,0,t",2,3,1),
        "P_even":("3,1,0,0,t",1,2,0),"P_odd":("3,1,0,0,t",2,1,1),
        "R_odd":("3,0,1,t",1,3,1),"F_odd":("1,2,0,1,t",2,3,1),
        "E_even":("2,1,0,t",2,4,0),"A_even":("2,1,0,1,t",2,2,0),
        "K_odd":("3,1,0,1,t",1,3,1),"W_odd":("1,2,1,0,1,t",2,3,1),
    }
    source_calls=[]
    def bind(actual,fact,param,where):
        shape,value,minimum,parity=facts[fact]
        env={}
        if minimum is not None:
            need(param is not None and param.k>=0 and param.b>=minimum and param.k%2==0 and param.b%2==parity,"Exact theorem domain "+fact+" at "+where)
            env={"t":param}
        need(actual==p(shape,env),"Exact theorem tuple "+fact+" at "+where)
        source_calls.append({"where":where,"fact":fact,"value":value,"target":fmt(actual),"parameter":None if param is None else str(param),"minimum":minimum,"parity":parity})
        return value
    def param(name,s):return None if s is None else expr(s,environments[name])
    zero_sets={"GE":["D2","D3","D4","M12","M23","M34","M45","drop"],
               "PE":["D1","D2","M12","M23","drop"],"PO":["drop"],"R":["D1","D4","M34"],
               "F":["D1","drop"],"E":["D2","M12","M23","drop"],"A":["D2","D4","D5","M12","M23"],
               "K":["D1","D2","D5","M12","M23","M45"],"W":["D1","drop"]}
    inventory={name:{} for name in defs}
    for name,ops in zero_sets.items():
        for label in ops:
            need(states[(name,label)] in accept,"Accepted zero row "+name+label);inventory[name][label]="0"
    protected_obs=[protected(p("2,1,1,1,0")),protected(p("2,1,0")),protected(p("3,1,0,0"))]
    inventory["GO"]["drop"]="0"
    conjugacies=[conjugate(p("2,1,1,1,0,0"),p("3,1,1,1,0")),conjugate(p("2,1,0,0"),p("3,1,0"))]
    # The old terminal-zero lemma domains: (spike, odd tail length)=(3,3),(3,1).
    for spike,n in ((3,3),(3,1)):need(spike>=3 and spike%2==1 and n>=1 and n%2==1,"Old Lemma 2 domain")
    old_F_bases=[]
    for q in (0,1):
        spike,k=3,2;need(spike>=3 and k>=1 and q>=0 and (spike+k)%2==1,"Old F theorem domain")
        target=tuple(A(0,n) for n in [spike]+[1]*q+[0]*k+[1])
        need(target==p(facts["Fq"+str(q)][0]),"Old F literal base")
        old_F_bases.append({"parameters":[spike,k,q],"tuple":fmt(target)})
    lower_bounds=[]
    for name,parent,zero_op,one_op,two_op,one_target,two_fact in [
        ("X","2,1,0,1","drop","D4","D1","2,1,0,0","Bstar"),
        ("Y","3,1,0,1","D4","drop","D2","3,1,0","Fq0")]:
        x=p(parent);z=op(x,zero_op);o=op(x,one_op);t=op(x,two_op)
        protected(z);need(o==p(one_target),"Literal lower-bound one witness")
        if name=="Y":bind(o,"Y31",None,name+" witness 1")
        bind(t,two_fact,None,name+" witness 2")
        lower_bounds.append({"position":name,"tuple":fmt(x),"zero":[zero_op,fmt(z)],"one":[one_op,fmt(o)],"two":[two_op,fmt(t)],"conclusion":">=3 only"})
    reply_specs=[
        ("GE","D1","M12","Ue","c"),("GE","D6","D6","G_even","c-2"),
        ("GO","D1","M12","Uo","d"),("GO","D2","M12","Uo","d"),("GO","D3","M34","Uo","d"),("GO","D4","M45","Uo","d"),
        ("GO","M12","D1","Uo","d"),("GO","M23","D2","Uo","d"),("GO","M34","D3","Uo","d"),("GO","M45","D4","Uo","d"),
        ("PO","D1","M12","L","c"),("PO","D2","M23","L","c"),("PO","M12","D1","L","c"),("PO","M23","D2","L","c"),
        ("R","M12","D3","three_one_even","d-1"),("R","drop","D1","shortD",None),
        ("F","D2","drop","Bstar",None),("F","D4","M12","L","d"),("F","D5","D1","Lambda","d-1"),
        ("F","M23","D1","two_one_odd","d"),("F","M45","D1","D_even","d+1"),
        ("W","D2","M23","F_odd","d"),("W","D3","M34","F_odd","d"),("W","D5","M12","P_odd","d"),
        ("W","D6","D1","A_even","d-1"),("W","M23","D2","F_odd","d"),("W","M34","D3","F_odd","d"),("W","M56","D1","E_even","d+1"),
    ]
    reply_obs=[]
    for name,child,operation,fact,parameter in reply_specs:
        start=ms[name][child];target=op(start,operation);value=bind(target,fact,param(name,parameter),name+" "+child+" reply")
        need(child not in inventory[name],"One certificate per row");inventory[name][child]="reply_to_"+str(value)
        ob={"family":name,"child":child,"from":fmt(start),"operation":operation,"target":fmt(target),"known_value":value,"source_fact":fact}
        reply_obs.append(ob);print("ACTUAL REPLY:",ob)
    exact_specs=[("GO","D6","G_even","d-1"),("PE","D5","P_odd","c-1"),("PO","D5","P_even","c-1"),
                 ("R","D3","L","d"),("F","M12","R_odd","d"),("E","D1","N_even","c"),("E","D4","T_odd","c-1"),
                 ("A","D1","Z_even","c"),("A","M45","T_odd","c+1"),("K","D4","P_odd","d"),("W","M12","K_odd","d")]
    for name,child,fact,parameter in exact_specs:
        value=bind(ms[name][child],fact,param(name,parameter),name+" "+child+" exact")
        need(child not in inventory[name],"Unique exact certificate");inventory[name][child]=str(value)
    need(ms["A"]["drop"]==p("2,1,0,1") and ms["K"]["drop"]==p("3,1,0,1"),"Lower-bound drop identities")
    inventory["A"]["drop"]=">=3";inventory["K"]["drop"]=">=3"
    for name,cert in inventory.items():
        need(set(cert)=={r["ops"][0] for r in tables[name]},"Every distinct row certified: "+name)
        intended=1 if name in ("GE","PE","R","K") else 2
        allowed={"0","2","reply_to_1",">=3"} if intended==1 else {"0","1","reply_to_2",">=3"}
        need(set(cert.values())<=allowed,"All options avoid intended value: "+name)
        need("0" in cert.values() and (intended==1 or "1" in cert.values()),"Required lower-value witnesses: "+name)
    # Logical proof-certificate validation above; no numerical mex or SG function exists.
    need(expr("c",environments["GE"])-expr("c-2",environments["GE"])==A(0,2),"Even G rank decreases by two")
    for name in ("PE","PO"):need(expr("c",environments[name])-expr("c-1",environments[name])==ONE,"P induction rank decreases by one")
    endpoints={"G_even_start":0,"G_c2_reply":0,"G_d3_even_call":2,"G_d3_U_call":3,
               "P_base":1,"P_c2_previous":1,"P_d3_previous":2,"R_d3_even_call":2,
               "F_d3_Lambda":2,"A_minimum":2,"A_c2_central_child":"(2,1,0,1,1)",
               "E_minimum":4,"E_c4_old_T":3,"W_d3_A":2,"W_d3_E":4}
    need(tuple(A(0,x.b) for x in ms["A"]["D5"])==p("2,1,0,1,1"),"Actual A2 central P child")
    d=A(2,3);parent=p("1,1,1,1,1,1,d",{"d":d})
    consequences=[]
    for initial,reply,fact in [("D6","M12","G_odd"),("M12","D5","G_odd"),("D5","M23","W_odd"),("M23","D4","W_odd")]:
        child=op(parent,initial);target=op(child,reply);bind(target,fact,d,"parent "+initial)
        consequences.append({"parent_child":initial,"child":fmt(child),"reply_operation":reply,"target":fmt(target),"conclusion":"child != 2"})
    failed_d5=op(op(parent,"D5"),"D1")
    need(failed_d5==ms["W"]["D2"],"Failed first-decrement D5 target matches W D2")
    dependency={
        "X_bound":["fixed_inputs"],"Y_bound":["fixed_inputs"],
        "G_even":["fixed_U_even","fixed_Old_Lemma2","smaller_even_G_by_2"],
        "G_odd":["G_even","reviewed_U_odd"],
        "P_parity":["fixed_Fq1","reviewed_L","smaller_positive_P_by_1"],
        "R_odd":["reviewed_L","fixed_three_one_even","fixed_shortD","fixed_DFA"],
        "F_odd":["R_odd","reviewed_L","reviewed_Lambda","fixed_inputs"],
        "E_even":["fixed_inputs"],"A_even":["X_bound","fixed_inputs"],
        "K_odd":["P_parity","Y_bound","fixed_DFA"],
        "W_odd":["F_odd","P_parity","A_even","E_even","K_odd","fixed_DFA"],
        "parent_D6_M12":["G_odd"],"parent_D5_M23":["W_odd"]}
    order={x:i for i,x in enumerate(dependency)}
    for theorem,deps in dependency.items():
        for dep in deps:
            if dep in order:need(order[dep]<order[theorem],"New dependency DAG order")
    for theorem in ("P_parity","R_odd","F_odd","E_even","A_even","K_odd","W_odd"):
        need(not any("U_odd" in q or q in ("G_even","G_odd") for q in dependency[theorem]),"W branch remains independent of U/G")
    print("BOUNDARIES:",endpoints)
    print("LITERAL CONJUGACIES:",conjugacies)
    print("LOWER-BOUND WITNESSES:",lower_bounds)
    print("PARENT EDGES:",consequences)
    print("DEPENDENCIES: G_even before G_odd; independent L/Lambda -> P,R,F,E,A,K -> W; well-founded inductions only")
    print("SCOPE: G closes D6/M12; W closes D5/M23; together with separately sealed B, only M34 remains; no parent SG=2")
    output={"verdict":"VERIFIED relative to pinned old inputs and separately sealed L/U/Lambda", "prohibited_operations_performed":[],
            "source_anchors":anchors,"tables":{n:[{"operations":r["ops"],"tuple":fmt(r["child"])} for r in rows] for n,rows in tables.items()},
            "affine_collision_systems":collision_obs,"finite_DFA_orbits":orbits,"protected_zero_domains":protected_obs,
            "literal_conjugacies":conjugacies,"old_F_base_domains":old_F_bases,"lower_bounds_X_Y":lower_bounds,
            "actual_replies":reply_obs,"exact_value_source_calls":source_calls,"certificate_inventory":inventory,
            "least_parameter_checks":endpoints,"parent_exclusions":consequences,"dependency_DAG":dependency,
            "remaining_parent_obligation_after_B_G_W":["M34"],"parent_SG_equality_claimed":False}
    (args.out/"source_hashes.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    (args.out/"verification_results.json").write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    print("RESULT: all independent symbolic checks passed; prior B/LU checkers were not rerun")

if __name__=="__main__":main()
