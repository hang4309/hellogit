"""Independent byte/scope/publication audit. No mathematical program is executed.

Reads frozen manifests, file bytes, retained process records, and read-only git
metadata. Every subprocess used here is a recorded read-only git command.
"""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT=Path(__file__).resolve().parent
BASE=Path('/workspace/scratch/ed9e1de5dec9')
REPO=BASE/'open-math-research'
AUDIT=REPO/'audit/crim4_q_d4_reduction'
FIXED='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
CORE_REL='audit/crim4_q_d4_reduction/publication_core_manifest.json'
CORE_HASH='cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b'
sha=lambda b:hashlib.sha256(b).hexdigest()
result={}

def safe(base,rel):
    assert rel and not PurePosixPath(rel).is_absolute(),rel
    p=base/rel
    assert '..' not in PurePosixPath(rel).parts,rel
    assert p.resolve().is_relative_to(base.resolve()),rel
    assert not p.is_symlink(),rel
    return p

def git_read(name,*args):
    dest=ROOT/'check_git'/name
    dest.mkdir(parents=True,exist_ok=False)
    command=['git','-C',str(REPO),*args]
    (dest/'command.json').write_text(json.dumps(command,indent=2)+'\n')
    run=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    (dest/'stdout.bin').write_bytes(run.stdout)
    (dest/'stderr.txt').write_bytes(run.stderr)
    (dest/'status.json').write_text(json.dumps({'exit_code':run.returncode})+'\n')
    assert run.returncode==0,(name,run.stderr)
    return run.stdout

raw=(REPO/CORE_REL).read_bytes()
assert sha(raw)==CORE_HASH
assert raw==(ROOT/'publication_core_manifest.json').read_bytes()
core=json.loads(raw)
assert core['fixed_input']==FIXED
entries=core['files']
assert len(entries)==466
paths=[e['path'] for e in entries]
assert len(set(paths))==len(paths)
total=0
for e in entries:
    p=safe(REPO,e['path'])
    assert '__pycache__' not in p.parts and p.suffix not in ('.pyc','.pyo'),e['path']
    b=p.read_bytes()
    assert len(b)==e['bytes'] and sha(b)==e['sha256'],e['path']
    total+=len(b)
assert total==core['total_bytes']==5707813
old_names=[
    'HANDOFF.md',
    'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
]
assert core['modified_existing']==old_names
assert set(core['new_paths'])==set(paths)-set(old_names)
assert len(core['new_paths'])==462
assert git_read('head','rev-parse','HEAD').decode().strip()==FIXED
changed=git_read('changed','diff','--name-status','--no-renames',FIXED,'--').decode().splitlines()
assert sorted(changed)==sorted('M\t'+p for p in old_names),changed
tracked={p.decode() for p in git_read('tracked','ls-files','-z').split(b'\0') if p}
others={p.decode() for p in git_read('all-untracked','ls-files','--others','-z').split(b'\0') if p}
assert set(old_names)<=tracked
assert set(core['new_paths']).isdisjoint(tracked)
assert set(core['new_paths'])|{CORE_REL}<=others
extra=others-set(core['new_paths'])-{CORE_REL}
allowed=core['declared_post_core_supplement_paths']
assert allowed==[
    'audit/crim4_q_d4_reduction/publication/reviewer/',
    'audit/crim4_q_d4_reduction/publication/verifier/',
    'audit/crim4_q_d4_reduction/publication/root/',
    'audit/crim4_q_d4_reduction/publication_acceptance.json',
]
assert all(any(p.startswith(a) if a.endswith('/') else p==a for a in allowed) for p in extra),sorted(extra)
assert not (set(paths)-set(old_names)-others)
result['core']={'sha256':CORE_HASH,'files':len(entries),'bytes':total,'modified_existing':old_names,
                'new_core_paths':462,'extra_manifest_paths':[CORE_REL],
                'post_core_files_observed':sorted(extra),'unexpected_paths':[]}

