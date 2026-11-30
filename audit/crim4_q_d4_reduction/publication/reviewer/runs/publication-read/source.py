"""Read-only publication metadata and exact four-file diff; no mathematical execution."""
from pathlib import Path
import hashlib
import json
import subprocess
ROOT=Path(__file__).resolve().parent
REPO=Path("/workspace/scratch/ed9e1de5dec9/open-math-research")
CORE=REPO/"audit/crim4_q_d4_reduction/publication_core_manifest.json"
raw=CORE.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b"
(ROOT/"publication_core_manifest.json").write_bytes(raw)
data=json.loads(raw)
print("CORE_KEYS",list(data))
print("CORE_METADATA",json.dumps({k:v for k,v in data.items() if k not in ("files","new_paths")},ensure_ascii=False,indent=2))
print("CORE_FILE_COUNT",len(data["files"]))
gitdir=ROOT/"git_reads"
gitdir.mkdir(exist_ok=False)
commands={
 "head":["git","-C",str(REPO),"rev-parse","HEAD"],
 "tracked_diff":["git","-C",str(REPO),"diff","--name-status",data["fixed_input"]],
 "untracked":["git","-C",str(REPO),"ls-files","--others","--exclude-standard","-z"],
 "diff_four":["git","-C",str(REPO),"diff",data["fixed_input"],"--",*data["modified_existing"]],
}
for i,path in enumerate(data["modified_existing"]):
    commands[f"old_{i}"]=["git","-C",str(REPO),"show",data["fixed_input"]+":"+path]
for name,command in commands.items():
    result=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    (gitdir/(name+".command.json")).write_text(json.dumps(command)+"\n")
    (gitdir/(name+".stdout")).write_bytes(result.stdout)
    (gitdir/(name+".stderr")).write_bytes(result.stderr)
    (gitdir/(name+".status.json")).write_text(json.dumps({"exit_code":result.returncode})+"\n")
    assert result.returncode==0,(name,result.stderr)
    if name in ("head","tracked_diff","diff_four"):
        print(name.upper(),result.stdout.decode())
    if name.startswith("old_"):
        p=data["modified_existing"][int(name.split("_")[1])]
        print("OLD_HEADINGS",p,[line for line in result.stdout.decode().splitlines() if line.startswith("#")])
print("NEW_FILE_PREFIXES")
for binding in data["proof_body_bindings"]:
    b=(REPO/binding["path"]).read_bytes()
    print(binding["path"])
    print(b.split(binding["body_marker"].encode(),1)[0].decode())
for path in ("audit/CRIM4_Q_D4_REDUCTION_REVIEW.md","audit/crim4_q_d4_reduction/accepted_reports.json","audit/crim4_q_d4_reduction/publication_body_binding.json"):
    print("CURRENT_PUBLICATION_DOCUMENT",path)
    print((REPO/path).read_text())
