#!/usr/bin/env python3
"""Fresh R50/R51/R52 source compilation against the independently frozen contract.

Project objects are built in a newly created directory. Only external package
build directories at the pinned manifest revisions and the pinned Lean library
are retained. Existing output directories are never overwritten.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = HERE / 'formal_contract'
IMPLEMENTATION = 'Narayanan52MixedProfiles.lean'
EXPECTED_SPEC = '4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc'
EXPECTED_FREEZE = '2e92d46cd37073533125fd206138f47a410cc7a8735aa98fab0cc4ce4b580fd3'


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def source_code_only(source: str) -> str:
    """Mask Lean comments and strings while preserving line numbers for diagnostics."""
    masked = list(source)
    index = 0
    depth = 0
    quoted = False
    line_comment = False
    while index < len(source):
        pair = source[index:index + 2]
        char = source[index]
        if line_comment:
            if char == '\n':
                line_comment = False
            else:
                masked[index] = ' '
            index += 1
        elif depth:
            if pair == '/-':
                masked[index:index + 2] = [' ', ' ']
                depth += 1
                index += 2
            elif pair == '-/':
                masked[index:index + 2] = [' ', ' ']
                depth -= 1
                index += 2
            else:
                if char != '\n':
                    masked[index] = ' '
                index += 1
        elif quoted:
            if char == '\\' and index + 1 < len(source):
                masked[index:index + 2] = [' ', ' ']
                index += 2
            else:
                if char != '\n':
                    masked[index] = ' '
                if char == '"':
                    quoted = False
                index += 1
        elif pair == '--':
            masked[index:index + 2] = [' ', ' ']
            line_comment = True
            index += 2
        elif pair == '/-':
            masked[index:index + 2] = [' ', ' ']
            depth = 1
            index += 2
        elif char == '"':
            masked[index] = ' '
            quoted = True
            index += 1
        else:
            index += 1
    return ''.join(masked)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--lean', help='Direct Lean binary; defaults to lake env which lean.')
    parser.add_argument('--dependency-root', type=Path,
                        help='Pinned Lake packages directory; defaults to repository .lake/packages.')
    parser.add_argument('--expected-implementation-sha256',
                        help='Optional independently received implementation handoff digest.')
    args = parser.parse_args()

    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    objects = out / 'objects'
    sources = out / 'sources'
    objects.mkdir()
    sources.mkdir()
    records: list[dict] = []
    env = os.environ.copy()
    result: dict = {
        'started_utc': utc(),
        'project_objects_initially_empty': not any(objects.iterdir()),
        'records': records,
        'passed': False,
        'scope': 'Fresh finite real-weight R52 contracts only; no encoded graph theorem or Narayanan01.Conjecture.',
    }

    def run(name: str, argv: list[str], cwd: Path = ROOT) -> tuple[int, Path, Path]:
        started = utc()
        process = subprocess.run(argv, cwd=cwd, env=env, capture_output=True)
        stdout = out / (name + '.stdout.txt')
        stderr = out / (name + '.stderr.txt')
        stdout.write_bytes(process.stdout)
        stderr.write_bytes(process.stderr)
        record = {
            'name': name, 'argv': argv, 'cwd': str(cwd),
            'LEAN_PATH': env.get('LEAN_PATH', ''),
            'started_utc': started, 'completed_utc': utc(),
            'returncode': process.returncode,
            'stdout_sha256': sha(stdout), 'stderr_sha256': sha(stderr),
        }
        command = out / (name + '.command.json')
        command.write_text(json.dumps(record, indent=2) + '\n')
        records.append(record)
        if process.returncode:
            print(process.stdout.decode(errors='replace'))
            print(process.stderr.decode(errors='replace'), file=sys.stderr)
        return process.returncode, stdout, command

    rc = 1
    try:
        result['git_head'] = subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
        freeze_path = CONTRACT / 'freeze_receipt.json'
        if sha(freeze_path) != EXPECTED_FREEZE:
            raise ValueError('The independently sealed freeze receipt has changed.')
        freeze = json.loads(freeze_path.read_text())
        if freeze['public_spec_sha256'] != EXPECTED_SPEC:
            raise ValueError('Unexpected approved public specification.')
        expected = {CONTRACT / name: digest
                    for name, digest in freeze['frozen_files'].items()}
        expected[HERE / 'public_spec.md'] = EXPECTED_SPEC
        expected.update({ROOT / name: digest
                         for name, digest in freeze['baseline_sha256'].items()})
        integrity = {
            str(path.relative_to(ROOT)): {'expected': digest, 'actual': sha(path)}
            for path, digest in expected.items()
        }
        (out / 'frozen_input_hashes.json').write_text(json.dumps(integrity, indent=2) + '\n')
        result['frozen_input_hashes'] = integrity
        result['freeze_receipt_sha256'] = sha(freeze_path)
        if any(item['expected'] != item['actual'] for item in integrity.values()):
            raise ValueError('Frozen specification, definitions, wrappers, checker, or baseline has changed.')

        lean = args.lean or subprocess.check_output(
            ['lake', 'env', 'which', 'lean'], cwd=ROOT, text=True).strip()
        lean = str(Path(lean).resolve())
        version_rc, version_stdout, _ = run('00a_lean_version', [lean, '--version'])
        result['lean_version'] = version_stdout.read_text().strip()
        if version_rc or not re.search(r'\bversion 4\.36\.0\b', result['lean_version']):
            raise ValueError('The actual compiler is not the pinned Lean 4.36.0.')
        prefix_rc, prefix_stdout, _ = run('00b_lean_prefix', [lean, '--print-prefix'])
        if prefix_rc:
            raise ValueError('Could not locate the actual Lean library prefix.')
        lean_library = Path(prefix_stdout.read_text().strip()).resolve() / 'lib/lean'
        if not lean_library.is_dir():
            raise ValueError('The actual Lean library directory is absent.')

        manifest = json.loads((ROOT / 'lake-manifest.json').read_text())
        dependency_root = (args.dependency_root or ROOT / '.lake/packages').resolve()
        dependency_records = []
        retained = []
        for package in manifest['packages']:
            package_root = dependency_root / package['name']
            revision = subprocess.check_output(
                ['git', '-C', str(package_root), 'rev-parse', 'HEAD'], text=True).strip()
            build = package_root / '.lake/build/lib/lean'
            record = {
                'name': package['name'], 'source_path': str(package_root),
                'expected_revision': package['rev'], 'actual_revision': revision,
                'matches': revision == package['rev'],
                'build_path': str(build), 'build_exists': build.is_dir(),
            }
            dependency_records.append(record)
            if revision != package['rev']:
                raise ValueError('Dependency revision mismatch: ' + package['name'])
            if build.is_dir():
                if any(build.glob('Narayanan*.olean')):
                    raise ValueError('Project object found in external dependency cache: ' + str(build))
                retained.append(str(build.resolve()))
        retained.append(str(lean_library))
        result['dependency_inventory'] = dependency_records
        result['retained_dependency_paths'] = retained
        inherited = env.get('LEAN_PATH', '').split(os.pathsep)
        result['discarded_inherited_lean_path'] = [entry for entry in inherited if entry]
        result['excluded_project_build_paths'] = [
            str((ROOT / '.lake/build/lib/lean').resolve()),
            str((dependency_root.parent / 'build/lib/lean').resolve()),
        ]
        env['LEAN_PATH'] = os.pathsep.join([str(objects), *retained])
        result['LEAN_PATH'] = env['LEAN_PATH']

        compile_inputs = [
            ('01_r50', ROOT / 'Narayanan50CoupledRestoration.lean', 'Narayanan50CoupledRestoration'),
            ('02_r51', ROOT / 'Narayanan51ShiftedRoot.lean', 'Narayanan51ShiftedRoot'),
            ('03_r52', ROOT / IMPLEMENTATION, 'Narayanan52MixedProfiles'),
            ('04_definitions', CONTRACT / 'IndependentDefinitions.lean', 'IndependentDefinitions'),
            ('05_contract', CONTRACT / 'FrozenContract.lean', 'FrozenContract'),
        ]
        input_hashes = {str(path.relative_to(ROOT)): sha(path)
                        for _, path, _ in compile_inputs}
        result['input_sha256'] = input_hashes
        if (args.expected_implementation_sha256
                and input_hashes[IMPLEMENTATION] != args.expected_implementation_sha256):
            raise ValueError('Implementation handoff digest does not match the delivered bytes.')
        result['expected_implementation_sha256'] = args.expected_implementation_sha256
        for _, path, module in compile_inputs:
            snapshot = sources / (module + '.lean')
            snapshot.write_bytes(path.read_bytes())
            if sha(snapshot) != input_hashes[str(path.relative_to(ROOT))]:
                raise ValueError('A source changed while creating the immutable compilation snapshot.')
        for name in ['public_spec_approved.md', 'expected_declarations.json', 'check_axioms.py',
                     'freeze_receipt.json']:
            snapshot = sources / name
            snapshot.write_bytes((CONTRACT / name).read_bytes())
            expected_digest = EXPECTED_FREEZE if name == 'freeze_receipt.json' else freeze['frozen_files'][name]
            if sha(snapshot) != expected_digest:
                raise ValueError('A frozen contract artifact changed while snapshotting it.')
        for name in ['lake-manifest.json', 'lean-toolchain']:
            (sources / name).write_bytes((ROOT / name).read_bytes())
        result['snapshot_sha256'] = {path.name: sha(path) for path in sorted(sources.iterdir())}

        implementation_code = source_code_only((sources / IMPLEMENTATION).read_text())
        forbidden = []
        for match in re.finditer(
                r'(?<![\w\x27])(?:sorry|admit|axiom|native_decide|sorryAx|Lean\.ofReduceBool)(?![\w\x27])',
                implementation_code):
            forbidden.append({'token': match.group(),
                              'line': implementation_code.count('\n', 0, match.start()) + 1})
        result['implementation_forbidden_tokens'] = forbidden
        if forbidden:
            raise ValueError('Forbidden implementation token outside comments/strings.')

        rc = 0
        for name, _, module in compile_inputs:
            rc, stdout, command = run(name, [lean, '-o', str(objects / (module + '.olean')),
                                            str(sources / (module + '.lean'))], sources)
            if rc:
                break
        if rc == 0:
            rc, _, _ = run('06_axiom_gate', [sys.executable, str(sources / 'check_axioms.py'),
                                             '--stdout', str(stdout), '--command', str(command),
                                             '--output', str(out / 'axioms.json')], sources)
        if rc == 0:
            result['axiom_gate'] = json.loads((out / 'axioms.json').read_text())
            if not result['axiom_gate']['passed']:
                raise ValueError('Frozen axiom gate did not report a complete successful inventory.')
        after = {str(path.relative_to(ROOT)): sha(path) for _, path, _ in compile_inputs}
        result['original_source_sha256_after'] = after
        result['source_inputs_unchanged_during_run'] = after == input_hashes
        if after != input_hashes:
            raise ValueError('A handed-off source changed while the frozen snapshot was checked.')
        result['git_head_after'] = subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
        result['git_head_stable'] = result['git_head_after'] == result['git_head']
        result['passed'] = rc == 0
    except Exception as error:
        result['error'] = {'type': type(error).__name__, 'message': str(error)}
        print(type(error).__name__ + ': ' + str(error), file=sys.stderr)
        rc = 1
    finally:
        result['completed_utc'] = utc()
        (out / 'receipt.json').write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps({key: result.get(key) for key in [
            'git_head', 'passed', 'input_sha256', 'source_inputs_unchanged_during_run', 'error']}, indent=2))
    return rc


if __name__ == '__main__':
    raise SystemExit(main())
