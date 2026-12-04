#!/usr/bin/env python3
"""Verify downloaded R52 remote evidence; run only the frozen output parser.

This audit never invokes Lean or either scientific graph control.
"""
from __future__ import annotations

import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys

BASE = Path(__file__).resolve().parent
TARGET = '530a82b48136f43f23b06a7609581c7463691c38'
TREE = '46190770463f1c4325f6daa40709927e252a351d'
PARENT = '2992c94715d74d5e49a5c6c27bec47fa45407da3'
RUN_ID = 47346969354
JOB_ID = 145089091872
PREFIX = 'audit/narayanan01/round52/'
CONTRACT = PREFIX + 'formal_contract/'
FRESH_PATH = '/tmp/narayanan-r52-fresh'


def read(path: Path):
    return json.loads(path.read_text())


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def payload(name: str):
    value = read(BASE / name)['structuredContent']
    return json.loads(value['content']) if 'content' in value else value


def main() -> int:
    commit = payload('001_commit.envelope.json')
    run = payload('038_run_completed.envelope.json')
    jobs = payload('039_jobs_completed.envelope.json')['jobs']
    job = next(item for item in jobs if item['id'] == JOB_ID)
    artifacts = payload('040_artifacts_completed.envelope.json')['artifacts']
    download = read(BASE / 'artifact_download_receipt.json')
    artifact = next(item for item in artifacts if item['id'] == download['artifact_id'])
    bindings = {item['path']: item for item in read(BASE / 'source_bindings.json')}
    source = BASE / 'sources'
    fresh_dir = BASE / 'artifact/narayanan-r52-fresh'
    control_dir = BASE / 'artifact/narayanan-r52-controls'
    fresh = read(fresh_dir / 'receipt.json')
    controls = read(control_dir / 'receipt.json')
    log = (BASE / 'job_145089091872.log').read_text()
    freeze = read(source / CONTRACT / 'freeze_receipt.json')
    manifest = read(source / 'lake-manifest.json')
    declaration_manifest = read(source / CONTRACT / 'expected_declarations.json')
    checks = {}

    checks['exact_commit_tree_parent'] = (
        commit['sha'] == TARGET and commit['tree']['sha'] == TREE
        and [item['sha'] for item in commit['parents']] == [PARENT])
    checks['all_25_immutable_source_bindings'] = (
        len(bindings) == 25
        and all(item['remote_ref'] == TARGET and item['matches_preparation']
                and item['sha256'] == sha(source / path)
                for path, item in bindings.items()))
    checks['exact_delivered_implementation_and_frozen_receipt'] = (
        sha(source / 'Narayanan52MixedProfiles.lean') ==
        'd0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c'
        and sha(source / CONTRACT / 'freeze_receipt.json') ==
        '2e92d46cd37073533125fd206138f47a410cc7a8735aa98fab0cc4ce4b580fd3'
        and sha(source / PREFIX / 'run_ci.py') ==
        'bd69302b3c14534acf15fbcdc3c8ae7c163cd240e396b2f9640165ef7eac8b55')
    checks['exact_run_binding_and_success'] = (
        run['id'] == RUN_ID and run['head_sha'] == TARGET
        and run['head_branch'] == 'narayanan-01-20261201'
        and run['path'] == '.github/workflows/narayanan-round52.yml'
        and run['event'] == 'push' and run['run_attempt'] == 1
        and run['status'] == 'completed' and run['conclusion'] == 'success')
    required_steps = {
        'Record actual research revision and exact contracts',
        'Fresh source compilation and independently frozen complete contracts',
        'Replay the two named graphs and their complete physical columns',
        'Verify research notation and frozen evidence exceptions',
        'Preserve exact execution receipts',
    }
    checks['exact_job_binding_and_successful_steps'] = (
        job['run_id'] == RUN_ID and job['head_sha'] == TARGET
        and job['name'] == 'actual-mixed-column'
        and job['status'] == 'completed' and job['conclusion'] == 'success'
        and required_steps <= {item['name'] for item in job['steps']}
        and all(item['status'] == 'completed' and item['conclusion'] == 'success'
                for item in job['steps']))
    checks['artifact_binding_and_actual_digest'] = (
        artifact['workflow_run']['id'] == RUN_ID
        and artifact['workflow_run']['head_sha'] == TARGET
        and artifact['name'] == 'narayanan-r52-' + TARGET
        and not artifact['expired']
        and artifact['size_in_bytes'] == download['downloaded_bytes']
        and artifact['digest'] == 'sha256:' + download['actual_zip_sha256']
        and download['github_digest_matches'])
    checks['all_downloaded_archive_member_bytes'] = all(
        sha(BASE / 'artifact' / member['path']) == member['sha256']
        for member in download['files'])
    checks['objects_excluded_as_published'] = (
        '!/tmp/narayanan-r52-fresh/objects' in
        (source / '.github/workflows/narayanan-round52.yml').read_text()
        and not any(member['path'].endswith('.olean') for member in download['files']))

    expected_names = ['00a_lean_version', '00b_lean_prefix', '01_r50', '02_r51',
                      '03_r52', '04_definitions', '05_contract', '06_axiom_gate']
    modules = ['Narayanan50CoupledRestoration', 'Narayanan51ShiftedRoot',
               'Narayanan52MixedProfiles', 'IndependentDefinitions', 'FrozenContract']
    records = fresh['records']
    checks['fresh_receipt_binds_actual_publication'] = (
        fresh['git_head'] == fresh['git_head_after'] == TARGET
        and fresh['git_head_stable'] and fresh['passed']
        and fresh['project_objects_initially_empty'] is True
        and fresh['source_inputs_unchanged_during_run']
        and [item['name'] for item in records] == expected_names)
    checks['five_explicit_successful_source_compiles'] = all(
        item['returncode'] == 0
        and PurePosixPath(item['argv'][0]).name == 'lean'
        and item['argv'][1:] == [
            '-o', FRESH_PATH + '/objects/' + module + '.olean',
            FRESH_PATH + '/sources/' + module + '.lean']
        and item['cwd'] == FRESH_PATH + '/sources'
        for item, module in zip(records[2:7], modules))
    checks['actual_frozen_gate_command_succeeded'] = (
        records[7]['returncode'] == 0
        and records[7]['argv'][1:] == [FRESH_PATH + '/sources/check_axioms.py',
            '--stdout', FRESH_PATH + '/05_contract.stdout.txt',
            '--command', FRESH_PATH + '/05_contract.command.json',
            '--output', FRESH_PATH + '/axioms.json'])
    checks['all_actual_command_and_output_hashes'] = all(
        read(fresh_dir / (item['name'] + '.command.json')) == item
        and sha(fresh_dir / (item['name'] + '.stdout.txt')) == item['stdout_sha256']
        and sha(fresh_dir / (item['name'] + '.stderr.txt')) == item['stderr_sha256']
        and not (fresh_dir / (item['name'] + '.stderr.txt')).read_bytes()
        and item['returncode'] == 0
        for item in records)
    checks['actual_pinned_compiler_version'] = (
        'Lean (version 4.36.0' in (fresh_dir / '00a_lean_version.stdout.txt').read_text()
        and '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9' in
        (fresh_dir / '00a_lean_version.stdout.txt').read_text())
    checks['compiled_input_bytes_match_immutable_sources'] = (
        len(fresh['input_sha256']) == 5
        and fresh['input_sha256'] == fresh['original_source_sha256_after']
        and all(path in bindings and digest == bindings[path]['sha256']
                and digest == sha(fresh_dir / 'sources' / Path(path).name)
                for path, digest in fresh['input_sha256'].items()))
    snapshot_sources = {Path(path).name: path for path in fresh['input_sha256']}
    snapshot_sources.update({name: CONTRACT + name for name in [
        'public_spec_approved.md', 'expected_declarations.json', 'check_axioms.py',
        'freeze_receipt.json']})
    snapshot_sources.update({'lake-manifest.json': 'lake-manifest.json',
                             'lean-toolchain': 'lean-toolchain'})
    checks['all_eleven_snapshot_sources_exact'] = (
        set(fresh['snapshot_sha256']) == set(snapshot_sources)
        and all(digest == sha(fresh_dir / 'sources' / name)
                == bindings[snapshot_sources[name]]['sha256']
                for name, digest in fresh['snapshot_sha256'].items()))
    gates = fresh['frozen_input_hashes']
    checks['ten_frozen_live_and_baseline_hash_gates'] = (
        len(gates) == 10 and gates == read(fresh_dir / 'frozen_input_hashes.json')
        and all(path in bindings and item['expected'] == item['actual']
                == bindings[path]['sha256'] for path, item in gates.items())
        and fresh['freeze_receipt_sha256'] == sha(source / CONTRACT / 'freeze_receipt.json')
        and freeze['public_spec_sha256'] == bindings[PREFIX + 'public_spec.md']['sha256'])
    expected_revisions = {item['name']: item['rev'] for item in manifest['packages']}
    inventory = fresh['dependency_inventory']
    checks['all_pinned_dependency_revisions'] = (
        len(inventory) == len(expected_revisions) == 9
        and {item['name'] for item in inventory} == set(expected_revisions)
        and all(item['matches'] and item['actual_revision'] == item['expected_revision']
                == expected_revisions[item['name']] for item in inventory))
    project_root = PurePosixPath(records[0]['cwd'])
    project_build = project_root / '.lake/build'
    def is_project_build(path: str) -> bool:
        parsed = PurePosixPath(path)
        return parsed == project_build or project_build in parsed.parents
    retained = fresh['retained_dependency_paths']
    checks['fresh_compile_project_cache_isolation'] = (
        str(project_build / 'lib/lean') in fresh['excluded_project_build_paths']
        and all(not is_project_build(path) for path in retained)
        and all(item['LEAN_PATH'].split(':') == [FRESH_PATH + '/objects', *retained]
                and all(path and not is_project_build(path)
                        for path in item['LEAN_PATH'].split(':'))
                for item in records[2:]))

    checker = source / CONTRACT / 'check_axioms.py'
    checks['checker_and_inventory_are_exact_frozen_versions'] = (
        sha(checker) == 'f15ec0cb1a4f2a1cf673b9501e9eb09836d4d9916da48f8b5a408a74f8543781'
        and sha(source / CONTRACT / 'expected_declarations.json') ==
        '3ea0d04bed5066ff3cdc25c1650822d3c349f307c26e477579491dab7f34a5f5'
        and len(declaration_manifest['all_declarations']) == 57)
    if not checks['checker_and_inventory_are_exact_frozen_versions']:
        raise RuntimeError('Refusing to execute a parser that differs from the frozen checker.')
    recheck_argv = [sys.executable, str(checker),
        '--stdout', str(fresh_dir / '05_contract.stdout.txt'),
        '--command', str(fresh_dir / '05_contract.command.json'),
        '--output', str(BASE / 'independent_remote_axiom_recheck.json')]
    recheck = subprocess.run(recheck_argv, cwd=BASE, capture_output=True)
    (BASE / 'independent_remote_axiom_recheck.stdout.txt').write_bytes(recheck.stdout)
    (BASE / 'independent_remote_axiom_recheck.stderr.txt').write_bytes(recheck.stderr)
    independent = read(BASE / 'independent_remote_axiom_recheck.json')
    checks['independent_57_closure_type_and_body_recheck'] = (
        recheck.returncode == 0 and independent['passed']
        and independent['actual_closure_count'] == independent['expected_closure_count'] == 57
        and independent == read(fresh_dir / 'axioms.json') == fresh['axiom_gate']
        and not independent['missing_type_prints']
        and not independent['missing_definition_body_prints'])
    (BASE / 'independent_remote_axiom_recheck.command.json').write_text(json.dumps({
        'argv': recheck_argv, 'cwd': str(BASE), 'returncode': recheck.returncode,
        'checker_sha256': sha(checker),
        'stdout_sha256': sha(BASE / 'independent_remote_axiom_recheck.stdout.txt'),
        'stderr_sha256': sha(BASE / 'independent_remote_axiom_recheck.stderr.txt'),
        'scope': 'Output parser only; no Lean or scientific control execution.'}, indent=2) + '\n')

    control_records = controls['records']
    checks['two_control_receipt_exact_commit_and_scope'] = (
        controls['git_head'] == TARGET and controls['passed']
        and controls['named_graph_count'] == 2 and controls['physical_columns'] == 3
        and [item['label'] for item in control_records] ==
        ['n190_one_receiver', 'e38_two_receivers'])
    checks['six_exact_control_fixture_hash_gates'] = (
        len(controls['frozen_inputs']) == 6
        and controls['frozen_inputs'] == read(control_dir / 'frozen_inputs.json')
        and all(item['expected'] == item['actual'] == bindings[PREFIX + name]['sha256']
                for name, item in controls['frozen_inputs'].items()))
    control_files = [
        ('n190_one_receiver', 'check_r52_draft001.py', 'r52_draft001.stdout.json'),
        ('e38_two_receivers', 'check_two_circle_v2.py', 'two_circle_v2.stdout.json')]
    comparisons = []
    for item, (label, script, expected_file) in zip(control_records, control_files):
        actual = control_dir / (label + '.stdout.json')
        expected = source / PREFIX / 'issue_review' / expected_file
        actual_script = control_dir / 'fixture' / PREFIX / 'issue_review' / script
        comparisons.append({
            'label': label, 'actual_bytes': actual.stat().st_size,
            'actual_sha256': sha(actual), 'published_expected_sha256': sha(expected),
            'byte_identical': actual.read_bytes() == expected.read_bytes(),
            'script_matches_published': sha(actual_script) ==
            bindings[PREFIX + 'issue_review/' + script]['sha256'],
            'record_checks': item['returncode'] == 0
            and item['scientific_output_byte_identical']
            and item['script_sha256'] == sha(actual_script)
            and item['stdout_sha256'] == item['expected_output_sha256'] == sha(actual)
            and item['stderr_sha256'] == sha(control_dir / (label + '.stderr.txt'))
            and not (control_dir / (label + '.stderr.txt')).read_bytes(),
        })
    checks['two_actual_control_outputs_byte_identical'] = (
        len(comparisons) == 2
        and all(item['byte_identical'] and item['script_matches_published']
                and item['record_checks'] for item in comparisons))
    checks['actual_frozen_manuscript_and_v2_fixture'] = (
        sha(control_dir / 'fixture/research/NARAYANAN_01_ROUND52.md') ==
        bindings[PREFIX + 'checkpoint/manuscript_reviewed.md']['sha256']
        and sha(control_dir / 'fixture' / PREFIX / 'mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md') ==
        bindings[PREFIX + 'mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md']['sha256'])
    (BASE / 'independent_control_byte_comparison.json').write_text(
        json.dumps(comparisons, indent=2) + '\n')
    n190 = read(control_dir / 'n190_one_receiver.stdout.json')
    e38 = read(control_dir / 'e38_two_receivers.stdout.json')
    columns = [('N190_receiver', n190['complete_receiver']),
               ('e38_short_receiver', e38['short_receiver']),
               ('e38_long_receiver', e38['long_receiver'])]
    ledger_summary = []
    for label, column in columns:
        values = {key: Fraction(column[key]) for key in
                  ['H', 'Delta', 'S0', 'SK', 'SW', 'final_load', 'final_slack']}
        valid = (values['S0'] + values['SK'] + values['SW'] == 1 - values['H']
                 and values['H'] + values['Delta'] == values['final_load']
                 and 1 - values['final_load'] == values['final_slack']
                 and all(value >= 0 for value in values.values())
                 and values['final_load'] <= 1)
        ledger_summary.append({'label': label, 'values': {key: str(value) for key, value in values.items()},
                               'ledger_identities_and_capacity': valid})
    checks['three_reported_complete_ledgers_are_self_consistent'] = (
        n190['complete_receiver']['N'] == 190 and e38['e'] == 38
        and all(item['ledger_identities_and_capacity'] for item in ledger_summary))
    (BASE / 'reported_column_ledger_check.json').write_text(
        json.dumps(ledger_summary, indent=2) + '\n')
    checks['job_log_records_actual_head_and_execution'] = (
        TARGET in log and 'Lean (version 4.36.0' in log
        and 'run_ci.py --output /tmp/narayanan-r52-fresh' in log
        and 'reproduce_controls.py --output /tmp/narayanan-r52-controls' in log
        and all(value in log for value in fresh['input_sha256'].values())
        and all(item['actual_sha256'] in log for item in comparisons))
    checks['job_log_records_actual_artifact_digest'] = download['actual_zip_sha256'] in log
    checks['artifact_scope_is_explicit'] = (
        'no encoded graph theorem' in fresh['scope']
        and 'two e=38 complete receivers' in controls['scope']
        and 'No graph-order sweep' in controls['scope'])
    summary = {
        'audited_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'target_sha': TARGET, 'tree': TREE, 'parent': PARENT,
        'run_id': RUN_ID, 'job_id': JOB_ID, 'artifact_id': artifact['id'],
        'checks': checks, 'passed': all(checks.values()),
        'failed_checks': [name for name, passed in checks.items() if not passed],
        'job_started_at': job['started_at'], 'job_completed_at': job['completed_at'],
        'actual_source_bindings': len(bindings),
        'artifact_zip_sha256': download['actual_zip_sha256'],
        'artifact_member_count': len(download['files']),
        'fresh_receipt_sha256': sha(fresh_dir / 'receipt.json'),
        'job_log_sha256': sha(BASE / 'job_145089091872.log'),
        'axiom_closure_count': independent['actual_closure_count'],
        'axioms_seen': sorted({axiom for axioms in independent['closures'].values() for axiom in axioms}),
        'control_output_comparisons': comparisons,
        'archive_object_policy': 'The published workflow excludes compiled objects. No object-presence claim is made.',
        'review_execution': 'Read immutable sources, logs and downloaded artifact; reran only the frozen output parser. No Lean or graph control rerun.',
        'scope': 'Successful remote execution of the eleven-definition/twelve-theorem finite-real contract and two named controls; no encoded graph theorem or proof of Narayanan01.Conjecture.',
    }
    (BASE / 'REMOTE_VERIFICATION.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps({key: summary[key] for key in [
        'passed', 'failed_checks', 'axiom_closure_count', 'artifact_member_count',
        'job_log_sha256', 'fresh_receipt_sha256']}, indent=2))
    return 0 if summary['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
