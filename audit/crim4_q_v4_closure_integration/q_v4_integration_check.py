from pathlib import Path
import ast
import hashlib
import json
import posixpath
import re
import shlex
import subprocess
import urllib.parse

ROOT = Path('/workspace/scratch/261f044369bd')
FINAL = ROOT / 'q_v4_final'
REPO = ROOT / 'open-math-research'
FIXED = '064d7b7d2f1e389a07e329b8e4357ba1e5895bed'
INDEX = 'audit/CRIM4_Q_V4_CLOSURE_REVIEW.md'
FRESH = FINAL / 'audit/crim4_q_v4_closure_fresh'
REVIEWER = FINAL / 'audit/crim4_q_v4_closure_reviewer'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def checked(path, expected=None):
    data = path.read_bytes()
    actual = sha(data)
    if expected is not None:
        assert actual == expected, (str(path), actual, expected)
    return data

def git_bytes(path):
    return subprocess.check_output(['git', 'show', FIXED + ':' + path], cwd=REPO)

index_bytes = checked(FINAL / INDEX, '8376877f6c9d6dcac702dc34efdde628d66932612ebf012452a82eab914f57a3')
index = index_bytes.decode()
manifest_path = FINAL / 'audit/crim4_q_v4_closure_integration/archived_records.json'
manifest_bytes = checked(manifest_path, 'fab5451ef901b076e5473a46b7ce9e801570ad8b4f9e2d4ef20e4bd98499c490')
manifest = json.loads(manifest_bytes)
copies = []
for target, rec in manifest.items():
    source = checked(Path(rec['source']), rec['sha256'])
    target_bytes = checked(FINAL / target, rec['sha256'])
    copies.append({'target': target, 'source': rec['source'], 'sha256': rec['sha256'],
                   'bytes': len(target_bytes), 'source_archive_byte_equal': source == target_bytes,
                   'declared_length_matches': len(source) == len(target_bytes) == rec['bytes']})

index_hash_rows = []
for line in index.splitlines():
    match = re.search(r'\[([^\]]+)\]\(([^)]+)\)\s*\|\s*`([0-9a-f]{64})`', line)
    if match:
        label, target, expected = match.groups()
        rel = posixpath.normpath(posixpath.join('audit', target))
        data = checked(FINAL / rel, expected)
        index_hash_rows.append({'label': label, 'path': rel, 'sha256': sha(data), 'match': True})

checksum_rows = []
checksum_data = checked(FRESH / 'SHA256SUMS.txt', '73d20831a3b7422af9c534bf9f922dd8ebbfdcf40730dc17ca468d857ad40805')
for line in checksum_data.decode().splitlines():
    expected, rel = line.split(None, 1)
    data = checked(FRESH / rel.strip(), expected)
    checksum_rows.append({'path': rel.strip(), 'sha256': sha(data), 'match': True})

hk_observed = json.loads((REVIEWER / 'replacement_observations.json').read_bytes())
ra_observed = json.loads((REVIEWER / 'ra/ra_observations.json').read_bytes())
reviewer_publication = json.loads((REVIEWER / 'publication/publication_binding_observations.json').read_bytes())
fresh_observed = json.loads((FRESH / 'draft_run/verification_report.json').read_bytes())
fresh_publication = json.loads((FRESH / 'publication_binding.json').read_bytes())
fresh_report = (FRESH / 'INDEPENDENT_VERIFICATION_REPORT.md').read_text()
raw_output = (FRESH / 'draft_run/observed_output.txt').read_text()
fresh_counts = {'complete_family_certificates': len(fresh_observed['families']),
                'specified_legal_reply_records': len(fresh_observed['legal_replies']),
                'symbolic_dfa_call_records': len(fresh_observed['dfa_identities'])}
assert fresh_counts == {'complete_family_certificates': 16, 'specified_legal_reply_records': 70,
                        'symbolic_dfa_call_records': 67}
