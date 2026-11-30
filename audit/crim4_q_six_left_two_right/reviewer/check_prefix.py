"""Independent named-certificate review of the first-merge reduction."""
from pathlib import Path
import ast,json,re
from static_core import *

ROOT=Path(__file__).resolve().parent
M=bind_manifest(ROOT/"prefix_source_manifest.json")
assert M["drafts"][0]["sha256"]=="4e9b338fff29837cdc060a91d292b93739adcda763f827ab25b1ed69e2e5169f"
TEXT=Path(M["drafts"][0]["frozen_path"]).read_text()
# Read only the transition tuple and the literal set inside frozenset(...).
# The source Call expression is never evaluated or imported.
literal_data={}
dfa_path=ROOT/"frozen_inputs/accepted/research/crim4_family_automaton_check.py"
for node in ast.parse(dfa_path.read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name) and target.id=="TRANSITIONS":
                literal_data[target.id]=ast.literal_eval(node.value)
            if isinstance(target,ast.Name) and target.id=="ACCEPTING":
                v=node.value
                assert isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id=="frozenset" and len(v.args)==1 and not v.keywords
                literal_data[target.id]=ast.literal_eval(v.args[0])
TABLE,ACCEPT=literal_data["TRANSITIONS"],literal_data["ACCEPTING"]
assert len(TABLE)==17 and ACCEPT=={0,1,2,4,10,14,16}
D,C=Domain("odd d>=3",3),Domain("even c>=2",2)
OBS={"scope":"first_merge_new_obligations_only","tables":{},"replies":[],"zero_targets":{},"domains":[],"dependencies":{},"logic":{}}

def out(name,value): print(name+" "+json.dumps(value,ensure_ascii=False,sort_keys=True))

def expanded(text,variable="d"):
    result=[]
    for token in re.search(r"\(([^()]*)\)",text).group(1).split(","):
        token=token.strip()
        if re.fullmatch(r"1\^\d+",token): result.extend([affine(1)]*int(token[2:]))
        elif token==variable: result.append(P)
        elif token.startswith(variable): result.append(P+int(token[len(variable):]))
        else: result.append(affine(int(token)))
    return tuple(result)

def inventory(name,parent,domain,raw,distinct,dupes):
    ops=one_step(parent,domain); equations=collisions(ops,domain)
    assert all(row["kind"]!="point" for row in equations),(name,equations)
    groups={}
    for key,word in ops.items(): groups.setdefault(word,[]).append(key)
    repeats=sorted(sorted(keys) for keys in groups.values() if len(keys)>1)
    assert (len(ops),len(groups))==(raw,distinct),(name,len(ops),len(groups))
    assert repeats==sorted(sorted(x) for x in dupes),(name,repeats)
    certs={key:dfa_certificate(TABLE,ACCEPT,word,domain) for key,word in ops.items()}
    assert all(len(result["final_states"])==1 for result in certs.values())
    nonP={key for key,result in certs.items() if not result["accepting"]}
    record={"parent":display(parent),"domain":domain.name,"raw_operations":raw,"distinct_children":distinct,"duplicates":repeats,"children":{k:display(v) for k,v in ops.items()},"all_pair_collision_equations":equations,"dfa":certs,"nonP_operations":sorted(nonP)}
    OBS["tables"][name]=record;out("COMPLETE_TABLE_"+name,record)
    return ops,nonP

def edge(name,source,operation,target,domain,reason):
    assert apply_move(source,operation,domain)==target,(name,source,operation,target)
    record={"name":name,"source":display(source),"operation":operation,"target":display(target),"reason":reason}
    OBS["replies"].append(record);out("LITERAL_EDGE",record)

def zero(name,word,domain,expected=2):
    cert=dfa_certificate(TABLE,ACCEPT,word,domain)
    assert cert["final_states"]==[expected] and cert["accepting"]
    OBS["zero_targets"][name]={"tuple":display(word),**cert};out("UNIFORM_ZERO_"+name,OBS["zero_targets"][name])

def length(word):
    result=affine(len(word))
    for x in word: result=result+x
    return result