# Four frozen inputs are bound to the previously reviewed exact bytes.
frozen_hashes={
    'CRIM4_Q_D4_TERMINAL_SUPPORTS.md':'77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df',
    'CRIM4_Q_D4_GAP_S_SUPPORT.md':'d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c',
    'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75',
    'CRIM4_Q_D4_ODD_GAP_REPLIES.md':'c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b',
}
proof_records=[]
assert len(core['proof_body_bindings'])==4
for binding in core['proof_body_bindings']:
    name=Path(binding['path']).name
    frozen=safe(REPO,binding['frozen_path']).read_bytes()
    current=safe(REPO,binding['path']).read_bytes()
    assert sha(frozen)==binding['frozen_sha256']==frozen_hashes[name]
    assert sha(current)==binding['published_sha256']
    marker=b'**Fixed accepted input:**'
    assert binding['body_marker']==marker.decode()
    oldbody=frozen[frozen.index(marker):]
    body=current[current.index(marker):]
    assert body==oldbody
    assert len(body)==binding['body_bytes'] and sha(body)==binding['body_sha256']
    proof_records.append({'path':binding['path'],'body_bytes':len(body),'body_sha256':sha(body)})
result['proof_body_bindings']=proof_records

old={p:(ROOT/'git_reads'/f'old_{i}.stdout').read_bytes() for i,p in enumerate(old_names)}
cur={p:(REPO/p).read_bytes() for p in old_names}
for i,p in enumerate(old_names):
    command=json.loads((ROOT/'git_reads'/f'old_{i}.command.json').read_text())
    assert command==['git','-C',str(REPO),'show',FIXED+':'+p]
    assert json.loads((ROOT/'git_reads'/f'old_{i}.status.json').read_text())['exit_code']==0
preserved={}
mark='## 以下完整保留原有总交接（历史快照）'.encode()
a=old['HANDOFF.md'];b=cur['HANDOFF.md']
tail=a[a.index(mark):]
assert tail==b[b.index(mark):] and len(tail)==17004
assert sha(tail)=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
preserved['handoff_tail']={'marker':mark.decode(),'bytes':len(tail),'sha256':sha(tail)}
q=old_names[2];start=b'## 1. Single-spike';oh=b'## 28. Research hygiene';nh=b'## 29. Research hygiene'
oldq=old[q][old[q].index(start):old[q].index(oh)]
newq=cur[q][cur[q].index(start):cur[q].index(b'## 28. Original D4:')]
assert oldq==newq
preserved['q_sections_1_27_sha256']=sha(oldq)
oldh=old[q][old[q].index(oh)+len(oh):]
newh=cur[q][cur[q].index(nh)+len(nh):]
assert oldh==newh
preserved['q_hygiene_body_sha256']=sha(oldh)
p=old_names[1];mark=b'### Current Q checkpoint:'
oldp=old[p][:old[p].index(mark)];newp=cur[p][:cur[p].index(mark)]
assert oldp==newp
preserved['plan_before_current_sha256']=sha(oldp)
p=old_names[3];mark=b'**Status:**'
oldp=old[p][old[p].index(mark):];newp=cur[p][cur[p].index(mark):]
assert oldp==newp
preserved['parent_ledger_body_sha256']=sha(oldp)
assert preserved==core['preservation']
bb=json.loads((AUDIT/'publication_body_binding.json').read_text())
assert bb=={'fixed_input':FIXED,'proofs':core['proof_body_bindings'],'preserved':preserved}
result['preservation']=preserved

# Recompute author/source-audit archive manifests; no source is imported.
locations={
    'q_d4_author':'author/main',
    'q_d4_gap_author':'author/even_gap',
    'q_d4_terminal_author':'author/terminal',
    'q_d4_odd_gap_author':'author/odd_gap',
    'q_m45_author':'author/m45_exploration',
    'q_continue_audit':'source_audit',
}
archive_results=[]
for seal in json.loads((AUDIT/'author_seal_readback.json').read_text()):
    directory=AUDIT/locations[seal['directory']]
    mf=directory/seal['manifest']
    assert sha(mf.read_bytes())==seal['manifest_sha256']
    data=json.loads(mf.read_text());records=data.get('files',data.get('artifacts'))
    assert len(records)==len({x['path'] for x in records})
    count_bytes=0
    for e in records:
        raw=safe(directory,e['path']).read_bytes()
        assert sha(raw)==e['sha256'] and len(raw)==e['bytes'],(str(directory),e['path'])
        count_bytes+=len(raw)
    assert len(records)==seal['checked_files'] and count_bytes==seal['checked_bytes']
    actual={str(x.relative_to(directory)) for x in directory.rglob('*') if x.is_file()}
    assert actual=={x['path'] for x in records}|{seal['manifest']}
    archive_results.append({'archive':locations[seal['directory']],'files_bound':len(records),
                            'bytes_bound':count_bytes,'manifest_sha256':sha(mf.read_bytes())})
