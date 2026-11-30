from pathlib import Path
import hashlib
import json
import subprocess

TASK = Path(__file__).resolve().parent.parent
REPO = TASK / 'open-math-research'
OUT = TASK / 'd6_payload'
BASE = '6eacee8f915d56d170e84354bb65e81f395f6e90'
ALLOWED = {
    'HANDOFF.md',
    'research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
    'research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
    'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
    'audit/CRIM4_Q_D6_REVIEW.md',
}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO).decode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    assert git('rev-parse', 'HEAD').strip() == BASE
    assert not git('diff', '--name-only', '--diff-filter=D').strip()
    changed = set(git('diff', '--name-only').splitlines())
    changed.update(git('ls-files', '--others', '--exclude-standard').splitlines())
    assert changed
    assert all(p in ALLOWED or p.startswith('audit/crim4_q_d6/') for p in changed)
    core_path = 'audit/crim4_q_d6/publication_core_manifest.json'
    core = json.loads((REPO / core_path).read_text())
    for item in core['files']:
        assert sha((REPO / item['path']).read_bytes()) == item['sha256'], item['path']
    final_path = 'audit/crim4_q_d6/publication_acceptance.json'
    final = json.loads((REPO / final_path).read_text())
    assert final['reviewer_accepts'] and final['fresh_verifier_accepts']
    assert sha((REPO / core_path).read_bytes()) == final['core_manifest_sha256']
    for item in final['evidence']:
        assert sha((REPO / item['path']).read_bytes()) == item['sha256'], item['path']
    covered = {x['path'] for x in core['files']}
    covered.update(x['path'] for x in final['evidence'])
    covered.update({core_path, final_path})
    assert changed == covered, sorted(changed ^ covered)

    entries, manifest = [], []
    for relative in sorted(changed):
        path = REPO / relative
        assert path.is_file() and not path.is_symlink()
        data = path.read_bytes()
        text = data.decode('utf-8')
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        entries.append({'path': relative, 'mode': '100644', 'type': 'blob', 'content': text})
        manifest.append({'path': relative, 'bytes': len(data), 'sha256': sha(data), 'git_blob_sha': blob})
    OUT.mkdir(exist_ok=True)
    # Split the complete JSON by character count, including inside a large
    # evidence entry. The reader concatenates all raw parts before parsing.
    # This prevents a single large proof observation file from truncating a
    # tool result even when one entry alone exceeds the normal chunk budget.
    serialized = json.dumps(entries, ensure_ascii=False, separators=(',', ':'))
    chunk_paths = []
    for i, start in enumerate(range(0, len(serialized), 50000), 1):
        path = OUT / f'tree_part_{i:02d}.txt'
        path.write_text(serialized[start:start + 50000])
        chunk_paths.append(str(path))
    receipt = {
        'base_commit': BASE,
        'base_tree': git('rev-parse', 'HEAD^{tree}').strip(),
        'branch': 'crim4-staircase-sg-20261129',
        'files': manifest,
        'tree_payload_parts': chunk_paths,
        'tree_payload_sha256': sha(serialized.encode()),
        'file_count': len(entries),
        'content_bytes': sum(x['bytes'] for x in manifest),
        'publication_acceptance_sha256': sha((REPO / final_path).read_bytes()),
    }
    (OUT / 'readback_manifest.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({k: v for k, v in receipt.items() if k != 'files'}, indent=2))


if __name__ == '__main__':
    main()
