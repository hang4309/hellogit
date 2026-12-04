#!/usr/bin/env python3
"""Read-only audit of downloaded R51 CI evidence; does not run Lean or the witness."""
from pathlib import Path, PurePosixPath
import datetime as dt
import hashlib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE / 'remote_9882c517'
TARGET = '9882c517fb5946e292169329d423a19a77a038b0'
RUN_ID = 47335992747
JOB_ID = 145051370771
ARTIFACT_ID = 15840603882

def read(path):
    return json.loads(path.read_text())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def payload(name):
    obj = read(BASE / name)['structuredContent']
    return json.loads(obj['content']) if 'content' in obj else obj

run = payload('035_run_completed.envelope.json')
commit = payload('004_commit.envelope.json')
jobs = payload('043_full_jobs.envelope.json')['jobs']
job = next(j for j in jobs if j['id'] == JOB_ID)
artifacts = payload('032_artifacts_poll.envelope.json')['artifacts']
artifact = next(a for a in artifacts if a['id'] == ARTIFACT_ID)
download = read(BASE / 'artifact_download_receipt.json')
sources = {row['path']: row for row in read(BASE / 'source_bindings.json')}
fresh_dir = BASE / 'artifact/narayanan-r51-fresh'
fresh = read(fresh_dir / 'receipt.json')
replay_dir = BASE / 'artifact/narayanan-r51-witness'
replay = read(replay_dir / 'replay_receipt.json')
comparisons = read(BASE / 'independent_four_ledger_comparison.json')
log = (BASE / 'job_145051370771.log').read_text()
checks = {}
checks['exact_commit_tree_parent'] = (
    commit['sha'] == TARGET
    and commit['commit']['tree']['sha'] == 'bcab01b60d2440ccb3681828e71d9ea99314a16d'
    and [p['sha'] for p in commit['parents']] == ['342bd92dd00871d880482a2ad67ae71cb1bcff34'])
checks['exact_run_binding_and_success'] = (
    run['id'] == RUN_ID and run['head_sha'] == TARGET and run['event'] == 'push'
    and run['head_branch'] == 'narayanan-01-20261201'
    and run['path'] == '.github/workflows/narayanan-round51.yml'
    and run['run_attempt'] == 1 and run['status'] == 'completed' and run['conclusion'] == 'success')
checks['exact_job_binding_and_all_steps_success'] = (
    job['run_id'] == RUN_ID and job['head_sha'] == TARGET
    and job['status'] == 'completed' and job['conclusion'] == 'success'
    and len(job['steps']) == 10
    and all(s['status'] == 'completed' and s['conclusion'] == 'success' for s in job['steps']))
checks['artifact_binding_and_digest'] = (
    artifact['workflow_run']['id'] == RUN_ID
    and artifact['workflow_run']['head_sha'] == TARGET
    and artifact['name'] == 'narayanan-r51-' + TARGET
    and not artifact['expired']
    and artifact['size_in_bytes'] == download['downloaded_bytes'] == 841241
    and artifact['digest'] == 'sha256:' + download['actual_zip_sha256']
    and download['github_digest_matches'])
checks['artifact_member_hashes'] = all(
    sha(BASE / 'artifact' / member['path']) == member['sha256']
    for member in download['files'])

expected_modules = ['Narayanan50CoupledRestoration', 'Narayanan51ShiftedRoot',
                    'IndependentDefinitions', 'FrozenContractAdapter']
expected_names = ['01_r50', '02_r51', '03_definitions', '04_contract', '05_axiom_gate']
records = fresh['records']
checks['fresh_receipt_binding'] = (fresh['git_head'] == TARGET and fresh['passed']
    and fresh['project_objects_initially_empty'] is True
    and [r['name'] for r in records] == expected_names)
checks['four_explicit_source_compiles'] = all(
    record['returncode'] == 0
    and record['argv'][0].endswith('/leanprover--lean4---v4.36.0/bin/lean')
    and record['argv'][1] == '-o'
    and record['argv'][2] == '/tmp/narayanan-r51-fresh/objects/' + module + '.olean'
    and record['argv'][3].endswith('/' + module + '.lean')
    for record, module in zip(records[:4], expected_modules))
checks['axiom_gate_command_succeeded'] = (records[4]['returncode'] == 0
    and records[4]['argv'][1].endswith('/formal_audit/new_contract/check_axioms.py'))
checks['all_command_files_and_output_hashes'] = all(
    read(fresh_dir / (r['name'] + '.command.json')) == {k: v for k, v in r.items() if k != 'name'}
    and sha(fresh_dir / (r['name'] + '.stdout.txt')) == r['stdout_sha256']
    and sha(fresh_dir / (r['name'] + '.stderr.txt')) == r['stderr_sha256']
    and not (fresh_dir / (r['name'] + '.stderr.txt')).read_bytes()
    for r in records)
checks['compiled_input_hashes_match_exact_published_sources'] = all(
    p in sources and sources[p]['sha256'] == h for p, h in fresh['input_sha256'].items())

gate = fresh['frozen_input_hashes']
checks['six_frozen_hash_gates'] = (len(gate) == 6
    and gate == read(fresh_dir / 'frozen_input_hashes.json')
    and all(p in sources and row['actual'] == row['expected'] == sources[p]['sha256']
            for p, row in gate.items()))
