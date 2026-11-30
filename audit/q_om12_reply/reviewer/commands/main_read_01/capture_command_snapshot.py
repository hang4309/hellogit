#!/usr/bin/env python3
"""Capture actual review commands, UTC times, raw outputs, exit and script bytes.

This is an execution recorder, not a mathematical checker. Every invocation
gets a fresh record directory. Python command scripts must be Reviewer-owned
files in this evidence tree; this prevents accidentally running old/author code.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,required=True)
    parser.add_argument("--tag",required=True)
    parser.add_argument("command",nargs=argparse.REMAINDER)
    args=parser.parse_args()
    command=args.command[1:] if args.command and args.command[0]=="--" else args.command
    assert command and all(ch.isalnum() or ch in "_-" for ch in args.tag)
    evidence_root=Path(__file__).resolve().parent
    output=args.output_dir.resolve()/"commands"/args.tag
    output.mkdir(parents=True,exist_ok=False)
    runner_bytes=Path(__file__).read_bytes()
    (output/"capture_command_snapshot.py").write_bytes(runner_bytes)
    snapshots=[]
    for index,arg in enumerate(command):
        candidate=Path(arg)
        if candidate.suffix==".py" and candidate.is_file():
            original=candidate.resolve()
            assert original.is_relative_to(evidence_root), "Only independent Reviewer Python scripts may execute"
            raw=original.read_bytes()
            name=f"executed_script_{index}.py"
            (output/name).write_bytes(raw)
            snapshots.append({"argv_index":index,"original_path":str(original),"snapshot":name,"sha256":sha(raw)})
    start=now()
    result=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    finish=now()
    (output/"stdout.bin").write_bytes(result.stdout)
    (output/"stderr.bin").write_bytes(result.stderr)
    # Text copies preserve exact UTF-8 bytes for these text-only review commands.
    (output/"stdout.txt").write_bytes(result.stdout)
    (output/"stderr.txt").write_bytes(result.stderr)
    record={"argv":command,"started_utc":start,"finished_utc":finish,"exit_code":result.returncode,
            "stdout_sha256":sha(result.stdout),"stderr_sha256":sha(result.stderr),
            "runner_sha256":sha(runner_bytes),"script_snapshots":snapshots}
    (output/"execution.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({"record":str(output/"execution.json"),"started_utc":start,"finished_utc":finish,"exit_code":result.returncode}))
    sys.stdout.flush()
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    raise SystemExit(result.returncode)


if __name__=="__main__":
    main()
