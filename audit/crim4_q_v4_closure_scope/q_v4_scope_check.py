from pathlib import Path, PurePosixPath
import difflib
import hashlib
import json
import posixpath
import re
import subprocess
import urllib.parse

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
FINAL = ROOT / 'q_v4_final'
FIXED = '064d7b7d2f1e389a07e329b8e4357ba1e5895bed'
PENDING = 'audit/CRIM4_Q_V4_CLOSURE_REVIEW.md'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def git_bytes(path, revision=FIXED):
    return subprocess.check_output(['git', 'show', revision + ':' + path], cwd=REPO)

def checked_read(path):
    data = path.read_bytes()
    return data, digest(data)

def links(text):
    # All link destinations in the reviewed artifact set use this simple form.
    return re.findall(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text)

def headings(text):
    found = set()
    duplicates = {}
    in_fence = False
    for line in text.splitlines():
        if re.match(r'^\s*(```|~~~)', line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r'^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$', line)
        if not match:
            continue
        slug = re.sub(r'<[^>]*>', '', match.group(1)).lower()
        slug = re.sub(r'''[!"#$%&'()*+,./:;<=>?@\[\]\\^`{|}~]''', '', slug)
        slug = slug.replace(' ', '-')
        count = duplicates.get(slug, 0)
        duplicates[slug] = count + 1
        found.add(slug if not count else slug + '-' + str(count))
    found.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', text))
    return found

manifest_bytes, manifest_hash = checked_read(FINAL / 'note_bindings.json')
status_bytes, status_hash = checked_read(FINAL / 'status_bindings.json')
notes = json.loads(manifest_bytes)
statuses = json.loads(status_bytes)
result = {'fixed_head': FIXED, 'note_manifest_sha256': manifest_hash,
          'status_manifest_sha256': status_hash, 'bindings': [], 'status_diffs': [],
          'fixed_source_manifests': [], 'new_input_bindings': [], 'old_audit_bindings': [],
          'links_checked': [], 'pending_links': [], 'link_defects': [],
          'incoming_heading_checks': [], 'scanned_bytes_sha256': {}}

for name, rec in notes.items():
    for kind in ('draft', 'final'):
        data, actual = checked_read(Path(rec[kind]))
        result['bindings'].append({'path': rec[kind], 'kind': kind, 'bytes': len(data),
                                   'actual': actual, 'expected': rec[kind + '_sha256'],
                                   'match': actual == rec[kind + '_sha256']})
for rel, rec in statuses.items():
    old = git_bytes(rel)
    new, actual = checked_read(Path(rec['path']))
    result['bindings'].append({'path': rel, 'kind': 'fixed', 'actual': digest(old),
                               'expected': rec['old_sha256'], 'match': digest(old) == rec['old_sha256']})
    result['bindings'].append({'path': rec['path'], 'kind': 'final', 'actual': actual,
                               'expected': rec['new_sha256'], 'match': actual == rec['new_sha256']})
    diff_path = FINAL / (PurePosixPath(rel).name + '.status.diff')
    supplied, supplied_hash = checked_read(diff_path)
    computed = ''.join(difflib.unified_diff(old.decode().splitlines(keepends=True),
                      new.decode().splitlines(keepends=True), fromfile='064d7b7/' + rel,
                      tofile='closure/' + rel)).encode()
    result['status_diffs'].append({'path': str(diff_path), 'sha256': supplied_hash,
                                  'exactly_matches_fixed_to_final': supplied == computed})

tracked = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', FIXED], cwd=REPO).decode().splitlines()
overlays = {str(p.relative_to(FINAL)): p for p in FINAL.rglob('*') if p.is_file()
            and (str(p.relative_to(FINAL)).startswith(('research/', 'audit/')) or p.name == 'HANDOFF.md')}
all_paths = set(tracked) | set(overlays)
cache = {}
def read_overlay(rel):
    if rel not in cache:
        data = overlays[rel].read_bytes() if rel in overlays else git_bytes(rel)
        result['scanned_bytes_sha256'][rel] = digest(data)
        cache[rel] = data.decode()
    return cache[rel]

def resolve(source, destination):
    parsed = urllib.parse.urlsplit(destination)
    if parsed.scheme or parsed.netloc:
        return None
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), urllib.parse.unquote(parsed.path))) if parsed.path else source
    return target, urllib.parse.unquote(parsed.fragment)

for source in sorted(overlays):
    if not source.endswith('.md'):
        continue
    body = read_overlay(source)
    for destination in links(body):
        resolved = resolve(source, destination)
        if resolved is None:
            continue
        target, anchor = resolved
        entry = {'source': source, 'destination': destination, 'target': target, 'anchor': anchor}
        if target == PENDING and target not in all_paths:
            result['pending_links'].append(entry)
        elif target not in all_paths:
            result['link_defects'].append(dict(entry, defect='missing target'))
        elif anchor and target.endswith('.md') and anchor not in headings(read_overlay(target)):
            result['link_defects'].append(dict(entry, defect='missing heading'))
        else:
            result['links_checked'].append(entry)

