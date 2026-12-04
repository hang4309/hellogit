#!/usr/bin/env python3
"""Keep an exact source snapshot and an actual Lean receipt for every attempt."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time

ROOT = Path('/workspace/scratch/7ffff341b2aa/open-math-research')
AUDIT = ROOT / 'audit/narayanan01/round51_resumed/lean_implementation'
LEAN = Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean')
PACKAGES = Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
OUTPUT = AUDIT / '.compiled'

source = (ROOT / sys.argv[1]).resolve()
label = sys.argv[2]
OUTPUT.mkdir(parents=True, exist_ok=True)
index = 1
while (AUDIT / f'{label}_{index:03d}').exists():
    index += 1
attempt = AUDIT / f'{label}_{index:03d}'
attempt.mkdir()
data = source.read_bytes()
(attempt / source.name).write_bytes(data)
lean_path = ':'.join([str(OUTPUT)] + [
    str(p / '.lake/build/lib/lean') for p in sorted(PACKAGES.iterdir())
    if (p / '.lake/build/lib/lean').is_dir()
])
env = dict(os.environ, LEAN_PATH=lean_path)
command = [str(LEAN), '--root=' + str(ROOT), '-o', str(OUTPUT / (source.stem + '.olean')), str(source)]
version = subprocess.run([str(LEAN), '--version'], capture_output=True, text=True, check=False)
metadata = {
    'started_utc': datetime.now(timezone.utc).isoformat(),
    'cwd': str(ROOT),
    'source': str(source),
    'source_sha256': hashlib.sha256(data).hexdigest(),
    'public_spec_sha256': hashlib.sha256((ROOT / 'audit/narayanan01/round51_resumed/public_spec.md').read_bytes()).hexdigest(),
    'baseline_sha256': hashlib.sha256((ROOT / 'Narayanan50CoupledRestoration.lean').read_bytes()).hexdigest(),
    'manifest_sha256': hashlib.sha256((ROOT / 'lake-manifest.json').read_bytes()).hexdigest(),
    'lean_toolchain_sha256': hashlib.sha256((ROOT / 'lean-toolchain').read_bytes()).hexdigest(),
    'lean_version': version.stdout.strip(),
    'lean_version_exit_code': version.returncode,
    'command_argv': command,
    'LEAN_PATH': lean_path,
}
(attempt / 'command.txt').write_text('cd ' + shlex.quote(str(ROOT)) + '\n' + 'LEAN_PATH=' + shlex.quote(lean_path) + ' ' + shlex.join(command) + '\n')
(attempt / 'receipt.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
start = time.monotonic()
with (attempt / 'stdout.txt').open('wb') as stdout, (attempt / 'stderr.txt').open('wb') as stderr:
    result = subprocess.run(command, cwd=ROOT, env=env, stdout=stdout, stderr=stderr, check=False)
metadata.update({
    'finished_utc': datetime.now(timezone.utc).isoformat(),
    'duration_seconds': time.monotonic() - start,
    'exit_code': result.returncode,
    'source_unchanged_during_compile': hashlib.sha256(source.read_bytes()).hexdigest() == metadata['source_sha256'],
})
(attempt / 'exit_code.txt').write_text(str(result.returncode) + '\n')
(attempt / 'receipt.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'attempt': str(attempt), 'source_sha256': metadata['source_sha256'], 'exit_code': result.returncode, 'duration_seconds': metadata['duration_seconds']}, ensure_ascii=False))
print((attempt / 'stdout.txt').read_text(), end='')
print((attempt / 'stderr.txt').read_text(), end='', file=sys.stderr)
sys.exit(result.returncode)
