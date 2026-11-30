"""Independent exact S/B one-step review and six specified local edge checks."""
from pathlib import Path
import hashlib
import itertools
import json
import re
from collections import Counter
from symbolic_core import coordinates as F, constant as C, operation, one_step_table, grouped_table, composition_text, parse_composition, collision, literal_dfa, dfa_profile

ROOT = Path(__file__).resolve().parent
AUTHOR = Path("/workspace/scratch/ed9e1de5dec9/q_d4_gap_author/frozen/CRIM4_Q_D4_GAP_S_SUPPORT.md")
EXPECTED = "d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c"
raw = AUTHOR.read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED
(ROOT / "gap_input.md").write_bytes(raw)
text = raw.decode()
T,P = literal_dfa(ROOT / "accepted" / "crim4_family_automaton_check.py")
print("INPUT_SHA256",EXPECTED)
print("DFA_LITERAL",json.dumps({"transitions":T,"accepting":sorted(P)}))

def table_after(header):
    tail = text.split(header,1)[1]
    rows = []
    started = False
    for line in tail.splitlines():
        if line.startswith("|---"):
            started = True
        elif started and line.startswith("|"):
            rows.append([x.strip() for x in line.strip("|").split("|")])
        elif started:
            break
    assert rows
    return rows

def labels(s):
    return re.findall(r"D\d+|M\d\d|drop",s)

S = F(1,0,0,2,"c")
B = F(1,0,0,1,1,"d",1)
Z = F(1,0,0,2,"d",1)
A = F(1,1,0,1,1,"d",1)
definitions = {"S":(S,"c",2,0),"B":(B,"d",3,1)}
table_headers = {"S":"| S operation(s) |","B":"| B operation(s) |"}
profile_sections = {"S":"### S_even profiles", "B":"### B_odd profiles"}
records = {}
all_collisions = []
for name,(parent,var,lower,parity) in definitions.items():
    edges = one_step_table(parent,lower)
    groups = grouped_table(edges)
    claimed_rows = table_after(table_headers[name])
    claimed = {}
    for row in claimed_rows:
        tuple_literal = re.search(r"\([^)]*\)",row[1]).group()
        child = parse_composition(tuple_literal,var)
        assert child not in claimed
        claimed[child] = labels(row[0])
    assert groups == claimed
    section = text.split(profile_sections[name],1)[1]
    profile_header = next(line for line in section.splitlines() if line.startswith("| Operations |"))
    # Restrict the helper's exact header to its occurrence in this section.
    profile_rows = []
    started = False
    for line in section.splitlines():
        if line.startswith("|---"):
            started = True
        elif started and line.startswith("|"):
            profile_rows.append([x.strip() for x in line.strip("|").split("|")])
        elif started:
            break
    assert len(profile_rows) == len(groups)
    records[name] = []
    for (child,ops),pr,tr in zip(groups.items(),profile_rows,claimed_rows,strict=True):
        profile = dfa_profile(T,child,lower)
        assert labels(pr[0]) == ops
        if profile["kind"] == "fixed":
            claimed_word = re.search(r"`([^`]+)`",pr[1]).group(1)
            assert profile["word"] == claimed_word
            assert all(x == "—" for x in pr[2:6])
        else:
            expected = {"kind":"variable", "u":pr[1].strip("`"),"q":int(pr[2]),"seed_exponent":int(pr[3]),"r":int(pr[4]),"EE(r)":int(pr[4]),"v":pr[5].strip("`"),"state":int(pr[6])}
            assert profile == expected, (name,ops,profile,expected)
        assert profile["state"] == int(pr[6])
        if name == "B":
            assert profile["state"] == int(tr[2])
        rec = {"operations":ops,"child":composition_text(child,var),**profile,"PN":"P" if profile["state"] in P else "N"}
        records[name].append(rec)
        print("ROW",name,json.dumps(rec))
    for (x,xops),(y,yops) in itertools.combinations(groups.items(),2):
        result = collision(x,y,lower,parity)
        assert result["kind"] not in ("legal_root","identical"),(name,xops,yops,result)
        rec = {"family":name,"left":xops,"right":yops,**result}
        all_collisions.append(rec)
        print("COLLISION",json.dumps(rec))
    assert (len(edges),len(groups)) == {"S":(8,6),"B":(12,10)}[name]
    print("COUNTS",json.dumps({"family":name,"raw":len(edges),"distinct":len(groups),"P":sum(r["PN"] == "P" for r in records[name])}))

