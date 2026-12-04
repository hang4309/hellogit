#!/usr/bin/env python3
"""Read-only Phase B receipt/scope checks; does not execute Lean or graph controls."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[5]
BASE = 'audit/narayanan01/round52'
OUT = ROOT / BASE / 'issue_review/final_integration'
seen = {}
checks = {}


def read(name):
    p = Path(name)
    if not p.is_absolute():
        p = ROOT / p
    key = str(p.relative_to(ROOT))
    data = p.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if key in seen:
        assert seen[key] == digest, ('input changed while reviewing', key)
    seen[key] = digest
    return data


def js(name):
    return json.loads(read(name))


def require(name, condition):
    checks[name] = bool(condition)
    assert condition, name


def seal(name, expected_count):
    rows = []
    for line in read(name).decode().splitlines():
        digest, rel = line.split('  ', 1)
        actual = hashlib.sha256(read(rel)).hexdigest()
        rows.append({'path': rel, 'expected': digest, 'actual': actual})
    require(name + ': intact', len(rows) == expected_count and
            all(x['expected'] == x['actual'] for x in rows))
    return {'count': len(rows), 'all_match': True}


pre = js(BASE + '/integration_prepublication.json')
for name, expected in pre['current_files'].items():
    require('delivered ' + name, hashlib.sha256(read(name)).hexdigest() == expected)
require('Phase B initial handoff hashes stable', all(
    hashlib.sha256(read(line.split('  ', 1)[1])).hexdigest() == line.split('  ', 1)[0]
    for line in read(OUT / 'PHASE_B_INPUT_SHA256SUMS.txt').decode().splitlines()))

before = read(OUT / 'manuscript_reviewed.md').decode()
after = read('research/NARAYANAN_01_ROUND52.md').decode()
heading15 = '## 15. Precise formalization boundary and publication status'
heading16 = '## 16. FIRST remaining obligation'
require('manuscript before section 15 unchanged',
        before.split(heading15)[0] == after.split(heading15)[0])
require('manuscript from section 16 unchanged',
        before.split(heading16)[1] == after.split(heading16)[1])
diff = ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
               fromfile='phase_a_manuscript_reviewed.md', tofile='phase_b_current.md'))

seals = {
    'original_review': seal(BASE + '/issue_review/DELIVERY_SHA256SUMS.txt', 33),
    'phase_a': seal(BASE + '/issue_review/final_integration/PHASE_A_SHA256SUMS.txt', 18),
}
tails = {}
initial = 'fccb4745e281890f633c8ed183102ac2fa7dbec9'
for name, marker, field in [
    ('HANDOFF.md', b'# ROUND51 resumed handoff', 'historical_handoff_tail_sha256'),
    ('research/NARAYANAN_01_STATUS.md', b'# ROUND51 resumed live status',
     'historical_status_tail_sha256'),
]:
    current = read(name)
    tail = current[current.index(marker):]
    historical = subprocess.check_output(['git', 'show', initial + ':' + name], cwd=ROOT)
    digest = hashlib.sha256(tail).hexdigest()
    require(name + ': historical suffix byte identical', tail == historical)
    require(name + ': historical suffix receipt matches', digest == pre[field])
    tails[name] = {'source_commit': initial, 'sha256': digest, 'byte_identical': True}

fc = BASE + '/formal_contract'
run = fc + '/verification_runs/attempt01'
summary = js(fc + '/verification_summary.json')
receipt = js(run + '/receipt.json')
gate = js(run + '/axioms.json')
manifest = js(fc + '/expected_declarations.json')
require('verifier report successful', summary['passed'] and all(summary['checks'].values()))
for field, path in [
    ('fresh_receipt_sha256', run + '/receipt.json'),
    ('contract_stdout_sha256', run + '/05_contract.stdout.txt'),
    ('axiom_gate_result_sha256', run + '/axioms.json'),
    ('runner_sha256', BASE + '/run_ci.py'),
    ('freeze_receipt_sha256', fc + '/freeze_receipt.json'),
    ('implementation_sha256', 'Narayanan52MixedProfiles.lean'),
]:
    require('summary binds ' + field, hashlib.sha256(read(path)).hexdigest() == summary[field])

expected_names = ['00a_lean_version', '00b_lean_prefix', '01_r50', '02_r51',
                  '03_r52', '04_definitions', '05_contract', '06_axiom_gate']
require('exact recorded execution inventory',
        [x['name'] for x in receipt['records']] == expected_names)
commands = []
for recorded in receipt['records']:
    name = recorded['name']
    command = js(run + '/' + name + '.command.json')
    require(name + ': command receipt equals execution receipt', command == recorded)
    counts = {}
    for stream in ['stdout', 'stderr']:
        data = read(run + '/' + name + '.' + stream + '.txt')
        require(name + ': ' + stream + ' hash bound',
                hashlib.sha256(data).hexdigest() == recorded[stream + '_sha256'])
        counts[stream + '_bytes'] = len(data)
    require(name + ': successful and empty stderr', recorded['returncode'] == 0 and
            counts['stderr_bytes'] == 0)
    entry = {'name': name, 'returncode': recorded['returncode'], **counts}
    require(name + ': counts match verifier summary',
            entry == next(x for x in summary['commands'] if x['name'] == name))
    commands.append(entry)

for name, hashes in receipt['frozen_input_hashes'].items():
    require('frozen input remains ' + name,
            hashlib.sha256(read(name)).hexdigest() == hashes['expected'] == hashes['actual'])
for name, expected in receipt['input_sha256'].items():
    require('compiled source remains ' + name, hashlib.sha256(read(name)).hexdigest() == expected)
for name, expected in receipt['snapshot_sha256'].items():
    require('compiled snapshot remains ' + name,
            hashlib.sha256(read(run + '/sources/' + name)).hexdigest() == expected)
require('original frozen wrappers directly compiled',
        receipt['snapshot_sha256']['FrozenContract.lean'] ==
        receipt['frozen_input_hashes'][fc + '/FrozenContract.lean']['expected'])
require('five snapshot hashes equal their delivered sources', all(
    receipt['snapshot_sha256'][Path(name).name] == expected
    for name, expected in receipt['input_sha256'].items()))
require('fresh source receipts report stability', receipt['project_objects_initially_empty'] and
        receipt['source_inputs_unchanged_during_run'] and
        receipt['input_sha256'] == receipt['original_source_sha256_after'])
require('all nine dependency revisions match', len(receipt['dependency_inventory']) == 9 and
        all(x['matches'] and x['expected_revision'] == x['actual_revision']
            for x in receipt['dependency_inventory']))
require('normal project objects excluded from Lean path', all(
    x not in receipt['LEAN_PATH'].split(':') for x in receipt['excluded_project_build_paths']))

raw = read(run + '/05_contract.stdout.txt').decode()
raw_closures = re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]*)\]", raw)
closure_map = {name: [a.strip() for a in axioms.split(',') if a.strip()]
               for name, axioms in raw_closures}
require('actual exact 57 unique closure names', len(raw_closures) == len(closure_map) == 57 and
        set(closure_map) == set(manifest['all_declarations']))
require('actual closures equal gate records', closure_map == gate['closures'])
axioms = sorted({a for names in closure_map.values() for a in names})
require('actual axiom union exactly standard three',
        axioms == ['Classical.choice', 'Quot.sound', 'propext'])
defs = manifest['public_definitions'] + manifest['independent_definitions']
types_present = [name for name in manifest['all_declarations'] if re.search(
    r'^' + re.escape(name) + r'(?:\.\{[^}]+\})?(?=\s|:)', raw, re.M)]
bodies_present = [name for name in defs if re.search(
    r'^def ' + re.escape(name) + r'(?:\.\{[^}]+\})?\s*:', raw, re.M)]
require('all 57 declaration types actually printed', len(types_present) == 57)
require('all 22 definition bodies actually printed', len(bodies_present) == 22)
require('original public inventory retained',
        len(manifest['public_definitions']) == 11 and
        len(manifest['public_theorems']) == 12 and
        len(manifest['rfl_equalities']) == 11 and len(manifest['full_typed_wrappers']) == 12)
base = receipt['git_head']
tree = subprocess.check_output(['git', 'ls-tree', '--name-only', base,
                               'Narayanan52MixedProfiles.lean'], cwd=ROOT)
require('R52 module absent from execution checkout base', not tree.strip() and
        not summary['implementation_present_in_base_commit'])
require('checkout base consistently attributed',
        base == '2992c94715d74d5e49a5c6c27bec47fa45407da3' == summary['base_git_head'])

result = {
    'scope': 'Phase B review of publication wording, unchanged mathematics, and verifier receipts. '
             'No Lean compilation, axiom gate, or graph control was rerun by this reviewer.',
    'passed': all(checks.values()), 'checks': checks,
    'publication_file_sha256': pre['current_files'], 'seals': seals,
    'historical_suffixes': tails, 'actual_command_receipts': commands,
    'actual_definition_bodies': len(bodies_present),
    'actual_declaration_types': len(types_present), 'actual_closures': len(raw_closures),
    'actual_axiom_union': axioms, 'input_sha256': dict(sorted(seen.items())),
}
with (OUT / 'phase_b_checks.json').open('x') as f:
    json.dump(result, f, indent=2, ensure_ascii=False)
    f.write('\n')
with (OUT / 'phase_b_manuscript.diff').open('x') as f:
    f.write(diff)
print(json.dumps({'passed': result['passed'], 'check_count': len(checks),
                  'input_count': len(seen), 'seals': seals,
                  'actual_closures': 57, 'actual_definition_bodies': 22,
                  'actual_axiom_union': axioms}, indent=2))
