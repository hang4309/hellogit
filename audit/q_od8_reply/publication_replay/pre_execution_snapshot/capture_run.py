#!/usr/bin/env python3
"""Capture a real, non-overwriting independent-verifier execution."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def digest(data):
    return hashlib.sha256(data).hexdigest()


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--proof-dir', required=True)
    ap.add_argument('--output-dir', required=True)
    args = ap.parse_args()
    out = Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=False)
    snap = out / 'pre_execution_snapshot'
    snap.mkdir()
    source = Path(__file__).resolve().with_name('verify_od8.py')
    verifier_bytes = source.read_bytes()
    runner_bytes = Path(__file__).read_bytes()
    (snap / 'verify_od8.py').write_bytes(verifier_bytes)
    (snap / 'capture_run.py').write_bytes(runner_bytes)
    argv = [sys.executable, str(snap / 'verify_od8.py'), '--repo',
            str(Path(args.repo).resolve()), '--proof-dir',
            str(Path(args.proof_dir).resolve()), '--output-dir', str(out / 'result')]
    record = {'utc_start': utc(), 'argv': argv, 'cwd': str(Path.cwd()),
              'capture_argv': sys.argv, 'python': sys.version,
              'script_sha256': digest(verifier_bytes),
              'capture_script_sha256': digest(runner_bytes),
              'snapshot_before_execution': True}
    (out / 'invocation.json').write_text(json.dumps(record, indent=2) + '\n')
    try:
        result = subprocess.run(argv, capture_output=True, check=False)
        stdout, stderr, code = result.stdout, result.stderr, result.returncode
    except BaseException as exc:
        stdout, stderr, code = b'', repr(exc).encode(), 125
    (out / 'stdout.raw').write_bytes(stdout)
    (out / 'stderr.raw').write_bytes(stderr)
    record.update(utc_end=utc(), exit_code=code,
                  stdout_sha256=digest(stdout), stderr_sha256=digest(stderr))
    (out / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))
    if stdout:
        sys.stdout.buffer.write(stdout)
    if stderr:
        sys.stderr.buffer.write(stderr)
    return code


if __name__ == '__main__':
    raise SystemExit(main())
