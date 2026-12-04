#!/usr/bin/env python3
"""Compile eight source snapshots into an empty project-object directory.

Only the nine revision-checked external dependency caches and actual Lean core
library survive in LEAN_PATH. No earlier project .olean enters this run.
The preimplementation contract is immutable; each run uses a new output path.
"""
from pathlib import Path
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
SPEC_SHA256="7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0"
MODULES=["Narayanan50CoupledRestoration","Narayanan51ShiftedRoot","Narayanan52MixedProfiles","Narayanan53CoreC4","Narayanan54SharedCoreC4","Narayanan55TwoShort","IndependentDefinitions","FrozenContract"]
IMPLEMENTATION="Narayanan55TwoShort.lean"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write_json(p,data): p.open("x").write(json.dumps(data,indent=2)+"\n")

def code_only(source):
    result=list(source)
    i=depth=0
    string=line_comment=False
    while i<len(source):
        pair=source[i:i+2]
        c=source[i]
        if line_comment:
            if c=="\n": line_comment=False
            else: result[i]=" "
            i+=1
        elif depth:
            if pair=="/-": result[i:i+2]=[" "," "]; depth+=1; i+=2
            elif pair=="-/": result[i:i+2]=[" "," "]; depth-=1; i+=2
            else:
                if c!="\n": result[i]=" "
                i+=1
        elif string:
            if c=="\\" and i+1<len(source): result[i:i+2]=[" "," "]; i+=2
            else:
                if c!="\n": result[i]=" "
                if c=='"': string=False
                i+=1
        elif pair=="--": result[i:i+2]=[" "," "]; line_comment=True; i+=2
        elif pair=="/-": result[i:i+2]=[" "," "]; depth=1; i+=2
        elif c=='"': result[i]=" "; string=True; i+=1
        else: i+=1
    return "".join(result)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--lean",type=Path,required=True)
    ap.add_argument("--dependency-root",type=Path,required=True)
    ap.add_argument("--expected-implementation-sha256",required=True)
    args=ap.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    sources=out/"sources"; sources.mkdir()
    objects=out/"objects"; objects.mkdir()
    env=os.environ.copy()
    inherited={k:env.pop(k,None) for k in ["LEAN_PATH","LEAN_SRC_PATH"]}
    report={"started_utc":utc(),"passed":False,"project_objects_initially_empty":not any(objects.iterdir()),"discarded_inherited_paths":inherited,"expected_source_compile_count":8,"expected_modules":MODULES,"commands":[],"scope":"Twelve new and seven inherited definition bodies, nineteen rfl checks, nine complete theorem types, 75 standard-axiom closures; no graph theorem or arbitrary-graph conjecture."}
    def run(label,argv,cwd=ROOT):
        started=utc()
        proc=subprocess.run(argv,cwd=cwd,env=env,capture_output=True)
        stdout=out/(label+".stdout.txt"); stdout.open("xb").write(proc.stdout)
        stderr=out/(label+".stderr.txt"); stderr.open("xb").write(proc.stderr)
        rec={"argv":argv,"cwd":str(cwd),"LEAN_PATH":env.get("LEAN_PATH"),"LEAN_SRC_PATH":env.get("LEAN_SRC_PATH"),"started_utc":started,"completed_utc":utc(),"returncode":proc.returncode,"stdout_sha256":sha(stdout),"stderr_sha256":sha(stderr)}
        command=out/(label+".command.json"); write_json(command,rec)
        report["commands"].append(rec)
        print(json.dumps({"stage":label,"returncode":proc.returncode}),flush=True)
        if proc.returncode:
            print(proc.stdout.decode(errors="replace"),flush=True)
            print(proc.stderr.decode(errors="replace"),file=sys.stderr,flush=True)
        return proc,stdout,command
    try:
        head,headout,_=run("git_head_before",["git","rev-parse","HEAD"])
        if head.returncode: raise ValueError("Cannot record actual repository HEAD")
        report["git_head_before"]=headout.read_text().strip()
        status,statusout,_=run("git_status_before",["git","status","--porcelain=v1","--untracked-files=normal"])
        report["git_worktree_status_before"]=statusout.read_text()
        report["commit_attribution_limit"]="Verification compiles the saved working-tree bytes. A source is attributable to HEAD only where its separately recorded HEAD blob hash matches its snapshot hash."
        freeze=json.loads((HERE/"freeze_receipt.json").read_text())
        report["freeze_receipt_sha256"]=sha(HERE/"freeze_receipt.json")
        if freeze["public_spec_sha256"]!=SPEC_SHA256 or freeze["production_module_exists_at_freeze"] or freeze["implementation_source_seen"]:
            raise ValueError("Invalid preimplementation freeze receipt")
        if (freeze["public_definition_count"],freeze["inherited_definition_count"],freeze["rfl_check_count"],freeze["complete_typed_wrapper_count"],freeze["expected_axiom_closures"])!=(12,7,19,9,75):
            raise ValueError("Unexpected contract inventory")
        integrity={}
        for relative,expected in freeze["frozen_files"].items():
            path=HERE/relative
            integrity[str(path.relative_to(ROOT))]={"expected":expected,"actual":sha(path)}
        for relative,expected in freeze["baseline_sha256"].items():
            integrity[relative]={"expected":expected,"actual":sha(ROOT/relative)}
        integrity["audit/narayanan01/round55/PUBLIC_SPEC.md"]={"expected":SPEC_SHA256,"actual":sha(HERE.parent/"PUBLIC_SPEC.md")}
        write_json(out/"frozen_input_hashes.json",integrity)
        report["frozen_input_hashes"]=integrity
        if any(v["actual"]!=v["expected"] for v in integrity.values()): raise ValueError("Frozen source or dependency manifest changed")
        for relative in freeze["frozen_files"]:
            path=HERE/relative
            if path.is_file() and path.suffix not in [".olean",".ilean"]:
                target=sources/"frozen_contract"/relative
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(path.read_bytes())
        lean=args.lean.resolve()
        version,stdout,_=run("00_lean_version",[str(lean),"--version"])
        report["lean_binary"]=str(lean); report["lean_binary_sha256"]=sha(lean); report["lean_version"]=stdout.read_text().strip()
        if version.returncode or not re.search(r"\bversion 4\.36\.0\b",report["lean_version"]): raise ValueError("Lean version mismatch")
        prefix,prefixout,_=run("00b_lean_prefix",[str(lean),"--print-prefix"])
        if prefix.returncode: raise ValueError("Cannot find actual Lean core")
        core=Path(prefixout.read_text().strip())/"lib/lean"
        packages=json.loads((ROOT/"lake-manifest.json").read_text())["packages"]
        if len(packages)!=9: raise ValueError("Expected exactly nine pinned packages")
        dependency_inventory=[]; retained=[]
        for p in packages:
            path=args.dependency_root.resolve()/p["name"]
            proc,revout,_=run("dep_"+p["name"],["git","-C",str(path),"rev-parse","HEAD"])
            revision=revout.read_text().strip(); build=path/".lake/build/lib/lean"
            unexpected=sorted({str(f) for f in build.glob("Narayanan*.olean")} | {str(build/(m+".olean")) for m in MODULES[-2:] if (build/(m+".olean")).exists()})
            item={"name":p["name"],"expected_revision":p["rev"],"actual_revision":revision,"matches":proc.returncode==0 and revision==p["rev"],"build":str(build),"build_exists":build.is_dir(),"unexpected_project_objects":unexpected}
            dependency_inventory.append(item)
            if not item["matches"] or unexpected: raise ValueError("Dependency mismatch/contamination: "+p["name"])
            if build.is_dir(): retained.append(str(build))
        core_unexpected=[str(core/(m+".olean")) for m in MODULES if (core/(m+".olean")).exists()]
        if core_unexpected: raise ValueError("Project objects inside core library")
        retained.append(str(core))
        report["dependency_inventory"]=dependency_inventory
        report["all_nine_dependency_manifest_pins_match"]=all(p["matches"] for p in dependency_inventory)
        report["unexpected_project_objects_in_core"]=core_unexpected
        report["excluded_project_build_paths"]=[str(ROOT/".lake/build/lib/lean"),str(args.dependency_root.resolve().parent/"build/lib/lean")]
        env["LEAN_PATH"]=os.pathsep.join([str(objects),*retained]); report["LEAN_PATH"]=env["LEAN_PATH"]
        implementation=ROOT/IMPLEMENTATION
        if sha(implementation)!=args.expected_implementation_sha256: raise ValueError("Implementation handoff hash mismatch")
        report["expected_implementation_sha256"]=args.expected_implementation_sha256
        code=code_only(implementation.read_text())
        forbidden=sorted(set(re.findall(r"\b(?:sorry|admit|axiom|native_decide|unsafe)\b",code)))
        report["implementation_forbidden_tokens"]=forbidden
        report["implementation_sensitive_constructs"]=[line for line in code.splitlines() if re.search(r"\b(?:elab|macro|run_cmd|initialize|implemented_by|extern)\b",line)]
        imports=re.findall(r"^import\s+([^\n]+)",code,re.M)
        report["implementation_imports"]=imports
        if forbidden or report["implementation_sensitive_constructs"]: raise ValueError("Production source contains a prohibited/sensitive construct requiring independent review")
        if any(not (name=="Narayanan54SharedCoreC4" or name.startswith("Mathlib.")) for line in imports for name in line.split()): raise ValueError("Unexpected production import")
        original_paths={m:(HERE if m in MODULES[-2:] else ROOT)/(m+".lean") for m in MODULES}
        original_hashes={m:sha(p) for m,p in original_paths.items()}; report["source_sha256_before"]=original_hashes
        for m,p in original_paths.items(): (sources/(m+".lean")).open("xb").write(p.read_bytes())
        if any(sha(sources/(m+".lean"))!=original_hashes[m] for m in MODULES): raise ValueError("Snapshot changed during capture")
        report["source_head_attribution"]={}
        for m,p in original_paths.items():
            proc,blobout,_=run("head_blob_"+m,["git","show","HEAD:"+str(p.relative_to(ROOT))])
            head_hash=sha(blobout) if proc.returncode==0 else None
            report["source_head_attribution"][m]={"path":str(p.relative_to(ROOT)),"head_blob_present":proc.returncode==0,"head_blob_sha256":head_hash,"working_tree_sha256":original_hashes[m],"matches_HEAD":head_hash==original_hashes[m]}
        for name in ["lean-toolchain","lake-manifest.json","lakefile.lean"]: (sources/name).write_bytes((ROOT/name).read_bytes())
        report["lakefile_sha256_at_execution"]=sha(ROOT/"lakefile.lean")
        report["snapshot_sha256"]={str(p.relative_to(sources)):sha(p) for p in sources.rglob("*") if p.is_file()}
        for i,m in enumerate(MODULES,1):
            proc,stdout,command=run(f"{i:02d}_{m}",[str(lean),"-o",str(objects/(m+".olean")),str(sources/(m+".lean"))],sources)
            if proc.returncode: raise ValueError("Compilation failed: "+m)
            if m=="FrozenContract":
                audit,_,_=run("09_axiom_audit",[sys.executable,str(HERE/"check_axioms.py"),"--stdout",str(stdout),"--command",str(command),"--output",str(out/"axiom_audit.json")])
                if audit.returncode: raise ValueError("Axiom/type/body audit failed")
        report["source_sha256_after"]={m:sha(p) for m,p in original_paths.items()}
        report["source_inputs_unchanged_during_run"]=report["source_sha256_after"]==original_hashes
        if not report["source_inputs_unchanged_during_run"]: raise ValueError("Source changed during verification")
        report["frozen_inputs_unchanged_after"]=all(sha(ROOT/p)==v["expected"] for p,v in integrity.items())
        if not report["frozen_inputs_unchanged_after"]: raise ValueError("Frozen input changed during verification")
        after,afterout,_=run("git_head_after",["git","rev-parse","HEAD"])
        report["git_head_after"]=afterout.read_text().strip()
        report["git_head_stable_during_run"]=after.returncode==0 and report["git_head_after"]==report["git_head_before"]
        report["fresh_object_sha256"]={p.name:sha(p) for p in objects.glob("*.olean")}
        report["actual_source_compile_count"]=len([r for r in report["commands"] if r["argv"][0]==str(lean) and "-o" in r["argv"]])
        report["exact_eight_objects_present"]=set(report["fresh_object_sha256"])=={m+".olean" for m in MODULES}
        report["passed"]=report["exact_eight_objects_present"] and report["actual_source_compile_count"]==8
    except Exception as exc:
        report["exception"]=repr(exc)
        print(str(exc),file=sys.stderr,flush=True)
    finally:
        report["completed_utc"]=utc()
        write_json(out/"receipt.json",report)
    print(json.dumps({"passed":report["passed"],"output":str(out)},indent=2))
    return 0 if report["passed"] else 1

if __name__=="__main__": raise SystemExit(main())
