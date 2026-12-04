#!/usr/bin/env python3
"""Record each actual implementer compiler invocation without overwriting evidence."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path('/workspace/scratch/e891c16bba0c/open-math-research')
AUDIT = ROOT / 'audit/narayanan01/round53/lean_implementation'
OBJECTS = AUDIT / 'fresh_objects'
LEAN = Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean')
PACKAGES = Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
TOOLCHAIN_LIB = LEAN.parent.parent / 'lib/lean'
ALLOWED = {'Narayanan50CoupledRestoration', 'Narayanan51ShiftedRoot',
           'Narayanan52MixedProfiles', 'Narayanan53CoreC4'}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    module = sys.argv[1]
    if module not in ALLOWED:
        raise SystemExit('Unsupported module')
    AUDIT.mkdir(parents=True, exist_ok=True)
    OBJECTS.mkdir(exist_ok=True)
    n = 1
    while (AUDIT / f'attempt_{n:03d}').exists():
        n += 1
    attempt = AUDIT / f'attempt_{n:03d}'
    attempt.mkdir()
    source = ROOT / (module + '.lean')
    shutil.copyfile(source, attempt / source.name)
    manifest = json.loads((ROOT / 'lake-manifest.json').read_text())
    packages = []
    search = [str(OBJECTS)]
    for package in manifest['packages']:
        path = PACKAGES / package['name']
        rev = subprocess.run(['git', '-C', str(path), 'rev-parse', 'HEAD'],
                             capture_output=True, text=True)
        record = {'name': package['name'], 'expected': package['rev'],
                  'actual': rev.stdout.strip(), 'exit': rev.returncode}
        packages.append(record)
        if rev.returncode or record['actual'] != record['expected']:
            raise SystemExit(f'Pinned dependency revision mismatch: {record}')
        build = path / '.lake/build/lib/lean'
        if build.is_dir():
            search.append(str(build))
    search.append(str(TOOLCHAIN_LIB))
    env = os.environ.copy()
    env['LEAN_PATH'] = ':'.join(search)
    command = [str(LEAN), '-o', str(OBJECTS / (module + '.olean')), str(source)]
    version = subprocess.run([str(LEAN), '--version'], capture_output=True, text=True)
    (attempt / 'compiler_version.stdout').write_text(version.stdout)
    (attempt / 'compiler_version.stderr').write_text(version.stderr)
    receipt = {'kind': 'implementation compiler attempt', 'module': module,
               'cwd': str(ROOT), 'command': command, 'LEAN_PATH': env['LEAN_PATH'],
               'compiler_version_exit': version.returncode,
               'source_sha256_before': sha(source),
               'public_spec_sha256': sha(ROOT / 'audit/narayanan01/round53/PUBLIC_SPEC.md'),
               'manifest_sha256': sha(ROOT / 'lake-manifest.json'),
               'dependencies': packages,
               'start_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    (attempt / 'command.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(f'ATTEMPT {attempt.name} {module}', flush=True)
    with (attempt / 'stdout.txt').open('w') as stdout, (attempt / 'stderr.txt').open('w') as stderr:
        result = subprocess.run(command, cwd=ROOT, env=env, stdout=stdout, stderr=stderr)
    receipt.update({'exit_code': result.returncode, 'source_sha256_after': sha(source),
                    'end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()})
    if result.returncode == 0:
        receipt['object_sha256'] = sha(OBJECTS / (module + '.olean'))
    (attempt / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    (attempt / 'exit_code.txt').write_text(str(result.returncode) + '\n')
    print((attempt / 'stdout.txt').read_text(), end='')
    print((attempt / 'stderr.txt').read_text(), end='', file=sys.stderr)
    print(f'EXIT {result.returncode}; SHA256 {receipt["source_sha256_after"]}', flush=True)
    if receipt['source_sha256_before'] != receipt['source_sha256_after']:
        raise SystemExit('Source changed during compiler run')
    raise SystemExit(result.returncode)

if __name__ == '__main__':
    main()