S4=position(1,1,1,1)
old_terminal=S4+position(P,1,0)
assert is_oae_fixed(S4)
OBS["domains"].append({"source":"Old Theorem 3; OAE S4 and n=1",**D.prove_target(P,3,1)})
prefixes={"P1":position(2,1,0,1,1),"P2":position(2,1,1,1,0),"P3":position(2,2,1,1),"P4":position(2,1,1,2)}
specs={"P1":(14,12,[["M23","M34"],["M78","Drop"]],"M34"),"P2":(14,12,[["M45","M56"],["M78","Drop"]],"M56"),"P3":(13,12,[["M67","Drop"]],"D2"),"P4":(13,12,[["M67","Drop"]],"D4")}
ones={}
first_rows={row[0]:row for row in markdown_table(TEXT,"| Prefix | Exceptional first-E child |")}
for name,prefix in prefixes.items():
    assert length(prefix)==affine(10) and prefix[0]==affine(2)
    assert follow(TABLE,0,constant_word(prefix))==2
    parent=prefix+position(P,1,0)
    raw,distinct,dupes,move=specs[name]
    options,nonP=inventory("Support."+name,parent,D,raw,distinct,dupes)
    assert length(parent)==P+14 and nonP=={"D1"}
    assert options["D1"]==expanded(first_rows[name][1])
    edge(name+" exceptional reply",options["D1"],move,old_terminal,D,"Old specific S4 terminal-zero theorem gives 1")
    for key,child in options.items():
        if key not in {"D1","Drop",f"M{len(parent)-1}{len(parent)}"}:
            assert D.lower(child[0])>=2 and child[-1]==ZERO and length(child)==P+13
    zero(name+" final-N child",prefix+position(P,1),D)
    ones[name]=parent
    OBS["dependencies"]["Support."+name]=["Old.Theorem3","Old.protected_ends","DFA"]

# Double-zero and positive-even terminal-zero supports, each with its full list.
odd3=position(2,1,1,1,P,0,0);odd4=position(2,1,1,1,1,P,0,0)
even3=position(2,1,1,1,P,0);even4=position(2,1,1,1,1,P,0)
for name,parent,domain,raw,distinct,dupes,expected_nonP,earlier in [
 ("OddDouble3",odd3,D,12,10,[["M56","M67","Drop"]],set(),None),
 ("OddDouble4",odd4,D,14,12,[["M67","M78","Drop"]],{"D1"},odd3),
 ("EvenZero3",even3,C,11,10,[["M56","Drop"]],set(),None),
 ("EvenZero4",even4,C,13,12,[["M67","Drop"]],{"D1"},even3)]:
    options,nonP=inventory(name,parent,domain,raw,distinct,dupes)
    assert nonP==expected_nonP
    assert length(parent).coefficient==1 and domain.lower(length(parent))%2==1
    assert set(options)-nonP
    if earlier:
        edge(name+" exceptional reply",options["D1"],"M12",earlier,domain,"Earlier exact new value-one support")
    assert all(result["final_states"]==[2] for key,result in OBS["tables"][name]["dfa"].items() if key not in nonP)
    ones[name]=parent
    OBS["dependencies"][name]=["Old.protected_ends","DFA"]+(["OddDouble3" if name=="OddDouble4" else "EvenZero3"] if earlier else [])
assert length(odd3)==P+12 and length(odd4)==P+14
zero("EvenZero3 terminal-N child",even3[:-1],C)
zero("EvenZero4 terminal-N child",even4[:-1],C)
OBS["domains"].append({"source":"New positive-even supports",**C.prove_target(P,2,0)})

# Seven explicit lower bounds, using actual zero and one options.
lower_bounds={}
for name,prefix in prefixes.items():
    parent=prefix+position(P,1,1)
    edge("Lower."+name+" zero",parent,"Drop",prefix+position(P,1),D,"DFA P target already checked")
    edge("Lower."+name+" one",parent,f"D{len(parent)}",ones[name],D,"New fixed-prefix terminal-zero support")
    lower_bounds[name]=parent
gap=position(2,1,1,1,1,P,0,1)
gap_zero=gap[:-1]
edge("Lower.Gap zero",gap,"Drop",gap_zero,D,"Protected even-length EE/NN target")
zero("Lower.Gap zero",gap_zero,D)
edge("Lower.Gap one",gap,"D8",odd4,D,"OddDouble4=1")
lower_bounds["Gap"]=gap
R=position(3,1,1,1)
assert is_oae_fixed(R)
top_rows=[6,5,4,3]
assert [sum(x>=i for x in top_rows) for i in range(1,7)]==[4,4,4,3,2,1]
row=R+position(P,1,1)
edge("Lower.R zero",row,"Drop",R+position(P,1),D,"Old OAE preservation of P suffix (d,1)")
zero("Lower.R zero",R+position(P,1),D)
edge("Lower.R one",row,"D7",R+position(P,1,0),D,"Old specific terminal-zero theorem; fixed R is OAE")
lower_bounds["R"]=row
even_inst=position(2,1,1,1,1,P+1,1)
edge("Lower.Even zero",even_inst,"Drop",position(2,1,1,1,1,P+1),D,"EvenZero4 terminal-N P row at c=d+1")
zero("Lower.Even zero",position(2,1,1,1,1,P+1),D)
edge("Lower.Even one",even_inst,"D7",position(2,1,1,1,1,P+1,0),D,"EvenZero4=1 at c=d+1>=4")
OBS["domains"].append({"source":"EvenZero4 parameter substitution",**D.prove_target(P+1,2,0)})
lower_bounds["Even"]=even_inst
OBS["lower_bound_scope"]={name:{"tuple":display(word),"conclusion":"at least 2 from actual zero and one options, no exact positive value"} for name,word in lower_bounds.items()}

