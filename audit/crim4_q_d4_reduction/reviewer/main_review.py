"""Independent exact check of main R/E/Y/L/A/H math, with no SG evaluator."""
from pathlib import Path
import hashlib
import itertools
import json
import re
from collections import Counter
from symbolic_core import coordinates as F, constant as C, operation, one_step_table, grouped_table, composition_text, parse_composition, collision, literal_dfa, dfa_profile

ROOT=Path(__file__).resolve().parent
RAW=(ROOT/"main_input.md").read_bytes()
assert hashlib.sha256(RAW).hexdigest()=="c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75"
text=RAW.decode()
T,P=literal_dfa(ROOT/"accepted_main"/"crim4_family_automaton_check.py")
print("MAIN_INPUT_SHA256",hashlib.sha256(RAW).hexdigest())

def between(start,end):
    return text.split(start,1)[1].split(end,1)[0]

def tables(block):
    result=[]
    current=None
    for line in block.splitlines():
        if line.startswith("|"):
            if line.startswith("|---"):
                continue
            if current is None:
                current=[]
                result.append(current)
            current.append([cell.strip() for cell in line.strip("|").split("|")])
        else:
            current=None
    return result

def labels(s):
    return re.findall(r"D\d+|M\d\d|drop",s)

parent={
 "R":F(1,1,1,0,1,1,"d",1),
 "E":F(2,0,2,"c",0),
 "Y":F(2,0,2,"d",1),
 "L":F(2,0,0,"c",1),
 "A":F(1,1,0,1,1,"d",1),
 "H":F(1,1,1,0,1,1,"d",1,1),
}
domain={"R":("d",3,1),"E":("c",2,0),"Y":("d",3,1),"L":("c",4,0),"A":("d",3,1),"H":("d",3,1)}
blocks={
 "R":(between("## 2.","## 3."),between("## 4.","## 5.")),
 "E":(between("### 6.1","### 6.2"),)*2,
 "Y":(between("### 6.2","## 7."),)*2,
 "L":(between("## 7.","## 8."),)*2,
 "A":(between("## 8.","## 9."),)*2,
 "H":(between("## 9.","## 10."),)*2,
}
expected_counts={"R":(15,14,8),"E":(8,6,6),"Y":(9,8,5),"L":(8,6,1),"A":(13,12,4),"H":(17,16,6)}
row_records={}
edge_tables={}
group_tables={}
all_collisions=[]
for name,xs in parent.items():
    var,lower,parity=domain[name]
    edge_tables[name]=one_step_table(xs,lower)
    groups=grouped_table(edge_tables[name])
    group_tables[name]=groups
    option_candidates=[t for t in tables(blocks[name][0]) if t[0][0] in ("Local move in R","Operation(s)")]
    profile_candidates=[t for t in tables(blocks[name][1]) if t[0][0] in ("Local row","Row")]
    assert len(option_candidates)==len(profile_candidates)==1,(name,len(option_candidates),len(profile_candidates))
    option_table=option_candidates[0][1:]
    profile_table=profile_candidates[0][1:]
    claimed={}
    for row in option_table:
        xs_literal=re.search(r"\([^)]*\)",row[1]).group()
        child=parse_composition(xs_literal,var)
        assert child not in claimed
        claimed[child]=labels(row[0])
    assert claimed==groups,(name,claimed,groups)
    assert len(profile_table)==len(groups)
    row_records[name]=[]
    for (child,ops),pr,orow in zip(groups.items(),profile_table,option_table,strict=True):
        profile=dfa_profile(T,child,lower)
        assert profile["kind"]=="variable"
        assert labels(pr[0])==ops
        q_column=3 if name=="R" else 2
        exponent_column=2 if name=="R" else 3
        expected={"kind":"variable","u":pr[1].strip("`"),"q":int(pr[q_column]),"seed_exponent":int(pr[exponent_column]),"r":int(pr[4]),"EE(r)":int(pr[4]),"v":pr[5].strip("`"),"state":int(pr[6])}
        assert profile==expected,(name,ops,profile,expected)
        assert profile["state"]==int(orow[2])
        rec={"operations":ops,"child":composition_text(child,var),**profile,"PN":"P" if profile["state"] in P else "N"}
        row_records[name].append(rec)
        print("ROW",name,json.dumps(rec))
    collisions=[]
    for (x,xops),(y,yops) in itertools.combinations(groups.items(),2):
        result=collision(x,y,lower,parity)
        assert result["kind"] not in ("legal_root","identical"),(name,xops,yops,result)
        rec={"family":name,"left":xops,"right":yops,**result}
        collisions.append(rec)
        all_collisions.append(rec)
        if result["kind"] in ("excluded_root","inconsistent_roots"):
            print("NONTRIVIAL_COLLISION",json.dumps(rec))
    counts=(len(edge_tables[name]),len(groups),sum(row["PN"]=="P" for row in row_records[name]))
    assert counts==expected_counts[name]
    print("TABLE_COUNTS",json.dumps({"family":name,"raw":counts[0],"distinct":counts[1],"P":counts[2],"pair_count":len(collisions),"pair_results":dict(Counter(r["kind"] for r in collisions))}))

