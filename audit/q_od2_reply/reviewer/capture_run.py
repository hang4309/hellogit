#!/usr/bin/env python3
"""Capture one actual independent-review execution before and after running it."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', required=True)
    p.add_argument('--proof-dir', required=True)
    p.add_argument('--output-dir', required=True)
    p.add_argument('--script', required=True)
    p.add_argument('--name', required=True)
    p.add_argument('extra', nargs=argparse.REMAINDER)
    a = p.parse_args()
    out = Path(a.output_dir).resolve()
    run = out / 'runs' / a.name
    run.mkdir(parents=True, exist_ok=False)
    script = Path(a.script).resolve()
    before = script.read_bytes()
    snapshot = run / 'executed_script.before.py'
    snapshot.write_bytes(before)
    command = [sys.executable, str(script), '--repo', str(Path(a.repo).resolve()),
               '--proof-dir', str(Path(a.proof_dir).resolve()), '--output-dir', str(run / 'results')]
    command.extend(a.extra[1:] if a.extra[:1] == ['--'] else a.extra)
    record = {'command': command, 'cwd': str(Path.cwd()), 'utc_started': utc(),
              'script_sha256_before': sha(before), 'script_snapshot': snapshot.name}
    (run / 'started.json').write_text(json.dumps(record, indent=2) + '\n')
    completed = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    (run / 'stdout.raw.txt').write_bytes(completed.stdout)
    (run / 'stderr.raw.txt').write_bytes(completed.stderr)
    record.update({'utc_ended': utc(), 'exit': completed.returncode,
                   'stdout_sha256': sha(completed.stdout), 'stderr_sha256': sha(completed.stderr),
                   'script_sha256_after': sha(script.read_bytes())})
    (run / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
    sys.stdout.buffer.write(completed.stdout)
    sys.stderr.buffer.write(completed.stderr)
    print(json.dumps({'run': a.name, 'exit': completed.returncode, 'record': str(run/'execution.json')}))
    raise SystemExit(completed.returncode)

if __name__ == '__main__':
    main()
