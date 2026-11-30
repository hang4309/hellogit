#!/usr/bin/env python3
"""Independent narrow Pi/K verification; no SG/mex evaluation or old-code execution.

Only frozen source hashes, new named one-step symbolic tables, affine collision
equations, AST literal DFA data, finite orbits, literal replies/conjugation and
source-domain checks. Earlier B/LU/GW checks are neither imported nor rerun.
"""
import argparse, ast, hashlib, json, re, subprocess
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path

COMMIT="f03275461ca53370cce7fc7686566c8dbeb6a59d"
DRAFT_SHA="f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f"
OLD={
 "research/CRIM4_COMPOSITION_GAME.md":"4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
 "research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md":"2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
 "research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md":"9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
 "research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md":"ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
 "research/crim4_family_automaton_check.py":"74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}
def need(ok,message):
 if not ok:raise AssertionError(message)
def sha(data):return hashlib.sha256(data).hexdigest()
@dataclass(frozen=True)
class Lin:
 a:int
 b:int
 def __add__(self,x):return Lin(self.a+x.a,self.b+x.b)
 def __sub__(self,x):return Lin(self.a-x.a,self.b-x.b)
 def __str__(self):return str(self.b) if not self.a else f"{self.a}h{self.b:+}"
Z,O=Lin(0,0),Lin(0,1)
def term(s,env):
 def walk(n):
  if isinstance(n,ast.Constant) and type(n.value) is int:return Lin(0,n.value)
  if isinstance(n,ast.Name) and n.id in env:return env[n.id]
  if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Add,ast.Sub)):
   a,b=walk(n.left),walk(n.right);return a+b if isinstance(n.op,ast.Add) else a-b
  raise ValueError("Not a permitted affine expression: "+s)
 return walk(ast.parse(s.strip(),mode="eval").body)
def p(s,env=None):return tuple(term(x,env or {}) for x in s.strip("()").split(","))
def fmt(x):return "("+",".join(map(str,x))+")"
def norm(x):
 x=list(x)
 while x and x[0]==Z:x.pop(0)
 need(all(t.a>=0 and t.b>=0 for t in x),"Nonnegative coordinates uniformly")
 need(not x or x[0].b>0,"Leading endpoint normalization needs case split")
 return tuple(x)
def act(x,label):
 x=list(x)
 if label=="drop":need(bool(x),"Nonempty drop");return norm(x[:-1])
 if label.startswith("D"):
  i=int(label[1:])-1;need(0<=i<len(x) and x[i].b>0 and x[i].a>=0,"Legal decrement "+label)
  x[i]=x[i]-O;return norm(x)
 m=re.fullmatch(r"M([1-9])([1-9])",label);need(m is not None,"Merge syntax")
 i,j=[int(t)-1 for t in m.groups()];need(j==i+1 and 0<=i<j<len(x),"Adjacent merge")
 return norm(x[:i]+[x[i]+x[j]]+x[j+1:])
def one_step(x):
 out={}
 for i,t in enumerate(x,1):
  if t!=Z:need(t.b>0 and t.a>=0,"Positive coordinate domain");out[f"D{i}"]=act(x,f"D{i}")
 for i in range(1,len(x)):out[f"M{i}{i+1}"]=act(x,f"M{i}{i+1}")
 out["drop"]=act(x,"drop");return out
def equal_locus(x,y):
 if len(x)!=len(y):return {"kind":"none","reason":"different lengths"}
 root=None
 for i,(a,b) in enumerate(zip(x,y),1):
  t=a-b
  if not t.a:
   if t.b:return {"kind":"none","reason":f"coordinate {i} constant difference {t.b}"}
  else:
   q=Fraction(-t.b,t.a)
   if root is not None and q!=root:return {"kind":"none","reason":"inconsistent roots"}
   root=q
 if root is None:return {"kind":"identical"}
 if root<0 or root.denominator!=1:return {"kind":"none","reason":f"only algebraic root {root}, outside nonnegative integers"}
 return {"kind":"isolated","h":int(root)}
