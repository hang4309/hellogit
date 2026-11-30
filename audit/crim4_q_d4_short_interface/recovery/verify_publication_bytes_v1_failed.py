#!/usr/bin/env python3
"""Independent read-only publication check. No imported project code or maths."""
from pathlib import Path
import ast
import collections
import hashlib
import json
import re
import subprocess

REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT = Path('/workspace/scratch/e844b1884790/d4_publication_verify')
ARCH = REPO / 'audit/crim4_q_d4_reduction'
HEAD = 'b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
checks = []

def record(label, actual, expected):
    checks.append({'label': label, 'actual': actual, 'expected': expected,
                   'ok': actual == expected})

def digest(b):
    return hashlib.sha256(b).hexdigest()

def jload(p):
    return json.loads(p.read_text())

def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO)

def filecheck(p, expected_hash, label, expected_bytes=None):
    record(label + ': exists', p.is_file(), True)
    if not p.is_file():
        return
    b = p.read_bytes()
    record(label + ': sha256', digest(b), expected_hash)
    if expected_bytes is not None:
        record(label + ': bytes', len(b), expected_bytes)

initial = jload(OUT / 'INITIAL_FILE_INVENTORY.json')
initial_paths = {r['path'] for r in initial['files']}
record('HEAD', git('rev-parse', 'HEAD').decode().strip(), HEAD)
record('branch', git('branch', '--show-current').decode().strip(), 'crim4-staircase-sg-20261129')
for rec in initial['files']:
    filecheck(REPO / rec['path'], rec['sha256'], 'initial snapshot: '+rec['path'], rec['size'])

core = jload(ARCH / 'publication_core_manifest.json')
accept = jload(ARCH / 'publication_acceptance.json')
record('core accepted input', core['fixed_input'], HEAD)
record('acceptance accepted input', accept['fixed_input'], HEAD)
filecheck(REPO / accept['core_manifest'], accept['core_manifest_sha256'], 'accepted core manifest')
record('core file count', len(core['files']), accept['core_file_count'])
record('core size', sum(r['bytes'] for r in core['files']), accept['core_bytes'])
record('core declared total size', core['total_bytes'], accept['core_bytes'])
record('core manifest unique paths', len({r['path'] for r in core['files']}), len(core['files']))
for rec in core['files']:
    filecheck(REPO / rec['path'], rec['sha256'], 'core: '+rec['path'], rec['bytes'])
for rec in accept['supplement_files']:
    filecheck(REPO / rec['path'], rec['sha256'], 'supplement: '+rec['path'], rec['bytes'])
for item in accept['publication_judgments']:
    filecheck(REPO / item['report'], item['report_sha256'], 'publication '+item['role']+' report')
    filecheck(REPO / item['manifest'], item['manifest_sha256'], 'publication '+item['role']+' seal')

declared = set(core['modified_existing']) | set(core['new_paths'])
record('core changed scope', declared, {r['path'] for r in core['files']})
record('tracked modifications', sorted(git('diff','--name-only').decode().splitlines()), sorted(core['modified_existing']))
core_paths = {r['path'] for r in core['files']}
supplement_paths = {r['path'] for r in accept['supplement_files']}
post_core_paths = sorted(initial_paths - core_paths)
prefixes = core['declared_post_core_supplement_paths']
unpermitted = [p for p in post_core_paths if p != 'audit/crim4_q_d4_reduction/publication_core_manifest.json'
               and not any(p == q or p.startswith(q) for q in prefixes)]
record('no undeclared post-core path', unpermitted, [])
uncovered = sorted(initial_paths - core_paths - supplement_paths)

# Recompute every checksum-list entry, including historical stage seals.
checksum_lists = []
for p in sorted(ARCH.rglob('*')):
    if not p.is_file() or not ('SHA256SUMS' in p.name or p.suffix == '.sha256'):
        continue
    lines = p.read_text().splitlines()
    entries = []
    for n, line in enumerate(lines, 1):
        m = re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)', line)
        if m:
            target = p.parent / m.group(2)
            filecheck(target, m.group(1), f'checksum {p.relative_to(REPO)}:{n}')
            entries.append(str(target.relative_to(REPO)))
        elif re.fullmatch(r'[0-9a-f]{64}', line) and p.name == 'source.sha256':
            target = p.with_name('source.py')
            filecheck(target, line, f'checksum {p.relative_to(REPO)}:{n}')
            entries.append(str(target.relative_to(REPO)))
        elif line.strip():
            record(f'parse checksum {p.relative_to(REPO)}:{n}', line, 'parseable checksum record')
    checksum_lists.append({'path':str(p.relative_to(REPO)), 'entries':len(entries)})

# Verify the source-to-archive author seals without executing those sources.
mapping = {'q_d4_author':'author/main','q_d4_gap_author':'author/even_gap',
           'q_d4_terminal_author':'author/terminal','q_d4_odd_gap_author':'author/odd_gap',
           'q_m45_author':'author/m45_exploration','q_continue_audit':'source_audit'}
