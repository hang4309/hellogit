"""New central-draft obligations only; prior parent/interface math is not rerun."""
from pathlib import Path
import json
import re
from static_core import *

ROOT = Path(__file__).resolve().parent
M = bind_manifest(ROOT / "central_R2_source_manifest.json")
assert M["drafts"][0]["sha256"] == "fea226a348761d6acffeed8a9efbbbb30c37bf187f4cb2f423194dad0c72e26a"
TEXT = Path(M["drafts"][0]["frozen_path"]).read_text()
TABLE, ACCEPT = read_dfa(ROOT / "frozen_inputs/accepted/research/crim4_q_child_automaton_check.py")
C, D = Domain("even c>=4",4), Domain("odd d>=3",3)
OBS = {"scope":"central_new_obligations_only", "tables":{}, "replies":[], "domains":[], "dependencies":{}, "mathematical_claims":{}}


def out(tag,data):
    print(tag+" "+json.dumps(data,ensure_ascii=False,sort_keys=True))


def parse_expanded(text,variable):
    tokens=re.search(r"\(([^()]*)\)",text).group(1).split(",")
    entries=[]
    for token in tokens:
        token=token.strip()
        if re.fullmatch(r"1\^\d+",token):
            entries.extend([affine(1)]*int(token[2:]))
        elif token==variable:
            entries.append(P)
        elif token.startswith(variable):
            entries.append(P+int(token[len(variable):]))
        else:
            entries.append(affine(int(token)))
    return tuple(entries)


def inventory(name,parent,domain,expected_groups=None):
    options=one_step(parent,domain)
    pairs=collisions(options,domain)
    assert all(x["kind"]!="point" for x in pairs), (name,pairs)
    groups={}
    for operation,word in options.items():
        groups.setdefault(word,[]).append(operation)
    repeats=sorted(sorted(x) for x in groups.values() if len(x)>1)
    if expected_groups is not None:
        assert repeats==sorted(sorted(x) for x in expected_groups),(name,repeats)
    certificates={key:dfa_certificate(TABLE,ACCEPT,word,domain) for key,word in options.items()}
    nonP={key for key,result in certificates.items() if not result["accepting"]}
    assert all(len(x["final_states"])==1 for x in certificates.values()),(name,certificates)
    record={"domain":domain.name,"parent":display(parent),"raw_operations":len(options),"distinct_children":len(groups),"repeated_groups":repeats,"options":{k:display(v) for k,v in options.items()},"all_pair_collision_equations":pairs,"dfa":certificates,"nonP_operations":sorted(nonP)}
    OBS["tables"][name]=record
    out("NAMED_COMPLETE_TABLE_"+name,record)
    return options,nonP


fixed_one={}
prefixes={name:parse_expanded(row[1],"c") for row in markdown_table(TEXT,"| Name | Prefix P |") for name in [row[0]]}
assert prefixes=={
 "V":position(2,0,1,1),"U":position(2,1,1,0),"R":position(3,1,1,1),"W":position(5,1),
 "R0":position(3,1),"S":position(1,1,3,1),"T":position(2,0,1,1,1),"J":position(2,1,1,0,1)}
for name,prefix in prefixes.items():
    fixed_one["Fixed."+name]=prefix+position(P)
    lower=2 if name in {"R0","T","J"} else 0
    result={"input":"Four III.4" if name=="R0" else "Evenrow stated row", "family":name, **C.prove_target(P,lower,0)}
    OBS["domains"].append(result)
fixed_one["Fixed.X6"]=position(1,1,1,1,1,1,P)
fixed_one["Old.terminal_one"]=position(1,1,1,1,1,1,P-1,1,0)
assert is_oae_fixed(position(1,1,1,1,1,1)) and is_oae_fixed(prefixes["S"])
OBS["domains"].append({"input":"Old Theorem 3; S6 OAE, n=1",**C.prove_target(P-1,3,1)})
proved_one={}


def reply(name,source,move,target_name,domain=C):
    targets=fixed_one|proved_one
    assert target_name in targets,(name,target_name)
    target=targets[target_name]
    assert apply_move(source,move,domain)==target,(name,source,move,target)
    record={"name":name,"source":display(source),"move":move,"target":display(target),"value_one_input":target_name}
    OBS["replies"].append(record);out("SINGLE_VALUE_ONE_REPLY",record)


