#!/usr/bin/env python3
"""Transcribe the approved public signature bytes, never a production theorem."""
from pathlib import Path
import hashlib
import json
import re

HERE=Path(__file__).resolve().parent
SPEC_DIGEST="7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0"
PUBLIC="Narayanan55TwoShort"
INDEPENDENT="Narayanan55IndependentSpec"
INHERITED="Narayanan55InheritedSpec"
AUDIT="Narayanan55IndependentAudit"
NEW_DEFS=["Phi","oneCoreOriginalK","oneCoreW","twoCoreOriginalK","longOriginalK","longK","longAlpha","longRawMass","shortMassBound","completeBound","completeCeiling","qualified"]
REUSED={"withdrawalFraction":"Narayanan50CoupledRestoration","normalizedLoad":"Narayanan51ShiftedRoot","addedLoad":"Narayanan51ShiftedRoot","rawMass":"Narayanan52MixedProfiles","missingSlack":"Narayanan52MixedProfiles","gateSlack":"Narayanan52MixedProfiles","normalSlack":"Narayanan52MixedProfiles"}
THEOREMS=["parameter_certificate","one_core_gate_and_normalization","two_core_original_exclusion","shared_pool_loss","two_circle_counted_missing_repair","actual_long_gate_lower","one_core_short_baseline","complete_long_column","double_channel_positive"]

def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def save(name,text): (HERE/name).open("x").write(text)

def separate_signature(block):
    match=re.match(r"theorem\s+(\w+)(.*)",block,re.S)
    name,rest=match.groups()
    level=0
    for i,c in enumerate(rest):
        if c in "([{": level+=1
        elif c in ")]}": level-=1
        elif c==":" and level==0:
            return name,rest[:i].strip(),rest[i+1:].strip()
    raise ValueError("No top-level type colon: "+name)

def main():
    spec=(HERE/"public_spec_approved.md").read_text()
    assert digest(spec)==SPEC_DIGEST
    blocks=re.findall(r"```lean\n(.*?)\n```",spec,re.S)
    definitions={m.group(1):m.group(0).strip() for m in re.finditer(r"noncomputable def (\w+)\b.*?(?=\nnoncomputable def|\Z)",blocks[0],re.S)}
    assert list(definitions)==NEW_DEFS
    independent=(HERE/"IndependentDefinitions.lean").read_text()
    independent_new=independent.split("namespace "+INDEPENDENT+"\n",1)[1].split("end "+INDEPENDENT,1)[0]
    independent_defs={m.group(1):m.group(0).strip() for m in re.finditer(r"noncomputable def (\w+)\b.*?(?=\nnoncomputable def|\Z)",independent_new,re.S)}
    definition_comparison={name:{"public_sha256":digest(definitions[name]),"independent_sha256":digest(independent_defs[name]),"exact_text_equal":definitions[name]==independent_defs[name]} for name in NEW_DEFS}
    assert all(v["exact_text_equal"] for v in definition_comparison.values())
    typed=[separate_signature(b.strip()) for b in blocks if b.strip().startswith("theorem ")]
    assert [n for n,_,_ in typed]==THEOREMS
    contract=["import Narayanan55TwoShort\nimport IndependentDefinitions\n\n/-! Immutable full-type contracts prepared before the production source exists.\nEvery wrapper is the original constant at its entire independently fixed Pi type;\nthere is no theorem application, adapter, weakened conjunct, or proof search. -/\n\nnamespace "+AUDIT+"\nopen scoped BigOperators\nopen "+INDEPENDENT+"\n"]
    syntax=["import IndependentDefinitions\nnamespace Narayanan55ExpectedTypes\nopen scoped BigOperators\nopen "+INDEPENDENT+"\n"]
    rfls=[]
    wrappers=[]
    source_records={}
    for name in NEW_DEFS:
        text=f"theorem {name}_rfl : @{PUBLIC}.{name} = @{INDEPENDENT}.{name} := rfl"
        contract.append(text+"\n")
        rfls.append(AUDIT+"."+name+"_rfl")
        source_records[rfls[-1]]={"kind":"rfl whole-definition equality","complete_declaration":text,"sha256":digest(text)}
    for name,ns in REUSED.items():
        text=f"theorem {name}_rfl : @{ns}.{name} = @{INHERITED}.{name} := rfl"
        contract.append(text+"\n")
        rfls.append(AUDIT+"."+name+"_rfl")
        source_records[rfls[-1]]={"kind":"rfl inherited whole-definition equality","complete_declaration":text,"sha256":digest(text)}
    for name,binders,conclusion in typed:
        full_type="∀ "+binders+",\n    "+conclusion
        wrapper=f"theorem {name}_contract :\n    {full_type} :=\n  @{PUBLIC}.{name}"
        contract.append(wrapper+"\n")
        syntax.append(f"noncomputable def {name}_expected_type : Prop :=\n    {full_type}\n")
        wrappers.append(AUDIT+"."+name+"_contract")
        source_records[wrappers[-1]]={"kind":"entire Pi-type wrapper","public_signature":"theorem "+name+"\n    "+binders+" :\n    "+conclusion,"full_type":full_type,"full_type_sha256":digest(full_type),"complete_declaration":wrapper,"sha256":digest(wrapper)}
    contract.append("end "+AUDIT+"\n")
    syntax.append("end Narayanan55ExpectedTypes\n")
    public_defs=[PUBLIC+"."+n for n in NEW_DEFS]
    inherited_defs=[ns+"."+n for n,ns in REUSED.items()]
    theorem_names=[PUBLIC+"."+n for n in THEOREMS]
    independent_defs=[INDEPENDENT+"."+n for n in NEW_DEFS]+[INHERITED+"."+n for n in REUSED]
    ordered=public_defs+inherited_defs+theorem_names+independent_defs+rfls+wrappers
    bodies=public_defs+inherited_defs+independent_defs
    assert len(ordered)==75 and len(bodies)==38 and len(rfls)==19 and len(wrappers)==9
    contract.append("set_option pp.universes true\nset_option pp.fullNames true\n")
    for name in ordered: contract.append("#check "+name)
    contract.append("")
    for name in bodies: contract.append("#print "+name)
    contract.append("")
    for name in ordered: contract.append("#print axioms "+name)
    save("FrozenContract.lean","\n".join(contract)+"\n")
    save("ExpectedTypesSyntax.lean","\n".join(syntax)+"\n")
    manifest={"public_spec_sha256":SPEC_DIGEST,"public_definitions":public_defs,"inherited_definitions":inherited_defs,"public_theorems":theorem_names,"independent_definitions":independent_defs,"rfl_equalities":rfls,"full_typed_wrappers":wrappers,"all_declarations":ordered,"expected_type_prints":ordered,"expected_definition_body_prints":bodies,"expected_axiom_closure_count":len(ordered),"allowed_axioms":["propext","Classical.choice","Quot.sound"],"type_and_body_contracts":source_records,"public_definition_text":definitions}
    save("expected_declarations.json",json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    save("contract_transcription_check.json",json.dumps({"public_definition_count":12,"inherited_definition_count":7,"complete_typed_wrapper_count":9,"whole_definition_rfl_count":19,"definition_comparison":definition_comparison,"wrapper_method":"Unapplied original constants checked at complete Pi types; no corollary extraction or weakening.","source":"Approved public specification only; production R55 module absent."},ensure_ascii=False,indent=2)+"\n")

if __name__=="__main__": main()