for seal in jload(ARCH / 'author_seal_readback.json'):
    base = ARCH / mapping[seal['directory']]
    p = base / seal['manifest']
    filecheck(p, seal['manifest_sha256'], 'readback manifest: '+str(p.relative_to(REPO)))
    manifest = jload(p)
    rows = manifest.get('files', manifest.get('artifacts', []))
    record('readback count: '+seal['directory'], len(rows), seal['checked_files'])
    record('readback bytes: '+seal['directory'], sum(r['bytes'] for r in rows), seal['checked_bytes'])
    for r in rows:
        filecheck(base / r['path'], r['sha256'], 'author/source manifest: '+str((base/r['path']).relative_to(REPO)), r['bytes'])

# Independently bind reports and their frozen inputs.
gate = jload(ARCH / 'accepted_reports.json')
record('mathematical gate fixed input', gate['fixed_input'], HEAD)
for report in gate['reports']:
    filecheck(ARCH/report['archive_report'], report['sha256'], 'accepted '+report['label'])
for role in ['reviewer','verifier']:
    filecheck(ARCH/role/gate[role]['manifest'], gate[role]['manifest_sha256'], role+' final mathematical seal')

binding = jload(ARCH / 'publication_body_binding.json')
proof_bodies = []
for proof in binding['proofs']:
    pub = REPO / proof['path']; frozen = REPO / proof['frozen_path']
    filecheck(pub, proof['published_sha256'], 'published proof '+pub.name)
    filecheck(frozen, proof['frozen_sha256'], 'frozen proof '+pub.name)
    marker = proof['body_marker'].encode()
    pub_bytes = pub.read_bytes(); frozen_bytes = frozen.read_bytes()
    record('single published body marker '+pub.name, pub_bytes.count(marker), 1)
    record('single frozen body marker '+pub.name, frozen_bytes.count(marker), 1)
    published_body = pub_bytes[pub_bytes.index(marker):]
    frozen_body = frozen_bytes[frozen_bytes.index(marker):]
    record('body identity '+pub.name, digest(published_body), digest(frozen_body))
    record('body claim hash '+pub.name, digest(published_body), proof['body_sha256'])
    record('body claim bytes '+pub.name, len(published_body), proof['body_bytes'])
    proof_bodies.append({'name':pub.name,'frozen_sha256':proof['frozen_sha256'],
                         'published_sha256':proof['published_sha256'],
                         'body_sha256':digest(published_body),'body_bytes':len(published_body)})

vb = jload(ARCH/'verifier/INPUT_BINDINGS.json')
for label, item in vb['frozen_manuscripts'].items():
    filecheck(ARCH/'verifier'/item['sealed_path'], item['sha256'], 'verifier frozen '+label)
    reviewer_input = ARCH/'reviewer'/({'gap':'gap_input.md','odd_gap':'odd_gap_input.md',
                       'main':'main_input.md','terminal':'terminal_input.md'}[label])
    filecheck(reviewer_input, item['sha256'], 'reviewer frozen '+label)
for filename, item in vb['accepted_sources'].items():
    rel = ('scripts/' if filename.endswith('.py') else 'research/') + filename
    data = git('show',HEAD+':'+rel)
    record('accepted-source hash '+rel, digest(data), item['sha256'])
    record('accepted-source bytes '+rel, len(data), item['bytes'])
    for copy in (ARCH/'reviewer').rglob(filename):
        if 'accepted' in copy.parent.name:
            record('reviewer source snapshot '+str(copy.relative_to(REPO)), digest(copy.read_bytes()), digest(data))

# Preserve exactly the advertised legacy slices, compared with the accepted Git object.
pres = binding['preserved']
hnew = (REPO/'HANDOFF.md').read_bytes(); hold=git('show',HEAD+':HANDOFF.md')
mark=pres['handoff_tail']['marker'].encode(); htail=hnew[hnew.index(mark):]; oldtail=hold[hold.index(mark):]
record('historical HANDOFF tail identity', digest(htail), digest(oldtail))
record('historical HANDOFF claimed hash', digest(htail), pres['handoff_tail']['sha256'])
record('historical HANDOFF claimed bytes', len(htail), pres['handoff_tail']['bytes'])
qpath='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'; qnew=(REPO/qpath).read_bytes(); qold=git('show',HEAD+':'+qpath)
qs=qnew[qnew.index(b'## 1. Single-spike'):qnew.index(b'## 28. Original D4:')]
qo=qold[qold.index(b'## 1. Single-spike'):qold.index(b'## 28. Research hygiene')]
record('Q Sections 1-27 preserved bytes', digest(qs), digest(qo))
record('Q Sections 1-27 claimed hash', digest(qs), pres['q_sections_1_27_sha256'])
qh=qnew.split(b'## 29. Research hygiene',1)[1]; qoh=qold.split(b'## 28. Research hygiene',1)[1]
record('Q hygiene preserved bytes', digest(qh), digest(qoh))
record('Q hygiene claimed hash', digest(qh), pres['q_hygiene_body_sha256'])
pp='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'; pn=(REPO/pp).read_bytes().split(b'### Current Q checkpoint:',1)[0]; po=git('show',HEAD+':'+pp).split(b'### Current Q checkpoint:',1)[0]
record('plan prior body preserved', digest(pn), digest(po))
record('plan prior body claimed hash', digest(pn), pres['plan_before_current_sha256'])
lp='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'; ln=(REPO/lp).read_bytes().split(b'**Status:**',1)[1]; lo=git('show',HEAD+':'+lp).split(b'**Status:**',1)[1]
record('parent ledger body preserved', digest(ln), digest(lo))
record('parent ledger body claimed hash', digest(ln), pres['parent_ledger_body_sha256'])

