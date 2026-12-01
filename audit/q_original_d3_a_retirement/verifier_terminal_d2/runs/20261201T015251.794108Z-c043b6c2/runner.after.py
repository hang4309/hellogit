#!/usr/bin/env python3
"""Capture a fresh real run without replacing any earlier record."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import uuid

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-root', required=True)
    ap.add_argument('--script', required=True)
    ap.add_argument('--repo', required=True)
    ap.add_argument('--proof-dir', required=True)
    ap.add_argument('--output', required=True, help='JSON output file, not a directory')
    a = ap.parse_args()
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    rd = Path(a.run_root) / (stamp + '-' + uuid.uuid4().hex[:8])
    rd.mkdir(parents=True, exist_ok=False)
    script = Path(a.script).resolve()
    runner = Path(__file__).resolve()
    for tag, source in [('program', script), ('runner', runner)]:
        shutil.copyfile(source, rd / (tag + '.before.py'))
    output = Path(a.output).resolve()
    if output.exists():
        raise FileExistsError('Refusing to overwrite output: ' + str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    proof_files = sorted(p for p in Path(a.proof_dir).iterdir() if p.is_file())
    inputs = [{'path': str(p.resolve()), 'sha256': sha(p), 'bytes': p.stat().st_size}
              for p in proof_files]
    argv = [sys.executable, str(script), '--repo', a.repo,
            '--proof-dir', a.proof_dir, '--output', str(output)]
    start = now()
    p = subprocess.run(argv, capture_output=True)
    end = now()
    (rd / 'stdout.txt').write_bytes(p.stdout)
    (rd / 'stderr.txt').write_bytes(p.stderr)
    for tag, source in [('program', script), ('runner', runner)]:
        shutil.copyfile(source, rd / (tag + '.after.py'))
    record = {
        'kind': 'actual_instrumented_run', 'argv': argv,
        'runner_argv': sys.argv, 'cwd': str(Path.cwd()),
        'start_utc': start, 'end_utc': end, 'exit_code': p.returncode,
        'input_files': inputs,
        'source_snapshot_hashes': {
            n: sha(rd / n) for n in ['program.before.py','program.after.py',
                                    'runner.before.py','runner.after.py']},
        'stdout_sha256': sha(rd / 'stdout.txt'),
        'stderr_sha256': sha(rd / 'stderr.txt'),
        'output_file': str(output),
        'output_sha256': sha(output) if output.is_file() else None,
        'output_exists': output.is_file(),
        'run_directory': str(rd.resolve()),
    }
    (rd / 'run.json').write_text(json.dumps(record, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps({'run_directory':str(rd), 'exit_code':p.returncode,
                      'output_file':str(output)}, indent=2))
    sys.stdout.buffer.write(p.stdout)
    sys.stderr.buffer.write(p.stderr)
    return p.returncode

if __name__ == '__main__':
    raise SystemExit(main())