def collide(ms,expected):
 out=[];same=[]
 for (a,x),(b,y) in combinations(ms.items(),2):
  obs=equal_locus(x,y);need(obs["kind"]!="isolated","Extra endpoint collision")
  out.append({"pair":[a,b],**obs})
  if obs["kind"]=="identical":same.append(frozenset((a,b)))
 need(same==[frozenset(expected)],"Exactly one duplicate operation pair")
 return out
def sec(text,start,end):return text.split(start,1)[1].split(end,1)[0]
def table(text,env,ms):
 result=[];seen={}
 for line in text.splitlines():
  if not line.startswith("|"):continue
  cells=[s.strip() for s in line.strip("|").split("|")]
  labels=["drop"] if cells[0].lower().startswith(("drop","delete")) else re.findall(r"D[1-9]|M[1-9][1-9]",cells[0])
  if not labels:continue
  child_text=cells[1]
  if child_text.startswith("Pi_("):child=p("4,0,c-1",env)
  elif child_text=="K_(c-1)":child=p("1,1,2,0,c-1",env)
  elif child_text=="K_(d-1)":child=p("1,1,2,0,d-1",env)
  else:
   match=re.search(r"\(([^()]+)\)",child_text);need(match is not None,"Literal child or declared predecessor")
   child=p(match.group(1),env)
  for label in labels:
   need(label not in seen and ms.get(label)==child,"Frozen operation "+label);seen[label]=child
  result.append({"ops":labels,"child":child,"cells":cells})
 need(seen==ms,"Complete first-step coverage")
 need(len(set(r["child"] for r in result))==len(result),"Distinct displayed rows")
 return result
def dfa_literals(text):
 defs={}
 for node in ast.parse(text).body:
  if isinstance(node,ast.Assign):
   for target in node.targets:
    if isinstance(target,ast.Name):defs[target.id]=node.value
 tr=ast.literal_eval(defs["TRANSITIONS"]);wrap=defs["ACCEPTING"]
 need(isinstance(wrap,ast.Call) and isinstance(wrap.func,ast.Name) and wrap.func.id=="frozenset" and len(wrap.args)==1 and not wrap.keywords,"Unevaluated literal wrapper")
 accept=set(ast.literal_eval(wrap.args[0]));need(len(tr)==17 and all(len(r)==2 for r in tr) and accept=={0,1,2,4,10,14,16},"DFA literal shape")
 return tr,accept
def word(x):
 need(all(t.a==0 and t.b>=0 for t in x),"Literal constant word")
 return "".join("E"*t.b+"N" for t in x)
def read(tr,w,state=0):
 for s in w:state=tr[state][0 if s=="E" else 1]
 return state
def orbit(tr,x):
 if all(t.a==0 for t in x):return {"kind":"constant","state":read(tr,word(x))}
 need(all(t.a==0 for t in x[:-1]) and x[-1].a==2,"Fixed-prefix plus E^(b+2h)N")
 pref=read(tr,word(x[:-1]));s=read(tr,"E"*x[-1].b,pref);s2=read(tr,"EE",s)
 need(s==s2,"EE orbit fixed point")
 return {"kind":"all_parameter_fixed_EE","b":x[-1].b,"prefix_state":pref,"before_N":s,"after_EE":s2,"state":read(tr,"N",s)}
