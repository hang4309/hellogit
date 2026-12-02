#!/usr/bin/env python3
"""Mechanical publication checks; no proof, novelty, source, Lean or CI review."""
import hashlib
import json
from pathlib import Path
import re
import string
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
from capture_run import capture_run

REPO = Path('/workspace/scratch/narayanan-round3-20261201/open-math-research')
BUNDLE = Path(__file__).resolve().parent
ROUND_REL = 'audit/narayanan01/round10'
ROUND = REPO / ROUND_REL
PARENT = '3364154a936ea237b5edb4309e5bc7293f2cc3a7'
MAIN = 'f82d7321cad795548e12c22adcfe503092250e91'
BRANCH = 'narayanan-01-20261201'
ALLOWED_CHANGED = {'HANDOFF.md', 'research/NARAYANAN_01_STATUS.md'}
PROOFS = {
    'research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md': ('bridge/ETA_ZERO_D_COVERAGE.author.md', 'b83cdb161e7c73e31001245ad50d287101a8ce7caa57adfd12c71514eee355e4'),
    'research/NARAYANAN_01_ETA_ZERO_J_BOUND.md': ('bridge/j/ETA_ZERO_J_BOUND.author.md', 'eb8244c077cff896168df6521fa1252cb7bf00cb1f9dad7b2c99a5811f066304'),
    'research/NARAYANAN_01_FIBER_RESIDUAL_BUDGET.md': ('cut_extension/MIXED_FIBER_TOTAL_BUDGET.author.md', '32296ac3214287e0f096e330fe75f03aa16dbbd3628e6ab7a805130334cbe128'),
    'research/NARAYANAN_01_NEAR_COMPLETE.md': ('integration/NARAYANAN_01_NEAR_COMPLETE.md', '3e2d0241142cf7267326d4607d8d57b1c4b697e9277d1a856fb3d61fdd079d32'),
}
checks = []


def sha(data):
    return hashlib.sha256(data).hexdigest()


def add(name, passed, **detail):
    checks.append({'check': name, 'pass': bool(passed), **detail})


def git(label, *args):
    meta = capture_run('git_' + label + '_attempt2', ['git', *args], REPO, BUNDLE / 'raw')
    if meta['exit_code'] != 0:
        raise RuntimeError(f'Git read failed: {label}; preserved in raw/')
    return (BUNDLE / 'raw' / f'git_{label}_attempt2.stdout').read_bytes()


# Validate the handoff root again before trusting its packaging assertions.
manifest = ROUND / 'REVIEW_INPUT_SHA256SUMS.txt'
anchor = sha(manifest.read_bytes())
add('review_input_anchor', anchor == '257a0c53e339522c2548188db737ed95afd950eda978c0c9e03b208fa86a2c32', actual=anchor)
if not checks[-1]['pass']:
    raise SystemExit('Frozen anchor changed')

head = git('head', 'rev-parse', 'HEAD').decode().strip()
branch = git('branch', 'branch', '--show-current').decode().strip()
status = git('status', 'status', '--porcelain=v1', '-z')
add('branch_and_parent', head == PARENT and branch == BRANCH, head=head, branch=branch)
tree_bytes = git('base_tree', 'ls-tree', '-r', '-z', PARENT)
base = []
changed = []
for record in tree_bytes.split(b'\0'):
    if not record:
        continue
    meta, name = record.split(b'\t', 1)
    mode, kind, oid = meta.decode().split()
    path = name.decode()
    local = REPO / path
    present = local.is_file()
    content = local.read_bytes() if present else b''
    local_git_oid = hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest() if present else None
    matches = present and local_git_oid == oid and kind == 'blob' and not local.is_symlink()
    row = {'path': path, 'mode': mode, 'kind': kind, 'base_git_oid': oid, 'worktree_git_oid': local_git_oid, 'present': present, 'bytes_equal': matches, 'current_sha256': sha(content) if present else None}
    base.append(row)
    if not matches:
        changed.append(path)
add('only_two_existing_files_changed', set(changed) == ALLOWED_CHANGED, changed=changed, base_tracked_files=len(base), unchanged_tracked_files=sum(row['bytes_equal'] for row in base))