assert len(archive_results)==6
gate=json.loads((AUDIT/'accepted_reports.json').read_text())
assert gate['fixed_input']==FIXED and gate['reviewer_all_accepted'] is True and gate['fresh_verifier_all_accepted'] is True
for role,count,expected in (
    ('reviewer',267,'5d6debc8ccf1303fd807fd320d86e4c8430ddf3f1fc77e844efa5fbb0391b9fb'),
    ('verifier',63,'36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665'),
):
    directory=AUDIT/role;spec=gate[role];mf=directory/spec['manifest']
    assert sha(mf.read_bytes())==spec['manifest_sha256']==expected
    bound={}
    for line in mf.read_text().splitlines():
        m=re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)',line)
        assert m,line
        h,rel=m.groups();assert rel not in bound
        assert sha(safe(directory,rel).read_bytes())==h,(role,rel)
        bound[rel]=h
    assert len(bound)==count==core['sealed_role_file_counts'][role]
    extras={spec['manifest']}
    if spec.get('manifest_hash_file'):
        hp=directory/spec['manifest_hash_file']
        assert hp.read_text().split()[0]==expected
        extras.add(spec['manifest_hash_file'])
    actual={str(x.relative_to(directory)) for x in directory.rglob('*') if x.is_file()}
    assert actual==set(bound)|extras,(role,sorted(actual-set(bound)-extras))
    archive_results.append({'archive':role,'files_bound':len(bound),'manifest_sha256':expected,
                            'total_files_in_archive':len(actual)})
report_hashes={
    'reviewer/REPORT_TERMINAL.md':'d1db2dabeaf0a91c7bceb640e6c91c8a182175e4cb3773090b981eb89f0d8f8a',
    'reviewer/REPORT_GAP.md':'9404ac9bc5b64876bfbfe3ce08482cda8476254a1857238038e9656da11927f5',
    'reviewer/REPORT_MAIN.md':'1f05ca5f7241fd298c099b9826ae00c2c3152360f81348e46fc5945a80e6795e',
    'reviewer/REPORT_ODD_GAP.md':'fdf13db47dd1902d908299816cd6de6d12396ebbf0954b73abbf4dfa22ee189e',
    'verifier/INDEPENDENT_MATHEMATICAL_VERDICT.md':'2a10bc331c5e712703bc01b83f0e202501bd8d3deebfdf389a9cc651ea8fdd54',
}
assert len(gate['reports'])==len(report_hashes)
for e in gate['reports']:
    assert sha(safe(AUDIT,e['archive_report']).read_bytes())==e['sha256']==report_hashes[e['archive_report']]
result['archives']=archive_results
result['sealed_math_report_hashes']=report_hashes

# Check the retained source, streams, and actual inner statuses of executions.
execution=[]
for relative,expected in [('author/even_gap',[0,0,1,0]),('author/terminal',[0,0,0]),
                         ('author/odd_gap',[0,0]),('author/m45_exploration',[0])]:
    directory=AUDIT/relative
    records=sorted(list(directory.rglob('run.json'))+list(directory.rglob('execution.json')))
    assert len(records)==len(expected),(relative,records)
    for p,code in zip(records,expected):
        d=json.loads(p.read_text());assert d['exit_code']==code
        sources=list(p.parent.glob('*.py'));assert len(sources)==1
        assert sha(sources[0].read_bytes())==d['source_sha256']
        stdout=(p.parent/'stdout.txt').read_bytes();stderr=(p.parent/'stderr.txt').read_bytes()
        if code: assert stderr and b'AssertionError' in stderr
        execution.append({'archive':relative,'run':p.parent.name,'exit_code':code,
                          'source_sha256':d['source_sha256'],'stdout_bytes':len(stdout),'stderr_bytes':len(stderr)})
