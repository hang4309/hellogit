#!/usr/bin/env python3
"""Compile only inherited R50--R54 sources for later pre-freeze syntax checks."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
MODULES=["Narayanan50CoupledRestoration","Narayanan51ShiftedRoot","Narayanan52MixedProfiles","Narayanan53CoreC4","Narayanan54SharedCoreC4"]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main():
    out=HERE/"baseline_attempt01"
    out.mkdir(exist_ok=False)
    objects=out/"objects"
    sources=out/"sources"
    objects.mkdir()
    sources.mkdir()
    inventory=json.loads((HERE/"receipt.json").read_text())
    env=os.environ.copy()
    inherited={k:env.pop(k,None) for k in ["LEAN_PATH","LEAN_SRC_PATH"]}
    lean=Path(inventory["lean_binary"])
    retained=[d["build"] for d in inventory["dependencies"] if d["build_exists"]]+[str(lean.parent.parent/"lib/lean")]
    env["LEAN_PATH"]=os.pathsep.join([str(objects),*retained])
    report={"started_utc":utc(),"passed":False,"initial_object_files":list(objects.iterdir()),"discarded_paths":inherited,"LEAN_PATH":env["LEAN_PATH"],"commands":[],"sources":{},"purpose":"Inherited sources only; no R55 implementation or R55 theorem verification."}
    try:
        if not inventory["all_nine_revisions_match"]: raise ValueError("dependency revision mismatch")
        for module in MODULES:
            source=ROOT/(module+".lean")
            target=sources/source.name
            target.write_bytes(source.read_bytes())
            report["sources"][module] = {"original":str(source),"sha256":sha(source)}
        for module in MODULES:
            argv=[str(lean),"-o",str(objects/(module+".olean")),str(sources/(module+".lean"))]
            started=utc()
            run=subprocess.run(argv,cwd=sources,env=env,capture_output=True)
            stdout=out/(module+".stdout.txt")
            stderr=out/(module+".stderr.txt")
            stdout.write_bytes(run.stdout)
            stderr.write_bytes(run.stderr)
            command={"argv":argv,"cwd":str(sources),"LEAN_PATH":env["LEAN_PATH"],"started_utc":started,"completed_utc":utc(),"returncode":run.returncode,"stdout_sha256":sha(stdout),"stderr_sha256":sha(stderr)}
            (out/(module+".command.json")).write_text(json.dumps(command,indent=2)+"\n")
            report["commands"].append(command)
            print(json.dumps({"module":module,"returncode":run.returncode}),flush=True)
            if run.returncode:
                print(run.stdout.decode(errors="replace"),flush=True)
                print(run.stderr.decode(errors="replace"),flush=True)
                raise ValueError("Inherited source compilation failed: "+module)
        report["object_sha256"]={p.name:sha(p) for p in objects.glob("*.olean")}
        report["passed"]=len(report["object_sha256"])==5
    except Exception as exc:
        report["exception"]=repr(exc)
        raise
    finally:
        report["completed_utc"]=utc()
        report["production_r55_files_present"]=[str(p) for p in ROOT.glob("Narayanan55*.lean")]
        (out/"receipt.json").write_text(json.dumps(report,indent=2)+"\n")

if __name__=="__main__": main()
