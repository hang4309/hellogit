"""Independent review of two frozen reductions. Static symbolic scope only."""
from pathlib import Path
import json
import re
from static_core import *


ROOT = Path(__file__).resolve().parent
M = bind_manifest(ROOT / "source_manifest.json")
assert M["head"] == "5275716774783ba7434176e07e4f6d64d6062fac"
assert {x["sha256"] for x in M["drafts"]} == {
    "8c505c73dd2cd9f411cd2b1a5db2598c34bf90e7ed9644c077af7c83ca02bd8c",
    "8696f01d11c7a778e0d9bb2ee601af0cd52fd7c401a14a5fe3bf57d30c7adf4b",
}
texts = [Path(x["frozen_path"]).read_text() for x in M["drafts"]]
TABLE, ACCEPT = read_dfa(ROOT / "frozen_inputs/accepted/research/crim4_q_child_automaton_check.py")
D = Domain("odd d >= 3", 3)
OBS = {"scope": "parent_and_interface_only", "head": M["head"], "tables": {}, "replies": [], "domain_checks": [], "dfa": {}}


def note(name, value):
    print(name + " " + json.dumps(value, ensure_ascii=False, sort_keys=True))


def table_check(name, parent, draft_table):
    actual = one_step(parent, D)
    stated = {operation_label(row[0]): parse_tuple(row[1]) for row in draft_table}
    assert len(stated) == len(draft_table)
    assert actual == stated, {"actual": actual, "stated": stated}
    equations = collisions(actual, D)
    assert all(e["kind"] == "none" for e in equations), equations
    result = {"parent": display(parent), "row_count": len(actual), "children": {k: display(v) for k,v in actual.items()}, "all_pair_collision_equations": equations}
    OBS["tables"][name] = result
    note("COMPLETE_ONE_STEP_" + name, result)
    return actual


def reply(name, source, move, target, input_name, target_value):
    got = apply_move(source, move, D)
    assert got == target, (name, got, target)
    record = {"name": name, "source": display(source), "move": move, "target": display(target), "accepted_input": input_name, "target_value": target_value}
    OBS["replies"].append(record)
    note("LITERAL_REPLY", record)


def dfa(name, word, expected):
    result = dfa_certificate(TABLE, ACCEPT, word, D)
    assert result["final_states"] == [expected], (name, result)
    if result["kind"] == "affine":
        assert result["orbit"] == [result["seed_state"]]
        assert result["cycle_return"] == result["seed_state"]
    OBS["dfa"][name] = result
    note("FINITE_DFA_" + name, result)
    return result


parent = position(1,1,1,1,1,1,P,1,1)
parent_rows = markdown_table(texts[0], "| Parent move | Complete child |")
parent_options = table_check("P", parent, parent_rows)
assert len(parent_options) == 18
parent_claims = {}
for row in markdown_table(texts[0], "| Children | Final DFA state |"):
    keys = ["Drop"] if row[0] == "Final deletion" else re.findall(r"D\d+|M\d+", row[0])
    for key in keys:
        assert key not in parent_claims
        parent_claims[key] = int(row[1])
assert set(parent_claims) == set(parent_options)
for key, child in parent_options.items():
    dfa("P." + key, child, parent_claims[key])

reply("P.D2", parent_options["D2"], "D1", position(1,1,1,1,P,1,1), "Four-left-base-d3 equation (1), odd t>=3", 2)
reply("P.M56", parent_options["M56"], "M56", position(1,1,1,1,P+2,1,1), "Four-left-base-d3 equation (1), odd t>=3", 2)
reply("P.M67", parent_options["M67"], "M56", position(1,1,1,1,P+2,1,1), "Four-left-base-d3 equation (1), odd t>=3", 2)
reply("P.M78", parent_options["M78"], "M78", position(1,1,1,1,1,1,P+2), "Odd-boundary equation (1), odd t>=3", 2)
reply("P.M89", parent_options["M89"], "Drop", position(1,1,1,1,1,1,P), "Odd-boundary equation (1), odd t>=3", 2)
for term, low, parity, reason in [(P,3,1,"V2 and Odd6"),(P+2,3,1,"V2 and Odd6 shifted"),(P+1,2,0,"Evenrow Section 3 positive-even rows"),(affine(2),1,0,"Interface E2")]:
    result = {"reason": reason, **D.prove_target(term,low,parity)}
    OBS["domain_checks"].append(result); note("DOMAIN", result)
assert is_oae_fixed(position(1,1,1,1,1,1))
assert D.prove_target(P,3,1) and 1 >= 1 and 1 % 2 == 1
assert parent_options["D9"] == position(1,1,1,1,1,1,P,1,0)
assert parent_options["Drop"] == position(1,1,1,1,1,1,P,1)
assert parent_options["D1"] == position(1,1,1,1,1,P,1,1)
assert 6+1 == 7 and 5+2 == 7
parent_zero = {"D1", "Drop"}
parent_one = {"D9"}
parent_two_replies = {"D2", "M56", "M67", "M78", "M89"}
parent_closed = parent_zero | parent_one | parent_two_replies
parent_open = set(parent_options) - parent_closed
assert len(parent_closed) == 8
assert parent_open == {"D3","D4","D5","D6","D7","D8","M12","M23","M34","M45"}
OBS["parent_logic"] = {"known_zero_options": sorted(parent_zero), "known_one_options": sorted(parent_one), "already_excluded_two": sorted(parent_closed), "unresolved_no_two": sorted(parent_open), "equivalence": "G(P)=2 iff all ten unresolved child values differ from 2", "lower_bound": 2}
note("P_MEX_CONDITIONAL", OBS["parent_logic"])