reviewer_blocks = [v['display_math_blocks_unchanged'] for v in reviewer_publication['bindings'].values()]
fresh_blocks = [v['display_math_blocks_unchanged'] for v in fresh_publication['bindings']]
assert reviewer_blocks == fresh_blocks == [4, 15, 18]
notes = json.loads((FINAL / 'note_bindings.json').read_bytes())
for role, filename in [('hk', 'CRIM4_Q_R_SHORT_REPLACEMENTS.md'),
                       ('r', 'CRIM4_Q_R_FOUR_RIGHT_ONES.md'),
                       ('a', 'CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md')]:
    rec = next(v for v in fresh_publication['bindings'] if v['role'] == role)
    assert rec['final_sha256'] == notes[filename]['final_sha256']
    assert reviewer_publication['bindings'][filename]['final_sha256'] == rec['final_sha256']

def heading_ids(text):
    ids = set()
    counts = {}
    fenced = False
    for line in text.splitlines():
        if re.match(r'^\s*(```|~~~)', line):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = re.match(r'^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$', line)
        if m:
            slug = re.sub(r'<[^>]*>', '', m.group(1)).lower()
            slug = re.sub(r'''[!"#$%&'()*+,./:;<=>?@\[\]\\^`{|}~]''', '', slug).replace(' ', '-')
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            ids.add(slug if n == 0 else slug + '-' + str(n))
    return ids

statuses = json.loads((FINAL / 'status_bindings.json').read_bytes())
current_docs = list(statuses) + ['research/' + name for name in notes] + ['HANDOFF.md', INDEX]
resolved_links = []
missing_links = []
landed_previous_pending = []
for source in current_docs:
    body = (FINAL / source).read_text()
    for target in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)(?:\s+"[^"]*")?\)', body):
        parsed = urllib.parse.urlsplit(target)
        if parsed.scheme or parsed.netloc:
            continue
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(source), urllib.parse.unquote(parsed.path))) if parsed.path else source
        local = FINAL / rel if (FINAL / rel).is_file() else REPO / rel
        anchor = urllib.parse.unquote(parsed.fragment)
        entry = {'source': source, 'destination': target, 'target': rel, 'anchor': anchor}
        if not local.is_file():
            missing_links.append(dict(entry, reason='missing target'))
        elif anchor and local.suffix == '.md' and anchor not in heading_ids(local.read_text()):
            missing_links.append(dict(entry, reason='missing heading'))
        else:
            resolved_links.append(entry)
            if rel == INDEX:
                landed_previous_pending.append(entry)
assert len(landed_previous_pending) == 6
assert len(missing_links) == 2
assert all(e['source'] == 'HANDOFF.md' and e['target'] in {
    'research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md', 'research/CRIM4_PROVED_SUBFAMILIES.md'
} for e in missing_links)

old_scope_results = json.loads(checked(ROOT / 'q_v4_scope_check_results.json',
                                     'abd45646cb208429c5e6faa1cd93b0b2232236c4d0f5995d97b9cb865ddf6cd9'))
old_raw = []
for rec in old_scope_results['old_audit_bindings']:
    rel = rec['path']
    if not rel.startswith('audit/'):
        continue
    fixed_bytes = git_bytes(rel)
    working_bytes = (REPO / rel).read_bytes()
    old_raw.append({'path': rel, 'sha256': sha(working_bytes),
                    'matches_frozen_record': sha(working_bytes) == rec['expected'],
                    'matches_fixed_git_object': working_bytes == fixed_bytes,
                    'no_overlay_replacement': not (FINAL / rel).exists()})
assert all(r['matches_frozen_record'] and r['matches_fixed_git_object'] and r['no_overlay_replacement'] for r in old_raw)

portable_section = index.split('## Portable reproduction of the new verification', 1)[1].split('## External checks', 1)[0]
command = re.search(r'```bash\n(.*?)\n```', portable_section, re.S).group(1)
argv = shlex.split(command.replace('\\\n', ' '))
assert argv[:2] == ['python', 'audit/crim4_q_v4_closure_fresh/verify_q_v4_published.py']
passed = dict(zip(argv[2::2], argv[3::2]))
base_text = (FRESH / 'verify_q_v4.py').read_text()
adapter_text = (FRESH / 'verify_q_v4_published.py').read_text()
base_tree = ast.parse(base_text)
adapter_tree = ast.parse(adapter_text)
accepted_flags = sorted(ast.literal_eval(n.args[0]) for n in ast.walk(base_tree)
                        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                        and n.func.attr == 'add_argument')
