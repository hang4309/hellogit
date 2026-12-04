#!/usr/bin/env python3
"""Compile with isolated fresh project objects and retain every attempt."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import shlex
import subprocess
import sys

ROOT = Path('/workspace/scratch/e891c16bba0c/open-math-research')
EVIDENCE = ROOT / 'audit/narayanan01/round52/lean_implementation'
LEAN = Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean')
PACKAGES = Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
OBJECTS = EVIDENCE / 'fresh_objects'
OBJECTS.mkdir(parents=True, exist_ok=True)
source = ROOT / sys.argv[1]
attempts = EVIDENCE / 'attempts'
attempts.mkdir(parents=True, exist_ok=True)
number = len(list(attempts.iterdir())) + 1
dest = attempts / f'{number:03d}_{source.stem}'
dest.mkdir()
raw = source.read_bytes()
(dest / source.name).write_bytes(raw)
dependencies = sorted(PACKAGES.glob('*/.lake/build/lib/lean'))
lean_path = ':'.join(str(p) for p in [OBJECTS, *dependencies])
environment = os.environ.copy()
environment['LEAN_PATH'] = lean_path
environment['PATH'] = str(LEAN.parent) + os.pathsep + environment['PATH']
command = [str(LEAN), '-o', str(OBJECTS / (source.stem + '.olean')), str(source)]
metadata = {
    'source': str(source),
    'source_sha256': hashlib.sha256(raw).hexdigest(),
    'utc_started': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'cwd': str(ROOT),
    'argv': command,
    'LEAN_PATH': lean_path,
    'project_object_policy': 'Only project objects freshly compiled by this evidence runner are present.',
}
(dest / 'command.sh').write_text('cd ' + shlex.quote(str(ROOT)) + '\n' +
    'LEAN_PATH=' + shlex.quote(lean_path) + ' ' + shlex.join(command) + '\n')
(dest / 'receipt.json').write_text(json.dumps(metadata, indent=2) + '\n')
with (dest / 'stdout.txt').open('wb') as stdout, (dest / 'stderr.txt').open('wb') as stderr:
    result = subprocess.run(command, cwd=ROOT, env=environment, stdout=stdout, stderr=stderr)
metadata['exit_code'] = result.returncode
metadata['utc_finished'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(dest / 'receipt.json').write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps({'attempt': str(dest), 'source_sha256': metadata['source_sha256'],
                  'exit_code': result.returncode}, indent=2))
print((dest / 'stdout.txt').read_text())
print((dest / 'stderr.txt').read_text(), file=sys.stderr)
sys.exit(result.returncode)
