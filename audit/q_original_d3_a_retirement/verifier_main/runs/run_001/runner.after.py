#!/usr/bin/env python3
"""Append-only execution recorder for the independent symbolic checker."""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import subprocess
import sys


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--proof-dir', required=True)
    ap.add_argument('--run-dir', required=True)
    ap.add_argument('--checker', default=str(pathlib.Path(__file__).with_name('fresh_check.py')))
    args = ap.parse_args()
    run = pathlib.Path(args.run_dir).resolve()
    run.mkdir(parents=True, exist_ok=False)
    checker = pathlib.Path(args.checker).resolve()
    runner = pathlib.Path(__file__).resolve()
    for name, source in [('checker', checker), ('runner', runner)]:
        (run / (name + '.before.py')).write_bytes(source.read_bytes())
    inputs = []
    for source in sorted(pathlib.Path(args.proof_dir).resolve().glob('CRIM4_Q_ORIGINAL_D3_*.md')):
        target = run / ('input.' + source.name)
        target.write_bytes(source.read_bytes())
        inputs.append({'path': str(source), 'snapshot': target.name, 'sha256': sha(target)})
    argv = [sys.executable, str(checker), '--repo', str(pathlib.Path(args.repo).resolve()), '--proof-dir', str(pathlib.Path(args.proof_dir).resolve()), '--output', str(run / 'evidence.json')]
    before = utc()
    proc = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    after = utc()
    (run / 'stdout.txt').write_bytes(proc.stdout)
    (run / 'stderr.txt').write_bytes(proc.stderr)
    snapshots_unchanged = True
    for name, source in [('checker', checker), ('runner', runner)]:
        target = run / (name + '.after.py')
        target.write_bytes(source.read_bytes())
        snapshots_unchanged &= sha(target) == sha(run / (name + '.before.py'))
    manifest = {'runner_argv': sys.argv, 'actual_checker_argv': argv, 'utc_start': before, 'utc_end': after, 'exit_code': proc.returncode, 'snapshots_unchanged': snapshots_unchanged, 'input_proofs': inputs, 'files': {p.name: {'sha256': sha(p), 'size_bytes': p.stat().st_size} for p in sorted(run.iterdir()) if p.is_file()}}
    (run / 'run_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'run_dir': str(run), 'exit_code': proc.returncode, 'snapshots_unchanged': snapshots_unchanged, 'manifest_sha256': sha(run / 'run_manifest.json')}, sort_keys=True))
    sys.exit(proc.returncode if proc.returncode else (0 if snapshots_unchanged else 3))


if __name__ == '__main__':
    main()