adapter_constants = {}
for node in adapter_tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        if node.targets[0].id in ('BASE_SHA256', 'FINAL_HASHES'):
            adapter_constants[node.targets[0].id] = ast.literal_eval(node.value)
assert sorted(passed) == accepted_flags
assert passed['--repo'] == '.'
assert passed['--out'] == '/tmp/crim4_q_v4_closure_reproduction'
assert sha((FRESH / 'verify_q_v4.py').read_bytes()) == adapter_constants['BASE_SHA256']
assert adapter_constants['FINAL_HASHES'] == {r['role']: r['final_sha256'] for r in fresh_publication['bindings']}
for flag, role in [('--proof-hk', 'hk'), ('--proof-r', 'r'), ('--proof-a', 'a')]:
    assert sha((FINAL / passed[flag]).read_bytes()) == adapter_constants['FINAL_HASHES'][role]

result = {
    'scope': 'Integration metadata, hashes, recorded counts, links, and portable-command text only; no mathematical checker executed.',
    'index_sha256': sha(index_bytes), 'archive_manifest_sha256': sha(manifest_bytes),
    'copies': copies, 'copied_file_count': len(copies), 'copied_bytes': sum(r['bytes'] for r in copies),
    'all_44_copies_exact': len(copies) == 44 and sum(r['bytes'] for r in copies) == 452416
                         and all(r['source_archive_byte_equal'] and r['declared_length_matches'] for r in copies),
    'index_proof_and_report_hash_rows': index_hash_rows,
    'fresh_SHA256SUMS_sha256': sha(checksum_data), 'fresh_SHA256SUMS_rows': checksum_rows,
    'recorded_execution_counts': {
        'fresh': fresh_counts,
        'reviewer_hk_distinct_children': {k: v['distinct_children'] for k, v in hk_observed['completeness'].items()},
        'reviewer_ra_distinct_children': {k: v['distinct'] for k, v in ra_observed['complete_children'].items()},
        'reviewer_display_blocks': reviewer_blocks, 'fresh_display_blocks': fresh_blocks,
        'display_blocks_total': sum(fresh_blocks),
        'raw_observed_output_in_fresh_report': raw_output.strip() in fresh_report,
        'reviewer_mathematical_rerun_for_publication': reviewer_publication['math_checker_rerun'],
        'fresh_mathematical_rerun_for_publication': fresh_publication['mathematical_verification_rerun'],
        'reviewer_old_ledger_record': ra_observed['accepted_old_v4_ledger'],
    },
    'current_document_count': len(current_docs), 'resolved_relative_links': resolved_links,
    'six_previously_pending_links_landed': landed_previous_pending,
    'inherited_historical_tail_link_limitations': missing_links,
    'old_raw_records_unchanged': old_raw,
    'portable_command': {'argv': argv, 'accepted_flags': accepted_flags,
                          'adapter_constants': adapter_constants, 'all_paths_and_hashes_match': True,
                          'same_directory_base_checker_present': True, 'executed_in_this_review': False},
    'repo_head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO).decode().strip(),
    'repo_status': subprocess.check_output(['git', 'status', '--porcelain'], cwd=REPO).decode(),
}
assert result['repo_head'] == FIXED and result['repo_status'] == ''
assert result['recorded_execution_counts']['raw_observed_output_in_fresh_report']
output = ROOT / 'q_v4_integration_acceptance_evidence.json'
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'index_sha256': result['index_sha256'], 'manifest_sha256': result['archive_manifest_sha256'],
                  'copied_files': result['copied_file_count'], 'copied_bytes': result['copied_bytes'],
                  'all_copies_match': result['all_44_copies_exact'],
                  'three_proof_and_five_report_hashes_match': len(index_hash_rows) == 8,
                  'fresh_checksum_rows_match': len(checksum_rows),
                  'fresh_counts': fresh_counts, 'display_bodies': sum(fresh_blocks),
                  'relative_links_resolved': len(resolved_links),
                  'previously_pending_links_now_resolved': len(landed_previous_pending),
                  'new_missing_links': 0, 'inherited_tail_missing_targets': len(missing_links),
                  'old_raw_records_unchanged': len(old_raw), 'portable_command_executed': False,
                  'repository_unchanged': True, 'evidence_path': str(output),
                  'evidence_sha256': sha(output.read_bytes())}, indent=2))
