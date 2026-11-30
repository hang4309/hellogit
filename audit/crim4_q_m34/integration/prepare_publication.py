"""Bind accepted frozen M34 mathematics to same-branch publication.

Only file/byte and navigation operations; never executes mathematical code.
Run only after both independent roles seal both mathematical manuscripts.
"""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess

TASK = Path(__file__).resolve().parent.parent
REPO = TASK / 'open-math-research'
PREVIEW = TASK / 'm34_publication'
ARCHIVE = REPO / 'audit/crim4_q_m34'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'
ANCHOR = '27-a-proved-short-interface-closes-original-m34-30-november-2026'
PROOFS = [
    ('m34_author/frozen/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',
     '97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8'),
    ('m34_support_author/frozen/CRIM4_Q_M34_TERMINAL_SUPPORTS.md',
     '4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25'),
]
ALLOWED = {
    'HANDOFF.md',
    'research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',
    'research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
    'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
    'audit/CRIM4_Q_M34_REVIEW.md',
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
        # Include all sealed text files, including extensionless SHA256SUMS.
        data = path.read_bytes()
        data.decode('utf-8')
        put(target / relative, data)


def main():
    assert git('rev-parse', 'HEAD').strip() == BASE
    assert not git('status', '--porcelain').strip()
    assert not ARCHIVE.exists()
    gate = json.loads((PREVIEW / 'accepted_reports.json').read_text())
    assert gate['reviewer_accepts'] and gate['fresh_verifier_accepts']
    assert gate['fixed_input'] == BASE
    assert {x['scope'] for x in gate['reports']} == {'auxiliary', 'main'}
    assert len(gate['reports']) == 4
    for item in gate['reports']:
        checked(TASK / item['path'], item['sha256'])
    required_previews = [
        'Q_SECTION_M34.md', 'PLAN_CURRENT_M34.md', 'HANDOFF_HEADER_M34.md',
        'CRIM4_Q_M34_REVIEW.md', 'external_status.json', 'external_refresh.json',
        'author_seal_readback.json', 'make_payload.py',
    ]
    for name in required_previews:
        text = (PREVIEW / name).read_text()
        assert '@@PENDING' not in text, name

    bindings, publication_diff = [], []
    for source, expected in PROOFS:
        path = TASK / source
        frozen = checked(path, expected)
        name = path.name
        original = frozen.decode()
        if 'ODD_SUPPORT' in name:
            old = ('**Status:** author manuscript awaiting independent mathematical review\n'
                   'and fresh-context verification. No author execution result is an\n'
                   'independent acceptance decision.\n')
        else:
            old = ('**Status:** frozen auxiliary author manuscript, awaiting independent\n'
                   'mathematical review and fresh-context verification. The author does\n'
                   'not certify its own work as independently accepted.\n')
        assert original.count(old) == 1
        new = ('**Status:** independently reviewed for the stated scope. See the\n'
               '[M34 review record](../audit/CRIM4_Q_M34_REVIEW.md) for separate\n'
               'Reviewer and fresh-context Verifier judgments. Frozen author-review\n'
               'and authorship statements below are preserved as historical provenance;\n'
               'the current result and remaining obligations are in\n'
               '[Q Section 27](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#' + ANCHOR + ').\n')
        published = original.replace(old, new, 1).encode()
        put(ARCHIVE / 'frozen' / name, frozen)
        put(REPO / 'research' / name, published)
        publication_diff.extend(difflib.unified_diff(
            original.splitlines(keepends=True), published.decode().splitlines(keepends=True),
            fromfile='frozen/' + name, tofile='research/' + name))
        bindings.append({
            'frozen_path': 'audit/crim4_q_m34/frozen/' + name,
            'frozen_sha256': expected,
            'published_path': 'research/' + name,
            'published_sha256': sha(published),
            'difference': 'Current review/status/navigation paragraph only; every mathematical body byte is unchanged.'
        })
    put(ARCHIVE / 'proof_bindings.json', json.dumps(bindings, indent=2) + '\n')
    put(ARCHIVE / 'proof_publication.diff', ''.join(publication_diff))

    qpath = REPO / 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    q = qpath.read_text()
    start, end = q.index('**Current checkpoint:**'), q.index('**Target:**')
    q = q[:start] + (
        '**Current checkpoint:** Section 27 first proves the short interface\n'
        'A_d=(1,2,1,1,d,1)=1 and then original M34=(1,1,2,1,1,d,1,1)\n'
        'has SG 1 for every odd d>=3. Actual J_0 and P_1 bases cover\n'
        'the endpoint without extending old c>=4 contracts. For the\n'
        'selected X5(6,2), thirteen exclusions of 2 are closed and five\n'
        'remain. The parent equality and general Q are still unproved.\n'
        'Original D7 still requires odd d>=5.\n\n') + q[end:]
    old_status = (
        "**Status:** continue only Q at Section 26's remaining six parent\n"
        'obligations for d=5. Sections 7–25 retain historical checkpoints;\n'
        'their D6/D8/M12 residuals and proposed I_d=1 detour are superseded.\n'
        'The accepted four-left strip, six-left zero-right boundary, D7\n'
        'in its stated domain, M12, D8 and D6 are not tasks to redo.')
    new_status = (
        "**Status:** continue only Q at Section 27's remaining five parent\n"
        'obligations for d=5. Sections 7–26 retain historical checkpoints;\n'
        'their M34/D6/D8/M12 residuals and proposed I_d=1 detour are superseded.\n'
        'The accepted four-left strip, six-left zero-right boundary, D7\n'
        'in its stated domain, M12, D8, D6 and original M34 are not tasks to redo.')
    assert q.count(old_status) == 1
    q = q.replace(old_status, new_status, 1)
    hygiene = '## 27. Research hygiene'
    assert q.count(hygiene) == 1
    q = q.replace(hygiene, (PREVIEW / 'Q_SECTION_M34.md').read_text().rstrip()
                  + '\n\n\n## 28. Research hygiene', 1)
    put(qpath, q)

    plan_path = REPO / 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    plan = plan_path.read_text()
    marker = '### Current Q checkpoint: complete zero-gap replies close original D6'
    assert plan.count(marker) == 1
    put(plan_path, plan.split(marker)[0] + (PREVIEW / 'PLAN_CURRENT_M34.md').read_text())

    ledger = REPO / 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
    title, rest = ledger.read_text().split('\n\n', 1)
    assert rest.startswith('**Current update:**')
    old_update, rest = rest.split('\n\n', 1)
    assert 'twelve closed' in old_update
    update = (
        '**Current update:** this is the preserved original-parent ledger.\n'
        '[Q Section 27](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#' + ANCHOR + ')\n'
        'adds original M34 for every odd d>=3, following the accepted\n'
        'D6, D8 and M12 closures and D7 for odd d>=5. At d=5 there\n'
        'are thirteen closed exclusions and five open: D3,D4,D5,M23,M45.\n'
        'At d=3 original D7 additionally remains open, giving twelve\n'
        'closed and six open. The original proof body below is preserved.\n\n')
    put(ledger, title + '\n\n' + update + rest)

    handoff = (REPO / 'HANDOFF.md').read_bytes()
    marker = '## 以下完整保留原有总交接（历史快照）'.encode()
    tail = handoff[handoff.index(marker):]
    assert len(tail) == 17004
    assert sha(tail) == 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
    current = (PREVIEW / 'HANDOFF_HEADER_M34.md').read_bytes().rstrip() + b'\n\n' + tail
    put(REPO / 'HANDOFF.md', current)

    for name in ['external_status.json', 'external_refresh.json', 'accepted_reports.json',
                 'author_seal_readback.json']:
        put(ARCHIVE / name, (PREVIEW / name).read_bytes())
    put(REPO / 'audit/CRIM4_Q_M34_REVIEW.md', (PREVIEW / 'CRIM4_Q_M34_REVIEW.md').read_bytes())
    for role, folder in [('reviewer', 'm34_review'), ('verifier', 'm34_fresh_verification')]:
        archive_folder(TASK / folder, ARCHIVE / role, exclude_publication=True)
    for role, folder in [('main', 'm34_author'), ('terminal', 'm34_support_author'),
                         ('root_short_supports', 'm34_root_support')]:
        archive_folder(TASK / folder, ARCHIVE / 'author' / role)
    for name in ['prepare_publication.py', 'make_payload.py']:
        put(ARCHIVE / 'integration' / name, (PREVIEW / name).read_bytes())

    changed = set(git('diff', '--name-only').splitlines())
    changed.update(git('ls-files', '--others', '--exclude-standard').splitlines())
    assert all(p in ALLOWED or p.startswith('audit/crim4_q_m34/') for p in changed)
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