replies=[]
def edge(name,x,op,target,lower,info):
    actual=operation(x,op,lower)
    assert actual==target,(name,composition_text(actual),composition_text(target))
    rec={"name":name,"from":composition_text(x),"op":op,"to":composition_text(target),"justification":info}
    replies.append(rec)
    print("LEGAL_EDGE",json.dumps(rec))

OldB=F(1,1,0,1,1,"d")
edge("original D4",F(1,1,1,1,1,1,"d",1,1),"D4",parent["H"],3,"identity only; original ledger exact tuple")
edge("H drop",parent["H"],"drop",parent["R"],3,"R remains conditional; R=2 would imply H!=2")
edge("R D1 child drop",edge_tables["R"]["D1"],"drop",OldB,3,"accepted odd B SG2; implies A!=2 only")
edge("R drop child D1",edge_tables["R"]["drop"],"D1",OldB,3,"accepted odd B SG2; implies T!=2 only")
edge("R I child",edge_tables["R"]["M34"],"D7",F(1,1,1,1,1,"d",0),3,"accepted FiveOddTerminal SG1 d>=3; implies I!=1")

assert all(row["PN"]=="P" for row in row_records["E"])
edge("Y D3",edge_tables["Y"]["D3"],"D5",F(2,0,1,"d",0),3,"accepted D6 OldB SG1 for odd d>=3")
edge("Y D4",edge_tables["Y"]["D4"],"D5",F(2,0,2)+((1,-1),C(0)),3,"new E_(d-1) SG1; even d-1>=2, E before Y")
edge("Y drop",edge_tables["Y"]["drop"],"M12",F(2,2,"d"),3,"accepted M34 Old22 SG1 for positive odd d; d>=3 here")
assert {row["operations"][0] for row in row_records["Y"] if row["PN"]=="N"}=={"D3","D4","drop"}

edge("L D5",edge_tables["L"]["D5"],"D1",F(1,0,0,"c",0),4,"accepted Four III B_c SG1 for positive even c")
edge("L zero-merge",edge_tables["L"]["M12"],"D1",F(1,0,"c",1),4,"accepted TerminalTwo U_c SG1 for positive even c")
assert edge_tables["L"]["D1"]==F(1,0,0,"c",1) # accepted exact SG2, c positive even
assert edge_tables["L"]["D4"]==F(2,0,0)+((1,-1),C(1)) # accepted exact SG2, c-1 odd>=3
assert edge_tables["L"]["M45"]==F(2,0,0)+((1,1),) # accepted exact SG3, c+1 positive odd
assert {row["operations"][0] for row in row_records["L"] if row["PN"]=="P"}=={"drop"}
X=F(2,0,0,1,"d",1)
edge("X exclusion",X,"M45",F(2,0,0)+((1,1),C(1)),3,"new L_(d+1) SG1; even d+1>=4")
edge("Ezero exclusion",F(2,0,0,"c",0),"D1",F(1,0,0,"c",0),2,"accepted Four III positive even c; SG1 target, no Ezero exact value")