def prove_one(name,parent,expected_nonP,reply_data,groups=None):
    options,nonP=inventory(name,parent,C,groups)
    assert nonP==set(expected_nonP),(name,nonP,expected_nonP)
    assert set(reply_data)==nonP and set(options)-nonP
    for operation,(move,target_name) in reply_data.items():
        reply(name+"."+operation,options[operation],move,target_name)
    assert all(result["final_states"]==[2] for key,result in OBS["tables"][name]["dfa"].items() if key not in nonP)
    proved_one[name]=parent
    OBS["dependencies"][name]=sorted({target for _,target in reply_data.values()}|{"DFA","Composition"})
    OBS["mathematical_claims"][name]="Complete nonempty option set has a P option and excludes 1 via the recorded replies; mex is 1."


# Bare suffix and the exact hypotheses of the restricted OAE lift.
bare,nonP=inventory("Bare_c00",position(P,0,0),C,[["M12","M23","Drop"]])
assert not nonP
assert all(result["final_states"]==[2] for result in OBS["tables"]["Bare_c00"]["dfa"].values())
assert C.lower(P)>=4 and C.lower(P-1)>=3
for target in bare.values():
    assert C.lower(target[0])>=3 and target[-1]==ZERO
proved_one["Restricted.S6_c00"]=position(1,1,1,1,1,1,P,0,0)
OBS["dependencies"]["Restricted.S6_c00"]=["Old.OAE_pair_contraction","Old.P_preservation","Bare_c00"]
OBS["dependencies"]["Bare_c00"]=["Old.protected_ends"]
example=position(1,1,P,0,0)
first=apply_move(example,"D1",C)
second=apply_move(first,"D1",C)
assert second==position(P,0,0)
def word_length(word):
    total=affine(len(word))
    for entry in word: total=total+entry
    return total
assert word_length(example)-word_length(second)==affine(4)
assert "shorter by at least two letters; trimming can remove" in TEXT
OBS["restricted_lift"]={"bare_suffix":"(c,0,0)","bare_length":"c+3, odd", "c_minimum":4,"c_after_even_spill_minimum":4,"induction":"Each paired prefix contraction removes two chosen letters and can remove additional leading Ns; total length strictly decreases.","R1_precision_counterexample":{"prefix":"S2","two_legal_column_deletions_remove_total_letters":4},"R2_corrected":True}
out("RESTRICTED_OAE_LIFT",OBS["restricted_lift"])

# Ten genuinely all-P families, then the two S families with exactly two replies.
for name in ["V","U","R","W","R0"]:
    prove_one("A_"+name,prefixes[name]+position(P-1,1,0),set(),{})
    prove_one("B_"+name,prefixes[name]+position(P,0,0),set(),{})
for letter,suffix in [("A",position(P-1,1,0)),("B",position(P,0,0))]:
    prove_one(letter+"_S",prefixes["S"]+suffix,{"D1","M23"},{"D1":("D1",letter+"_R0"),"M23":("M12",letter+"_W")})
for name in ["T","J"]:
    prove_one("B_"+name,prefixes[name]+position(P,0,0),set(),{})
    prove_one("C_"+name,prefixes[name]+position(P+1,0),set(),{})

# Eight extensions, proved in an order following the actual dependencies.
for name in ["V","U","R","W","R0","S"]:
    count=len(prefixes[name])
    common={f"D{count+1}":(f"D{count+3}","A_"+name),f"D{count+2}":(f"D{count+3}","B_"+name),"Drop":("Drop","Fixed."+name)}
    if name=="S":
        common|={"D1":("D1","E_R0"),"M23":("M12","E_W")}
    prove_one("E_"+name,prefixes[name]+position(P,1,1),set(common),common)
for name,short,dupes in [("T","V",[["M12","M23"]]),("J","U",[["M34","M45"]])]:
    common={"D7":("D8","B_"+name),"M56":("D5","E_"+short),"M67":("D7","C_"+name),"Drop":("Drop","Fixed."+name)}
    prove_one("E_"+name,prefixes[name]+position(P,1,1),set(common),common,dupes)
    record=OBS["tables"]["E_"+name]
    assert (record["raw_operations"],record["distinct_children"])==(15,14)

