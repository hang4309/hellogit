#!/usr/bin/env python3
"""Verify the delivered R51 bytes in a newly empty project-object directory."""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
EXPECTED_DELIVERY = 'c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d'

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
def stamp() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()
def git(path: Path, *args: str) -> dict:
    cmd = ['git', '-C', str(path), *args]
    result = subprocess.run(cmd, text=True, capture_output=True)
    return {'argv': cmd, 'returncode': result.returncode,
            'stdout': result.stdout, 'stderr': result.stderr}

def strip_comments(text: str) -> str:
    out, depth, i = [], 0, 0
    while i < len(text):
        if text.startswith('/-', i):
            depth += 1
            out.append('  ')
            i += 2
        elif depth and text.startswith('-/', i):
            depth -= 1
            out.append('  ')
            i += 2
        elif depth:
            out.append('\n' if text[i] == '\n' else ' ')
            i += 1
        elif text.startswith('--', i):
            end = text.find('\n', i)
            if end == -1:
                out.append(' ' * (len(text) - i))
                break
            out.append(' ' * (end - i))
            i = end
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--attempt', required=True)
    parser.add_argument('--wrapper', default='FrozenContract.lean')
    args = parser.parse_args()
    if not re.fullmatch(r'attempt[0-9]{2}', args.attempt):
        raise ValueError('Use a fresh numbered attempt directory')
    if args.wrapper not in {'FrozenContract.lean', 'FrozenContractAdapter.lean'}:
        raise ValueError('Unknown wrapper')
    target = HERE / 'verification_runs' / args.attempt
    target.mkdir(parents=True, exist_ok=False)
    source_dir, objects, logs = target / 'sources', target / 'objects', target / 'logs'
    for directory in (source_dir, objects, logs):
        directory.mkdir()
    assert not any(objects.iterdir())
    baseline = json.loads((HERE.parent / 'baseline_receipt.json').read_text())
    freeze = json.loads((HERE / 'freeze_receipt.json').read_text())
    frozen_integrity = {name: sha(HERE / name) == h for name, h in freeze['frozen_files'].items()}
    if not all(frozen_integrity.values()):
        raise RuntimeError('Frozen contract changed')
    implementation = REPO / 'Narayanan51ShiftedRoot.lean'
    if sha(implementation) != EXPECTED_DELIVERY:
        raise RuntimeError('Delivered implementation hash mismatch')
    protected_integrity = {name: sha(REPO / name) == row['source_sha256']
                           for name, row in baseline['source_snapshots'].items()}
    if not all(protected_integrity.values()):
        raise RuntimeError('Protected baseline/configuration changed before audit')
    lean = Path(baseline['lean_binary']['path'])
    if sha(lean) != baseline['lean_binary']['sha256']:
        raise RuntimeError('Pinned Lean binary changed')
    dependencies = []
    paths = []
    for row in baseline['dependencies']:
        dep = Path(row['path'])
        revision = git(dep, 'rev-parse', 'HEAD')
        status = git(dep, 'status', '--short', '--untracked-files=no')
        if revision['stdout'].strip() != row['required_revision'] or status['stdout']:
            raise RuntimeError('Dependency source/revision changed: ' + row['name'])
        dependencies.append({'name': row['name'], 'revision': revision,
                             'tracked_source_status': status})
        if Path(row['compiled_cache_path']).exists():
            paths.append(row['compiled_cache_path'])
    inputs = {'Narayanan50CoupledRestoration.lean': REPO / 'Narayanan50CoupledRestoration.lean',
              'Narayanan51ShiftedRoot.lean': implementation,
              'IndependentDefinitions.lean': HERE / 'IndependentDefinitions.lean',
              args.wrapper: HERE / args.wrapper,
              'lakefile.lean': REPO / 'lakefile.lean',
              'lake-manifest.json': REPO / 'lake-manifest.json',
              'lean-toolchain': REPO / 'lean-toolchain'}
    for name, source in inputs.items():
        shutil.copyfile(source, source_dir / name)
    source_text = strip_comments(implementation.read_text())
    forbidden = re.findall(r'\b(?:sorry|admit|native_decide)\b|^\s*(?:(?:private|protected|unsafe)\s+)*axiom\b', source_text, re.M)
    env = dict(baseline['environment'])
    env['LEAN_PATH'] = ':'.join([str(objects), *paths])
    receipt = {'started_utc': stamp(), 'repository_head': git(REPO, 'rev-parse', 'HEAD'),
               'attempt': args.attempt, 'exact_implementation_sha256': EXPECTED_DELIVERY,
               'freeze_receipt_sha256': sha(HERE / 'freeze_receipt.json'),
               'frozen_contract_integrity': frozen_integrity,
               'protected_integrity_before': protected_integrity,
               'project_object_directory_initially_empty': True,
               'external_cache_policy': 'Only pinned external dependency objects reused; all R50/R51/audit project objects rebuilt.',
               'source_hashes': {name: sha(source_dir / name) for name in inputs},
               'implementation_source_scan': {'forbidden_tokens': forbidden,
                   'definition_names': re.findall(r'^(?:noncomputable\s+)?def\s+(\w+)', source_text, re.M),
                   'theorem_names': re.findall(r'^theorem\s+(\w+)', source_text, re.M)},
               'dependencies': dependencies, 'environment': env, 'commands': []}
    def persist():
        (target / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    persist()
    def run(name: str, argv: list[str]) -> dict:
        command = {'argv': argv, 'cwd': str(source_dir), 'environment': env,
                   'started_utc': stamp(),
                   'project_objects_before': sorted(p.name for p in objects.glob('*.olean'))}
        proc = subprocess.run(argv, cwd=source_dir, env=env, capture_output=True)
        stdout, stderr = logs / (name + '.stdout.txt'), logs / (name + '.stderr.txt')
        stdout.write_bytes(proc.stdout)
        stderr.write_bytes(proc.stderr)
        command.update({'finished_utc': stamp(), 'returncode': proc.returncode,
                        'stdout_sha256': sha(stdout), 'stderr_sha256': sha(stderr),
                        'project_objects_after': sorted(p.name for p in objects.glob('*.olean'))})
        (logs / (name + '.command.json')).write_text(json.dumps(command, indent=2) + '\n')
        receipt['commands'].append({'label': name, **command})
        persist()
        print(json.dumps({'command': name, 'returncode': proc.returncode,
                          'stdout_bytes': len(proc.stdout), 'stderr_bytes': len(proc.stderr)}), flush=True)
        return command
    passed = not forbidden
    run('00_lean_version', [str(lean), '--version'])
    compile_names = ['Narayanan50CoupledRestoration', 'Narayanan51ShiftedRoot',
                     'IndependentDefinitions', Path(args.wrapper).stem]
    for index, name in enumerate(compile_names, 1):
        command = run(f'{index:02d}_{name}', [str(lean), '-o', str(objects / (name + '.olean')), name + '.lean'])
        if command['returncode'] != 0:
            passed = False
            break
    if command['argv'][-1] == args.wrapper:
        label = f'04_{Path(args.wrapper).stem}'
        check = subprocess.run([sys.executable, str(HERE / 'check_axioms.py'),
            '--stdout', str(logs / (label + '.stdout.txt')),
            '--command', str(logs / (label + '.command.json')),
            '--output', str(target / 'axiom_check.json')], capture_output=True)
        (logs / '05_axiom_checker.stdout.txt').write_bytes(check.stdout)
        (logs / '05_axiom_checker.stderr.txt').write_bytes(check.stderr)
        receipt['axiom_checker_returncode'] = check.returncode
        passed = passed and check.returncode == 0
        print(check.stdout.decode(), flush=True)
    receipt['finished_utc'] = stamp()
    receipt['protected_integrity_after'] = {name: sha(REPO / name) == row['source_sha256']
                           for name, row in baseline['source_snapshots'].items()}
    receipt['frozen_contract_integrity_after'] = {name: sha(HERE / name) == h
                           for name, h in freeze['frozen_files'].items()}
    receipt['implementation_hash_unchanged_after'] = sha(implementation) == EXPECTED_DELIVERY
    receipt['object_hashes'] = {p.name: sha(p) for p in sorted(objects.glob('*.olean'))}
    receipt['passed'] = (passed and all(receipt['protected_integrity_after'].values())
        and all(receipt['frozen_contract_integrity_after'].values())
        and receipt['implementation_hash_unchanged_after'])
    persist()
    return 0 if receipt['passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