ThreeOdd=F(1,1,1,"d",1)
edge("A D1",edge_tables["A"]["D1"],"M12",ThreeOdd,3,"accepted ThreeOdd SG1 for positive odd d")
edge("A D5",edge_tables["A"]["D5"],"M12",F(2,0,1,0,"d",1),3,"accepted Wv SG1 odd d>=3")
edge("A D7 Delta",edge_tables["A"]["D7"],"M12",F(2,0,1,1,"d",0),3,"accepted Vstar SG1 odd d>=3")
edge("A M45",edge_tables["A"]["M45"],"M12",parent["Y"],3,"new Y SG1, proved without A")
edge("A M67",edge_tables["A"]["M67"],"M12",F(2,0,1,1)+((1,1),),3,"accepted EvenV c=d+1 even>=4, allowed c>=0")
assert edge_tables["A"]["drop"]==OldB # exact source SG2 therefore not SG1
Bgap=F(1,0,0,1,1,"d",1)
Cgap=F(1,1,0,0,1,"d",1)
assert edge_tables["A"]["D2"]==Bgap
assert edge_tables["A"]["D4"]==Cgap
edge("Cgap rejected X reply",Cgap,"M12",X,3,"X!=1; this edge supplies no SG1 reply")
edge("Cgap SG2 reply",Cgap,"M34",F(1,1,0,1,"d",1),3,"accepted SecondZero SG2 odd d>=3; proves Cgap!=2 only")

companion_T2=F(1,0,1,0,1,1,"d",1,0)
companion_T56=F(1,1,1,0,2,"d",1,0)
edge("H D2",edge_tables["H"]["D2"],"D9",companion_T2,3,"SG1 from independently sealed terminal review")
oae_prefix=(1,1,0,0,1,1)
oae_target=tuple(map(C,oae_prefix))+F("d",1,0)
edge("H D3",edge_tables["H"]["D3"],"D9",oae_target,3,"accepted Old Theorem3 on exact OAE prefix and Y_d(1)")
rows=list(reversed(list(itertools.accumulate(oae_prefix))))
columns=[sum(r>=j for r in rows) for j in range(1,rows[0]+1)]
assert rows==[4,3,2,2,2,1] and columns==[6,5,2,1]
assert all(x%2==0 for x in rows[::2]) and all(x%2==0 for x in columns[::2])
word="".join("E"*c+"N" for c in oae_prefix)
assert word=="ENEN"+"NN"+"ENEN"
print("OAE_GEOMETRY",json.dumps({"increments":oae_prefix,"rows_top_down":rows,"columns_left_right":columns,"word":word,"suffix":"(d,1,0)","domain":"odd d>=3; n=1"}))
edge("H D6",edge_tables["H"]["D6"],"D9",F(1,1,1,0,1,0,"d",1,0),3,"accepted D6 T2old SG1, odd d>=3")
edge("H D8",edge_tables["H"]["D8"],"D9",F(1,1,1,0,1,1,"d",0,0),3,"accepted D8 support B SG1, odd d>=3 independently of narrower old main")
edge("H M12",edge_tables["H"]["M12"],"D8",F(2,1,0,1,1,"d",1,0),3,"accepted exact P1=(2,1,0,1,1) prefix SG1, odd d>=3")
edge("H M56",edge_tables["H"]["M56"],"D8",companion_T56,3,"SG1 from independently sealed terminal review")
edge("H M78",edge_tables["H"]["M78"],"M34",F(1,1,1,1,1)+((1,1),C(1)),3,"accepted FiveEven c=d+1 even>=4 gives SG1")
edge("H D1 endpoint",edge_tables["H"]["D1"],"drop",parent["A"],3,"A conditional, no value assigned")
edge("R endpoint",parent["R"],"D1",parent["A"],3,"A conditional, no value assigned")
edge("H O candidate",edge_tables["H"]["D5"],"D9",F(1,1,1,0,0,1,"d",1,0),3,"candidate only; no SG1 theorem supplied")