# Central parent: all seventeen rows except D1 avoid one.
H=position(1,1,1,1,1,1,P,1,1)
options,nonP=inventory("H_c",H,C,[])
table=markdown_table(TEXT,"| Operation | Child | Exclusion of 1 |")
declared={operation_label(row[0]):parse_expanded(row[1],"c") for row in table}
assert options==declared and len(options)==18
expected_replies={"D3":("M12","E_T"),"D5":("M12","E_J"),"D7":("D9","Old.terminal_one"),"D8":("D9","Restricted.S6_c00"),"M23":("M12","E_R"),"M45":("M34","E_S"),"Drop":("Drop","Fixed.X6")}
assert nonP==set(expected_replies)|{"D1"}
for operation,(move,target) in expected_replies.items(): reply("H."+operation,options[operation],move,target)
for row in table:
    if "state" in row[2]:
        expected=int(re.search(r"state (\d+)",row[2]).group(1))
        assert OBS["tables"]["H_c"]["dfa"][operation_label(row[0])]["final_states"]==[expected]
assert len(set(options)-nonP)==10
OBS["mathematical_claims"]["H_c"]={"P_options":sorted(set(options)-nonP),"value_one_reply_exclusions":sorted(expected_replies),"sole_open_row":"D1=X_c(5,2)","iff":"G(H_c)=1 iff G(D1)!=1", "if_open_row_is_one":"G(H_c)>=2"}
OBS["dependencies"]["H_c"]=[target for _,target in expected_replies.values()]+["DFA"]
interface=position(1,1,1,1,1,P+1,1)
assert apply_move(options["D1"],"M67",C)==interface
OBS["sufficient_condition"]={"source":display(options["D1"]),"move":"M67","target":display(interface),"target_value_one":"unproved conditional hypothesis, never a premise of any helper"}
out("CENTRAL_MEX_LOGIC",OBS["mathematical_claims"]["H_c"])
out("SUFFICIENT_INTERFACE_ONLY",OBS["sufficient_condition"])

# The odd zero-gap candidate has a separate, purely P/N inventory.
K=position(1,1,1,1,1,1,P,0,1)
options,nonP=inventory("K_d",K,D,[["M78","M89"]])
table=markdown_table(TEXT,"| Operation | Complete child | DFA state | Status |")
declared={}
for row in table:
    keys=["M78","M89"] if row[0]=="M78 or M89" else [operation_label(row[0])]
    for key in keys:
        declared[key]=parse_expanded(row[1],"d")
        assert OBS["tables"]["K_d"]["dfa"][key]["final_states"]==[int(row[2])]
assert options==declared
assert (len(options),OBS["tables"]["K_d"]["distinct_children"])==(17,16)
P_classes={display(options[key]) for key in set(options)-nonP}
N_classes={display(options[key]) for key in nonP}
assert len(P_classes)==7 and len(N_classes)==9
assert apply_move(K,"D7",D)==position(1,1,1,1,1,1,P-1,0,1)
OBS["mathematical_claims"]["K_d"]={"P_classes":len(P_classes),"N_classes":len(N_classes),"central_even_parameter":D.prove_target(P-1,2,0),"value":"unassigned","conditional_only":"An independent value-two theorem for the central even target would exclude 2 for K; it is not proved here."}
OBS["prior_math_reused_without_rerun"]="The repeated odd-parent M78 reply in Section 5 was already verified in parent_interface_raw.log; this checker does not repeat it or any prior P/L table."
OBS["dependency_order"]=acyclic(OBS["dependencies"])
out("NEW_DEPENDENCY_ORDER",OBS["dependency_order"])
assert all(not key.startswith("P.") and not key.startswith("L.") for key in OBS["tables"])
OBS["verdict"]="PASS R2: restricted helpers and eight extensions are proved; the central equivalence and K reduction remain conditional exactly as stated."
OBS["prohibited_work"]="No SG evaluator, recursive game-tree expansion, parameter sweep, old checker, author result, CI, or repetition of completed parent/interface mathematics."
(ROOT/"central_observations.json").write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+"\n")
out("VERDICT",OBS["verdict"])
