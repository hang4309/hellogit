"""Independent review of exactly J/W tables and eight specified reply edges."""
from pathlib import Path
import hashlib
import itertools
import json
import re
from collections import Counter
from symbolic_core import coordinates as F, constant as C, operation, one_step_table, grouped_table, composition_text, parse_composition, collision, literal_dfa, dfa_profile

ROOT=Path(__file__).resolve().parent
AUTHOR=Path("/workspace/scratch/ed9e1de5dec9/q_d4_odd_gap_author/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md")
raw=AUTHOR.read_bytes()
expected="c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b"
assert hashlib.sha256(raw).hexdigest()==expected
(ROOT/"odd_gap_input.md").write_bytes(raw)
text=raw.decode()
print("ODD_GAP_INPUT_SHA256",expected)
source_claims=re.findall(r"\| `(research/[^`]+)` \| `([a-f0-9]{64})` \|",text)
assert len(source_claims)==5
for path,digest in source_claims:
    name=Path(path).name
    directory="accepted_gap" if name=="CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md" else "accepted_main"
    data=(ROOT/directory/name).read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest
    print("ACCEPTED_SOURCE_HASH",path,digest)
assert hashlib.sha256((ROOT/"gap_input.md").read_bytes()).hexdigest()=="d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c"
T,P=literal_dfa(ROOT/"accepted_main"/"crim4_family_automaton_check.py")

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
            current.append([x.strip() for x in line.strip("|").split("|")])
        else:
            current=None
    return result

def labels(s):
    return re.findall(r"D\d+|M\d\d|drop",s)

parents={"J":F(1,0,2,"d"),"W":F(1,0,0,2,"d",0)}
blocks={"J":text.split("## 3.",1)[1].split("## 4.",1)[0],"W":text.split("## 4.",1)[1].split("## 5.",1)[0]}
rows={}
edges={}
all_collisions=[]
for name,parent in parents.items():
    edges[name]=one_step_table(parent,3)
    groups=grouped_table(edges[name])
    option_table,profile_table=tables(blocks[name])
    option_rows=option_table[1:]
    profile_rows=profile_table[1:]
    claimed={}
    for row in option_rows:
        child=parse_composition(row[1].strip("`"),"d")
        assert child not in claimed
        claimed[child]=labels(row[0])
    assert groups==claimed
    rows[name]=[]
    for (child,ops),claim,pr in zip(groups.items(),option_rows,profile_rows,strict=True):
        profile=dfa_profile(T,child,3)
        assert labels(pr[0])==ops
        if profile["kind"]=="fixed":
            word=re.search(r"`([^`]+)`",pr[1]).group(1)
            assert profile["word"]==word and all(x=="-" for x in pr[2:6])
        else:
            expected_profile={"kind":"variable","u":pr[1].strip("`"),"q":int(pr[2]),"seed_exponent":int(pr[3]),"r":int(pr[4]),"EE(r)":int(pr[4]),"v":pr[5].strip("`"),"state":int(pr[6])}
            assert profile==expected_profile
        assert profile["state"]==int(claim[2])==int(pr[6])
        record={"operations":ops,"child":composition_text(child,"d"),**profile,"PN":"P" if profile["state"] in P else "N"}
        rows[name].append(record)
        print("ROW",name,json.dumps(record))
    pair_records=[]
    for (x,xops),(y,yops) in itertools.combinations(groups.items(),2):
        result=collision(x,y,3,1)
        assert result["kind"] not in ("legal_root","identical")
        record={"family":name,"left":xops,"right":yops,**result}
        pair_records.append(record)
        all_collisions.append(record)
        print("COLLISION",json.dumps(record))
    expected_count={"J":(7,6,1),"W":(9,6,1)}[name]
    count=(len(edges[name]),len(groups),sum(row["PN"]=="P" for row in rows[name]))
    assert count==expected_count
    print("COUNTS",json.dumps({"family":name,"raw":count[0],"distinct":count[1],"P":count[2],"pair_results":dict(Counter(r["kind"] for r in pair_records))}))