# First merge parent, with exactly one residual no-one condition.
L=position(2,1,1,1,1,P,1,1)
lops,nonP=inventory("FirstMerge.L",L,D,16,16,[])
rows=markdown_table(TEXT,"| Operation | Complete child | Exclusion of value 1 |")
assert {operation_label(row[0]):expanded(row[1]) for row in rows}==lops
bound_rows={"D3":"P1","D5":"P2","D7":"Gap","M12":"R","M23":"P3","M45":"P4","M67":"Even"}
assert nonP==set(bound_rows)|{"Drop"}
for operation,name in bound_rows.items(): assert lops[operation]==lower_bounds[name]
assert len(set(lops)-nonP)==8
for row in rows:
    match=re.search(r"state (\d+)",row[2])
    if match: assert OBS["tables"]["FirstMerge.L"]["dfa"][operation_label(row[0])]["final_states"]==[int(match.group(1))]
T=lops["Drop"];I=position(1,1,1,1,1,P,1)
edge("Sufficient I condition",T,"D1",I,D,"Only if G(I)=1; premise remains unproved")
OBS["logic"]["FirstMerge.L"]={"P_rows":sorted(set(lops)-nonP),"seven_ge2_rows":bound_rows,"sole_unresolved":"Drop=T_d","iff":"G(L_d)=1 iff G(T_d)!=1","sufficient_only":"G(I_d)=1 implies T_d!=1 and L_d=1","alternative":"If T_d=1, only G(L_d)>=2 follows."}

# Match the finite-state identity table's five parent-row groups.
zero_identity_rows=markdown_table(TEXT,"| Zero assertion | Prefix state |")
for row in zero_identity_rows[:5]:
    for key in row[0].split(","):
        cert=OBS["tables"]["FirstMerge.L"]["dfa"][key]
        assert [cert["prefix_state"],cert["seed_exponent"],cert["seed_state"],cert["suffix"],cert["final_states"][0]]==[int(row[1]),int(row[2]),int(row[3]),row[4].replace(" ",""),int(row[5])]
        assert cert["orbit"]==[cert["seed_state"]]
for name in prefixes:
    cert=OBS["zero_targets"][name+" final-N child"]
    assert [cert["prefix_state"],cert["seed_exponent"],cert["seed_state"],cert["suffix"],cert["final_states"][0]]==[2,3,4,"NEN",2]
for name in ["EvenZero3 terminal-N child","EvenZero4 terminal-N child"]:
    cert=OBS["zero_targets"][name]
    assert [cert["prefix_state"],cert["seed_exponent"],cert["seed_state"],cert["suffix"],cert["final_states"][0]]==[5,2,5,"N",2]

# I_d table and all fourteen prefix-state/seed/suffix claims.
iops,inonP=inventory("I_d",I,D,14,14,[])
rows=markdown_table(TEXT,"| Operation | Complete child | Current justified status for excluding 1 |")
assert {operation_label(row[0]):expanded(row[1]) for row in rows}==iops
assert set(iops)-inonP=={"D1","Drop"}
ireplies={"D2":("D1",position(1,1,1,P,1),"Interface odd positive d"),"M45":("M45",position(1,1,1,P+2,1),"Interface odd d+2>=5"),"M56":("M56",position(1,1,1,1,P+2),"Four positive-odd row at d+2>=5"),"M67":("Drop",position(1,1,1,1,1),"Four S5=1")}
for operation,(move,target,source) in ireplies.items(): edge("I."+operation,iops[operation],move,target,D,source)
closed={"D1","Drop"}|set(ireplies)
open_rows=set(iops)-closed
assert open_rows=={"D3","D4","D5","D6","D7","M12","M23","M34"}
seed_rows=markdown_table(TEXT,"| Rows | Prefix state | Least variable E exponent |")
seed_keys=set()
for row in seed_rows:
    for key in row[0].split(","):
        cert=OBS["tables"]["I_d"]["dfa"][key]
        assert [cert["prefix_state"],cert["seed_exponent"],cert["seed_state"],cert["suffix"],cert["final_states"][0]]==[int(row[1]),int(row[2]),int(row[3]),row[4].replace(" ",""),int(row[5])]
        assert cert["orbit"]==[cert["seed_state"]]
        seed_keys.add(key)
