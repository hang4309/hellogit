from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess
import sys

B = Path('/workspace/scratch/bd9537b63cd9')
R = Path('/workspace/scratch/41e6a1a96562/open-math-research')
P = R / 'audit/q_original_d3_a_retirement'
PIN = 'afde3ffa4f9a7a2ece4b8443ca409950665c5148'
C = json.loads((B / 'a_retirement_assembly_configuration.json').read_text())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def copy(src, dst):
    assert not dst.exists(), str(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    assert sha(src) == sha(dst)

assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R).decode().strip() == PIN
assert not subprocess.check_output(['git', 'status', '--porcelain'], cwd=R)
assert not P.exists()
for item in C['copy_records']:
    assert sha(B / item['source']) == item['sha256'], item['source']
assert sha(B / 'a_retirement_navigation_preview/manifest.json') == C['navigation_manifest_sha256']
assert sha(B / 'a_retirement_audit_body.md') == C['audit_body_sha256']
for item in C['proofs']:
    assert sha(B / item['source']) == item['sha256']

# Copy only the explicit frozen file registry. Exploration is not an input.
for item in C['copy_records']:
    copy(B / item['source'], P / item['destination'])
for item in C['proofs']:
    copy(B / item['source'], R / 'research' / item['name'])
nav = B / 'a_retirement_navigation_preview'
nav_manifest = json.loads((nav / 'manifest.json').read_text())
for item in nav_manifest['files']:
    data = (nav / item['path']).read_bytes()
    assert hashlib.sha256(data).hexdigest() == item['sha256']
    old = subprocess.check_output(['git', 'show', PIN + ':' + item['path']], cwd=R)
    assert data[-len(old):] == old
    (R / item['path']).write_bytes(data)

for item in C['historical_proofs']:
    data = subprocess.check_output(['git', 'show', PIN + ':research/' + item['name']], cwd=R)
    assert hashlib.sha256(data).hexdigest() == item['sha256']
    dest = P / 'provenance/historical_proofs' / item['name']
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
copy(Path(__file__), P / 'provenance/assembly_program.py')
copy(B / 'a_retirement_assembly_configuration.json', P / 'provenance/assembly_configuration.json')

def differences(a, b, path='$'):
    if type(a) is not type(b):
        return [path]
    if isinstance(a, dict):
        paths = []
        for key in sorted(set(a) | set(b)):
            paths += [path + '.' + key] if key not in a or key not in b else differences(a[key], b[key], path + '.' + key)
        return paths
    if isinstance(a, list):
        if len(a) != len(b):
            return [path]
        paths = []
        for i, (x, y) in enumerate(zip(a, b)):
            paths += differences(x, y, f'{path}[{i}]')
        return paths
    return [] if a == b else [path]

replay_records = []
for spec in C['replays']:
    out = P / 'publication_replays' / spec['label']
    out.mkdir(parents=True, exist_ok=False)
    program = P / spec['program']
    evidence = out / 'evidence.json'
    assert sha(program) == spec['program_sha256']
    argv = [sys.executable, '-B', str(program), '--repo', str(R), '--proof-dir', str(R / 'research'), '--output', str(evidence)]
    copy(program, out / 'checker.before.py')
    copy(Path(__file__), out / 'assembler.before.py')
    input_hashes = {}
    for name in spec['proof_names']:
        copy(R / 'research' / name, out / ('input.' + name))
        input_hashes[name] = sha(R / 'research' / name)
    receipt = {'purpose': 'One publication-path replay of this unchanged fresh program; not another independent review', 'started_utc': now(), 'argv': argv, 'cwd': str(R), 'program_sha256_before': sha(program), 'assembler_sha256_before': sha(Path(__file__)), 'input_proof_sha256_before': input_hashes}
    write_json(out / 'pre_execution.json', receipt)
    run = subprocess.run(argv, cwd=R, capture_output=True)
    (out / 'stdout.txt').write_bytes(run.stdout)
    (out / 'stderr.txt').write_bytes(run.stderr)
    copy(program, out / 'checker.after.py')
    copy(Path(__file__), out / 'assembler.after.py')
    receipt.update({'ended_utc': now(), 'exit_code': run.returncode, 'program_sha256_after': sha(program), 'assembler_sha256_after': sha(Path(__file__)), 'stdout_sha256': sha(out / 'stdout.txt'), 'stderr_sha256': sha(out / 'stderr.txt'), 'input_proof_sha256_after': {name: sha(R / 'research' / name) for name in spec['proof_names']}})
    original = json.loads((P / spec['accepted_evidence']).read_text())
    actual = json.loads(evidence.read_text()) if evidence.exists() else {}
    changed = differences(original, actual)
    allowed = spec['permitted_metadata_roots']
    permitted = lambda key: any(key == a or key.startswith(a + '.') or key.startswith(a + '[') for a in allowed)
    receipt.update({'accepted_evidence': spec['accepted_evidence'], 'accepted_evidence_sha256': sha(P / spec['accepted_evidence']), 'replay_evidence_sha256': sha(evidence) if evidence.exists() else None, 'changed_json_paths': changed, 'permitted_metadata_roots': allowed, 'all_stable_fields_equal': bool(actual) and all(permitted(key) for key in changed), 'program_unchanged': receipt['program_sha256_before'] == receipt['program_sha256_after'] == spec['program_sha256'], 'assembler_unchanged': receipt['assembler_sha256_before'] == receipt['assembler_sha256_after'], 'proofs_unchanged': input_hashes == receipt['input_proof_sha256_after']})
    write_json(out / 'execution.json', receipt)
    assert run.returncode == 0 and not run.stderr and receipt['all_stable_fields_equal'] and receipt['program_unchanged'] and receipt['assembler_unchanged'] and receipt['proofs_unchanged'], receipt
    replay_records.append({'label': spec['label'], 'receipt': str((out / 'execution.json').relative_to(P)), 'receipt_sha256': sha(out / 'execution.json'), 'accepted_evidence': spec['accepted_evidence'], 'replay_evidence': str(evidence.relative_to(P)), 'all_stable_fields_equal': True, 'exit_code': 0})

