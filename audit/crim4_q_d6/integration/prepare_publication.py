"""Bind accepted frozen D6 mathematics to the same-branch publication.

This is a file/byte publication operation, not a mathematical test.
It runs only after both independent mathematical roles have sealed acceptance.
"""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess

TASK = Path(__file__).resolve().parent.parent
REPO = TASK / 'open-math-research'
PREVIEW = TASK / 'd6_publication'
ARCHIVE = REPO / 'audit/crim4_q_d6'
BASE = '6eacee8f915d56d170e84354bb65e81f395f6e90'
PROOFS = [
    ('d6_author/frozen/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
     '3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4'),
    ('d6_support_author/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md',
     '45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de'),
]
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


def checked(path, expected):
    data = path.read_bytes()
    assert sha(data) == expected, (str(path), sha(data), expected)
    return data


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode())


def archive_folder(source, target, exclude_publication=False):
    for path in sorted(source.rglob('*')):
        relative = path.relative_to(source)
        if not path.is_file() or '__pycache__' in relative.parts:
            continue
        if exclude_publication and 'publication' in relative.parts:
            continue
        assert not path.is_symlink(), path
        if path.suffix in {'.py', '.md', '.json', '.jsonl', '.txt', '.log', '.diff'}:
            put(target / relative, path.read_bytes())


