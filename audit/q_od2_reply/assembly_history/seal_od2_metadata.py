from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import subprocess

B = Path('/workspace/scratch/41e6a1a96562')
R = B / 'open-math-research'
A = 'audit/q_od2_reply'
PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
parser = argparse.ArgumentParser()
parser.add_argument('--phase', choices=['bootstrap', 'final'], required=True)
args = parser.parse_args()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*argv, text=True):
    return subprocess.check_output(['git', '-C', str(R), *argv], text=text).strip()


paths = set(json.loads((B / 'od2_publication_paths.json').read_text()))
bindings = json.loads((B / 'od2_assembly_bindings.json').read_text())
assert git('rev-parse', 'HEAD') == PIN
for binding in bindings:
    assert sha((R / binding['published_path']).read_bytes()) == binding['sha256']

if args.phase == 'final':
    nav = B / 'od2_navigation_postassembly.md'
    assert nav.is_file()
    expected = json.loads((B / 'od2_navigation_postassembly_binding.json').read_text())['sha256']
    assert sha(nav.read_bytes()) == expected
    rel = A + '/navigation_postassembly.md'
    assert rel not in paths
    (R / rel).write_bytes(nav.read_bytes())
    paths.add(rel)
    bindings.append({'role': 'independent_postassembly_navigation',
        'source_package': 'navigation_check', 'source_relative': nav.name,
        'published_path': rel, 'sha256': expected, 'bytes': nav.stat().st_size})

# Check the actual staged snapshot before writing its own receipt. This avoids
# asserting a self-referential checksum or a future commit identifier.
subprocess.run(['git', '-C', str(R), 'add', '--', *sorted(paths)], check=True)
assert set(git('diff', '--cached', '--name-only').splitlines()) == paths
assert not git('diff', '--name-only')
argv = ['git', '-C', str(R), 'diff', '--cached', '--check']
start = datetime.now(timezone.utc).isoformat()
run = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
end = datetime.now(timezone.utc).isoformat()
assert run.returncode in (0, 2)
assert not run.stderr
assert b'leftover conflict marker' not in run.stdout
out = run.stdout.decode()
staging_path = R / A / 'staging_checks.json'
staging = json.loads(staging_path.read_text()) if staging_path.exists() else {
    'meaning': 'Actual formatting observations. Immutable delivered source/report bytes are retained even when Git reports whitespace warnings. No mathematical execution is represented by this check.',
    'self_reference_boundary': 'Each check records the actual staged snapshot before this receipt and the indexes are regenerated. A final identical-output check is performed after regeneration and recorded outside the commit.',
    'rounds': []}
staging['rounds'].append({'phase': args.phase, 'actual_argv': argv,
    'utc_start': start, 'utc_end': end, 'exit_code': run.returncode,
    'staged_tree_before_receipt': git('write-tree'),
    'staged_path_count': len(paths), 'staged_paths': sorted(paths),
    'stdout': out, 'stderr': run.stderr.decode(),
    'stdout_sha256': sha(run.stdout), 'stderr_sha256': sha(run.stderr),
    'no_conflict_marker_reported': True,
    'whitespace_warning_lines': [line for line in out.splitlines()
        if line.endswith('trailing whitespace.') or line.endswith('new blank line at EOF.')]})
staging_path.write_text(json.dumps(staging, ensure_ascii=False, indent=2) + '\n')
paths.add(A + '/staging_checks.json')

map_rel = A + '/EVIDENCE_MAP.json'
sum_rel = A + '/SHA256SUMS'
paths.update([map_rel, sum_rel])
origins = {}
for binding in bindings:
    origins.setdefault(binding['published_path'], []).append(binding)
entries = []
for rel in sorted(paths - {map_rel, sum_rel}):
    data = (R / rel).read_bytes()
    entries.append({'path': rel, 'sha256': sha(data), 'bytes': len(data),
        'origins': origins.get(rel, [{'role': 'actual_staging_observations',
            'source_package': 'root_assembly', 'source_relative': 'staging_checks.json'}])})
mapping = {'format': 1, 'accepted_input_commit': PIN,
    'map_boundary': 'This map lists every published file except itself and the global SHA256SUMS. The global manifest additionally binds this map and excludes only itself.',
    'author_manifest_layout': 'Original author manifests retain their source-directory paths. Final manuscripts map to research/; other files preserve source-relative paths under author/<role>/. Independent Reviewer and Verifier manifests preserve their full original relative layout.',
    'authoritative_proofs': 'The six accepted research/ files are canonical. Copies within independently sealed packages preserve the actual input snapshots and do not constitute additional accepted proofs.',
    'file_count_excluding_map_and_global_manifest': len(entries), 'files': entries}
(R / map_rel).write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n')
(R / sum_rel).write_text(''.join(sha((R / p).read_bytes()) + '  ' + p + '\n'
    for p in sorted(paths - {sum_rel})))
subprocess.run(['git', '-C', str(R), 'add', '--', *sorted(paths)], check=True)
assert set(git('diff', '--cached', '--name-only').splitlines()) == paths
assert not git('diff', '--name-only')
assert not git('ls-files', '--others', '--exclude-standard')

final_start = datetime.now(timezone.utc).isoformat()
final_run = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
final_end = datetime.now(timezone.utc).isoformat()
assert final_run.returncode == run.returncode
assert final_run.stdout == run.stdout and final_run.stderr == run.stderr
receipt = {'phase': args.phase, 'actual_argv': argv, 'utc_start': final_start,
    'utc_end': final_end, 'exit_code': final_run.returncode,
    'stdout_sha256': sha(final_run.stdout), 'stderr_sha256': sha(final_run.stderr),
    'output_identical_to_in_commit_record': True, 'staged_tree': git('write-tree'),
    'staged_paths': sorted(paths), 'path_count': len(paths),
    'evidence_map_sha256': sha((R / map_rel).read_bytes()),
    'global_manifest_sha256': sha((R / sum_rel).read_bytes())}
(B / ('od2_staging_' + args.phase + '_receipt.json')).write_text(json.dumps(receipt, indent=2) + '\n')
(B / 'od2_assembly_bindings.json').write_text(json.dumps(bindings, ensure_ascii=False, indent=2) + '\n')
(B / 'od2_publication_paths.json').write_text(json.dumps(sorted(paths), indent=2) + '\n')
print(json.dumps({k:v for k,v in receipt.items() if k != 'staged_paths'}, indent=2))
print('WHITESPACE_WARNINGS', len(staging['rounds'][-1]['whitespace_warning_lines']))
print(out)
