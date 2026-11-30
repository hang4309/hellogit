"""Publication bytes and scope only. Never imports or executes project code."""
from pathlib import Path
import hashlib, json, re, subprocess, sys, urllib.parse

REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT = Path('/workspace/scratch/e844b1884790/d4_final_publication_verify')
SCRATCH = Path('/workspace/scratch/e844b1884790')
AUDIT = REPO / 'audit/crim4_q_d4_short_interface'
BASE = 'e4f01b60ba7d5db1d141c203be992667b8ca277f'
MREL = 'audit/crim4_q_d4_short_interface/PUBLICATION_INPUT_SHA256SUMS.txt'
MHASH = 'd453937f68df25cb5612d10045a16b175a4fe7f675d0b1436770f608ea47a95e'
XREL = 'audit/crim4_q_d4_short_interface/PUBLICATION_EXTERNAL_REFRESH.json'
XHASH = '539b61a7e8a475a7c04b5b24e020678b614f2cf7e34ae9519ecba17ee1183941'
checks, detail = [], {}

def sha(b): return hashlib.sha256(b).hexdigest()
def check(name, ok, **more):
    checks.append({'check': name, 'ok': bool(ok), **more})
def git(*args): return subprocess.check_output(['git', *args], cwd=REPO)
def old(path): return git('show', BASE + ':' + path)
def split_once(data, marker):
    assert data.count(marker) == 1, ('nonunique marker', marker)
    n = data.index(marker)
    return data[:n], data[n:]
def cached(path):
    return any(p in {'__pycache__', '.cache', '.pytest_cache', '.mypy_cache', 'node_modules'} for p in path.parts) or path.suffix in {'.pyc', '.pyo'}
def files(directory): return {p.relative_to(directory): p for p in directory.rglob('*') if p.is_file() and not cached(p)}

# Pin the intake manifest before using any records.
manifest = (REPO / MREL).read_bytes()
assert sha(manifest) == MHASH, 'pinned manifest differs'
rows = []
for line in manifest.decode().splitlines():
    m = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
    assert m and not Path(m[2]).is_absolute() and '..' not in Path(m[2]).parts
    raw = (REPO / m[2]).read_bytes()
    rows.append({'path': m[2], 'expected': m[1], 'sha256': sha(raw), 'bytes': len(raw)})
listed = {r['path'] for r in rows}
check('frozen_input_manifest', len(rows) == 347 and len(listed) == 347 and all(r['expected'] == r['sha256'] for r in rows), files=len(rows), bytes=sum(r['bytes'] for r in rows), sha256=MHASH)
check('base_head', git('rev-parse', 'HEAD').decode().strip() == BASE, expected=BASE)
check('research_branch', git('branch', '--show-current').decode().strip() == 'crim4-staircase-sg-20261129')
changed = set(git('diff', '--name-only', '-z', 'HEAD').decode().split('\0')) | set(git('ls-files', '--others', '--exclude-standard', '-z').decode().split('\0'))
changed.discard('')
expected_set = listed | {MREL, XREL}
check('complete_349_file_input_set', changed == expected_set and len(changed) == 349, actual=len(changed), missing=sorted(expected_set-changed), additional=sorted(changed-expected_set))
external = (REPO / XREL).read_bytes()
check('external_refresh_pin', sha(external) == XHASH, sha256=sha(external), bytes=len(external))
OUT.joinpath('BOUND_PUBLICATION_EXTERNAL_REFRESH.json').write_bytes(external)
detail['input_files'] = rows + [{'path': MREL, 'sha256': sha(manifest), 'bytes': len(manifest)}, {'path': XREL, 'sha256': sha(external), 'bytes': len(external)}]