assert seed_keys==set(iops)
for term in [P,P+2]: OBS["domains"].append({"source":"Interface and/or Four positive-odd input",**D.prove_target(term,1,1)})
OBS["logic"]["I_d"]={"closed_rows":sorted(closed),"eight_open_rows":sorted(open_rows),"iff":"G(I_d)=1 iff all eight open rows avoid 1","value":"unassigned"}

# Three failed certificates: appended B, parameter-one I base, shifted S2 input.
B=position(1,1,0,1,1,P,1,1)
parent_D4=position(1,1,1,0,1,1,P,1,1)
edge("parent D4 proposed first reply",parent_D4,"D1",B,D,"Identity only")
for move in ["M23","M34"]: edge("B appended route fails "+move,B,move,position(1,1,1,1,P,1,1),D,"Accepted V2=2, so B!=2")
edge("I1 base fails",position(1,1,1,1,1,1,1),"M12",position(2,1,1,1,1,1),D,"Fixed accepted Even Base K=1; S7!=1")
H=position(3,1,1,P,0)
hops,hnonP=inventory("FailedLift.H",H,D,9,8,[["M45","Drop"]])
assert not hnonP
hrows=markdown_table(TEXT,"| Operation(s) | Child | Zero certificate |")
hdeclared={}
for row in hrows:
    keys=["M45","Drop"] if row[0]=="M45 or drop" else [operation_label(row[0])]
    for key in keys: hdeclared[key]=expanded(row[1])
assert hdeclared==hops
for key,word in hops.items():
    cert=OBS["tables"]["FailedLift.H"]["dfa"][key]
    assert cert["final_states"]==[2]
    if key not in {"M45","Drop"}: assert word[0].constant>=2 and word[-1]==ZERO and D.lower(length(word))%2==0
drop_cert=OBS["tables"]["FailedLift.H"]["dfa"]["Drop"]
assert [drop_cert["prefix_state"],drop_cert["seed_exponent"],drop_cert["seed_state"],drop_cert["suffix"],drop_cert["final_states"][0]]==[8,3,5,"N",2]
J=position(3,1,1,P,1)
edge("shifted S2 input fails",J,"D5",H,D,"Complete H table is all P, hence H=1 and J!=1")
suffix=position(1,1,1,P,1)
assert position(1,1)+suffix==I and (suffix[0]+2,)+suffix[1:]==J
assert all(OBS["tables"]["I_d"]["dfa"][key]["final_states"]==[5] for key in ["D4","M12","M34"])
OBS["failed_certificates"]={"B_appending":"B!=2; parent D4 remains unresolved","I1":"I1=S7!=1; no odd induction can assume base value one at d=1","S2_shift":"J!=1, so the proposed equal-value-one shifted input fails; I remains unresolved","rejected_P_guesses":{"rows":["I.D4","I.M12","I.M34"],"actual_state":5,"status":"N only, no positive nimber assigned"}}
OBS["dependencies"]|={"Lower.P1":["Support.P1"],"Lower.P2":["Support.P2"],"Lower.P3":["Support.P3"],"Lower.P4":["Support.P4"],"Lower.Gap":["OddDouble4"],"Lower.R":["Old.Theorem3","Old.OAE_P"],"Lower.Even":["EvenZero4"],"FirstMerge.conditional":["Lower."+key for key in lower_bounds]+["DFA"],"I.conditional":["Interface","Four","DFA"],"FailedLift.H":["Old.protected_ends","DFA"],"FailedLift.J":["FailedLift.H"],"FailedBase.I1":["EvenBase.K"],"FailedAppend.B":["V2"]}
OBS["dependency_order"]=acyclic(OBS["dependencies"])
OBS["verdict"]="PASS: eight terminal supports and H support are proved; the first-merge and I equalities remain exactly conditional; all three failed-certificate scopes are correct."
(ROOT/"prefix_observations.json").write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+"\n")
out("MEX_LOGIC",OBS["logic"]);out("FAILED_CERTIFICATES",OBS["failed_certificates"]);out("VERDICT",OBS["verdict"])
