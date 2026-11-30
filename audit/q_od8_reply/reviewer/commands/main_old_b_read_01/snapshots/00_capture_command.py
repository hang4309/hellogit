#!/usr/bin/env python3
"""Capture actual Reviewer executions; never synthesize execution history."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-root', required=True)
    parser.add_argument('--tag', required=True)
    parser.add_argument('--snapshot', action='append', default=[])
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command
    if command and command[0] == '--':
        command = command[1:]
    if not command:
        parser.error('missing actual command')
    evidence = Path(args.output_root).resolve()
    destination = evidence / 'commands' / args.tag
    destination.mkdir(parents=True, exist_ok=False)
    snapshot_dir = destination / 'snapshots'
    snapshot_dir.mkdir()
    paths = [Path(__file__).resolve()]
    paths += [Path(x).resolve() for x in args.snapshot]
    if Path(command[0]).name.startswith('python') and len(command) > 1:
        script = Path(command[1]).resolve()
        if not script.is_relative_to(evidence):
            raise RuntimeError('Refusing to execute Python outside this Reviewer evidence tree')
        paths.append(script)
    snapshots = []
    for index, path in enumerate(dict.fromkeys(paths)):
        data = path.read_bytes()
        name = f'{index:02d}_{path.name}'
        (snapshot_dir / name).write_bytes(data)
        snapshots.append({'original_path': str(path), 'snapshot': f'snapshots/{name}',
                          'sha256': sha(data), 'bytes': len(data)})
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            cwd=evidence, check=False)
    finished = dt.datetime.now(dt.timezone.utc).isoformat()
    for name, data in [('stdout', result.stdout), ('stderr', result.stderr)]:
        (destination / (name + '.bin')).write_bytes(data)
        (destination / (name + '.txt')).write_text(data.decode('utf-8', errors='replace'))
    record = {'argv': command, 'cwd': str(evidence), 'started_utc': started,
              'finished_utc': finished, 'exit_code': result.returncode,
              'pre_execution_snapshots': snapshots,
              'stdout_sha256': sha(result.stdout), 'stderr_sha256': sha(result.stderr),
              'stdout_bytes': len(result.stdout), 'stderr_bytes': len(result.stderr)}
    (destination / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    print(json.dumps({'captured_execution': str(destination), 'exit_code': result.returncode}))
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()