binding = json.loads((AUDIT / 'PUBLICATION_BINDING.json').read_text())
proof_specs = [
    ('U1', 'CRIM4_Q_D4_U1_OBSTRUCTION.md', 'a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02', b'**Fixed accepted input:**'),
    ('U2', 'CRIM4_Q_D4_U2_OBSTRUCTION.md', '38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f', b'**Fixed accepted input:**'),
    ('Cgap', 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md', 'f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2', b'**Old accepted input:**'),
]
detail['proof_bodies'] = []
for name, filename, frozen_hash, marker in proof_specs:
    frozen = (AUDIT / 'frozen' / filename).read_bytes()
    published = (REPO / 'research' / filename).read_bytes()
    frozen_header, frozen_body = split_once(frozen, marker)
    header, body = split_once(published, marker)
    declared = next(x for x in binding['proofs'] if x['name'] == name)
    check('proof_body_' + name, sha(frozen) == frozen_hash and body == frozen_body and header.splitlines()[0] == frozen_header.splitlines()[0] and b'Original D4 and the original parent remain open.' in header)
    check('proof_binding_record_' + name, declared['frozen_sha256'] == sha(frozen) and declared['published_sha256'] == sha(published) and declared['body_sha256'] == sha(body) and declared['unchanged_body_marker'].encode() == marker)
    detail['proof_bodies'].append({'name': name, 'frozen_sha256': sha(frozen), 'published_sha256': sha(published), 'body_sha256': sha(body), 'body_bytes': len(body), 'published_header_bytes': len(header)})

nav_specs = {
    'HANDOFF_PREFIX.md': 'fd2b90ad2a2148346dfba1bd5dd16147a305963d4ebf632da800debd8af63c55',
    'Q_SECTION_29.md': 'a27b8a42343ac27f2b648634bad0a639296b4011407b7491dfc57def08482530',
    'PLAN_CURRENT.md': 'a959be3dc1d8cabedfa3cb2026a8cedbabfdaaf7b0f73a4d4e69c1d70bbbaebd',
}
nav = {}
for filename, expected in nav_specs.items():
    raw = (AUDIT / 'navigation' / filename).read_bytes()
    copies = [SCRATCH / 'd4_integration' / filename, AUDIT / 'reviewer/integration/frozen_inputs' / filename, AUDIT / 'verifier/integration_logic/integration/inputs' / filename]
    check('navigation_frozen_' + filename, sha(raw) == expected and all(p.read_bytes() == raw for p in copies) and binding['frozen_navigation_sha256'][filename] == expected, sha256=sha(raw), bytes=len(raw))
    nav[filename] = raw

handoff = (REPO / 'HANDOFF.md').read_bytes()
hm = '## 以下完整保留原有总交接（历史快照）'.encode()
hprefix, htail = split_once(handoff, hm)
_, old_htail = split_once(old('HANDOFF.md'), hm)
check('handoff_exact_navigation_prefix', hprefix == nav['HANDOFF_PREFIX.md'])
check('handoff_historical_tail', htail == old_htail and len(htail) == 17004 and sha(htail) == 'a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45', bytes=len(htail), sha256=sha(htail))

qpath = 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
q, oq = (REPO/qpath).read_bytes(), old(qpath)
qfirst = b'## 1. Single-spike notation and partition form'
qnew = b'## 29. Both short gaps equal one; the A=1 shortcut is refuted (30 November 2026)'
qoldh, qnewh = b'## 29. Research hygiene', b'## 30. Research hygiene'
qoldbody = oq[oq.index(qfirst):oq.index(qoldh)]
qbody = q[q.index(qfirst):q.index(qnew)]
check('q_sections_1_to_28_unchanged', qbody == qoldbody and sha(qbody) == '5a50902bc2a326d6f84facadaaabc6188e6a34990f744702468aa39786d71c56', bytes=len(qbody), sha256=sha(qbody))
check('q29_exact_navigation', q[q.index(qnew):q.index(qnewh)] == nav['Q_SECTION_29.md'])
check('q_hygiene_only_heading_renumbered', q[q.index(qnewh)+len(qnewh):] == oq[oq.index(qoldh)+len(qoldh):])

planpath = 'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
plan, oplan = (REPO/planpath).read_bytes(), old(planpath)
pprefix, pcurrent = split_once(plan, b'### Current Q checkpoint:')
old_pprefix, _ = split_once(oplan, b'### Current Q checkpoint:')
check('plan_prefix_unchanged', pprefix == old_pprefix and sha(pprefix) == '65ac6bae527b00811be50a6f466c2baf0f2bfd2aa800557821974c5d4905e99c', bytes=len(pprefix), sha256=sha(pprefix))
check('plan_current_exact_navigation', pcurrent == nav['PLAN_CURRENT.md'])

ledgerpath = 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
ledger, oledger = (REPO/ledgerpath).read_bytes(), old(ledgerpath)
lheader, lbody = split_once(ledger, b'**Status:**')
_, old_lbody = split_once(oledger, b'**Status:**')
check('old_parent_ledger_body_unchanged', lbody == old_lbody and sha(lbody) == 'ebd65970fa43f16937a0878857ceb96028f2c4ccdec18cfb0457ba93ac60d02d', bytes=len(lbody), sha256=sha(lbody))
detail['old_d4_manuscripts'] = []
for filename in ['CRIM4_Q_ORIGINAL_D4_REDUCTION.md', 'CRIM4_Q_D4_TERMINAL_SUPPORTS.md', 'CRIM4_Q_D4_GAP_S_SUPPORT.md', 'CRIM4_Q_D4_ODD_GAP_REPLIES.md']:
    rel = 'research/' + filename
    raw = (REPO/rel).read_bytes()
    check('old_d4_unchanged_' + filename, raw == old(rel))
    detail['old_d4_manuscripts'].append({'path': rel, 'sha256': sha(raw), 'bytes': len(raw)})

# Independently match archived directories to their original sealed source locations.
source_dirs = {
    'author/short': 'd4_short_gap_author', 'author/cgap': 'd4_cgap_author',
    'reviewer/u1': 'd4_u1_review', 'reviewer/u2': 'd4_u2_review',
    'reviewer/cgap': 'd4_cgap_review', 'reviewer/integration': 'd4_integration_review',
    'verifier/u1_u2': 'd4_obstruction_verifier/sealed_u1_u2',
    'verifier/cgap': 'd4_obstruction_verifier/sealed_cgap',
    'verifier/integration_logic': 'd4_obstruction_verifier/sealed_integration_logic',
    'recovery': 'd4_publication_verify',
}
detail['archive_equality'] = []
for subdir, source in source_dirs.items():
    archived, original = files(AUDIT/subdir), files(SCRATCH/source)
    record = {'archive': subdir, 'source': str(SCRATCH/source), 'files': len(archived), 'bytes': sum(p.stat().st_size for p in archived.values()), 'missing': [str(x) for x in sorted(original.keys()-archived.keys())], 'extra': [str(x) for x in sorted(archived.keys()-original.keys())], 'mismatch': [str(x) for x in sorted(archived.keys() & original.keys()) if archived[x].read_bytes() != original[x].read_bytes()]}
    check('archive_bytes_' + subdir, not record['missing'] and not record['extra'] and not record['mismatch'] and record['files'] == binding['archives'][subdir]['files'] and record['bytes'] == binding['archives'][subdir]['bytes'])
    detail['archive_equality'].append(record)

seal_rows = []
for seal in sorted(AUDIT.rglob('SHA256SUMS*')):
    for line in seal.read_text().splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        assert m and not Path(m[2]).is_absolute() and '..' not in Path(m[2]).parts
        target = seal.parent / m[2]
        seal_rows.append({'seal': str(seal.relative_to(REPO)), 'target': m[2], 'ok': target.is_file() and sha(target.read_bytes()) == m[1]})
check('all_archived_seal_entries', all(r['ok'] for r in seal_rows), entries=len(seal_rows), files=len({r['seal'] for r in seal_rows}))
detail['archive_seal_entries'] = seal_rows

report_hashes = {
    'reviewer/u1/REPORT_U1.md':'72687c0e85277ba9b4f43ea0c73a0fa1ede9bcb820b74f9e43db1941477bb95a',
    'reviewer/u2/REPORT_U2.md':'a22341b68492b91cce40fc476ea89b52cdec315cfe4ef7bb42487e5f8ce54cd7',
    'reviewer/cgap/REPORT_CGAP.md':'b4200f19d8f174373a50d85c5330fee387b3be956d651cb69833570128af4d69',
    'reviewer/integration/REPORT_INTEGRATION_LOGIC.md':'a2da6cef3df27ae5c19219e3c90c695dd5f8ee51d33c47ef9513ed559356d674',
    'verifier/u1_u2/U1_U2_VERIFIER_REPORT.md':'f93c151977fa5ecc7df9842ab0a19177d24f0f90cad6acafdef33ce966867134',
    'verifier/cgap/CGAP_VERIFIER_REPORT.md':'abd5c02a9c8fd05650567649ff3cbd276d4cc42bdd2d12cf52da5d2aad9d32e8',
    'verifier/integration_logic/integration/LOGIC_VERIFIER_ADDENDUM.md':'bfbec9975f6e6556c4d6204e91c127052a21f68d69552a5653cbf46a76e817ec',
    'recovery/PUBLICATION_VERDICT.md':'0cd51c283ab97d27c73c4b32fc010fb8ce91c518e742f47b6cd219838b26af0e',
}
audit_text = (REPO/'audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md').read_text()
for rel, expected in report_hashes.items():
    check('report_bound_' + rel, sha((AUDIT/rel).read_bytes()) == expected and (rel.startswith('recovery/') or expected in audit_text), sha256=expected)
check('fresh_verifier_PLAN_scope_explicit', 'The fresh Verifier only hash-bound PLAN_CURRENT; it did not judge\nthat document\'s content.' in audit_text)

# Bind source/output/exit records; do not execute any recorded command.
run_rows = []
for role in ['u1','u2','cgap']:
    p = AUDIT/'reviewer'/role/'runs/symbolic_review_01'
    s = json.loads((p/'status.json').read_text())
    ok = s['exit_code'] == 0 and (p/'stderr.txt').read_bytes() == b''
    for key, filename in [('source_sha256','executed_source.py'),('stdout_sha256','stdout.txt'),('stderr_sha256','stderr.txt')]:
        ok = ok and s[key] == sha((p/filename).read_bytes())
    run_rows.append({'role': 'Reviewer/' + role, 'exit': s['exit_code'], 'record_binding_ok': ok})
for rel, expected_exit in [('u1_u2/evidence/00_literal_reader_failure',1), ('u1_u2/evidence/02_symbolic_u1_u2',0), ('cgap/evidence/04_symbolic_cgap',0), ('integration_logic/evidence/05_integration_capture',0)]:
    p = AUDIT/'verifier'/rel
    actual_exit = int((p/'exit.txt').read_text())
    run_rows.append({'role': 'Verifier/' + rel, 'exit': actual_exit, 'record_binding_ok': actual_exit == expected_exit, 'stderr_bytes': (p/'stderr.txt').stat().st_size})
check('recorded_role_exits_and_reviewer_stream_bindings', all(r['record_binding_ok'] for r in run_rows))
detail['archived_run_records_read_only'] = run_rows

# Current links only: historical preserved blocks remain separately disclosed.
segments = {'HANDOFF.md': hprefix, qpath: q[:q.index(qfirst)] + nav['Q_SECTION_29.md'], planpath: pcurrent, ledgerpath: lheader, 'audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md': audit_text.encode()}
for _, filename, _, _ in proof_specs: segments['research/'+filename] = (REPO/'research'/filename).read_bytes()
def slugs(data):
    counts, result = {}, set()
    for line in data.decode().splitlines():
        m = re.match(r'^#{1,6} +(.+?)\s*#*$', line)
        if not m: continue
        slug = re.sub(r'[^\w\- ]', '', m[1].lower(), flags=re.UNICODE).replace(' ', '-')
        n = counts.get(slug,0); counts[slug] = n+1
        result.add(slug if n == 0 else slug+'-'+str(n))
    return result
links = []
for rel, raw in segments.items():
    for match in re.finditer(r'\[[^\]\n]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)', raw.decode()):
        url = match[1]
        if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:', url): continue
        urlpath, _, anchor = url.partition('#')
        target = ((REPO/rel).parent / urllib.parse.unquote(urlpath)).resolve() if urlpath else (REPO/rel)
        ok = target.exists() and (not anchor or (target.is_file() and urllib.parse.unquote(anchor) in slugs(target.read_bytes())))
        links.append({'source': rel, 'link': url, 'ok': ok})
check('current_relative_links_and_anchors', all(x['ok'] for x in links), links=len(links))
detail['current_links'] = links

allowed_single = {'HANDOFF.md',qpath,planpath,ledgerpath,'audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md'} | {'research/'+x[1] for x in proof_specs}
outside = [p for p in changed if p not in allowed_single and not p.startswith('audit/crim4_q_d4_short_interface/')]
cache_paths = [p for p in changed if cached(Path(p))]
symlinks = [p for p in changed if (REPO/p).is_symlink()]
check('only_Q_publication_paths', not outside, outside=outside)
check('no_cache_or_symlink_publication', not cache_paths and not symlinks, caches=cache_paths, symlinks=symlinks)
privacy_patterns = {
    'private_key': rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
    'github_token': rb'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,})',
    'openai_token': rb'sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{30,}',
    'aws_access_key': rb'AKIA[0-9A-Z]{16}',
    'authorization_bearer': rb'(?i)authorization\s*[:=]\s*[\"\x27]?bearer\s+[A-Za-z0-9_.-]{20,}',
    'email_address': rb'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
}
privacy_hits, binary_paths = [], []
for rel in sorted(changed):
    raw = (REPO/rel).read_bytes()
    try: raw.decode('utf-8')
    except UnicodeDecodeError: binary_paths.append(rel)
    for kind, pattern in privacy_patterns.items():
        for m in re.finditer(pattern, raw):
            privacy_hits.append({'path':rel, 'kind':kind, 'line':raw[:m.start()].count(b'\n')+1})
check('privacy_pattern_scan_no_hits', not privacy_hits, hits=len(privacy_hits))
check('all_publication_inputs_utf8_text', not binary_paths, non_utf8_paths=binary_paths)
detail['privacy_pattern_hits_without_values'] = privacy_hits
detail['external_refresh_scope'] = json.loads(external)
check('external_refresh_declared_scope', detail['external_refresh_scope']['prepublication_pr'] == {'state':'open','draft':True,'merged':False,'head_sha':BASE} and detail['external_refresh_scope']['prepublication_main_sha'] == 'f82d7321cad795548e12c22adcfe503092250e91' and not detail['external_refresh_scope']['private_profile_or_mail_body_included'] and not detail['external_refresh_scope']['messages_sent'] and not detail['external_refresh_scope']['issue_state_modified'])
detail['checks'] = checks
detail['summary'] = {'checks':len(checks), 'failed':[x for x in checks if not x['ok']], 'listed_files':len(rows), 'listed_bytes':sum(r['bytes'] for r in rows), 'total_bound_input_files':len(expected_set), 'total_bound_input_bytes':sum(x['bytes'] for x in detail['input_files']), 'mathematics_executed':False, 'project_code_imported':False, 'repository_written':False}
(OUT/'FINAL_BYTE_AND_SCOPE_CHECKS.json').write_text(json.dumps(detail, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(detail['summary'], ensure_ascii=False, indent=2))
sys.exit(1 if detail['summary']['failed'] else 0)