L = position(1,1,1,2,1,P,1)
L_rows = markdown_table(texts[1], "| Operation | Child | Fixed DFA final state |")
L_options = table_check("L", L, L_rows)
assert len(L_options) == 14
L_claims = {operation_label(row[0]): int(row[2]) for row in L_rows}
seed_claims = {operation_label(row[0]): row[1:] for row in markdown_table(texts[1], "| Operation | Prefix state s |")}
for key, child in L_options.items():
    result = dfa("L." + key, child, L_claims[key])
    s,b,t,suffix,final = seed_claims[key]
    assert [result["prefix_state"],result["offset"],result["seed_state"],result["suffix"],result["final_states"][0]] == [int(s),int(b),int(t),suffix,int(final)]
L_P = {key for key in L_options if L_claims[key] in ACCEPT}
assert L_P == {"D3","D6","M23","M34","M45","M56"}

U = position(1,1,1,2,1,P,1,1)
assert parent_options["M45"] == U
reply("U terminal deletion is candidate L only", U, "Drop", L, "Conditional: L=2 is not established", "conditional 2")
reply("V already closed", parent_options["M56"], "M56", position(1,1,1,1,P+2,1,1), "Four-left-base-d3 equation (1)", 2)
reply("L.M67 zero witness", L_options["M67"], "D1", position(1,1,2,1,P+1), "Evenrow Section 3 P row", 0)
dfa("L.M67.zero_target", position(1,1,2,1,P+1), 2)
reply("L.M67 one witness", L_options["M67"], "M34", position(1,1,3,1,P+1), "Evenrow Section 3 equation (3), even c>=0", 1)
reply("L.M67 two witness", L_options["M67"], "Drop", position(1,1,1,2,1), "Interface E_c equation (1), c=2", 2)
reply("L.Drop exclusion", L_options["Drop"], "Drop", position(1,1,1,2,1), "Interface E_c equation (1), c=2", 2)
L_closed = L_P | {"M67","Drop"}
L_open = set(L_options) - L_closed
L_possible_one = L_open | {"Drop"}
assert len(L_closed) == 8 and len(L_open) == 6 and len(L_possible_one) == 7
assert L_open == {"D1","D2","D4","D5","D7","M12"}
OBS["L_logic"] = {"known_zero_options": sorted(L_P), "at_least_three": ["M67"], "known_avoids_two": sorted(L_closed), "unresolved_no_two": sorted(L_open), "possible_one_witnesses": sorted(L_possible_one), "equivalence": "G(L)=2 iff all six unresolved rows avoid 2 and at least one of those six or Drop has value 1"}
note("L_MEX_CONDITIONAL", OBS["L_logic"])

H = position(1,1,1,2,1,P,2)
W = position(1,2,1,P,2)
W_plus = position(3,2,1,P,2)
reply("U terminal merge reaches H", U, "M78", H, "No assigned value", "unresolved")
assert position(1,1) + W == H
assert W_plus == (W[0] + 2,) + W[1:]
plus_cert = dfa("W_plus_two", W_plus, 2)
assert plus_cert["prefix_state"] == 5 and plus_cert["seed_state"] == 8 and plus_cert["suffix"] == "NEEN"
assert "This refutes only that attempted certificate, not G(H_d)=2 itself." in texts[1]
OBS["failed_route"] = {"W": display(W), "accepted_W_value": 2, "W_plus": display(W_plus), "W_plus_value": 0, "S2_equal_target_hypothesis_holds": False, "H_value": "unassigned"}
note("FAILED_CERTIFICATE_SCOPE", OBS["failed_route"])

dependencies = {
 "P.one_witness": {"Old.Theorem3"},
 "P.zero_witness": {"Old.odd_spike"},
 "P.D2_M56_M67_exclusions": {"V2"},
 "P.M78_M89_exclusions": {"Odd6"},
 "P.conditional_reduction": {"P.one_witness","P.zero_witness","P.D2_M56_M67_exclusions","P.M78_M89_exclusions","DFA"},
 "L.M67_ge3": {"DFA","Evenrow.S","Interface.E2"},
 "L.Drop_exclusion": {"Interface.E2"},
 "L.conditional_reduction": {"DFA","L.M67_ge3","L.Drop_exclusion"},
 "U.conditional_L_reply": {"L.conditional_reduction"},
 "H.failed_lift": {"TerminalTwo.W","S2.prefix_reply","DFA"},
}
OBS["dependency_order"] = acyclic(dependencies)
note("ACYCLIC_DEPENDENCIES", OBS["dependency_order"])
OBS["verdict"] = "PASS: both frozen documents are sound reductions only; no new exact value assigned to P, L, H, U, or X_d(5,1)."
OBS["prohibited_work"] = "No SG evaluation, recursive game expansion, parameter sweep, author checker/results, old execution, or CI run."
(ROOT / "parent_interface_observations.json").write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+"\n")
note("VERDICT", OBS["verdict"])