main=AUDIT/'author/main'
main_runs=sorted(main.glob('*.exit'))
assert len(main_runs)==6
for p in main_runs:
    assert int(p.read_text().strip())==0
    stem=p.stem
    for suffix in ('.py','.out','.json'):assert (main/(stem+suffix)).is_file()
    execution.append({'archive':'author/main','run':stem,'exit_code':0,
                      'source_sha256':sha((main/(stem+'.py')).read_bytes()),
                      'combined_output_bytes':len((main/(stem+'.out')).read_bytes())})
vindex=json.loads((AUDIT/'verifier/EXECUTION_INDEX.json').read_text())
assert len(vindex)==10
for e in vindex:
    directory=AUDIT/'verifier/runs'/e['run'];status=json.loads((directory/'status.json').read_text())
    code=1 if e['run'] in ('run-002','run-004') else 0
    assert status['exit_status']==e['exit_status']==code
    assert sha((directory/'executed_source.py').read_bytes())==status['source_sha256']==e['source_sha256']
    assert (directory/'runner_source.py').is_file()
    stdout=(directory/'stdout.txt').read_bytes();stderr=(directory/'stderr.txt').read_bytes()
    assert len(stdout)==e['stdout_bytes'] and len(stderr)==e['stderr_bytes']
    if code:assert stderr
    execution.append({'archive':'verifier','run':e['run'],'exit_code':code,
                      'stdout_bytes':len(stdout),'stderr_bytes':len(stderr)})
rinv=json.loads((AUDIT/'reviewer/MATH_EXECUTION_INVENTORY.json').read_text())
assert (rinv['captured_payload_invocations'],rinv['nested_accepted_git_reads'],rinv['initial_hash_and_read_commands'],
        rinv['total_recorded_command_invocations'],rinv['failed_recorded_commands'],
        rinv['mathematical_checker_invocations'])==(26,24,2,52,0,4)
for e in rinv['captured_payload_records']:
    directory=AUDIT/'reviewer/runs'/e['run']
    assert json.loads((directory/'status.json').read_text())['exit_code']==e['exit_code']==0
    assert sha((directory/'stdout.txt').read_bytes())==e['stdout_sha256']
    assert sha((directory/'stderr.txt').read_bytes())==e['stderr_sha256']
    if e.get('executed_source_sha256'):
        assert sha((directory/'source.py').read_bytes())==e['executed_source_sha256']
receipt=AUDIT/'verifier_seal_receipt';status=json.loads((receipt/'status.json').read_text())
assert status['exit_status']==0
assert sha((receipt/'executed_source.py').read_bytes())==status['source_sha256']
assert (receipt/'runner_source.py').is_file() and (receipt/'stdout.txt').is_file() and (receipt/'stderr.txt').is_file()
result['retained_executions']=execution
result['reviewer_recorded_commands']={'payload':26,'nested_git':24,'initial':2,'total':52,'failures':0,'math_checkers':4}
result['verifier_metadata_seal_receipt']={'exit_code':0,'source_sha256':status['source_sha256']}
gap_provenance=(AUDIT/'author/even_gap/AUTHOR_PROVENANCE.md').read_text()
assert 'JSONDecodeError' in gap_provenance
result['gap_display_failure']={'retention':'Exact exception line reproduced in author provenance; no separate wrapped command record was claimed.',
                               'mathematical_run':'run03 exit 1 has complete separate source/stdout/stderr/status'}

root_receipts=[]
for run,code in [('assembly_run_001',1),('assembly_run_002',0)]:
    directory=BASE/'q_d4_publication'/run
    status=json.loads((directory/'status.json').read_text())
    source=(directory/'executed_source.py').read_bytes()
    assert status['exit_code']==code and sha(source)==status['source_sha256']
    out=(directory/'stdout.txt').read_bytes();err=(directory/'stderr.txt').read_bytes()
    if code:
        assert b'FileNotFoundError' in err and b'line 13' in err and not out
        head=source.decode().splitlines()[:13]
        assert head[5]=='HERE=Path(__file__).parent'
        assert head[12]=="gate=json.loads((HERE/'accepted_reports.json').read_text())"
        assert all('write' not in line and 'mkdir' not in line and 'shutil.' not in line for line in head)
    else:
        assert not err and b"HERE=BASE/'q_d4_publication'" in source
        outdata=json.loads(out)
        assert outdata['core_manifest_sha256']==CORE_HASH and outdata['core_files']==466 and outdata['core_bytes']==5707813
    root_receipts.append({'run':run,'exit_code':code,'source_sha256':status['source_sha256'],
                          'stdout_bytes':len(out),'stderr_bytes':len(err),
                          'expected_publication_prefix':'audit/crim4_q_d4_reduction/publication/root/'})
