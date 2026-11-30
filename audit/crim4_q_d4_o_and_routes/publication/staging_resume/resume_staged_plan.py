from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

R = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
A = R / 'audit/crim4_q_d4_o_and_routes'
W = Path('/workspace/scratch/e844b1884790/q30_publication')
PARENT = '629f24039300527772a9952a8ee9517f85623701'
BASE_TREE = 'ec0d42a8021c30fbcbf54e6cbdb35d661759d25d'
BRANCH = 'crim4-staircase-sg-20261129'
INPUT_HASH = '4d8b6be09981d0fc5731bd3fea3e2a25a7d3c0fc1b26cac63e6df4762b104084'
CHECK_HASH = '1202bdc273c36217d0620fe5a6c168c4950838b05419d4453bffc5ff2d8b1fd2'
sha = lambda b: hashlib.sha256(b).hexdigest()

def git(*args):
    return subprocess.check_output(['git', *args], cwd=R)

def paths(data):
    return set(x.decode() for x in data.split(b'\0') if x)

def inventory(root, manifest, expected=None):
    raw = manifest.read_bytes()
    if expected:
        assert sha(raw) == expected, str(manifest)
    out = set()
    for line in raw.decode().splitlines():
        h, name = line.split(maxsplit=1)
        name = name.lstrip('*')
        assert name not in out
        p = root / name
        assert p.is_file() and not p.is_symlink()
        assert sha(p.read_bytes()) == h, name
        out.add(name)
    return out

def copy_exact(source, target):
    assert not target.exists(), str(target)
    result = []
    for p in sorted(source.rglob('*')):
        if not p.is_file():
            continue
        assert not p.is_symlink() and '__pycache__' not in p.parts and p.suffix != '.pyc'
        dest = target / p.relative_to(source)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(p.read_bytes())
        assert dest.read_bytes() == p.read_bytes()
        result.append(str(dest.relative_to(R)))
    return result

assert len(sys.argv) == 3, 'warning verifier directory and manifest SHA256 required'
warning = Path(sys.argv[1])
warning_hash = sys.argv[2]
assert not (W / 'plan.json').exists(), 'Do not recreate an existing publication plan'
assert git('rev-parse', 'HEAD').decode().strip() == PARENT
assert git('branch', '--show-current').decode().strip() == BRANCH
assert git('rev-parse', PARENT + '^{tree}').decode().strip() == BASE_TREE
assert not git('diff', '--name-only', '-z'), 'Unexpected unstaged changes'
assert not git('ls-files', '--others', '--exclude-standard', '-z'), 'Unexpected untracked files'
initial_paths = paths(git('diff', '--cached', '--name-only', '-z', PARENT))
assert len(initial_paths) == 1278
assert not git('diff', '--cached', '--name-only', '--diff-filter=D', PARENT)
inputs = A / 'PUBLICATION_INPUT_SHA256SUMS.txt'
input_paths = inventory(R, inputs, INPUT_HASH)
assert len(input_paths) == 1227
finalmanifest = A / 'FINAL_PUBLICATION_SHA256SUMS.txt'
provisional_bytes = finalmanifest.read_bytes()
provisional_paths = inventory(R, finalmanifest)
assert provisional_paths | {str(finalmanifest.relative_to(R))} == initial_paths

check_source = Path('/workspace/scratch/e844b1884790/q30_publication_verify')
check_copy = A / 'publication/final_check'
inventory(check_source, check_source / 'SHA256SUMS.txt', CHECK_HASH)
inventory(check_copy, check_copy / 'SHA256SUMS.txt', CHECK_HASH)
source_names = {str(p.relative_to(check_source)) for p in check_source.rglob('*') if p.is_file()}
copy_names = {str(p.relative_to(check_copy)) for p in check_copy.rglob('*') if p.is_file()}
assert source_names == copy_names
assert all((check_source / p).read_bytes() == (check_copy / p).read_bytes() for p in source_names)
warning_entries = inventory(warning, warning / 'SHA256SUMS.txt', warning_hash)
assert {str(p.relative_to(warning)) for p in warning.rglob('*') if p.is_file()} == warning_entries | {'SHA256SUMS.txt'}
assert sha((W / 'stage_and_plan.py').read_bytes()) == '23c089393834d3210e4fbcddbda5b22d8f2400b54e1cdc63a9e3209802eb453c'

extra = copy_exact(warning, A / 'publication/staging_warning')
resume_dir = A / 'publication/staging_resume'
assert not resume_dir.exists()
resume_dir.mkdir()
(resume_dir / 'PROVISIONAL_FINAL_SHA256SUMS.txt').write_bytes(provisional_bytes)
(resume_dir / 'resume_staged_plan.py').write_bytes(Path(__file__).read_bytes())
(resume_dir / 'OBSERVED_STAGING_FAILURE.json').write_text(json.dumps({
    'root_command': 'python /workspace/scratch/e844b1884790/q30_publication/stage_and_plan.py /workspace/scratch/e844b1884790/q30_publication_verify ' + CHECK_HASH,
    'observed_outer_exit_code': 1,
    'failing_subcommand': ['git', 'diff', '--cached', '--check'],
    'observed_subcommand_exit_code': 2,
    'tool_chunk_id': '9010a9',
    'original_output': 'Observed in tool response; displayed output was truncated. No claim that a complete original log was saved.',
    'complete_reproduction': '../staging_warning/',
    'completed_before_failure': ['copy sealed publication verdict', 'write provisional final inventory', 'stage 1278 paths'],
    'not_completed_before_failure': ['create publication payload plan', 'create new git tree', 'create commit', 'update remote ref'],
    'provisional_manifest_sha256': sha(provisional_bytes),
    'frozen_input_manifest_sha256': INPUT_HASH,
    'independent_publication_manifest_sha256': CHECK_HASH,
    'narrow_staging_warning_manifest_sha256': warning_hash,
}, indent=2) + '\n')
(resume_dir / 'README.md').write_text('''# Administrative staging continuation

The first root staging helper exited 1 because `git diff --cached --check`
returned 2 on preserved whitespace in immutable source copies, manuscript
bytes and real execution logs. The original full output was not saved;
the adjacent independent narrow report retains a complete reproduction
with its actual exit code. No frozen content was trimmed or normalized.

This continuation verifies the exact staged paths, both frozen inventories,
the copied publication verdict, and all index blobs. It adds only this
administrative record and the narrow staging report. The prior provisional
final inventory is preserved here; the outer final inventory is regenerated
to bind these additions. The original 1,227 publication inputs and the
independent publication verdict remain byte-for-byte unchanged.

The continuation does not rerun mathematics, SG evaluation, old tests or CI.
It creates a Git tree and content-upload plan only. A plan is not evidence
of a remote commit or ref update; those require separate actual readback.
''')