untracked = git('untracked', 'ls-files', '--others', '--exclude-standard', '-z').decode().split('\0')
untracked = [path for path in untracked if path]
unexpected = [path for path in untracked if path not in PROOFS and not path.startswith(ROUND_REL + '/')]
add('new_file_scope', not unexpected and all(path in untracked for path in PROOFS), untracked_file_count=len(untracked), unexpected=unexpected)

target_bytes = (REPO / 'research/NARAYANAN_01_STATUS.md').read_bytes()
start = target_bytes.index(b'## 1. Exact fixed target\n')
end = target_bytes.index(b'## 2. ', start)
section = target_bytes[start:end]
add('exact_target_section', sha(section) == '412cf135f604887d8a17df259c55d8373bdd1a1290cd89d3c7ca920970d81588', byte_count=len(section), actual_sha256=sha(section))

handoff_bytes = (REPO / 'HANDOFF.md').read_bytes()
tail = handoff_bytes[-16619:]
parent_handoff = git('parent_handoff', 'show', f'{PARENT}:HANDOFF.md')
add('historical_main_handoff_tail', len(tail) == 16619 and sha(tail) == '1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4' and tail == parent_handoff[-16619:], byte_count=len(tail), actual_sha256=sha(tail), equals_parent_tail=tail == parent_handoff[-16619:], main_object_scope='Historical main object is absent locally; attempt 1 failure is preserved. Verification uses supplied main-tail hash and available parent tail, not a fresh main read.')
lean = sha((REPO / 'Narayanan01.lean').read_bytes())
add('lean_file_unchanged', lean == '7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9', actual_sha256=lean)

package = json.loads((ROUND / 'packaging_map.json').read_text())
proof_rows = []
for published, (source, expected) in PROOFS.items():
    a = (REPO / published).read_bytes()
    b = (ROUND / source).read_bytes()
    mapping = [row for row in package['proofs'] if row['published'] == published]
    ok = a == b and sha(a) == expected and len(mapping) == 1 and mapping[0]['source'] == source and mapping[0]['sha256'] == expected
    proof_rows.append({'published': published, 'accepted_source': source, 'expected_sha256': expected, 'actual_sha256': sha(a), 'bytes_equal_to_source': a == b, 'pass': ok})
add('four_proofs_exact_accepted_bytes', len(package['proofs']) == 4 and all(r['pass'] for r in proof_rows), proofs=proof_rows)

copy_rows = []
source_to_delivery = {}
delivery_to_source = {}
for row in package['copied']:
    path = REPO / row['to']
    actual = sha(path.read_bytes()) if path.is_file() else None
    copy_rows.append({'path': row['to'], 'expected_sha256': row['sha256'], 'actual_sha256': actual, 'pass': actual == row['sha256']})
    source_to_delivery[row['from']] = path
    delivery_to_source[str(path)] = Path(row['from'])
add('packaging_copies', all(r['pass'] for r in copy_rows), copy_count=len(copy_rows))