def anchor(text,file,needle):
 need(needle in text,"Source anchor missing: "+needle);offset=text.index(needle)
 return {"file":file,"line":text[:offset].count("\n")+1,"text":needle}

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--repo",type=Path,required=True);ap.add_argument("--proof",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
 args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
 data=args.proof.read_bytes();need(sha(data)==DRAFT_SHA and len(data)==8844,"Frozen K R2 note hash/size");proof=data.decode()
 manifest={"fixed_commit":COMMIT,"draft":{"name":args.proof.name,"sha256":sha(data),"bytes":len(data)},"sources":[]}
 print("FROZEN K:",len(data),sha(data));sources={}
 for name,expected in OLD.items():
  data=subprocess.check_output(["git","-C",str(args.repo),"show",f"{COMMIT}:{name}"])
  need(sha(data)==expected,"Fixed source hash: "+name);sources[name]=data.decode()
  manifest["sources"].append({"path":name,"sha256":sha(data),"bytes":len(data)});print("FIXED SOURCE:",name,sha(data))
 rules_n,four_n,old_n,closure_n,dfa_n=OLD.keys();four,old,closure=[sources[n] for n in (four_n,old_n,closure_n)]
 anchors=[]
 for name,text,strings in [
  (rules_n,sources[rules_n],["1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.","2. Merge any adjacent pair of increments by replacing them with their sum.","3. Delete the last increment."]),
  (old_n,old,["F_{d,k}(q)=(d,1^q,0^k,1).","G(F_{d,k}(q))=2\n\\quad(d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd})."]),
  (four_n,four,["For odd d>=3, both\n$$\nG(3,0,d)=3,","so is 2; (4,positive odd) has decrement children P and row children\n1,2, so is 3.","The published S2 note establishes the following formulas for c>=1:","L_c=(1,c,0)&3&1","R^*_c=(1,1,c)&1&2.","Next set A_c=(1,0,c,0). Odd c is P by that same transition.\nFor positive even c, its complete options are","with values 0,0,1,0, so G(A_c)=2.","Since (1,1,1,0) is conjugate to C, it also has value 2.","with values 1,0,0,0, hence G(D)=2."]),
  (closure_n,closure,["### 2.1 $T_2=(3,0,1,1)$ has value 1","Thus there is a zero option and no one option; $G(T_2)=1$."," G(1,1,2,0,0)=1.\n\\tag{2.1}"]),
 ]:anchors.extend(anchor(text,name,s) for s in strings)
 definitions={"Pi_even":("4,0,c","c",2),"Pi_odd":("4,0,c","c",3),"K_even":("1,1,2,0,c","c",2),"K_odd":("1,1,2,0,d","d",3)}
 blocks={"Pi_even":sec(proof,"## 2.","The four children are distinct"),"Pi_odd":sec(proof,"## 2.","The four children are distinct"),"K_even":sec(proof,"## 3.","Induct in steps"),"K_odd":sec(proof,"## 4.","There are two zeros")}
 envs={};ms={};tables={}
 for name,(shape,var,lower) in definitions.items():
  envs[name]={var:Lin(2,lower)};ms[name]=one_step(p(shape,envs[name]));tables[name]=table(blocks[name],envs[name],ms[name])
  need((len(ms[name]),len(tables[name]))==((5,4) if name.startswith("Pi") else (9,8)),"Operation and child counts")
  print(f"COMPLETE {name}: {len(ms[name])} operations / {len(tables[name])} children")
  for row in tables[name]:print("TABLE",name,"=".join(row["ops"]),fmt(row["child"]))
 collisions={"Pi":collide(one_step(p("4,0,c",{"c":Lin(1,2)})),("M12","M23")),"K":collide(one_step(p("1,1,2,0,c",{"c":Lin(1,2)})),("M34","M45"))}
 need(sum(map(len,collisions.values()))==46,"Affine pair-system count")
 print("COLLISIONS: 46 systems over all integer parameters >=2; only Pi M12=M23 and K M34=M45")
 tr,accept=dfa_literals(sources[dfa_n]);zero_ops={"Pi_even":["D1","M12","drop"],"Pi_odd":["drop"],"K_even":["D2","D3","M12","M34","drop"],"K_odd":["D1","drop"]}
 zero_observations={};inventory={k:{} for k in definitions}
 for name,ops in zero_ops.items():
  for label in ops:
   o=orbit(tr,ms[name][label]);need(o["state"] in accept,"Zero theorem "+name+" "+label)
   zero_observations[name+" "+label]={"tuple":fmt(ms[name][label]),**o};inventory[name][label]="0"
   print("ZERO ORBIT",name,label,o)
 expected_rows={
  "Pi_even D1: (3,0,c)":"Pi_even D1","Pi_even merged child: (4,c)":"Pi_even M12",
  "K_even D2":"K_even D2","K_even D3":"K_even D3","K_even M12":"K_even M12",
  "K_even M34=M45":"K_even M34","K_odd D1":"K_odd D1"}
 observed=set()
 for line in sec(proof,"## 5.","The constant Pi drop").splitlines():
  if not line.startswith("|"):continue
  cells=[s.strip() for s in line.strip("|").split("|")]
  if cells[0] not in expected_rows:continue
  key=expected_rows[cells[0]];o=zero_observations[key]
  need([int(x) for x in cells[1:]]==[o["b"],o["before_N"],o["after_EE"],o["state"]],"Frozen orbit transcription "+key);observed.add(cells[0])
 need(observed==set(expected_rows),"All seven displayed zero-orbit rows")
 need(zero_observations["Pi_even drop"]["state"]==2 and zero_observations["K_even drop"]["state"]==2,"Two constant drop states")
 corrected_rejection=orbit(tr,ms["K_odd"]["M23"])
 need((corrected_rejection["before_N"],corrected_rejection["after_EE"],corrected_rejection["state"])==(15,15,12),"R2 corrected nonzero finite orbit")
 need(corrected_rejection["state"] not in accept,"R2 does not use M23 as a zero")
 print("CORRECTED M23 REJECTION ORBIT:",corrected_rejection)
 # Real old base domains, not a computed base.
 spike,zeros,ones=4,1,0;need(spike>=3 and zeros>=1 and ones>=0 and (spike+zeros)%2==1,"Old F_(4,1)(0) domain")
 pi1=tuple(Lin(0,n) for n in [spike]+[1]*ones+[0]*zeros+[1]);need(pi1==p("4,0,1"),"Pi1 actual base")
 k0=p("1,1,2,0,0");conj=p("3,0,1,1");rev=word(k0)[::-1].translate(str.maketrans({"E":"N","N":"E"}));need(rev==word(conj),"K0 exact conjugacy")
 base_obs={"Pi1":{"F_parameters":[4,1,0],"tuple":fmt(pi1),"D3_actual":fmt(act(pi1,"D3")),"source":"Old Theorem 4"},"K0":{"tuple":fmt(k0),"word":word(k0),"reverse_swap":rev,"conjugate":fmt(conj),"source":"Closure 2.1 (2.1)"}}
 print("BASES:",base_obs)
 # Pi parity induction: current - predecessor = 1; predecessors stay positive.
 for name in ("Pi_even","Pi_odd"):
  current=envs[name]["c"];previous=current-O
  need(previous.b>=1 and current-previous==O,"Pi well-founded positive induction")
 inventory["Pi_even"]["D3"]="2";inventory["Pi_odd"].update({"D1":"3","D3":"1","M12":"3"})
 need(envs["Pi_odd"]["c"].b>=3,"Fixed (3,0,d)=3 domain")
 need(envs["Pi_odd"]["c"].b>=1,"Fixed (4,d)=3 domain")
 replies=[]
 for name,child,operation,target,value,source in [
  ("K_even","D1","drop",p("1,2,0"),1,"Four II L_2, positive even parameter 2"),
  ("K_even","D5","D5",p("1,1,2,0,c-2",envs["K_even"]),1,"smaller even K / Closure K0"),
  ("K_even","M23","M12",p("4,0,c",envs["K_even"]),1,"new Pi_even, c>=2"),
  ("K_odd","D2","drop",p("1,0,2,0"),2,"Four III.2 A_2, positive even parameter 2"),
  ("K_odd","D3","drop",p("1,1,1,0"),2,"Four III.1 short conjugate"),
  ("K_odd","M12","drop",p("2,2,0"),2,"Four II.1 fixed short D"),
  ("K_odd","M23","M12",p("4,0,d",envs["K_odd"]),2,"new Pi_odd, positive odd d>=3"),
  ("K_odd","M34","drop",p("1,1,2"),2,"Four II R-star_2, positive even parameter 2"),
 ]:
  start=ms[name][child];need(act(start,operation)==target,"Actual reply "+name+child)
  need(child not in inventory[name],"Unique row certificate");inventory[name][child]="reply_to_"+str(value)
  item={"family":name,"child":child,"from":fmt(start),"operation":operation,"target":fmt(target),"value":value,"source":source};replies.append(item);print("LITERAL REPLY:",item)
 ce,do=envs["K_even"]["c"],envs["K_odd"]["d"]
 previous_even=ce-Lin(0,2);need(previous_even.b>=0 and previous_even.a%2==0 and previous_even.b%2==0 and ce-previous_even==Lin(0,2),"K even induction by two")
 odd_previous=do-O;need(odd_previous.b>=2 and odd_previous.a%2==0 and odd_previous.b%2==0,"Odd K uses completed even K domain")
 inventory["K_odd"]["D5"]="1"
 for name,certs in inventory.items():
  need(set(certs)=={r["ops"][0] for r in tables[name]},"Every different child certified")
  target=1 if name.endswith("even") else 2
  allowed={"0","2","reply_to_1"} if target==1 else {"0","1","3","reply_to_2"}
  need(set(certs.values())<=allowed and "0" in certs.values() and (target==1 or "1" in certs.values()),"Logical lower-value and excluded-value certificate "+name)
 # Certificate inventory only: the checker has no SG or mex function.
 support=p("1,1,1,1,0,d",{"d":do});need(act(support,"M34")==p("1,1,2,0,d",{"d":do}),"Stated narrow H->K edge")
 support_edge={"from":fmt(support),"operation":"M34","to":fmt(act(support,"M34")),"conclusion":"source != 2 only, no M34 parent exclusion"}
 dependency={"Pi_positive_parity":["fixed_F_(4,1)(0)","fixed_two_rows","fixed_DFA","strictly_smaller_positive_Pi"],"K_even_1":["fixed_Closure_K0","Pi_positive_parity","fixed_short_one","fixed_DFA","strictly_smaller_even_K"],"K_odd_2":["K_even_1","fixed_short_twos","fixed_DFA"]}
 endpoints={"Pi1_base":1,"Pi_c2_predecessor":1,"Pi_c3_predecessor":2,"K0_base":0,"K_c2_second_decrement":0,"K_d3_even_call":2,"odd_K_no_K1_call":True}
 print("INDUCTIVE BOUNDARIES:",endpoints);print("NARROW SUPPORT EDGE:",support_edge)
 print("DEPENDENCY: fixed old sources -> Pi parity -> even K -> odd K; no current L/U/G/W input")
 print("SCOPE: K support proved; M34 exclusion and parent SG=2 remain unproved")
 output={"verdict":"R2 VERIFIED relative only to pinned old inputs; R1 remains rejected","prohibited_computations_performed":[],"source_anchors":anchors,"tables":{n:[{"operations":r["ops"],"tuple":fmt(r["child"])} for r in rows] for n,rows in tables.items()},"affine_collision_systems":collisions,"zero_orbits":zero_observations,"corrected_M23_rejection_orbit":corrected_rejection,"base_domains_and_conjugacy":base_obs,"actual_replies":replies,"certificate_inventory":inventory,"endpoint_domains":endpoints,"dependency_order":dependency,"support_edge":support_edge,"M34_closed":False,"parent_SG_equality_claimed":False}
 (args.out/"source_hashes.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
 (args.out/"verification_results.json").write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
 print("RESULT: all new symbolic checks passed; no prior checker or old mathematical code executed")
if __name__=="__main__":main()
