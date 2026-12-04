#!/usr/bin/env python3
"""Require all 75 complete R55 contract declarations and standard axiom closures."""
from pathlib import Path
import argparse
import hashlib
import json
import re

HERE=Path(__file__).resolve().parent
SPEC_SHA256="7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0"
ALLOWED={"propext","Classical.choice","Quot.sound"}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inspect(stdout,command):
    output=stdout.read_text()
    receipt=json.loads(command.read_text())
    manifest=json.loads((HERE/"expected_declarations.json").read_text())
    names=manifest["all_declarations"]
    expected=set(names)
    body_names=manifest["expected_definition_body_prints"]
    entries=[(n,[a.strip() for a in s.split(",") if a.strip()]) for n,s in re.findall(r"^'([^']+)' depends on axioms: \[(.*?)\]",output,re.M|re.S)]
    entries += [(n,[]) for n in re.findall(r"^'([^']+)' does not depend on any axioms",output,re.M)]
    closures=dict(entries)
    duplicates=sorted({n for n,_ in entries if sum(m==n for m,_ in entries)>1})
    unexpected_axioms={n:sorted({re.sub(r"\.\{[^}]*\}$","",a) for a in values}-ALLOWED) for n,values in entries}
    unexpected_axioms={n:v for n,v in unexpected_axioms.items() if v}
    type_counts={n:len(re.findall(r"^"+re.escape(n)+r"(?:\.\{|\s|:)",output,re.M)) for n in names}
    body_counts={n:len(re.findall(r"^(?:noncomputable\s+)?def\s+"+re.escape(n)+r"(?:\.\{|\s|:)",output,re.M)) for n in body_names}
    source_records=manifest["type_and_body_contracts"]
    exact_text_hashes=all(hashlib.sha256(r["complete_declaration"].encode()).hexdigest()==r["sha256"] for r in source_records.values())
    full_type_hashes=all(hashlib.sha256(r["full_type"].encode()).hexdigest()==r["full_type_sha256"] for r in source_records.values() if "full_type" in r)
    consistent=(manifest["public_spec_sha256"]==SPEC_SHA256 and len(names)==len(expected)==75 and len(manifest["public_definitions"])==12 and len(manifest["inherited_definitions"])==7 and len(manifest["public_theorems"])==9 and len(manifest["independent_definitions"])==19 and len(manifest["rfl_equalities"])==19 and len(manifest["full_typed_wrappers"])==9 and len(body_names)==38 and set(manifest["allowed_axioms"])==ALLOWED and set(source_records)==set(manifest["rfl_equalities"]+manifest["full_typed_wrappers"]) and exact_text_hashes and full_type_hashes)
    result={"compiler_returncode":receipt["returncode"],"stdout_sha256":sha(stdout),"stdout_matches_command_receipt":sha(stdout)==receipt["stdout_sha256"],"command_sha256":sha(command),"manifest_sha256":sha(HERE/"expected_declarations.json"),"manifest_consistent":consistent,"full_type_hashes_valid":full_type_hashes,"expected_closure_count":75,"actual_closure_count":len(closures),"missing_closures":sorted(expected-set(closures)),"unexpected_closures":sorted(set(closures)-expected),"duplicate_closures":duplicates,"unexpected_axioms":unexpected_axioms,"missing_type_prints":[n for n,v in type_counts.items() if v!=1],"missing_definition_body_prints":[n for n,v in body_counts.items() if v!=1],"type_print_occurrences":type_counts,"definition_body_print_occurrences":body_counts,"closures":closures,"diagnostic_error_lines":[s for s in output.splitlines() if re.search(r"\berror(?:\(|:)",s)]}
    result["passed"]=(receipt["returncode"]==0 and result["stdout_matches_command_receipt"] and consistent and set(closures)==expected and not duplicates and not unexpected_axioms and not result["missing_type_prints"] and not result["missing_definition_body_prints"] and not result["diagnostic_error_lines"])
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--stdout",type=Path,required=True)
    p.add_argument("--command",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    result=inspect(args.stdout,args.command)
    args.output.open("x").write(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ["compiler_returncode","manifest_consistent","expected_closure_count","actual_closure_count","missing_closures","unexpected_closures","duplicate_closures","unexpected_axioms","missing_type_prints","missing_definition_body_prints","passed"]},indent=2))
    return 0 if result["passed"] else 1

if __name__=="__main__": raise SystemExit(main())
