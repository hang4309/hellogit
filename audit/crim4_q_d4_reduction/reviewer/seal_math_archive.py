"""Capture one metadata validation and bind all completed mathematical-review artifacts.

This is a recording/sealing wrapper, like capture.py. It never runs a
mathematical checker. Its one child is recorded with the actual source,
stdout, stderr, and process exit code before the final manifest is built.
The manifest excludes itself, its digest file, and disposable bytecode.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
name="math-archive-seal-check"
run=ROOT/"runs"/name
run.mkdir(parents=True,exist_ok=False)
source=ROOT/"validate_math_seals.py"
command=[sys.executable,str(source)]
(run/"command.json").write_text(json.dumps(command,indent=2)+"\n")
(run/"source.py").write_bytes(source.read_bytes())
(run/"source.sha256").write_text(hashlib.sha256(source.read_bytes()).hexdigest()+"\n")
result=subprocess.run(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
(run/"stdout.txt").write_bytes(result.stdout)
(run/"stderr.txt").write_bytes(result.stderr)
(run/"status.json").write_text(json.dumps({"exit_code":result.returncode},indent=2)+"\n")
if result.returncode:
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    raise SystemExit(result.returncode)

captured=[]
for status in sorted((ROOT/"runs").glob("*/status.json")):
    directory=status.parent
    record={"run":directory.name,"command":json.loads((directory/"command.json").read_text()),"exit_code":json.loads(status.read_text())["exit_code"],"stdout_sha256":hashlib.sha256((directory/"stdout.txt").read_bytes()).hexdigest(),"stderr_sha256":hashlib.sha256((directory/"stderr.txt").read_bytes()).hexdigest(),"stderr_bytes":(directory/"stderr.txt").stat().st_size}
    if (directory/"source.py").exists():
        digest=hashlib.sha256((directory/"source.py").read_bytes()).hexdigest()
        assert digest==(directory/"source.sha256").read_text().strip()
        record["executed_source_sha256"]=digest
    captured.append(record)
nested=[]
for directory in ("accepted","accepted_gap","accepted_main"):
    for status in sorted((ROOT/directory).glob("*.status.json")):
        base=status.name.removesuffix(".status.json")
        command=ROOT/directory/(base+".command.json")
        stderr=ROOT/directory/(base+".stderr.txt")
        nested.append({"accepted_snapshot":directory+"/"+base,"command":json.loads(command.read_text()),"exit_code":json.loads(status.read_text())["exit_code"],"stdout_sha256":hashlib.sha256((ROOT/directory/base).read_bytes()).hexdigest(),"stderr_sha256":hashlib.sha256(stderr.read_bytes()).hexdigest(),"stderr_bytes":stderr.stat().st_size})
initial=json.loads((ROOT/"initial_read_records.json").read_text())
mathematical_runs=[r for r in captured if "symbolic-review" in r["run"]]
assert len(mathematical_runs)==4
execution_inventory={
    "counting_rule":"A captured payload invocation counts once; its nested git reads are additionally counted as their own recorded subprocesses. Recording/sealing wrappers, apply_patch file writes, and skill-provider reads are not separate payloads. No author execution history is included.",
    "captured_payload_invocations":len(captured),
    "nested_accepted_git_reads":len(nested),
    "initial_hash_and_read_commands":len(initial),
    "total_recorded_command_invocations":len(captured)+len(nested)+len(initial),
    "failed_recorded_commands":sum(r["exit_code"]!=0 for r in captured+nested+initial),
    "mathematical_checker_invocations":len(mathematical_runs),
    "failed_mathematical_checker_invocations":sum(r["exit_code"]!=0 for r in mathematical_runs),
    "captured_payload_records":captured,
    "nested_git_records":nested,
    "initial_records":initial,
}
(ROOT/"MATH_EXECUTION_INVENTORY.json").write_text(json.dumps(execution_inventory,indent=2)+"\n")
report_hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ("REPORT_TERMINAL.md","REPORT_GAP.md","REPORT_MAIN.md","REPORT_ODD_GAP.md")}
index={
    "accepted_commit":"b7084d4cd0c3bdc12126109f3278a7b51a7d896c",
    "mathematical_review_complete":True,
    "current_author_nonmath_evidence_opened":False,
    "publication_draft_opened":False,
    "all_four_verdicts":"APPROVE within stated mathematical scope; no P0 or P1 finding; P2 limitations documented in reports",
    "report_sha256":report_hashes,
    "named_parameterized_tables":14,
    "raw_operations":155,
    "successor_rows":130,
    "affine_row_pairs":613,
    "separate_fixed_S0":{"raw_operations":7,"distinct_children":4,"excluded_from_parameterized_totals":True},
    "latest_Bgap_remaining":"U1 and U2 no-one conditions only; no Bgap exact value or original D4 closure",
    "execution_inventory":"MATH_EXECUTION_INVENTORY.json",
    "excluded":"__pycache__ directories and .pyc/.pyo bytecode; manifest itself and its digest file",
}
(ROOT/"MATH_ARCHIVE_INDEX.json").write_text(json.dumps(index,indent=2)+"\n")
manifest=ROOT/"MATH_ARCHIVE_SHA256SUMS.txt"
seal=ROOT/"MATH_ARCHIVE_SHA256SUMS.sha256.txt"
assert not manifest.exists() and not seal.exists()
paths=[]
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or "__pycache__" in path.parts or path.suffix in (".pyc",".pyo"):
        continue
    if path in (manifest,seal):
        continue
    paths.append(path)
manifest.write_text("".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT)}\n" for path in paths))
digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
seal.write_text(digest+"  "+manifest.name+"\n")
print(json.dumps({"manifest":manifest.name,"manifest_sha256":digest,"bound_file_count":len(paths),"package_files_including_manifest_and_digest":len(paths)+2,"report_sha256":report_hashes,"captured_payload_invocations":len(captured),"nested_accepted_git_reads":len(nested),"initial_read_commands":len(initial),"total_recorded_command_invocations":execution_inventory["total_recorded_command_invocations"],"failed_recorded_commands":execution_inventory["failed_recorded_commands"],"mathematical_checker_invocations":4,"failed_mathematical_checker_invocations":execution_inventory["failed_mathematical_checker_invocations"],"bytecode_excluded":True},indent=2))