def main():
    assert git('rev-parse', 'HEAD').strip() == BASE
    assert not git('status', '--porcelain').strip()
    gate = json.loads((PREVIEW / 'accepted_reports.json').read_text())
    assert gate['reviewer_accepts'] and gate['fresh_verifier_accepts']
    assert gate['fixed_input'] == BASE
    for item in gate['reports']:
        checked(TASK / item['path'], item['sha256'])

    bindings, publication_diff = [], []
    for source, expected in PROOFS:
        path = TASK / source
        frozen = checked(path, expected)
        name = path.name
        original = frozen.decode()
        if 'ODD_SUPPORT' in name:
            old = ('**Status:** frozen author manuscript, awaiting separate independent review\n'
                   'and fresh-context verification. Author transcription checks are provenance,\n'
                   'not an independent acceptance decision.\n')
        else:
            old = ('**Status:** frozen auxiliary author draft, awaiting independent review.\n'
                   'The author execution records are provenance, not an independent verdict.\n')
        assert original.count(old) == 1
        new = ('**Status:** independently reviewed for the stated scope. See the\n'
               '[D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) for separate\n'
               'Reviewer and fresh-context Verifier judgments. Frozen author\n'
               'statements below are retained as historical provenance; the\n'
               'current result and remaining obligations are in\n'
               '[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026).\n')
        published_text = original.replace(old, new, 1)
        difference = 'Status and review/navigation paragraph only; all mathematical bytes unchanged.'
        if 'ODD_SUPPORT' in name:
            # P2 provenance wording only: the tuple is literally common to
            # the two rows, but no historical name/source was identified.
            replacements = {
                'the value of the older shared D5/D6 candidate.':
                    'the value of the literal common D5/D6 child defined in Section 6.',
                '## 6. The exact OAE reply and the older shared candidate':
                    '## 6. The exact OAE reply and the literal common child',
                'The old shared D5/D6 candidate\n':
                    'The literal common child of original D5 and original D6\n',
                'can decrement its final 1 to T5_d. Thus its value is different from\n':
                    'is given this local label only; no historical candidate attribution is\n'
                    'asserted. It can decrement its final 1 to T5_d, so its value is different from\n',
            }
            for old_wording, new_wording in replacements.items():
                assert published_text.count(old_wording) == 1, old_wording
                published_text = published_text.replace(old_wording, new_wording, 1)
            difference = ('Status/review navigation and explicit local-label provenance clarification; '
                          'all tuples, mathematical claims, tables, replies, domains and profiles unchanged.')
        published = published_text.encode()
        put(ARCHIVE / 'frozen' / name, frozen)
        put(REPO / 'research' / name, published)
        publication_diff.extend(difflib.unified_diff(
            original.splitlines(keepends=True), published.decode().splitlines(keepends=True),
            fromfile='frozen/' + name, tofile='research/' + name))
        bindings.append({
            'frozen_path': 'audit/crim4_q_d6/frozen/' + name,
            'frozen_sha256': expected,
            'published_path': 'research/' + name,
            'published_sha256': sha(published),
            'difference': difference
        })
    put(ARCHIVE / 'proof_bindings.json', json.dumps(bindings, indent=2) + '\n')
    put(ARCHIVE / 'proof_publication.diff', ''.join(publication_diff))

    qpath = REPO / 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    q = qpath.read_text()
    start, end = q.index('**Current checkpoint:**'), q.index('**Target:**')
    q = q[:start] + (
        '**Current checkpoint:** Section 26 proves original D6=(1^5,0,d,1,1)\n'
        'has SG 1 for every odd d>=3, with its A4 support proved first.\n'
        'The new protected even supports include c=2; old c>=4 theorems\n'
        'are not extended. For the selected X5(6,2), twelve exclusions\n'
        'of 2 are closed and six remain. The parent equality and general\n'
        'Q are still unproved. Original D7 still requires odd d>=5.\n\n') + q[end:]
    old_status = (
        "**Status:** continue only Q at Section 25's remaining seven parent\n"
        'obligations for d=5. Sections 7–24 retain historical checkpoints;\n'
        'their D8/M12 residuals and proposed I_d=1 detour are superseded.\n'
        'The accepted four-left strip, six-left zero-right boundary, D7\n'
        'in its stated domain, M12 and D8 are not tasks to redo.')
    new_status = (
        "**Status:** continue only Q at Section 26's remaining six parent\n"
        'obligations for d=5. Sections 7–25 retain historical checkpoints;\n'
        'their D6/D8/M12 residuals and proposed I_d=1 detour are superseded.\n'
        'The accepted four-left strip, six-left zero-right boundary, D7\n'
        'in its stated domain, M12, D8 and D6 are not tasks to redo.')
    assert q.count(old_status) == 1
    q = q.replace(old_status, new_status, 1)
    hygiene = '## 26. Research hygiene'
    assert q.count(hygiene) == 1
    q = q.replace(hygiene, (PREVIEW / 'Q_SECTION_D6.md').read_text().rstrip()
                  + '\n\n\n## 27. Research hygiene', 1)
    put(qpath, q)

    plan_path = REPO / 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    plan = plan_path.read_text()
    marker = '### Current Q checkpoint: terminal-zero replies close original D8'
    assert plan.count(marker) == 1
    put(plan_path, plan.split(marker)[0] + (PREVIEW / 'PLAN_CURRENT_D6.md').read_text())

    ledger = REPO / 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
    title, rest = ledger.read_text().split('\n\n', 1)
    assert rest.startswith('**Current update:**')
    old_update, rest = rest.split('\n\n', 1)
    assert 'eleven closed' in old_update
    update = (
        '**Current update:** this is the preserved original-parent ledger.\n'
        '[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026)\n'
        'adds D6 for every odd d>=3, following the accepted D8 and M12\n'
        'closures and D7 for odd d>=5. At d=5 there are twelve closed\n'
        'exclusions and six open: D3,D4,D5,M23,M34,M45. At d=3\n'
        'original D7 additionally remains open. The original proof body\n'
        'below is preserved.\n\n')
    put(ledger, title + '\n\n' + update + rest)

    handoff = (REPO / 'HANDOFF.md').read_bytes()
    marker = '## 以下完整保留原有总交接（历史快照）'.encode()
    tail = handoff[handoff.index(marker):]
    assert len(tail) == 17004
    assert sha(tail) == 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
    current = (PREVIEW / 'HANDOFF_HEADER_D6.md').read_bytes() + tail
    put(REPO / 'HANDOFF.md', current)

    for name in ['external_status.json', 'external_refresh.json', 'accepted_reports.json']:
        put(ARCHIVE / name, (PREVIEW / name).read_bytes())
    put(REPO / 'audit/CRIM4_Q_D6_REVIEW.md', (PREVIEW / 'CRIM4_Q_D6_REVIEW.md').read_bytes())

    for role, folder in [('reviewer', 'd6_review'), ('verifier', 'd6_verify')]:
        archive_folder(TASK / folder, ARCHIVE / role, exclude_publication=True)
    for role, folder in [('main', 'd6_author'), ('terminal', 'd6_support_author'),
                         ('stopped_terminal_route', 'd6_support_resume'),
                         ('root_named_candidates', 'd6_root_support')]:
        archive_folder(TASK / folder, ARCHIVE / 'author' / role)
    put(ARCHIVE / 'integration/prepare_publication.py', Path(__file__).read_bytes())
    put(ARCHIVE / 'integration/make_payload.py', (PREVIEW / 'make_payload.py').read_bytes())

    changed = set(git('diff', '--name-only').splitlines())
    changed.update(git('ls-files', '--others', '--exclude-standard').splitlines())
    assert all(p in ALLOWED or p.startswith('audit/crim4_q_d6/') for p in changed)
    assert not git('diff', '--name-only', '--diff-filter=D').strip()
    files = []
    for relative in sorted(changed):
        data = (REPO / relative).read_bytes()
        files.append({'path': relative, 'bytes': len(data), 'sha256': sha(data)})
    core = {
        'purpose': 'Publication-only fixed byte scope; not mathematical execution evidence.',
        'fixed_input': BASE,
        'proof_bindings': bindings,
        'historical_tail': {'bytes': len(tail), 'sha256': sha(tail)},
        'files': files,
    }
    core_bytes = (json.dumps(core, indent=2) + '\n').encode()
    put(ARCHIVE / 'publication_core_manifest.json', core_bytes)
    print(json.dumps({'files': len(files), 'proof_bindings': bindings,
                      'handoff_sha256': sha(current),
                      'publication_core_manifest_sha256': sha(core_bytes)}, indent=2))


if __name__ == '__main__':
    main()