# A reference check of current entrypoints. Historical proof sections retain legacy links.
current = {'HANDOFF.md':hnew.split(mark,1)[0].decode(),
 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':qnew[:qnew.index(b'## 1. Single-spike')].decode()+qnew[qnew.index(b'## 28. Original D4:'):qnew.index(b'## 29. Research hygiene')].decode(),
 pp:(REPO/pp).read_text().split('### Current Q checkpoint:',1)[1],
 lp:(REPO/lp).read_text().split('**Status:**',1)[0],
 'audit/CRIM4_Q_D4_REDUCTION_REVIEW.md':(REPO/'audit/CRIM4_Q_D4_REDUCTION_REVIEW.md').read_text()}
for proof in binding['proofs']:
    current[proof['path']] = (REPO/proof['path']).read_text()
link_results=[]
def slugs(text):
    seen=collections.Counter(); vals=set()
    for line in text.splitlines():
        m=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
        if not m: continue
        s=m.group(1).lower().replace('`','')
        s=re.sub(r'[^\w\- ]','',s).replace(' ','-')
        n=seen[s]; seen[s]+=1
        vals.add(s if n==0 else s+'-'+str(n))
    return vals
for rel, content in current.items():
    for target in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)',content):
        if re.match(r'[a-z]+:',target): continue
        name,_,frag=target.partition('#'); resolved=(REPO/rel).parent/name if name else REPO/rel
        exists=resolved.is_file(); fragment_ok=(not frag or (exists and frag in slugs(resolved.read_text())))
        link_results.append({'source':rel,'target':target,'exists':exists,'fragment_ok':fragment_ok})
        record('current link '+rel+' -> '+target, exists and fragment_ok, True)

# Syntax and privacy/bulk inspection. Only parse source; never import or execute it.
syntax_errors=[]; privacy=[]
patterns={
 'email_address':re.compile(rb'\b[A-Za-z0-9.!#$%&\x27*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+\b'),
 'private_key':re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
 'github_token':re.compile(rb'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b'),
 'openai_token':re.compile(rb'\bsk-(?:proj-)?[A-Za-z0-9_-]{30,}\b'),
 'aws_access_key':re.compile(rb'\bAKIA[0-9A-Z]{16}\b'),
 'authorization_bearer':re.compile(rb'(?i)authorization\s*[:=]\s*[\x22\x27]?bearer\s+[A-Za-z0-9_./+=-]{12,}'),
}
extensions=collections.Counter(); group_sizes=collections.Counter()
for rec in initial['files']:
    if not rec['untracked']: continue
    p=REPO/rec['path']; data=p.read_bytes(); extensions[p.suffix]+=1
    pieces=Path(rec['path']).parts; group='/'.join(pieces[:4]) if pieces[0]=='audit' else pieces[0]
    group_sizes[group]+=len(data)
    for name, pattern in patterns.items():
        hits=list(pattern.finditer(data))
        if hits: privacy.append({'path':rec['path'],'type':name,'count':len(hits),
                                 'lines':sorted({data[:m.start()].count(b'\n')+1 for m in hits})})
    if p.suffix=='.py':
        try: ast.parse(data,filename=rec['path'])
        except (SyntaxError,ValueError) as exc: syntax_errors.append({'path':rec['path'],'error':str(exc)})
record('new Python sources parse', syntax_errors, [])

summary={'check_count':len(checks),'failed':[x for x in checks if not x['ok']],
 'checksum_lists':checksum_lists,'checksum_entries':sum(x['entries'] for x in checksum_lists),
 'core_count':len(core['files']),'supplement_count':len(accept['supplement_files']),
 'post_core_paths':post_core_paths,'not_directly_listed_in_core_or_supplement':uncovered,
 'proof_bodies':proof_bodies,'current_link_count':len(link_results),
 'link_errors':[r for r in link_results if not r['exists'] or not r['fragment_ok']],
 'privacy_matches':privacy,'untracked_extensions':dict(extensions),
 'group_bytes':dict(group_sizes)}

def serial(obj):
    if isinstance(obj,set): return sorted(obj)
    raise TypeError(type(obj).__name__)
(OUT/'BYTE_CHECKS.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2,default=serial)+'\n')
(OUT/'BYTE_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,default=serial)+'\n')
(OUT/'CURRENT_LINKS.json').write_text(json.dumps(link_results,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ['post_core_paths','checksum_lists','proof_bodies']},ensure_ascii=False,indent=2,default=serial))