result['root_assembly_receipts']=root_receipts

# Only newly written navigation is checked. Frozen bodies and old sections are
# immutable historical objects, not new link defects. External URL reachability
# is outside this local-byte publication audit.
new_blocks={}
text={p:b.decode() for p,b in cur.items()}
new_blocks['HANDOFF.md']=text['HANDOFF.md'].split('## 以下完整保留原有总交接（历史快照）',1)[0]
p=old_names[1];new_blocks[p]='### Current Q checkpoint:'+text[p].split('### Current Q checkpoint:',1)[1]
p=old_names[2];t=text[p]
new_blocks[p]=t[:t.index('## 1. Single-spike')]+t[t.index('## 28. Original D4:'):t.index('## 29. Research hygiene')]
p=old_names[3];new_blocks[p]=text[p].split('**Status:**',1)[0]
for e in core['proof_body_bindings']:
    new_blocks[e['path']]=(REPO/e['path']).read_text().split('**Fixed accepted input:**',1)[0]
new_blocks['audit/CRIM4_Q_D4_REDUCTION_REVIEW.md']=(REPO/'audit/CRIM4_Q_D4_REDUCTION_REVIEW.md').read_text()
(ROOT/'current_navigation_blocks.json').write_text(json.dumps(new_blocks,ensure_ascii=False,indent=2)+'\n')

def anchor_ids(path):
    out=set();seen={};fenced=False
    for line in path.read_text().splitlines():
        if line.lstrip().startswith('```'):
            fenced=not fenced
        if fenced:continue
        m=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
        if not m:continue
        value=m.group(1).lower()
        value=re.sub(r'<[^>]*>','',value)
        value=''.join(ch for ch in value if ch in ' -_' or unicodedata.category(ch)[0] in 'LN')
        value=value.replace(' ','-')
        n=seen.get(value,0);seen[value]=n+1
        out.add(value if not n else f'{value}-{n}')
    return out

links=[]
future=set(core['planned_current_forward_links'])
assert future=={'audit/crim4_q_d4_reduction/publication_acceptance.json'}
for path,block in new_blocks.items():
    for m in re.finditer(r'(?<!!)\[[^\]\n]*\]\(([^\s)]+)(?:\s+[^)]*)?\)',block):
        destination=m.group(1).strip('<>');parts=urlsplit(destination)
        if parts.scheme or parts.netloc:
            links.append({'source':path,'target':destination,'status':'external-link-text-only'});continue
        target=(REPO/path).parent/unquote(parts.path) if parts.path else REPO/path
        target=target.resolve();assert target.is_relative_to(REPO)
        rel=str(target.relative_to(REPO))
        if not target.exists():
            assert rel in future,(path,destination)
            state='declared-future-acceptance'
        else:
            assert target.is_file(),(path,destination)
            if parts.fragment:
                assert unquote(parts.fragment) in anchor_ids(target),(path,destination)
            state='exists-with-anchor' if parts.fragment else 'exists'
        links.append({'source':path,'target':destination,'resolved_path':rel,'status':state})
assert links
result['new_navigation']={'blocks':len(new_blocks),'links':links,'local_checked':sum('resolved_path' in x for x in links),
                          'future_links':sum(x['status']=='declared-future-acceptance' for x in links),
                          'new_broken_links':0}
result['scope_reading']='Human reading of the nine captured current navigation blocks agrees with sealed scopes; no mathematical checker was rerun.'
result['verdict']='PASS: frozen publication core byte, manifest, preservation, retained-history, and local-navigation obligations.'
(ROOT/'PUBLICATION_CHECK_RESULT.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('retained_executions','new_navigation')},ensure_ascii=False,indent=2))
print('NAVIGATION',json.dumps({k:v for k,v in result['new_navigation'].items() if k!='links'}))
print('RETAINED_EXECUTIONS',len(execution),'nonzero',sum(e['exit_code']!=0 for e in execution))
print('PASS: publication bytes only; no mathematical execution or repository mutation')
