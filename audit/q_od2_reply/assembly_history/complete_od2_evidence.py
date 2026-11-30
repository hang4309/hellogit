from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import subprocess

B = Path('/workspace/scratch/41e6a1a96562')
R = B / 'open-math-research'
A = 'audit/q_od2_reply'
PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
cfg = json.loads((B / 'od2_release_config.json').read_text())
bindings = json.loads((B / 'od2_assembly_bindings.json').read_text())
paths = set(json.loads((B / 'od2_publication_paths.json').read_text()))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def old(rel):
    return subprocess.check_output(['git', '-C', str(R), 'show', PIN + ':' + rel])


def add(source, rel, role, expected=None):
    data = source.read_bytes()
    if expected:
        assert sha(data) == expected, str(source)
    p = R / rel
    assert rel not in paths
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
    paths.add(rel)
    bindings.append({'role': role, 'source_package': source.parent.name,
                     'source_relative': source.name, 'published_path': rel,
                     'sha256': sha(data), 'bytes': len(data)})


remote = B / 'od2_remote_prepublication.json'
assert sha(remote.read_bytes()) == cfg['remote_prepublication_sha256']
rem = json.loads(remote.read_text())
assert rem['branch']['sha'] == PIN and rem['pr5']['head_sha'] == PIN
assert all(rem['preconditions_observed'].values()) and not rem['errors']
add(remote, A + '/remote_prepublication.json', 'remote_prepublication')

replay = B / 'od2_publication_replay'
# Exact replay schema is bound after the sealed fresh verifier is received.
replay_meta = json.loads((B / 'od2_replay_binding.json').read_text())
for item in replay_meta['files']:
    assert sha((replay / item['path']).read_bytes()) == item['sha256'], item['path']
rec = json.loads((replay / replay_meta['run_record_path']).read_text())
obs = json.loads((replay / replay_meta['observations_path']).read_text())
assert replay_meta['exit_code'] == 0 and replay_meta['script_bytes_unchanged']
assert replay_meta['script_sha256'] == cfg['fresh_verifier_script_sha256']
assert replay_meta['stderr_bytes'] == 0
assert replay_meta['new_proof_counts'] == {
    'tables': 14, 'raw_operations': 158, 'within_table_rows': 102,
    'affine_pairs': 320, 'fixed_pairs': 15, 'EE_profiles': 93,
    'fixed_child_words': 9, 'conjugacies': 2, 'complete_mex': 13}
for p in sorted(replay.rglob('*')):
    if p.is_file():
        add(p, A + '/publication_replay/' + p.relative_to(replay).as_posix(), 'final_path_replay')

nav = json.loads((B / 'od2_navigation_preview_manifest.json').read_text())
nav_files = [dict(path=p, kind='navigation_preview', **meta) for p, meta in nav['outputs'].items()]
proofs = json.loads((B / 'od2_frozen_input_hashes.json').read_text())
for n in nav_files:
    assert sha((R / n['path']).read_bytes()) == n['sha256']
for name, expected in proofs.items():
    assert sha((R / 'research' / name).read_bytes()) == expected
for b in bindings:
    assert sha((R / b['published_path']).read_bytes()) == b['sha256'], b['published_path']

preservation = {}
h = (R / 'HANDOFF.md').read_bytes()
marker = '## 以下完整保留原有总交接（历史快照）'.encode()
tail = h[h.index(marker):]
assert tail == old('HANDOFF.md')[old('HANDOFF.md').index(marker):]
assert len(tail) == 17004 and sha(tail) == 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
preservation['HANDOFF_historical_suffix'] = {'bytes': len(tail), 'sha256': sha(tail), 'unchanged': True}
qpath = 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
qo, qn = old(qpath), (R / qpath).read_bytes()
start = re.compile(rb'^## 1\.', re.M)
qend = re.compile(rb'^## 36\.', re.M)
qoldbody = qo[start.search(qo).start():qend.search(qo).start()]
qnewbody = qn[start.search(qn).start():qend.search(qn).start()]
assert qoldbody == qnewbody
preservation['Q_sections_1_to_35'] = {'unchanged': True, 'bytes': len(qoldbody), 'sha256': sha(qoldbody)}
assert len(re.findall(rb'^## 37\. Research hygiene', qn, re.M)) == 1
op = 'research/CRIM4_Q_D4_O_TWO_REDUCTION.md'
o_old_rest = old(op).split(b'\n', 1)[1]
assert (R / op).read_bytes().endswith(o_old_rest)
preservation['O_previous_headers_and_body'] = {'unchanged': True, 'bytes': len(o_old_rest), 'sha256': sha(o_old_rest)}
pp = 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
po, pn = old(pp), (R / pp).read_bytes()
assert po[po.index(b'**Status:**'):] == pn[pn.index(b'**Status:**'):]
preservation['original_parent_body'] = {'unchanged': True, 'sha256': sha(po[po.index(b'**Status:**'):])}
plan = 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
plo, pln = old(plan), (R / plan).read_bytes()
mark = b'### Current Q checkpoint:'
assert plo[:plo.index(mark)] == pln[:pln.index(mark)]
preservation['proof_plan_prefix'] = {'unchanged': True, 'sha256': sha(plo[:plo.index(mark)])}

modified = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--name-only'], text=True).splitlines())
assert modified == {i['path'] for i in nav_files}, modified
untracked = set(subprocess.check_output(['git', '-C', str(R), 'ls-files', '--others', '--exclude-standard'], text=True).splitlines())
assert untracked == paths - modified, (untracked - paths, paths - modified - untracked)

checks = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'input_commit': PIN,
    'branch': 'crim4-staircase-sg-20261129',
    'proof_sha256_verified': proofs,
    'navigation_matches_reviewed_preview': nav_files,
    'evidence_bindings_checked': len(bindings),
    'role_package_manifests_verified': {p['destination']: {
        'manifest_sha256': p['manifest_sha256'], 'covered_files': p['covered_files']}
        for p in cfg['packages']},
    'final_path_replay': replay_meta,
    'preservation': preservation,
    'remote_prepublication': {'path': A + '/remote_prepublication.json',
        'sha256': sha(remote.read_bytes()), 'checked_at_utc': rem['checked_at_utc'],
        'all_preconditions_observed': True, 'gmail_accessible': rem['gmail']['accessible'],
        'gmail_incremental_matches': rem['gmail']['result_count']},
    'tracked_changes': sorted(modified),
    'publication_state': 'Prepublication observations only. Ref, resulting commit and final tree are confirmed after creation; no upload is assumed here.',
    'final_navigation': 'The separate navigation_postassembly.md records its actual independent inspection.',
}
checks_path = B / 'od2_publication_checks.json'
checks_path.write_text(json.dumps(checks, ensure_ascii=False, indent=2) + '\n')
add(checks_path, A + '/publication_checks.json', 'publication_checks')

(B / 'od2_assembly_bindings.json').write_text(json.dumps(bindings, ensure_ascii=False, indent=2) + '\n')
(B / 'od2_publication_paths.json').write_text(json.dumps(sorted(paths), indent=2) + '\n')
print(json.dumps({'assembled_files_before_navigation_and_index': len(paths),
    'bindings_checked': len(bindings), 'replay_exit': replay_meta['exit_code'],
    'tracked_changes': sorted(modified), 'preservation': preservation}, indent=2))