allowed = {
    'HANDOFF.md', 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
    'research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',
    'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
    'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',
    'research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md',
    'research/CRIM4_Q_D4_O_TERMINAL_REPLY.md',
    'research/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md',
    'research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md',
    'research/CRIM4_Q_D4_O_TWO_REDUCTION.md',
    'research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md',
    'audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md',
}
files = sorted(paths(git('diff', '--name-only', '-z', 'HEAD')) |
               paths(git('ls-files', '--others', '--exclude-standard', '-z')))
assert all(p in allowed or p.startswith('audit/crim4_q_d4_o_and_routes/') for p in files)
assert all((R / p).is_file() and not (R / p).is_symlink() for p in files)
manifest_name = str(finalmanifest.relative_to(R))
finalmanifest.write_text(''.join(sha((R / p).read_bytes()) + '  ' + p + '\n'
                               for p in files if p != manifest_name))
inventory(R, inputs, INPUT_HASH)
assert inventory(R, finalmanifest) | {manifest_name} == set(files)
pathspec = W / 'final_pathspec.nul'
pathspec.write_bytes(b'\0'.join(p.encode() for p in files) + b'\0')
subprocess.run(['git', 'add', '--pathspec-from-file=' + str(pathspec), '--pathspec-file-nul'], cwd=R, check=True)
assert not git('diff', '--name-only', '-z')
assert not git('ls-files', '--others', '--exclude-standard', '-z')
assert paths(git('diff', '--cached', '--name-only', '-z', PARENT)) == set(files)

known = set()
for line in git('ls-tree', '-r', PARENT).decode().splitlines():
    meta, _ = line.split('\t', 1)
    _, typ, h = meta.split()
    if typ == 'blob':
        known.add(h)
modes = {}
for line in git('ls-files', '--stage').decode().splitlines():
    meta, name = line.split('\t', 1)
    mode, blob, stage = meta.split()
    assert stage == '0'
    modes[name] = (mode, blob)
entries = []
new = {}
for name in files:
    b = (R / name).read_bytes()
    blob = hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()
    mode, indexblob = modes[name]
    assert blob == indexblob and mode in ('100644', '100755'), name
    entries.append({'path': name, 'mode': mode, 'type': 'blob', 'sha': blob})
    if blob not in known:
        new.setdefault(blob, {'path': name, 'mode': mode, 'type': 'blob', 'content': b.decode('utf-8')})
tree = git('write-tree').decode().strip()
(W / 'final_paths.json').write_text(json.dumps(entries, ensure_ascii=False))
batches = []
current = []
size = 0
for entry in sorted(new.values(), key=lambda e: len(e['content']), reverse=True):
    n = len(json.dumps(entry, ensure_ascii=False))
    if current and size + n > 350000:
        batches.append(current)
        current = []
        size = 0
    current.append(entry)
    size += n
    if size > 350000:
        batches.append(current)
        current = []
        size = 0
if current:
    batches.append(current)
meta = []
for i, batch in enumerate(batches):
    p = W / ('blob_batch_%02d.json' % i)
    p.write_text(json.dumps(batch, ensure_ascii=False))
    meta.append({'path': str(p), 'entries': len(batch), 'chars': len(p.read_text())})
plan = {
    'repository': 'hang4309/open-math-research', 'branch': BRANCH,
    'parent': PARENT, 'base_tree': BASE_TREE, 'tree': tree,
    'changed_files': len(files), 'new_unique_blobs': len(new),
    'reused_or_duplicate_blobs': len(files) - len(new),
    'main_expected': 'f82d7321cad795548e12c22adcfe503092250e91',
    'publication_input_manifest_sha256': INPUT_HASH,
    'independent_publication_manifest_sha256': CHECK_HASH,
    'staging_warning_manifest_sha256': warning_hash,
    'final_manifest_sha256': sha(finalmanifest.read_bytes()),
    'copied_publication_check_files': len(source_names),
    'copied_warning_files': len(extra), 'batches': meta,
}
(W / 'plan.json').write_text(json.dumps(plan, indent=2) + '\n')
(W / 'PUBLICATION_STATE.json').write_text(json.dumps({
    'phase': 'staged-and-planned-after-preserved-whitespace-warning',
    'expected_parent': PARENT, 'branch': BRANCH, 'tree': tree,
    'changed_files': len(files), 'remote_ref_update_performed': False,
    'plan_path': str(W / 'plan.json'),
    'original_staging_helper_exit': 1,
    'original_whitespace_check_exit': 2,
}, indent=2) + '\n')
print(json.dumps(plan, indent=2))