# The actual c=0 position is a separately named fixed boundary, not a
# parameter sample or a substitute for the infinite symbolic proof.
S0 = F(1,0,0,2,0)
base_groups = grouped_table(one_step_table(S0,0))
expected_base = {
    F(2,0):["D1"],
    F(1,0,0,1,0):["D4"],
    F(1,0,2,0):["M12","M23","M34"],
    F(1,0,0,2):["M45","drop"],
}
assert base_groups == expected_base
base_source_values = {F(2,0):0,F(1,0,0,1,0):3,F(1,0,2,0):2,F(1,0,0,2):3}
base_records = []
for child,ops in base_groups.items():
    profile = dfa_profile(T,child,0)
    value = base_source_values[child]
    assert (profile["state"] in P) == (value == 0)
    rec = {"operations":ops,"child":composition_text(child),**profile,"accepted_source_value":value}
    base_records.append(rec)
    print("ACTUAL_S0_BASE_ROW",json.dumps(rec))
assert set(base_source_values.values()) == {0,2,3}

reply_checks = []
def edge(label,x,op,y,lower,target_domain):
    actual = operation(x,op,lower)
    assert actual == y,(label,composition_text(actual),composition_text(y))
    record = {"name":label,"source":composition_text(x),"operation":op,"target":composition_text(y),"target_domain":target_domain}
    reply_checks.append(record)
    print("ACTUAL_REPLY",json.dumps(record))

s_edges = one_step_table(S,2)
b_edges = one_step_table(B,3)
edge("S decrement reply",s_edges["D5"],"D5",F(1,0,0,2)+( (1,-2), ),2,"S_(c-2); c even>=2 so c-2 even>=0, induction rank drops one")
edge("S zero-merge reply",s_edges["M12"],"M12",F(1,2,"c"),2,"accepted Y_c; c even>=2")
edge("Z exclusion",Z,"M56",F(1,0,0,2)+((1,1),),3,"S_(d+1); d odd>=3 gives even>=4")
assert b_edges["M45"] == Z
edge("B D4 exclusion",b_edges["D4"],"D1",F(1,"d",1),3,"accepted K_d; d odd>=3")
edge("B M67 exclusion",b_edges["M67"],"M56",F(1,0,0,1)+((1,2),),3,"accepted H_(d+2); d+2 odd>=5")
edge("A candidate dependency",A,"D2",B,3,"B_d; no positive value assumed")

U = {
    "U1": F(1,0,0,1,0,"d",1),
    "U2": F(1,0,0,1,1)+((1,-1),C(1)),
    "U3": F(1,0,0,1,1,"d",0),
    "U4": F(1,0,1,1,"d",1),
    "U5": F(1,0,0,1)+((1,1),C(1)),
}
unresolved_ops = {"D5","D6","D7","M12","M23","M34","M56"}
assert {b_edges[label] for label in unresolved_ops} == set(U.values())
zero_ops = {"D1","drop"}
assert {tuple(r["operations"]) for r in records["B"] if r["PN"] == "P"} == {("D1",),("drop",)}
other_excluded_ops = {"D4","M45","M67"}
assert unresolved_ops | zero_ops | other_excluded_ops == set(b_edges)
assert not (unresolved_ops & zero_ops or unresolved_ops & other_excluded_ops or zero_ops & other_excluded_ops)
assert len(all_collisions) == 60
collision_counts = Counter(r["kind"] for r in all_collisions)
print("COLLISION_SUMMARY",json.dumps(collision_counts,sort_keys=True))
print("B_CONDITIONAL_PARTITION",json.dumps({"known_zero":sorted(zero_ops),"known_not_one_actual_reply":sorted(other_excluded_ops),"unresolved_exact_five":[composition_text(x,"d") for x in U.values()]}))
print("S_BOUNDARY_LOGIC: c=2 reply retains final zero S0; all parameter profiles have EE fixed points from their stated minimum; no even-B theorem tested or asserted")
(ROOT / "gap_derived.json").write_text(json.dumps({"tables":records,"actual_S0_base":base_records,"collisions":all_collisions,"reply_checks":reply_checks},indent=2)+"\n")
print("REVIEWER_CHECKER_RESULT: exact assertions satisfied; grade and infinite mex logic are in sealed report")
