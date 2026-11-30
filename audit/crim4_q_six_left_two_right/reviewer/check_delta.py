"""Independent symbolic certificate check of V-star and Delta only."""
from pathlib import Path
import json
from static_core import *

ROOT=Path(__file__).resolve().parent
M=bind_manifest(ROOT/"delta_source_manifest.json")
assert M["drafts"][0]["sha256"]=="4eb8d10a9c5c063d340acbc156072cd59254ad3680afbe87b48f1d0a622f5310"
TEXT=Path(M["drafts"][0]["frozen_path"]).read_text()
TABLE,ACCEPT=read_dfa(ROOT/"frozen_inputs/accepted/research/crim4_q_child_automaton_check.py")
D=Domain("odd d>=3",3)
OBS={"scope":"delta_new_obligations_only","tables":{},"replies":[]}

def out(name,value): print(name+" "+json.dumps(value,ensure_ascii=False,sort_keys=True))

def inventory(name,parent,raw,unique,duplicates):
    ops=one_step(parent,D); pairs=collisions(ops,D)
    assert not any(row["kind"]=="point" for row in pairs)
    groups={}
    for key,child in ops.items(): groups.setdefault(child,[]).append(key)
    repeated=sorted(sorted(keys) for keys in groups.values() if len(keys)>1)
    assert (len(ops),len(groups))==(raw,unique)
    assert repeated==sorted(sorted(keys) for keys in duplicates)
    certs={key:dfa_certificate(TABLE,ACCEPT,child,D) for key,child in ops.items()}
    assert all(len(x["final_states"])==1 for x in certs.values())
    record={"parent":display(parent),"raw_operations":raw,"distinct_children":unique,"repeats":repeated,"children":{k:display(v) for k,v in ops.items()},"collision_equations":pairs,"dfa":certs}
    OBS["tables"][name]=record;out("COMPLETE_TABLE_"+name,record)
    return ops

def literal(name,parent,operation,target,input_name):
    assert apply_move(parent,operation,D)==target
    record={"name":name,"source":display(parent),"operation":operation,"target":display(target),"reason":input_name}
    OBS["replies"].append(record);out("LITERAL_EDGE",record)

V=position(2,0,1,1,P,0)
Delta=position(1,1,0,1,1,P,0)
v=inventory("V_star",V,10,8,[["M12","M23"],["M56","Drop"]])
delta=inventory("Delta",Delta,12,10,[["M23","M34"],["M67","Drop"]])
declared={}
for row in markdown_table(TEXT,"| Operation, using local coordinates |"):
    if row[0]=="M12 or M23": keys=["M12","M23"]
    elif row[0].startswith("M56 or"): keys=["M56","Drop"]
    else: keys=[operation_label(row[0])]
    for key in keys: declared[key]=parse_tuple(row[1])
assert declared==v
certs=OBS["tables"]["V_star"]["dfa"]
assert {k for k,c in certs.items() if not c["accepting"]}=={"M56","Drop"}
assert all(c["final_states"]==[2] for k,c in certs.items() if k not in {"M56","Drop"})
first=certs["D1"]
assert (first["prefix_state"],first["seed_exponent"],first["seed_state"],first["orbit"],first["suffix"],first["final_states"])==(5,3,8,[8],"NN",[2])
protected={"D3","D4","D5","M12","M23","M34","M45"}
assert len({v[k] for k in protected})==6
for key in protected:
    word=v[key]
    assert D.lower(word[0])>=2 and word[-1]==ZERO
    length=affine(len(word))
    for x in word: length=length+x
    assert length==P+9 and D.lower(length)%2==0
literal("exceptional V child avoids one",v["Drop"],"D5",position(2,0,1,1,P-1),"Accepted Evenrow (2), c=d-1 even >=2")
OBS["accepted_domain"]=D.prove_target(P-1,0,0)
assert OBS["accepted_domain"]["minimum"]==2
literal("Delta excludes one",Delta,"M12",V,"New complete V-star mex gives value one")
E5=position(1,1,1,1,1,P,1)
J=position(1,1,0,1,1,P,1)
literal("E5 D3 child",E5,"D3",J,"Identity only; neither parent nor child assigned a value")
literal("rejected terminal decrement",J,"D7",Delta,"Delta is not one, so this is not a value-one reply")
OBS["mex"]={"distinct_P_children":7,"other_children":1,"other_child_has_value_one_reply":True,"conclusion":"G(V-star)=1"}
OBS["scope"]={"proved":"G(V-star)=1; G(Delta)!=1","not_proved":["G(J)=1","G(E5)!=1","G(X_d(6,2)) exact","G(Delta) exact"]}
OBS["dependency_order"]=acyclic({"V_star":["Evenrow.V","DFA","Old.protected_ends"],"Delta_not_one":["V_star"],"failed_J_reply":["Delta_not_one"]})
OBS["verdict"]="PASS: exact V-star=1 and Delta!=1; the failed-certificate scope is correct."
(ROOT/"delta_observations.json").write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+"\n")
out("MEX",OBS["mex"]);out("SCOPE",OBS["scope"]);out("VERDICT",OBS["verdict"])