# Check incoming links from unchanged Markdown into changed headings.
for source in sorted(p for p in tracked if p.endswith('.md') and p not in overlays):
    for destination in links(read_overlay(source)):
        resolved = resolve(source, destination)
        if resolved is None:
            continue
        target, anchor = resolved
        if target in overlays and anchor:
            valid = anchor in headings(read_overlay(target))
            result['incoming_heading_checks'].append({'source': source, 'target': target,
                                                      'anchor': anchor, 'valid': valid})
            if not valid:
                result['link_defects'].append({'source': source, 'destination': destination,
                                              'target': target, 'anchor': anchor,
                                              'defect': 'unchanged incoming link lost heading'})

for name in notes:
    rel = 'research/' + name
    body = read_overlay(rel)
    for line in body.splitlines():
        fixed = re.search(r'\|\s*`?(research/[^`|\s]+)`?\s*\|\s*`?([0-9a-f]{64})`?\s*\|', line)
        if fixed:
            path, expected = fixed.groups()
            data = git_bytes(path)
            result['fixed_source_manifests'].append({'source': rel, 'path': path, 'revision': FIXED,
                                                    'expected': expected, 'actual': digest(data),
                                                    'match': digest(data) == expected})
        new = re.search(r'\[[^\]]+\]\((CRIM4_Q_R_[^)]+\.md)\)\s*\|\s*`([0-9a-f]{64})`', line)
        if new:
            path, expected = new.groups()
            actual = digest((FINAL / 'research' / path).read_bytes())
            result['new_input_bindings'].append({'source': rel, 'path': path, 'expected': expected,
                                                'actual': actual, 'match': actual == expected})

for rel in ('audit/CRIM4_Q_V4_PROGRESS_REVIEW.md', 'audit/CRIM4_Q_M67_DIRECT_MERGE_REVIEW.md'):
    for line in read_overlay(rel).splitlines():
        match = re.search(r'\[[^\]]+\]\(([^)]+)\)\s*\|\s*`([0-9a-f]{64})`', line)
        if not match:
            continue
        destination, expected = match.groups()
        pinned = re.fullmatch(r'https://github\.com/hang4309/open-math-research/blob/([0-9a-f]{40})/(.+)', destination)
        if pinned:
            revision, path = pinned.groups()
        else:
            resolved = resolve(rel, destination)
            if resolved is None:
                continue
            path, _ = resolved
            revision = FIXED
        data = git_bytes(path, revision)
        working = (REPO / path).read_bytes()
        result['old_audit_bindings'].append({'source': rel, 'path': path, 'revision': revision,
                                            'expected': expected, 'actual': digest(data),
                                            'match': digest(data) == expected,
                                            'working_tree_unchanged_from_fixed': working == git_bytes(path),
                                            'overlaid': path in overlays})

prefix, prefix_hash = checked_read(ROOT / 'q_v4_handoff_prefix.md')
handoff, handoff_hash = checked_read(FINAL / 'HANDOFF.md')
tail = handoff[len(prefix):] if handoff.startswith(prefix) else b''
result['handoff'] = {'prefix_sha256': prefix_hash, 'prefix_bytes': len(prefix),
                     'starts_with_reviewed_prefix': handoff.startswith(prefix),
                     'final_sha256': handoff_hash, 'suffix_bytes': len(tail),
                     'suffix_sha256': digest(tail),
                     'suffix_expected_match': digest(tail) == 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45',
                     'suffix_equals_fixed_tail': tail == git_bytes('HANDOFF.md')[-17004:],
                     'math_commit_sha_count': prefix.count(b'MATH_COMMIT_SHA'),
                     'math_commit_short_count': prefix.count(b'MATH_COMMIT_SHORT')}
result['repo_end_head'] = subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO).decode().strip()
result['repo_end_status'] = subprocess.check_output(['git','status','--porcelain'],cwd=REPO).decode()
result['summary'] = {
    'all_bindings_match': all(c['match'] for c in result['bindings']),
    'all_six_status_diffs_exact': len(result['status_diffs']) == 6 and all(c['exactly_matches_fixed_to_final'] for c in result['status_diffs']),
    'fixed_source_manifest_rows': len(result['fixed_source_manifests']),
    'fixed_source_manifest_rows_match': all(c['match'] for c in result['fixed_source_manifests']),
    'new_input_binding_rows': len(result['new_input_bindings']),
    'new_input_binding_rows_match': all(c['match'] for c in result['new_input_bindings']),
    'old_audit_binding_rows': len(result['old_audit_bindings']),
    'old_audit_bindings_match': all(c['match'] for c in result['old_audit_bindings']),
    'old_working_artifacts_unchanged': all(c['working_tree_unchanged_from_fixed'] for c in result['old_audit_bindings']),
    'outgoing_relative_links_resolved': len(result['links_checked']),
    'pending_new_audit_links': len(result['pending_links']),
    'incoming_heading_checks': len(result['incoming_heading_checks']),
    'link_defects': len(result['link_defects']),
    'repository_unchanged': result['repo_end_head'] == FIXED and not result['repo_end_status'],
}
output = ROOT / 'q_v4_scope_check_results.json'
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'summary': result['summary'], 'handoff': result['handoff'],
                  'link_defects': result['link_defects'],
                  'report_path': str(output), 'report_sha256': digest(output.read_bytes())},
                 ensure_ascii=False, indent=2))
