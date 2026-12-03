#!/usr/bin/env python3
"""Preserve the actual independent command, source hash, stdout and exit code."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
script = here / "FRESH_INTERFACE_check.py"
repo = here.parents[2]
attempt = 1
while (here / f"FRESH_INTERFACE_EXECUTION_{attempt}.json").exists():
    attempt += 1
snapshot = here / f"FRESH_INTERFACE_SOURCE_RUN_{attempt}.py"
snapshot.write_bytes(script.read_bytes())
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
argv = [sys.executable, str(script.relative_to(repo))]
proc = subprocess.run(argv, cwd=repo, capture_output=True, text=True)
record = {"started_utc":started,"completed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
          "cwd":str(repo),"argv":argv,"command":" ".join(argv),
          "source_sha256":hashlib.sha256(snapshot.read_bytes()).hexdigest(),
          "source_snapshot":str(snapshot.relative_to(repo)),
          "exit_code":proc.returncode,"stdout":proc.stdout,"stderr":proc.stderr}
log = here / f"FRESH_INTERFACE_EXECUTION_{attempt}.json"
log.write_text(json.dumps(record,indent=2)+"\n")
print(proc.stdout,end="")
print(proc.stderr,end="",file=sys.stderr)
print(json.dumps({"execution_record":str(log.relative_to(repo)),
                  "execution_record_sha256":hashlib.sha256(log.read_bytes()).hexdigest(),
                  "source_sha256":record["source_sha256"],"exit_code":proc.returncode}))
raise SystemExit(proc.returncode)
