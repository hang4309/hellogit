"""Independent publication-only checks after sealed M34 mathematics.

Hashes, byte comparisons, exact changed-file scope, navigation and archive
seals only.  No mathematics checker is imported, executed or replayed.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re
import subprocess
import unicodedata

REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OWN = Path('/workspace/scratch/ed9e1de5dec9/m34_review')
OUT = OWN / 'publication'
CORE_REL = 'audit/crim4_q_m34/publication_core_manifest.json'
CORE_HASH = 'a7d58b54719ea12da0a1decd6df57811f0416a2fc4b2d03ac8143e0f82d3fb7c'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'
TAIL_MARKER = '## 以下完整保留原有总交接（历史快照）'.encode()
TAIL_HASH = 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
ARCH = REPO / 'audit/crim4_q_m34'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*arguments):
    command = ['git', *arguments]
    result = subprocess.run(command, cwd=REPO, capture_output=True, check=False)
    assert result.returncode == 0, (command, result.stderr.decode())
    return result.stdout


def repo_path(relative):
    p = Path(relative)
    assert not p.is_absolute() and '..' not in p.parts, relative
    absolute = REPO / p
    assert absolute.resolve().is_relative_to(REPO.resolve())
    assert not absolute.is_symlink()
    return absolute


def verify_file(path, digest, size=None):
    assert path.is_file(), str(path)
    data = path.read_bytes()
    assert sha(data) == digest, str(path)
    if size is not None:
        assert len(data) == size, str(path)
    return {'path': str(path.relative_to(REPO)), 'bytes': len(data), 'sha256': digest}


def marker_tail(data, marker):
    assert data.count(marker) == 1
    return data[data.index(marker):]


def check_core(core):
    assert core['fixed_input'] == BASE and len(core['files']) == 197
    paths = [row['path'] for row in core['files']]
    assert len(paths) == len(set(paths)) and CORE_REL not in paths
    observations = [verify_file(repo_path(row['path']), row['sha256'], row['bytes']) for row in core['files']]
    tracked = set(git('diff', '--name-only', BASE).decode().splitlines())
    untracked = set(git('ls-files', '--others', '--exclude-standard').decode().splitlines())
    actual = tracked | untracked
    expected = set(paths) | {CORE_REL}
    assert actual == expected, {'missing': sorted(expected - actual), 'extra': sorted(actual - expected)}
    modified = {'HANDOFF.md', 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
                'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
                'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'}
    assert tracked == modified, sorted(tracked)
    assert not git('diff', '--name-only', '--diff-filter=D', BASE).strip()
    assert git('rev-parse', 'HEAD').decode().strip() == BASE
    assert git('branch', '--show-current').decode().strip() == 'crim4-staircase-sg-20261129'
    return {'files': observations, 'core_file_count': len(paths),
            'changed_paths_including_core': sorted(actual), 'changed_count': len(actual),
            'modified_existing_paths': sorted(tracked), 'new_paths_count': len(untracked),
            'head': BASE, 'branch': 'crim4-staircase-sg-20261129'}


def check_proofs(core):
    recorded = json.loads((ARCH / 'proof_bindings.json').read_text())
    assert recorded == core['proof_bindings']
    result = []
    marker = b'**Fixed accepted input:**'
    for row in core['proof_bindings']:
        frozen = repo_path(row['frozen_path']).read_bytes()
        published = repo_path(row['published_path']).read_bytes()
        assert sha(frozen) == row['frozen_sha256']
        assert sha(published) == row['published_sha256']
        assert frozen == (OWN / 'frozen' / Path(row['frozen_path']).name).read_bytes()
        old_prefix, old_body = frozen.split(marker, 1)
        new_prefix, new_body = published.split(marker, 1)
        assert old_body == new_body
        assert old_prefix.split(b'**Status:**', 1)[0] == new_prefix.split(b'**Status:**', 1)[0]
        assert new_prefix.split(b'**Status:**', 1)[1].startswith(b' independently reviewed for the stated scope.')
        assert b'CRIM4_Q_M34_REVIEW.md' in new_prefix and b'Q Section 27' in new_prefix
        result.append({**row, 'body_from_marker_bytes': len(marker + new_body),
                       'body_from_marker_sha256': sha(marker + new_body),
                       'body_unchanged': True, 'title_unchanged': True})
    assert len(result) == 2
    return result


def check_history_and_current_scope():
    handoff = (REPO / 'HANDOFF.md').read_bytes()
    old_handoff = git('show', BASE + ':HANDOFF.md')
    tail = marker_tail(handoff, TAIL_MARKER)
    assert len(tail) == 17004 and sha(tail) == TAIL_HASH
    assert tail == marker_tail(old_handoff, TAIL_MARKER)
    current_handoff = handoff[:handoff.index(TAIL_MARKER)].decode()

    q_path = 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    q = (REPO / q_path).read_bytes(); old_q = git('show', BASE + ':' + q_path)
    first = b'## 1. Single-spike notation and partition form'
    old_last = b'## 27. Research hygiene'
    new_section = b'## 27. A proved short interface closes original M34 (30 November 2026)'
    new_last = b'## 28. Research hygiene'
    assert old_q[old_q.index(first):old_q.index(old_last)] == q[q.index(first):q.index(new_section)]
    assert old_q.split(old_last, 1)[1] == q.split(new_last, 1)[1]
    q_current = q[q.index(new_section):q.index(new_last)].decode()
    q_top = q[:q.index(first)].decode()

    plan_path = 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    plan = (REPO / plan_path).read_bytes(); old_plan = git('show', BASE + ':' + plan_path)
    plan_marker = b'### Current Q checkpoint:'
    assert plan.count(plan_marker) == old_plan.count(plan_marker) == 1
    assert plan.split(plan_marker, 1)[0] == old_plan.split(plan_marker, 1)[0]
    plan_current = marker_tail(plan, plan_marker).decode()

    parent_path = 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
    parent = (REPO / parent_path).read_bytes(); old_parent = git('show', BASE + ':' + parent_path)
    parent_marker = b'**Status:**'
    assert marker_tail(parent, parent_marker) == marker_tail(old_parent, parent_marker)
    parent_current = parent[:parent.index(parent_marker)].decode()

    closed = 'D1,D2,D6,D7,D8,D9,M12,M34,M56,M67,M78,M89'
    open_five = 'D3,D4,D5,M23,M45'
    for text in (q_current, plan_current):
        assert closed in text and open_five in text
        assert 'D3,D4,D5,M23,M34,M45' not in text
    hand_compact = current_handoff.replace('、', ',')
    assert closed in hand_compact and open_five in hand_compact
    assert '13 项排二已闭合' in current_handoff
    assert '12 项闭合、6 项待证' in current_handoff and 'D7=(1^6,2,1,1)' in current_handoff
    assert 'thirteen original exclusions' in q_current
    assert 'twelve exclusions are closed and six remain' in q_current
    assert 'D7=(1^6,2,1,1)' in q_current
    assert 'thirteen exclusions of 2 are closed' in plan_current
    assert 'twelve closed and six open' in plan_current
    assert 'five open: ' + open_five in parent_current
    assert 'twelve\nclosed and six open' in parent_current
    assert 'original D7 additionally remains open' in parent_current
    assert 'Original D7 still requires odd d>=5.' in q_top
    assert 'Section 27' in q_top and 'Sections 7–26 retain historical checkpoints' in q_top
    assert '父局面 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明' in current_handoff
    assert 'remain unproved' in q_current and 'remain open' in plan_current
    old_current = old_q[old_q.index(b'## 26.'):old_q.index(old_last)].decode()
    assert 'D3,D4,D5,M23,M34,M45' in old_current
    old_open = {'D3', 'D4', 'D5', 'M23', 'M34', 'M45'}
    new_open = set(open_five.split(','))
    assert old_open - new_open == {'M34'} and not new_open - old_open
    return {'historical_tail': {'bytes': len(tail), 'sha256': sha(tail), 'includes_marker': True, 'matches_fixed_input': True},
            'old_Q_sections_1_to_26_unchanged': True, 'old_Q_hygiene_body_unchanged': True,
            'old_plan_outside_current_block_unchanged': True, 'old_parent_proof_body_unchanged': True,
            'removed_original_parent_obligations': ['M34'], 'odd_d_ge5_closed_open': [13, 5],
            'odd_d_ge3_endpoint_closed_open': [12, 6], 'd3_additional_open': 'D7',
            'current_sections': {'HANDOFF.md': current_handoff, q_path: q_top + q_current,
                                 plan_path: plan_current, parent_path: parent_current},
            'tail_text': tail.decode(), 'old_tail_text': marker_tail(old_handoff, TAIL_MARKER).decode()}


def verify_json_artifacts(base, rows):
    result = []
    if isinstance(rows, dict):
        rows = [dict(value, path=key) if isinstance(value, dict) else {'path': key, 'sha256': value}
                for key, value in rows.items()]
    for row in rows:
        path = base / row['path']
        assert path.resolve().is_relative_to(REPO.resolve())
        result.append(verify_file(path, row['sha256'], row.get('bytes')))
    return result


def verify_sha_list(base, manifest_name, digest_name):
    manifest = base / manifest_name
    expected, named = (base / digest_name).read_text().strip().split(maxsplit=1)
    assert named == manifest_name and sha(manifest.read_bytes()) == expected
    result = []
    for line in manifest.read_text().splitlines():
        digest, relative = line.split(maxsplit=1)
        path = base / relative
        assert path.resolve().is_relative_to(REPO.resolve())
        result.append(verify_file(path, digest))
    return {'manifest_sha256': expected, 'files': result}


def check_archives(core):
    result = {}
    reviewer = ARCH / 'reviewer'
    own_matches = []
    for row in core['files']:
        prefix = 'audit/crim4_q_m34/reviewer/'
        if row['path'].startswith(prefix):
            rel = row['path'][len(prefix):]
            assert (OWN / rel).read_bytes() == (reviewer / rel).read_bytes(), rel
            own_matches.append(rel)
    result['reviewer_copy_matches_original'] = own_matches
    for name, expected in [('AUXILIARY_REVIEW_SEAL.json', '7491255be5698c4cfea0f6ba547e323347a578fecdb0b9739e9f305eb161efe1'),
                           ('MAIN_REVIEW_SEAL.json', '3d7bef46d6a002ee06e11f37804d8c96b00ad2d20e86d02d36c7679186966f0b')]:
        data = (reviewer / name).read_bytes()
        assert sha(data) == expected
        seal = json.loads(data)
        result[name] = {'sha256': expected, 'artifacts': verify_json_artifacts(reviewer, seal['artifacts'])}
    result['verifier_support'] = verify_sha_list(ARCH / 'verifier', 'SUPPORT_SHA256SUMS', 'SUPPORT_MANIFEST.sha256')
    result['verifier_main'] = verify_sha_list(ARCH / 'verifier/main', 'MAIN_SHA256SUMS', 'MAIN_MANIFEST.sha256')

    author = ARCH / 'author/main'
    seal = json.loads((author / 'AUTHOR_SEAL.json').read_text())
    manifest_bytes = (author / seal['manifest_file']).read_bytes()
    assert sha(manifest_bytes) == seal['manifest_sha256']
    manifest = json.loads(manifest_bytes)
    checked = verify_json_artifacts(author, manifest['artifacts'])
    assert len(checked) == seal['artifact_count'] == 25
    assert sum(row['bytes'] for row in checked) == seal['total_artifact_bytes']
    result['author_main'] = {'manifest_sha256': seal['manifest_sha256'], 'files': checked}
    for role, path, manifest_name in [('root', 'author/root_short_supports', 'FROZEN_ROOT_SUPPORT.json'),
                                       ('terminal', 'author/terminal', 'FROZEN_M34_SUPPORT_MANIFEST.json')]:
        base = ARCH / path
        data = (base / manifest_name).read_bytes()
        manifest = json.loads(data)
        result['author_' + role] = {'manifest_sha256': sha(data), 'files': verify_json_artifacts(base, manifest['files'])}

    report_gate = json.loads((ARCH / 'accepted_reports.json').read_text())
    assert report_gate['fixed_input'] == BASE and report_gate['reviewer_accepts'] and report_gate['fresh_verifier_accepts']
    report_paths = {
        ('Reviewer', 'auxiliary'): reviewer / 'AUXILIARY_REVIEW.md',
        ('Reviewer', 'main'): reviewer / 'MAIN_REVIEW.md',
        ('Fresh-context Verifier', 'auxiliary'): ARCH / 'verifier/SUPPORT_VERIFIER_REPORT.md',
        ('Fresh-context Verifier', 'main'): ARCH / 'verifier/main/MAIN_VERIFIER_REPORT.md',
    }
    reports = []
    for row in report_gate['reports']:
        path = report_paths[(row['role'], row['scope'])]
        bound = verify_file(path, row['sha256'])
        contents = path.read_text()
        assert row['manuscript_sha256'] in contents
        assert ('**ACCEPT' in contents or '**APPROVE' in contents)
        reports.append({**bound, 'role': row['role'], 'scope': row['scope'], 'manuscript_sha256': row['manuscript_sha256']})
    assert len(reports) == 4
    result['independent_report_bindings'] = reports
    return result


def slugs(text):
    found = set(); seen = {}; fenced = False
    for line in text.splitlines():
        if line.startswith('```') or line.startswith('~~~'):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = re.match(r'^#{1,6}\s+(.+?)\s*#*$', line)
        if not m:
            continue
        title = re.sub(r'<[^>]+>', '', m[1]).lower()
        slug = ''.join(c for c in title if c in '-_ ' or unicodedata.category(c)[0] in 'LN')
        slug = slug.replace(' ', '-')
        count = seen.get(slug, 0); seen[slug] = count + 1
        found.add(slug if count == 0 else slug + '-' + str(count))
    return found


def link_checks(relative, text, require_anchors):
    result = []; missing = []
    for match in re.finditer(r'(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)', text):
        target = match[1]
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith('//'):
            continue
        raw_path = unquote(parsed.path)
        path = ((REPO / relative).parent / raw_path).resolve() if raw_path else (REPO / relative)
        assert path.is_relative_to(REPO.resolve()), (relative, target)
        exists = path.is_file()
        row = {'source': relative, 'target': target, 'resolved': str(path.relative_to(REPO)), 'exists': exists}
        if not exists:
            missing.append(row)
        elif parsed.fragment and require_anchors and path.suffix.lower() == '.md':
            anchor = unquote(parsed.fragment)
            assert anchor in slugs(path.read_text()), (relative, target, 'missing heading anchor')
            row['anchor_exists'] = True
        result.append(row)
    return result, missing


def main():
    raw = (REPO / CORE_REL).read_bytes()
    assert sha(raw) == CORE_HASH and raw == (OUT / 'publication_core_manifest.json').read_bytes()
    core = json.loads(raw)
    observations = {'purpose': 'Publication-only; no mathematical program run or proof judgment reopened', 'core_sha256': CORE_HASH}
    observations['core'] = check_core(core)
    print('Core: 197 bound files; exact 198-file changed set including core; four existing files modified; HEAD and branch unchanged.')
    observations['proof_bindings'] = check_proofs(core)
    print('Proofs: both published titles and every byte from Fixed accepted input onward match the frozen manuscripts.')
    scope = check_history_and_current_scope()
    current_sections = scope.pop('current_sections')
    tail = scope.pop('tail_text'); old_tail = scope.pop('old_tail_text')
    observations['scope_and_history'] = scope
    print('History/scope: 17004-byte marked tail matches; old Q/plan/parent bodies preserved; only M34 removed; 13/5 and 12/6 with D7 open.')
    observations['archives'] = check_archives(core)
    print('Archives: both original Reviewer seals, both Verifier manifests, three author seals and four report bindings match the archived bytes.')

    link_rows = []
    for relative, contents in current_sections.items():
        checked, missing = link_checks(relative, contents, True)
        assert not missing, missing
        link_rows.extend(checked)
    for relative in ('research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md', 'research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md', 'audit/CRIM4_Q_M34_REVIEW.md'):
        checked, missing = link_checks(relative, (REPO / relative).read_text(), True)
        assert not missing, missing
        link_rows.extend(checked)
    _, historical_missing = link_checks('HANDOFF.md', tail, False)
    _, old_historical_missing = link_checks('HANDOFF.md', old_tail, False)
    missing_targets = {row['resolved'] for row in historical_missing}
    assert missing_targets == {row['resolved'] for row in old_historical_missing}
    assert len(missing_targets) == 2
    observations['current_links'] = link_rows
    observations['historical_missing_links_unchanged'] = historical_missing
    print(f'Current relative links/anchors: {len(link_rows)} checked, none missing. Two preexisting historical missing targets are unchanged.')
    observations['postseal_exposure'] = 'Archived author/Verifier metadata, report scopes and exposure declarations were read only after both own mathematical seals; no original mathematical verdict was based on them.'
    (OUT / 'observations.json').write_text(json.dumps(observations, indent=2, ensure_ascii=False) + '\n')
    print('No mathematical executable was run, imported or replayed. No repository file or prior seal was modified.')


if __name__ == '__main__':
    main()