# These partitions check full coverage of conditional obligations; they do
# not evaluate any unknown SG function or enumerate possible nimber values.
def representatives(name):
    return {ops[0] for ops in group_tables[name].values()}

def zero_representatives(name):
    return {row["operations"][0] for row in row_records[name] if row["PN"]=="P"}

r_zero=zero_representatives("R")
r_excluded2={"D1","drop"}
r_residual2={"D7","M23","M34","M67"}
r_excluded1={"M34"}
assert r_zero|r_excluded2|r_residual2==representatives("R")
assert len(r_zero)+len(r_excluded2)+len(r_residual2)==len(representatives("R"))
r_witness=representatives("R")-r_zero-r_excluded1
assert r_witness=={"D1","D7","M23","M67","drop"}
print("R_MEX_PARTITION",json.dumps({"zero":sorted(r_zero),"known_not2":sorted(r_excluded2),"need_not2":sorted(r_residual2),"possible_one_witnesses":sorted(r_witness),"known_not1":sorted(r_excluded1)}))

for name,known,unknown in (
    ("A",{"D1","D5","D7","M45","M67","drop"},{"D2","D4"}),
    ("H",{"D2","D3","D6","D8","M12","M56","M78"},{"D1","D5","drop"}),
):
    zeros=zero_representatives(name)
    assert zeros|known|unknown==representatives(name)
    assert len(zeros)+len(known)+len(unknown)==len(representatives(name))
    assert zeros
    print("CONDITIONAL_MEX_PARTITION",json.dumps({"family":name,"zero":sorted(zeros),"proved_not1":sorted(known),"remaining_not1_conditions":sorted(unknown)}))

U4=F(1,0,1,1,"d",1)
U5=F(1,0,0,1)+((1,1),C(1))
edge("Bgap U4",U4,"M12",ThreeOdd,3,"accepted ThreeOdd SG1 odd d>=3")
edge("Bgap U5",U5,"M56",F(1,0,0,1)+((1,2),),3,"accepted Four H_(d+2) SG1 positive odd>=5")
previous_gap=json.loads((ROOT/"gap_derived.json").read_text())
assert len(previous_gap["tables"]["B"])==10
assert {row["operations"][0] for row in previous_gap["tables"]["B"]}=={"D1","D4","D5","D6","D7","M12","M45","M56","M67","drop"}
previous_unknown={"D5","D6","D7","M12","M56"}
remaining=previous_unknown-{"M12","M56"}
assert remaining=={"D5","D6","D7"}
print("BGAP_REFINEMENT",json.dumps({"old_five_representatives":sorted(previous_unknown),"two_actual_reply_removals":["M12","M56"],"remaining_U1_U2_U3":sorted(remaining),"conclusion":"SG(Bgap)=1 iff all three avoid1; no unconditional Bgap value"}))

assert sum(len(x) for x in edge_tables.values())==70
assert sum(len(x) for x in group_tables.values())==62
assert len(all_collisions)==335
print("TOTALS",json.dumps({"raw":70,"distinct":62,"P":sum(row["PN"]=="P" for rows in row_records.values() for row in rows),"affine_pairs":len(all_collisions),"pair_results":dict(Counter(r["kind"] for r in all_collisions)),"literal_edges":len(replies)}))
(ROOT/"main_derived.json").write_text(json.dumps({"rows":row_records,"collisions":all_collisions,"edges":replies,"R_witness_operations":sorted(r_witness),"Bgap_remaining":sorted(remaining)},indent=2)+"\n")
print("REVIEWER_CHECKER_RESULT: exact assertions satisfied; no conditional value assumed; mathematical grade in sealed report")