project_root = PurePosixPath(records[0]['cwd'])
project_build = project_root / '.lake/build'
def excluded(path):
    path = PurePosixPath(path)
    return path == project_build or project_build in path.parents
checks['current_project_cache_excluded'] = (
    fresh['removed_project_build_paths'] == [str(project_build / 'lib/lean')]
    and all(not excluded(p) for p in fresh['retained_dependency_paths'])
    and all(r['LEAN_PATH'].split(':')[0] == '/tmp/narayanan-r51-fresh/objects'
            and r['LEAN_PATH'].split(':')[1:] == fresh['retained_dependency_paths']
            and all(p and not excluded(p) for p in r['LEAN_PATH'].split(':'))
            for r in records))
checks['four_expected_project_objects_present'] = (
    sorted(p.name for p in (fresh_dir / 'objects').iterdir())
    == sorted(m + '.olean' for m in expected_modules))

checker_relative = 'audit/narayanan01/round51_resumed/formal_audit/new_contract/check_axioms.py'
checker = BASE / 'sources' / checker_relative
checks['checker_source_is_frozen_version'] = sha(checker) == (
    'b9f5eed2742d04fc22e93814a173504552553063b3c588443607ceee03cfcfb2')
recheck_argv = [sys.executable, str(checker), '--stdout', str(fresh_dir / '04_contract.stdout.txt'),
    '--command', str(fresh_dir / '04_contract.command.json'),
    '--output', str(BASE / 'independent_remote_axiom_recheck.json')]
recheck = subprocess.run(recheck_argv, capture_output=True)
(BASE / 'independent_remote_axiom_recheck.stdout.txt').write_bytes(recheck.stdout)
(BASE / 'independent_remote_axiom_recheck.stderr.txt').write_bytes(recheck.stderr)
independent_axioms = read(BASE / 'independent_remote_axiom_recheck.json')
checks['independent_28_axiom_recheck'] = (recheck.returncode == 0
    and independent_axioms['passed'] and independent_axioms['actual_closure_count'] == 28
    and independent_axioms == read(fresh_dir / 'axioms.json'))

checks['replay_source_hash_and_actual_status'] = (
    replay['passed'] and replay['returncode'] == 0 and replay['source_equals_frozen']
    and not (replay_dir / 'stderr.txt').read_bytes()
    and replay['source_sha256_before'] == replay['source_sha256_after']
    == sha(replay_dir / 'independent_control.py')
    == sources['audit/narayanan01/round51_resumed/candidate_review/independent_control.py']['sha256'])
checks['four_actual_decoded_ledgers_match_exact_commit'] = (
    len(comparisons) == len(replay['comparisons']) == 4
    and all(row['remote_ref'] == TARGET and row['git_blob_identity_matches'] and row['decoded_equal']
            and row['decoded_sha256'] == replay['comparisons'][row['file']]['frozen_decoded_sha256']
            == replay['comparisons'][row['file']]['replayed_decoded_sha256']
            and replay['comparisons'][row['file']]['decoded_equal']
            for row in comparisons))
checks['job_log_records_head_version_and_fresh_gate'] = (
    TARGET in log and 'Lean (version 4.36.0' in log
    and 'run_ci.py --output /tmp/narayanan-r51-fresh' in log
    and '"commands": 5' in log and '"passed": true' in log
    and all(h in log for h in fresh['input_sha256'].values()))
checks['job_log_records_artifact_digest'] = download['actual_zip_sha256'] in log
checks['artifact_scope_is_explicit'] = (
    'no encoded graph theorem' in fresh['scope']
    and 'Only the named N=60' in replay['scope'])

summary = {
    'audited_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
    'target_sha': TARGET, 'run_id': RUN_ID, 'job_id': JOB_ID, 'artifact_id': ARTIFACT_ID,
    'checks': checks, 'passed': all(checks.values()),
    'failed_checks': [name for name, result in checks.items() if not result],
    'run_started_at': job['started_at'], 'job_completed_at': job['completed_at'],
    'artifact_zip_sha256': download['actual_zip_sha256'],
    'artifact_member_count': len(download['files']),
    'fresh_receipt_sha256': sha(fresh_dir / 'receipt.json'),
    'job_log_sha256': sha(BASE / 'job_145051370771.log'),
    'axiom_closure_count': independent_axioms['actual_closure_count'],
    'axioms_seen': sorted({a for closure in independent_axioms['closures'].values() for a in closure}),
    'frozen_gate_count': len(gate),
    'cache_boundary': 'lean-action restored the parent-checkpoint Lake cache and fetched mathlib cache; the later direct four-module source compilation explicitly excluded the current project build path.',
    'nonblocking_log_observations': ['Lake cache-save reservation failed because another job could be creating that key; all verification and artifact steps still succeeded.'],
    'scope': 'Remote proof of successful execution of the seven-definition/seven-theorem finite/real interface and the named N=60 replay, not a kernel graph theorem or the original conjecture.',
    'review_execution': 'Only read published sources/logs/artifacts and reran the frozen output-parser; did not rerun Lean or the witness locally.'}
(BASE / 'REMOTE_VERIFICATION.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps({key: summary[key] for key in ['passed', 'failed_checks', 'axiom_closure_count',
    'frozen_gate_count', 'artifact_member_count', 'job_log_sha256', 'fresh_receipt_sha256']}, indent=2))
raise SystemExit(0 if summary['passed'] else 1)
