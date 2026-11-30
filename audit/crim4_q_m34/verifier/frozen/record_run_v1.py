#!/usr/bin/env python3
"""Record one explicitly named frozen verifier program; no shell execution."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification')
run_id, program_name = sys.argv[1:3]
program = ROOT / 'frozen' / program_name
assert program.parent == ROOT / 'frozen'
assert not (ROOT / 'runs' / (run_id + '.meta.json')).exists()
source = program.read_bytes()
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
t0 = time.monotonic()
process = subprocess.run([sys.executable, str(program)], cwd=ROOT, capture_output=True)
elapsed = time.monotonic() - t0
finished = datetime.datetime.now(datetime.timezone.utc).isoformat()
out = ROOT / 'runs' / (run_id + '.stdout.txt')
err = ROOT / 'runs' / (run_id + '.stderr.txt')
out.write_bytes(process.stdout)
err.write_bytes(process.stderr)
metadata = {
    'run_id': run_id,
    'argv': [sys.executable, str(program)],
    'cwd': str(ROOT),
    'started_utc': started,
    'finished_utc': finished,
    'elapsed_seconds': elapsed,
    'exit_code': process.returncode,
    'source_sha256_before': hashlib.sha256(source).hexdigest(),
    'source_sha256_after': hashlib.sha256(program.read_bytes()).hexdigest(),
    'recorder_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'stdout_sha256': hashlib.sha256(process.stdout).hexdigest(),
    'stderr_sha256': hashlib.sha256(process.stderr).hexdigest(),
}
(ROOT / 'runs' / (run_id + '.meta.json')).write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps(metadata, indent=2))
print(process.stdout.decode(errors='replace'))
if process.stderr:
    print(process.stderr.decode(errors='replace'), file=sys.stderr)
raise SystemExit(process.returncode)
