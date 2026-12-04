#!/usr/bin/env python3
"""Fresh baseline compilation; cached external dependencies are read-only inputs."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
TOOLCHAIN = Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux')
CACHE = Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
OLD = Path('/workspace/scratch/99666618df81/open-math-research')
SNAP = HERE / 'baseline_sources'
OBJS = HERE / 'baseline_objects'
LOGS = HERE / 'baseline_logs'
MODULES = ['Narayanan01', 'Narayanan44RootWord', 'Narayanan45RowRestoration',
           'Narayanan46RowRestoration', 'Narayanan47MatchingExclusivity',
           'Narayanan48MatchingConflicts', 'Narayanan49MissingSlotUnion',
           'Narayanan50CoupledRestoration']

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()

def git(path: Path, *args: str) -> dict:
    result = subprocess.run(['git', '-C', str(path), *args], capture_output=True, text=True)
    return {'argv': ['git', '-C', str(path), *args], 'returncode': result.returncode,
            'stdout': result.stdout, 'stderr': result.stderr}

def main() -> int:
    for path in (SNAP, OBJS, LOGS):
        path.mkdir(parents=True, exist_ok=True)
    if any(OBJS.iterdir()):
        raise RuntimeError('Refusing to reuse nonempty baseline_objects')
    receipt = {'started_utc': now(), 'repository': str(REPO),
               'head': git(REPO, 'rev-parse', 'HEAD'),
               'status_before': git(REPO, 'status', '--short'),
               'external_cache_policy': 'External dependency objects reused read-only; all project objects rebuilt from current fixed-source snapshots.',
               'source_snapshots': {}, 'dependencies': [], 'commands': [],
               'old_stopped_sources': {}}
    for name in [*(m + '.lean' for m in MODULES), 'lakefile.lean', 'lake-manifest.json', 'lean-toolchain']:
        source, target = REPO / name, SNAP / name
        shutil.copyfile(source, target)
        receipt['source_snapshots'][name] = {'source_sha256': sha(source), 'snapshot_sha256': sha(target)}
    manifest = json.loads((SNAP / 'lake-manifest.json').read_text())
    dependency_paths = []
    for package in manifest['packages']:
        dep = CACHE / package['name']
        lib = dep / '.lake/build/lib/lean'
        revision = git(dep, 'rev-parse', 'HEAD')
        receipt['dependencies'].append({'name': package['name'], 'path': str(dep),
          'required_revision': package['rev'], 'actual_revision': revision,
          'revision_matches': revision['returncode'] == 0 and revision['stdout'].strip() == package['rev'],
          'tracked_source_status': git(dep, 'status', '--short', '--untracked-files=no'),
          'compiled_cache_path': str(lib), 'compiled_cache_exists': lib.exists(),
          'olean_count': sum(1 for _ in lib.rglob('*.olean')) if lib.exists() else 0})
        if lib.exists():
            dependency_paths.append(str(lib))
    if not all(p['revision_matches'] for p in receipt['dependencies']):
        raise RuntimeError('Dependency revision mismatch')
    lean = TOOLCHAIN / 'bin/lean'
    receipt['lean_binary'] = {'path': str(lean), 'sha256': sha(lean)}
    receipt['lake_binary'] = {'path': str(TOOLCHAIN / 'bin/lake'), 'sha256': sha(TOOLCHAIN / 'bin/lake')}
    for relative in ['Narayanan51OrdinaryRootRestoration.lean',
      'audit/narayanan01/round51/ordinary_root_public_spec.md',
      'audit/narayanan01/round51/relay_family/SUPERSEDED_WEAK_X_ROUTE.md',
      'audit/narayanan01/round51/relay_family/control_input.json']:
        receipt['old_stopped_sources'][str(OLD / relative)] = {'sha256': sha(OLD / relative), 'copied': False, 'compiled': False}
    env = {'PATH': str(TOOLCHAIN / 'bin') + ':/usr/bin:/bin', 'LC_ALL': 'C.UTF-8',
           'LEAN_PATH': ':'.join([str(OBJS), *dependency_paths])}
    receipt['environment'] = env
    def run(label: str, argv: list[str]) -> int:
        command = {'label': label, 'argv': argv, 'cwd': str(SNAP),
                   'environment': env, 'started_utc': now(),
                   'project_objects_before': sorted(p.name for p in OBJS.glob('*.olean'))}
        result = subprocess.run(argv, cwd=SNAP, env=env, capture_output=True)
        out, err = LOGS / (label + '.stdout.txt'), LOGS / (label + '.stderr.txt')
        out.write_bytes(result.stdout)
        err.write_bytes(result.stderr)
        command.update({'finished_utc': now(), 'returncode': result.returncode,
                        'stdout_sha256': sha(out), 'stderr_sha256': sha(err),
                        'project_objects_after': sorted(p.name for p in OBJS.glob('*.olean'))})
        (LOGS / (label + '.command.json')).write_text(json.dumps(command, indent=2) + '\n')
        receipt['commands'].append(command)
        print(json.dumps({'label': label, 'returncode': result.returncode,
                          'stdout_bytes': len(result.stdout), 'stderr_bytes': len(result.stderr)}), flush=True)
        (HERE / 'baseline_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        return result.returncode
    codes = [run('00_lean_version', [str(lean), '--version'])]
    for i, module in enumerate(MODULES, 1):
        codes.append(run(f'{i:02d}_{module}', [str(lean), '-o', str(OBJS / (module + '.olean')), module + '.lean']))
        if codes[-1] != 0:
            break
    if all(code == 0 for code in codes):
        wrapper = HERE / 'BaselineContractAudit.lean'
        shutil.copyfile(wrapper, SNAP / wrapper.name)
        receipt['wrapper_sha256'] = sha(wrapper)
        codes.append(run('09_baseline_contract_and_axioms', [str(lean), '-o', str(OBJS / 'BaselineContractAudit.olean'), wrapper.name]))
    receipt['finished_utc'] = now()
    receipt['all_commands_succeeded'] = all(code == 0 for code in codes)
    receipt['fresh_project_object_hashes'] = {p.name: sha(p) for p in sorted(OBJS.glob('*.olean'))}
    receipt['source_integrity_after'] = {name: sha(REPO / name) == row['source_sha256']
       for name, row in receipt['source_snapshots'].items()}
    receipt['status_after'] = git(REPO, 'status', '--short')
    (HERE / 'baseline_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    return 0 if receipt['all_commands_succeeded'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