# Every nested checksum assertion is checked in its stated historical scope.
# SOURCE_LOCAL_CHECKSUMS are scope records, with explicit omitted-source mappings.
omitted = {r['local_source']: r for r in package['omitted_source_inspection_artifacts']}
manifest_rows = []
for checksum_file in sorted(ROUND.rglob('*')):
    if not checksum_file.is_file() or checksum_file == manifest:
        continue
    if not ('SHA256' in checksum_file.name or 'sha256' in checksum_file.name or 'CHECKSUMS' in checksum_file.name):
        continue
    origin = delivery_to_source.get(str(checksum_file), checksum_file)
    for number, line in enumerate(checksum_file.read_text().splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
        if not match:
            manifest_rows.append({'manifest': str(checksum_file.relative_to(REPO)), 'line': number, 'pass': False, 'reason': 'malformed checksum line'})
            continue
        expected, raw_path = match.groups()
        record = {'manifest': str(checksum_file.relative_to(REPO)), 'line': number, 'member': raw_path, 'expected_sha256': expected}
        is_absolute = Path(raw_path).is_absolute()
        candidate = Path(raw_path) if is_absolute else checksum_file.parent / raw_path
        original_member = str(Path(raw_path) if is_absolute else origin.parent / raw_path)
        if str(checksum_file.relative_to(ROUND)) == 'reviews/cut/INPUTS.sha256.txt' and candidate == REPO / 'HANDOFF.md':
            actual = sha(parent_handoff)
            record.update(scope='historical parent HANDOFF input, not current HANDOFF', actual_sha256=actual, pass_=actual == expected)
        elif candidate.is_file() and candidate.is_relative_to(REPO):
            actual = sha(candidate.read_bytes())
            record.update(scope='delivered repository file', actual_sha256=actual, pass_=actual == expected)
        elif original_member in source_to_delivery:
            delivered = source_to_delivery[original_member]
            actual = sha(delivered.read_bytes())
            record.update(scope='relocated exact delivered copy', delivered=str(delivered.relative_to(REPO)), actual_sha256=actual, pass_=actual == expected)
        elif original_member in omitted and 'SOURCE_LOCAL_CHECKSUMS' in checksum_file.name:
            omission = omitted[original_member]
            record.update(scope='explicitly omitted third-party inspection artifact; manifest hash agrees with packaging record', pass_=omission['sha256'] == expected)
        else:
            record.update(scope='unresolved manifest member', pass_=False)
        record['pass'] = record.pop('pass_')
        manifest_rows.append(record)
add('nested_and_historical_manifests', all(r['pass'] for r in manifest_rows), manifest_entry_count=len(manifest_rows), documented_omission_count=sum('explicitly omitted' in r.get('scope', '') for r in manifest_rows), unresolved=[r for r in manifest_rows if not r['pass']])

accepted_reviews = {
    'reviews/bridge/REVIEW.final.md': '1d997468f91ec085e981e661fd0ae5f79c9ef7a495b373e6775f830f5a2952be',
    'reviews/cut/REVIEW.md': '36104bb3794871460f1e51c3208e5a42da920ad280a50588ce9324b1c7701768',
    'reviews/dense/DENSE_JOINED_INDEPENDENT_REVIEW.md': '83c501044761822f12cdae11d00b788420de29cf8928a1e1de15b4316de2e931',
    'reviews/dense/INTEGRATED_REVIEW_ADDENDUM.md': 'b66320651674a389084796f336ee0240405dfb69b730c4811b600abda06145b9',
}
review_rows = []
readme = (ROUND / 'README.md').read_text()
for path, expected in accepted_reviews.items():
    content = (ROUND / path).read_bytes()
    review_rows.append({'path': path, 'expected_sha256': expected, 'actual_sha256': sha(content), 'hash_present_in_public_readme': expected in readme, 'pass': sha(content) == expected and expected in readme})
bridge_meta = json.loads((ROUND / 'reviews/bridge/metadata.final.json').read_text())
add('accepted_review_hashes', all(r['pass'] for r in review_rows), reviews=review_rows)
add('bridge_accepted_inputs', bridge_meta['inputs']['ETA_ZERO_D_COVERAGE.author.md'] == PROOFS['research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md'][1] and bridge_meta['inputs']['j/ETA_ZERO_J_BOUND.author.md'] == PROOFS['research/NARAYANAN_01_ETA_ZERO_J_BOUND.md'][1])
add('cut_accepted_input', PROOFS['research/NARAYANAN_01_FIBER_RESIDUAL_BUDGET.md'][1] in (ROUND / 'reviews/cut/INPUTS.sha256.txt').read_text())
add('dense_accepted_input', PROOFS['research/NARAYANAN_01_NEAR_COMPLETE.md'][1] in (ROUND / 'reviews/dense/INTEGRATED_REVIEW_ADDENDUM.md').read_text())

# Conservative Markdown destination scanner: nested destination parentheses,
# escaped punctuation, reference definitions, and GitHub-style heading anchors.
def strip_code(text):
    output = []
    fence = None
    for line in text.splitlines(keepends=True):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence is None and match:
            fence = match.group(1)
            output.append('\n' if line.endswith('\n') else '')
        elif fence is not None:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence):
                fence = None
            output.append('\n' if line.endswith('\n') else '')
        else:
            output.append(line)
    text = ''.join(output)
    return re.sub(r'(`+)([^`]|`(?!`))*?\1', '', text)


