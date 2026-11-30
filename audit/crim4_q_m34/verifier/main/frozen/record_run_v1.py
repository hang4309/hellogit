#!/usr/bin/env python3
"""Record one frozen main-verification program, including failed executions."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys
import time

ROOT=Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification/main')
run_id,filename=sys.argv[1:3]
program=ROOT/'frozen'/filename
assert program.parent==ROOT/'frozen'
assert not (ROOT/'runs'/(run_id+'.meta.json')).exists()
before=program.read_bytes()
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
clock=time.monotonic()
result=subprocess.run([sys.executable,str(program)],cwd=ROOT,capture_output=True)
elapsed=time.monotonic()-clock
end=datetime.datetime.now(datetime.timezone.utc).isoformat()
(ROOT/'runs'/(run_id+'.stdout.txt')).write_bytes(result.stdout)
(ROOT/'runs'/(run_id+'.stderr.txt')).write_bytes(result.stderr)
meta={
    'run_id':run_id,'argv':[sys.executable,str(program)],'cwd':str(ROOT),
    'started_utc':start,'finished_utc':end,'elapsed_seconds':elapsed,
    'exit_code':result.returncode,
    'source_sha256_before':hashlib.sha256(before).hexdigest(),
    'source_sha256_after':hashlib.sha256(program.read_bytes()).hexdigest(),
    'recorder_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'stdout_sha256':hashlib.sha256(result.stdout).hexdigest(),
    'stderr_sha256':hashlib.sha256(result.stderr).hexdigest(),
}
(ROOT/'runs'/(run_id+'.meta.json')).write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
print(result.stdout.decode(errors='replace'))
if result.stderr:
    print(result.stderr.decode(errors='replace'),file=sys.stderr)
raise SystemExit(result.returncode)
