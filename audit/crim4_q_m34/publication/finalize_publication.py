"""Append only sealed publication evidence to the unchanged accepted core.

This is byte/scope bookkeeping; it executes no mathematical program.
"""
from pathlib import Path
import hashlib
import json
import subprocess

TASK = Path(__file__).resolve().parent.parent
REPO = TASK / 'open-math-research'
PREVIEW = TASK / 'm34_publication'
ARCHIVE = REPO / 'audit/crim4_q_m34'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'
CORE_SHA = 'a7d58b54719ea12da0a1decd6df57811f0416a2fc4b2d03ac8143e0f82d3fb7c'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO).decode()


def changes():
    return set(git('diff', '--name-only').splitlines()) | set(
        git('ls-files', '--others', '--exclude-standard').splitlines())


def main():
    assert git('rev-parse', 'HEAD').strip() == BASE
    core_path = ARCHIVE / 'publication_core_manifest.json'
    core_bytes = core_path.read_bytes()
    assert sha(core_bytes) == CORE_SHA
    core = json.loads(core_bytes)
    for item in core['files']:
        data = (REPO / item['path']).read_bytes()
        assert len(data) == item['bytes'] and sha(data) == item['sha256'], item['path']
    core_paths = {item['path'] for item in core['files']}
    core_paths.add(str(core_path.relative_to(REPO)))
    assert changes() == core_paths
    intake = json.loads((PREVIEW / 'publication_roles.json').read_text())
    assert {r['role'] for r in intake['roles']} == {'reviewer', 'verifier'}
    assert intake['core_manifest_sha256'] == CORE_SHA
    for role in intake['roles']:
        assert role['accepts_core'] is True
        root = TASK / role['source_directory']
        for field in ['report', 'manifest']:
            item = role[field]
            data = (root / item['path']).read_bytes()
            assert sha(data) == item['sha256'], (role['role'], field)
        assert CORE_SHA in (root / role['report']['path']).read_text()
    assert not (ARCHIVE / 'publication').exists()
    evidence, judgments = [], []
    for role in intake['roles']:
        source = TASK / role['source_directory']
        target = ARCHIVE / 'publication' / role['role']
        for p in sorted(source.rglob('*')):
            rel = p.relative_to(source)
            if not p.is_file() or '__pycache__' in rel.parts:
                continue
            assert not p.is_symlink(), p
            data = p.read_bytes()
            data.decode('utf-8')
            out = target / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
            evidence.append({'path':str(out.relative_to(REPO)),
                             'bytes':len(data),'sha256':sha(data)})
        judgments.append({'role':role['role'],'accepts_core':True,
                          'report':str((target / role['report']['path']).relative_to(REPO)),
                          'report_sha256':role['report']['sha256'],
                          'manifest':str((target / role['manifest']['path']).relative_to(REPO)),
                          'manifest_sha256':role['manifest']['sha256']})
    # This final byte-only recorder is supplementary publication evidence.
    recorder = ARCHIVE / 'publication' / 'finalize_publication.py'
    data = Path(__file__).read_bytes()
    recorder.write_bytes(data)
    evidence.append({'path':str(recorder.relative_to(REPO)),
                     'bytes':len(data),'sha256':sha(data)})
    final = {
        'fixed_input':BASE,
        'core_manifest_sha256':CORE_SHA,
        'reviewer_accepts':True,
        'fresh_verifier_accepts':True,
        'judgments':judgments,
        'evidence':evidence,
        'scope':'The unchanged core plus only these declared publication files; no mathematical rerun.',
        'required_branch':'crim4-staircase-sg-20261129',
        'required_pr_state':'PR 5 Open/Draft/unmerged; no main modification or base synchronization.',
    }
    final_path = ARCHIVE / 'publication_acceptance.json'
    final_bytes = (json.dumps(final,indent=2)+'\n').encode()
    final_path.write_bytes(final_bytes)
    expected = core_paths | {x['path'] for x in evidence} | {str(final_path.relative_to(REPO))}
    assert changes() == expected
    assert sha(core_path.read_bytes()) == CORE_SHA
    print(json.dumps({'core_files':len(core['files']),'supplementary_evidence_files':len(evidence),
                      'total_changed_files':len(expected),
                      'publication_acceptance_sha256':sha(final_bytes)},indent=2))


if __name__ == '__main__':
    main()