body = (B / 'a_retirement_audit_body.md').read_text()
body += '\n## Frozen independent decisions and actual assembly evidence\n\n'
body += C['independent_acceptance_paragraph'] + '\n\n'
body += '| Evidence | SHA-256 |\n|---|---|\n'
for label, path in C['evidence_table']:
    body += f'| [{label}](q_original_d3_a_retirement/{path}) | `{sha(P / path)}` |\n'
body += '\nBoth final-path replays exited 0 with empty stderr. Their unchanged program bytes, frozen proof hashes, fixed-source bindings and every stable mathematical field match the respective accepted run. The whole-file evidence hashes differ because their actual execution paths and timestamps differ; each receipt records every changed field and its permitted metadata root. These are two assembly replays of two separately accepted programs, not two more independent reviews.\n\n'
for item in replay_records:
    body += f'- [{item["label"]} replay receipt](q_original_d3_a_retirement/{item["receipt"]}), SHA-256 `{item["receipt_sha256"]}`.\n'
body += '\nThe [acceptance gate](q_original_d3_a_retirement/acceptance_gate.json), [reproduction README](q_original_d3_a_retirement/README.md) and repository-root [SHA-256 manifest](q_original_d3_a_retirement/SHA256SUMS.txt) bind the prepared package. The manifest excludes itself. The [exact independently reviewed aggregate body](q_original_d3_a_retirement/provenance/aggregate_body_reviewed.txt) is preserved separately; this appended section attaches later actual report identities and replay receipts.\n'
(R / 'audit/CRIM4_Q_ORIGINAL_D3_A_RETIREMENT_REVIEW.md').write_text(body)