replies=[]
def edge(name,x,op,y,justification):
    actual=operation(x,op,3)
    assert actual==y,(name,composition_text(actual),composition_text(y))
    record={"name":name,"from":composition_text(x,"d"),"operation":op,"to":composition_text(y,"d"),"justification":justification}
    replies.append(record)
    print("LEGAL_REPLY",json.dumps(record))

edge("J D4",edges["J"]["D4"],"M12",F(1,2)+((1,-1),),"old Y_even SG1; even d-1>=2")
assert edges["J"]["D1"]==F(2,"d") # accepted SG3, S2 rows positive odd
assert edges["J"]["D3"]==F(1,0,1,"d") # accepted SG2, Four P_odd
assert edges["J"]["M12"]==F(1,2,"d") # accepted SG2, Four Y_odd
assert edges["J"]["M34"]==F(1,0)+((1,2),) # accepted SG3, S2 rows odd d+2>=5
assert {row["operations"][0] for row in rows["J"] if row["PN"]=="P"}=={"drop"}

Sminus=F(1,0,0,2)+((1,-1),)
edge("W D4",edges["W"]["D4"],"drop",F(1,0,0,1,"d"),"old H_odd SG1, odd d>=3")
edge("W D5",edges["W"]["D5"],"drop",Sminus,"independently approved S_even SG1; even d-1>=2; final zero alone deleted")
edge("W zero-merges",edges["W"]["M12"],"drop",parents["J"],"new J SG1, proved first")
edge("W final merge/drop",edges["W"]["M56"],"D5",Sminus,"independently approved S_even SG1; no exact value for odd S_d assumed")
assert edges["W"]["M45"]==F(1,0,0)+((1,2),C(0)) # accepted Brect odd d+2>=5 has SG3
assert {row["operations"][0] for row in rows["W"] if row["PN"]=="P"}=={"D1"}

U3=F(1,0,0,1,1,"d",0)
U4=F(1,0,1,1,"d",1)
U5=F(1,0,0,1)+((1,1),C(1))
edge("B U3",U3,"M45",parents["W"],"new W SG1 => U3!=1 only")
edge("B U4",U4,"M12",F(1,1,1,"d",1),"accepted ThreeOdd SG1 at positive odd d")
edge("B U5",U5,"M56",F(1,0,0,1)+((1,2),),"accepted H_odd SG1 at d+2>=5")
assert len(replies)==8

previous=json.loads((ROOT/"gap_derived.json").read_text())
all_representatives={row["operations"][0] for row in previous["tables"]["B"]}
zero={row["operations"][0] for row in previous["tables"]["B"] if row["PN"]=="P"}
old_excluded={"D4","M45","M67"}
new_excluded={"D7","M12","M56"}
remaining={"D5","D6"}
assert zero|old_excluded|new_excluded|remaining==all_representatives
assert len(zero)+len(old_excluded)+len(new_excluded)+len(remaining)==len(all_representatives)==10
assert zero=={"D1","drop"}
print("B_FINAL_PARTITION",json.dumps({"zero":sorted(zero),"old_not_one":sorted(old_excluded),"new_not_one":sorted(new_excluded),"remaining_U1_U2":sorted(remaining),"logical_claim":"G(B)=1 iff both remaining children avoid1; B exact value remains unresolved"}))
assert len(all_collisions)==30
print("TOTALS",json.dumps({"named_tables":2,"raw":16,"distinct":12,"P":2,"pairs":30,"pair_results":dict(Counter(r["kind"] for r in all_collisions)),"actual_reply_edges":8}))
(ROOT/"odd_gap_derived.json").write_text(json.dumps({"tables":rows,"collisions":all_collisions,"replies":replies,"B_remaining":sorted(remaining)},indent=2)+"\n")
print("REVIEWER_CHECKER_RESULT: exact assertions satisfied; the complete mathematical judgment is in the sealed report")