def destinations(text):
    text = strip_code(text)
    found = []
    for match in re.finditer(r'!?\[(?:\\.|[^\]\\])*\]\(', text):
        index = match.end()
        depth = 1
        begin = index
        while index < len(text) and depth:
            ch = text[index]
            if ch == '\\':
                index += 2
                continue
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
            index += 1
        if depth:
            continue
        inside = text[begin:index - 1].strip()
        destination = inside[1:inside.index('>')] if inside.startswith('<') and '>' in inside else inside.split()[0] if inside else ''
        found.append((text.count('\n', 0, match.start()) + 1, destination))
    for match in re.finditer(r'^ {0,3}\[[^\]\n]+\]:\s*(<[^>]+>|\S+)', text, re.MULTILINE):
        found.append((text.count('\n', 0, match.start()) + 1, match.group(1).strip('<>')))
    return found


def heading_ids(text):
    ids = set()
    counts = {}
    for line in text.splitlines():
        match = re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*$', line)
        if not match:
            continue
        heading = re.sub(r'!?\[([^\]]+)\]\([^)]+\)', r'\1', match.group(1))
        heading = re.sub(r'<[^>]+>', '', heading).lower()
        heading = ''.join(ch for ch in heading if ch not in string.punctuation or ch in '-_')
        heading = re.sub(r'\s', '-', heading.strip())
        count = counts.get(heading, 0)
        counts[heading] = count + 1
        ids.add(heading + (f'-{count}' if count else ''))
    ids.update(re.findall(r'(?:id|name)=[\"\']([^\"\']+)', text))
    return ids


link_rows = []
md_paths = sorted({REPO / p for p in [*PROOFS, *ALLOWED_CHANGED]} | set(ROUND.rglob('*.md')))
future_root = (ROUND / 'verify_bundle').resolve()
for path in md_paths:
    full = path.read_text()
    segments = [('publication', full)]
    if path == REPO / 'HANDOFF.md':
        segments = [('publication', handoff_bytes[:-16619].decode()), ('inherited main historical tail', tail.decode())]
    for scope, text in segments:
        for line, destination in destinations(text):
            destination = re.sub(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]\\^_`{|}~])', r'\1', destination)
            parts = urlsplit(destination)
            if parts.scheme or parts.netloc:
                continue
            target_path = unquote(parts.path)
            target = (path.parent / target_path).resolve() if target_path else path.resolve()
            permitted_future = target == (ROUND / 'PUBLICATION_SHA256SUMS.txt').resolve() or target == future_root or target.is_relative_to(future_root)
            exists = target.exists()
            anchor_ok = True
            if exists and parts.fragment and target.suffix.lower() == '.md' and not parts.fragment.startswith('L'):
                anchor_ok = unquote(parts.fragment) in heading_ids(target.read_text())
            historical_missing = scope == 'inherited main historical tail' and not exists
            row = {'from': str(path.relative_to(REPO)), 'segment': scope, 'segment_line': line, 'destination': destination, 'resolved': str(target.relative_to(REPO)) if target.is_relative_to(REPO) else str(target), 'exists': exists, 'anchor_ok': anchor_ok, 'permitted_future_delivery': permitted_future, 'historical_missing': historical_missing}
            row['pass'] = (exists and anchor_ok) or permitted_future or historical_missing
            link_rows.append(row)
add('internal_markdown_links', all(r['pass'] for r in link_rows), markdown_files=len(md_paths), internal_links=len(link_rows), inherited_missing_not_new=[r for r in link_rows if r['historical_missing']], unresolved_new=[r for r in link_rows if not r['pass']])

summary = {
    'scope': 'Mechanical preservation and publication contract checks only, not a new mathematical proof review or novelty/external peer review.',
    'checks': checks,
    'base_files': base,
    'packaging_copy_entries': copy_rows,
    'nested_manifest_entries': manifest_rows,
    'markdown_links': link_rows,
    'git_status_porcelain_records': [r for r in status.decode().split('\0') if r],
    'pass': all(row['pass'] for row in checks),
}
with (BUNDLE / 'static_publication.results.json').open('x') as file:
    file.write(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'checks': checks, 'pass': summary['pass']}, indent=2, ensure_ascii=False))
sys.exit(0 if summary['pass'] else 1)