gate = {
    'status': 'Accepted within stated old-contract and evidence boundaries; assembled and replayed, not a remote publication receipt',
    'fixed_source_commit': PIN,
    'proofs': [{'path': 'research/' + x['name'], 'sha256': sha(R / 'research' / x['name'])} for x in C['proofs']],
    'independent_reports': [{'path': p, 'sha256': sha(P / p)} for p in C['independent_reports']],
    'scope_boundaries': C['scope_boundaries'],
    'navigation': nav_manifest,
    'counts': {'complete_tables': 7, 'raw_operations': 89, 'within_table_rows': 70, 'affine_pairs': 331, 'variable_EE_profiles': 68, 'fixed_child_words': 2, 'specified_edges': 25, 'fixed_conjugacies': 2, 'new_exact_positive_families': 6, 'conditional_reductions': 1, 'new_original_parent_closures': 0},
    'counting_note': 'Sums are within the seven manuscript tables. Supplemental orientation and old-A witness checks are separately recorded, not added. No full Y or Z table is accepted.',
    'accepted_mathematics': ['R=(2,0,0,1,0,d)=1 for odd d>=3, with actual R3 base and table only odd d>=5', 'S=(1,1,0,0,1,1,d)=1 for positive odd d, with actual S1 base', 'V=(1,1,0,0,1,1,d,2)=2 for odd d>=3', 'A=(1,1,0,0,1,1,d,1,1)>=3 for odd d>=3; A=2 route retired', 'B=(2,0,1,1,1,d,0)=1 and T=(2,0,1,1,1,d,1,0)=1 for odd d>=3', 'H=(1,0,0,1,0,0,d,1,0)=1 for odd d>=3', 'For odd d>=3, G(U)=1 iff G(J)!=1 and G(E)!=1, with U=(1,0,0,1,1,1,d,1,0), J=(1,0,0,2,1,d,1,0), E=(1,0,0,1,1,d+1,1,0)'],
    'retained_prior_results': ['F=(1,0,0,0,1,1,d,1)=2 for positive odd d', 'A-D2 child (1,0,0,0,1,1,d,1,1)!=2 for odd d>=3', 'Historical conditional A equivalences remain true; their no-two conjunction is false because V=2'],
    'unproved': ['G(J)!=1', 'G(E)!=1', 'G(U)=1', 'G(U)!=2', 'G(Z)=2 for Z=(1,1,0,1,1,1,d,1,0)', 'exact A=4', 'exact original D3 child Y value', 'C2=1', 'A1=2', 'original D3 closure', 'original-parent equality', 'general Q', 'staircase formula', 'Lean formalization'],
    'next_obligation': {'tuple': '(1,0,0,2,1,d,1,0)', 'domain': 'odd d>=3', 'claim_to_investigate': 'G!=1', 'second_open_condition': 'G(1,0,0,1,1,d+1,1,0)!=1', 'limitation': 'Both would prove U=1. This does not claim U=1 is necessary to prove U!=2.'},
    'ledger': {'odd_d_ge_5': '15/18', 'd_3': '14/18'},
    'publication_replays': replay_records,
    'publication_constraints': {'branch': 'crim4-staircase-sg-20261129', 'PR': 5, 'draft': True, 'no_merge': True, 'no_base_sync': True, 'main_unchanged': 'f82d7321cad795548e12c22adcfe503092250e91', 'skip_ci': True, 'expected_parent': PIN}
}
write_json(P / 'acceptance_gate.json', gate)
readme = '''# Q: A=2 route retirement and terminal supports

Read [the aggregate audit](../CRIM4_Q_ORIGINAL_D3_A_RETIREMENT_REVIEW.md)
and its separate independent reports. The A-M89 value-two obstruction
proves A>=3 on every odd d>=3 and retires that proposed route. Old F=2
and its A-D2 exclusion remain valid. New B/T/H supports advance original
D3's terminal D9 candidate Z; its D2 child U has an exact-one criterion
with two open conditions J!=1 and E!=1. U=1, U!=2, Z=2 and original D3
closure are not proved. The parent ledger stays 15/18 (odd d>=5), 14/18
(d=3), with zero new parent closures.

`reviewer/` preserves three separate mathematical programs and original
runs, plus the separately frozen navigation review. `verifier_main/`
covers the first two manuscripts; `verifier_terminal_d2/` independently
covers the third. All their original evidence is preserved, including
the second verifier's explicitly documented early source-reading failure
with unknown historical timing fields left unknown. `author/` is provenance
only. The B/T and H/U author packages use explicit whitelists; exploratory
candidate tables are not included or counted as accepted proofs.

`publication_replays/` contains one actual final-path replay per frozen
fresh program. These are assembly evidence, not additional independent
reviews. Actual timestamps and paths legitimately differ; receipts compare
all other fields and bind the unchanged scripts and proof inputs.

## Reproduce the accepted mathematical checks

Use a checkout containing fixed commit
`afde3ffa4f9a7a2ece4b8443ca409950665c5148`, and new output filenames:

```bash
python -B audit/q_original_d3_a_retirement/verifier_main/fresh_check.py \\
  --repo . --proof-dir research --output /tmp/q-retirement-main-new.json
python -B audit/q_original_d3_a_retirement/verifier_terminal_d2/scripts/verify_terminal_d2_v1.py \\
  --repo . --proof-dir research --output /tmp/q-terminal-d2-new.json
```

The programs use standard-library affine checks, literal DFA data and
fixed-pin git reads. They do not execute the historical checker, evaluate
SG recursively or sweep parameter values. Mathematical mex and dependency
logic are separately reviewed in the reports; this is not proof-assistant
formalization or a new proof of every transitive old contract.

The older A and F research documents now have current-status prefixes.
Their exact original bytes are retained flat under
`provenance/historical_proofs/`. Historical hash-bound replays must use
that directory (or the original fixed-commit contents) as their proof
directory, not the newly prefixed current research documents. The old
historical runs were not rerun or relabeled here.

`provenance/` includes the actual prior afde3ffa publication receipt,
sanitized external checks, public issue #18, reviewed navigation and
aggregate bytes, and the assembly file registry. No personal email body
or mailbox identifier is included. The gate and SHA-256 manifest describe
the prepared package and do not prefill their own future commit SHA.
'''
(P / 'README.md').write_text(readme)
print(json.dumps({'assembled': True, 'package_files': sum(x.is_file() for x in P.rglob('*')), 'publication_replays': replay_records, 'next': gate['next_obligation']}, ensure_ascii=False, indent=2))
