#!/usr/bin/env python3
"""Publication-only scope/link/seal checks; no mathematical programs run.

Scope assertions are compared to already sealed decisions. Archived source
and outputs are read only for byte provenance after those decisions exist.
"""
from pathlib import Path
from urllib.parse import unquote,urlsplit
import hashlib,json,re,subprocess

ROOT=Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification/publication')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
CORE='audit/crim4_q_m34/publication_core_manifest.json'
SHA='a7d58b54719ea12da0a1decd6df57811f0416a2fc4b2d03ac8143e0f82d3fb7c'
COMMIT='9b1535a18da79a7b65d1c0bd6d3033e035957f87'
PREFIX='audit/crim4_q_m34/'
def sha(data):return hashlib.sha256(data).hexdigest()
raw=(REPO/CORE).read_bytes()
assert sha(raw)==SHA
core=json.loads(raw)
files={entry['path']:entry for entry in core['files']}
def get(relative):
    assert relative in files,relative
    data=(REPO/relative).read_bytes()
    assert sha(data)==files[relative]['sha256'] and len(data)==files[relative]['bytes'],relative
    return data
def obj(relative):return json.loads(get(relative))
def old(relative):
    p=subprocess.run(['git','show',COMMIT+':'+relative],cwd=REPO,capture_output=True)
    assert p.returncode==0
    return p.stdout
def compact(text):return re.sub(r'\s+',' ',text)

qpath='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
planpath='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
parentpath='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
reviewpath='audit/CRIM4_Q_M34_REVIEW.md'
q=get(qpath)
qold=old(qpath)
body=b'## 1. Single-spike notation and partition form'
newsection=b'## 27. A proved short interface closes original M34 (30 November 2026)'
oldhygiene=b'## 27. Research hygiene'
newhygiene=b'## 28. Research hygiene'
assert q[q.index(body):q.index(newsection)]==qold[qold.index(body):qold.index(oldhygiene)]
assert q.split(newhygiene,1)[1]==qold.split(oldhygiene,1)[1]
q_current=q[:q.index(body)].decode()+q[q.index(newsection):q.index(newhygiene)].decode()
plan=get(planpath)
planold=old(planpath)
checkpoint=b'### Current Q checkpoint:'
assert plan.split(checkpoint,1)[0]==planold.split(checkpoint,1)[0]
plan_current=(checkpoint+plan.split(checkpoint,1)[1]).decode()
parent=get(parentpath)
parentold=old(parentpath)
assert parent.split(b'**Status:**',1)[1]==parentold.split(b'**Status:**',1)[1]
parent_current=parent.split(b'**Status:**',1)[0].decode()
handoff=get('HANDOFF.md')
handoff_current=handoff[:-17004].decode()
review=get(reviewpath).decode()

# Compare current accounting to the verifier's already sealed ledger data.
sealed_path=PREFIX+'verifier/main/main_ledger_v1.json'
assert files[sealed_path]['sha256']=='5a27539744224a5ffeb5573a5983577226eddd6c9d0543efb3ca7b0ec17e6a29'
sealed=obj(sealed_path)
expected_open=sealed['parent_scope']['odd_d_at_least_5_open_after']
assert expected_open==['D3','D4','D5','M23','M45']
assert set(sealed['parent_scope']['d3_open_after'])==set(expected_open)|{'D7'}
assert '$$\\boxed{'+','.join(expected_open)+'.}$$' in q_current
assert 'thirteen original exclusions of value 2 are now closed' in compact(q_current)
assert 'At d=3, twelve exclusions are closed and six remain: add original D7=(1^6,2,1,1)' in compact(q_current)
assert 'This continuation closes only original M34' in compact(q_current)
assert 'The five still open are D3,D4,D5,M23,M45.' in compact(plan_current)
assert 'giving twelve closed and six open' in compact(plan_current)
assert 'thirteen exclusions of 2 are closed' in compact(plan_current)
assert 'thirteen closed exclusions and five open: D3,D4,D5,M23,M45.' in compact(parent_current)
assert 'giving twelve closed and six open' in compact(parent_current)
assert '仍需排二的 5 项恰为：D3、D4、D5、M23、M45' in handoff_current
assert 'd=3 有 12 项闭合、6 项待证' in handoff_current
assert '本轮只有原父 M34 从开放表移出' in handoff_current
for text in [q_current,plan_current,review]:
    assert 'remain unproved' in compact(text) or 'remain open' in compact(text)
    assert 'D7' in text and ('Draft' in text or text is review)
assert 'SG=2 尚未证明' in handoff_current and '不合并、不改 main' in handoff_current

# Check new Q reply-summary rows against frozen observation records,
# without applying any move or reevaluating any value.
long_section=q_current.split('### 27.2 ',1)[1].split('### 27.3 ',1)[0]
q_reply_rows={}
for line in long_section.splitlines():
    if not line.startswith('|'):continue
    cells=[part.strip() for part in line.strip('|').split('|')]
    if cells and re.fullmatch(r'D\d+|M\d+|drop',cells[0]):q_reply_rows[cells[0]]=cells
expected_N={row['operations'][0]:row for row in sealed['families']['L']['rows'] if not row['trace']['P']}
assert set(q_reply_rows)==set(expected_N)
for label,row in expected_N.items():
    display=q_reply_rows[label]
    certificate=row['certificate']
    assert display[1].startswith(certificate['operation'])
    target=certificate['target'].replace('t','d')
    written=display[2].replace('(1^5,','(1,1,1,1,1,')
    if target not in written:
        assert label=='drop' and written.startswith('A_d') and certificate['contract']=='A'

# All current local navigation/audit links, including fragment targets.
texts={
    'HANDOFF.md':handoff_current,
    planpath:plan_current,
    qpath:q_current,
    parentpath:parent_current,
    reviewpath:review,
    'research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':get('research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md').decode(),
    'research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md':get('research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md').decode(),
}
def heading_ids(text):
    result=set()
    occurrences={}
    fenced=False
    for line in text.splitlines():
        if line.startswith('```'):
            fenced=not fenced
            continue
        if fenced:continue
        match=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
        if not match:continue
        title=re.sub(r'<[^>]*>','',match[1]).lower()
        title=title.replace('`','').replace('*','')
        slug=re.sub(r'[^\w\-\s]','',title,flags=re.UNICODE).replace(' ','-')
        count=occurrences.get(slug,0)
        occurrences[slug]=count+1
        result.add(slug if count==0 else slug+'-'+str(count))
    return result
links=[]
external=[]
for relative,text in texts.items():
    for match in re.finditer(r'(?<!!)\[[^\]]+\]\(([^\s)]+)(?:\s+"[^"]*")?\)',text):
        destination=match[1]
        parsed=urlsplit(destination)
        if parsed.scheme or parsed.netloc:
            assert parsed.scheme in {'http','https','mailto'},destination
            external.append({'source':relative,'url':destination,'network_checked':False})
            continue
        target=(REPO/relative).parent/unquote(parsed.path) if parsed.path else REPO/relative
        target=target.resolve()
        assert target.is_relative_to(REPO.resolve()) and target.is_file(),(relative,destination)
        fragment=unquote(parsed.fragment)
        if fragment:
            assert fragment in heading_ids(target.read_text()),(relative,destination,fragment)
        links.append({'source':relative,'target':str(target.relative_to(REPO)),'fragment':fragment,'valid':True})

seal_bindings=[]
def verify_list(base,entries,seal_name):
    for entry in entries:
        relative=base+entry['path']
        data=get(relative)
        assert len(data)==entry['bytes'] and sha(data)==entry['sha256'],(seal_name,relative)
    seal_bindings.append({'seal':seal_name,'artifacts_bound':len(entries)})

# Independently rehash role seal members; never run their source programs.
for name in ['AUXILIARY_REVIEW_SEAL.json','MAIN_REVIEW_SEAL.json']:
    path=PREFIX+'reviewer/'+name
    metadata=obj(path)
    assert metadata['fixed_accepted_commit']==COMMIT
    verify_list(PREFIX+'reviewer/',metadata['artifacts'],path)
    assert metadata['author_checker_or_output_read'] is False
    assert metadata['fresh_verifier_report_read'] is False
main_author_seal=obj(PREFIX+'author/main/AUTHOR_SEAL.json')
main_author_path=PREFIX+'author/main/'+main_author_seal['manifest_file']
assert sha(get(main_author_path))==main_author_seal['manifest_sha256']
main_author=obj(main_author_path)
verify_list(PREFIX+'author/main/',main_author['artifacts'],main_author_path)
assert len(main_author['artifacts'])==main_author_seal['artifact_count']==25
root_author_path=PREFIX+'author/root_short_supports/FROZEN_ROOT_SUPPORT.json'
root_author=obj(root_author_path)
verify_list(PREFIX+'author/root_short_supports/',root_author['files'],root_author_path)
terminal_path=PREFIX+'author/terminal/FROZEN_M34_SUPPORT_MANIFEST.json'
terminal=obj(terminal_path)
verify_list(PREFIX+'author/terminal/',[{'path':key,**value} for key,value in terminal['files'].items()],terminal_path)

gate=obj(PREFIX+'accepted_reports.json')
assert gate['fixed_input']==COMMIT and gate['math_rerun_in_this_operation'] is False
mapping={
    ('Reviewer','auxiliary'):PREFIX+'reviewer/AUXILIARY_REVIEW.md',
    ('Reviewer','main'):PREFIX+'reviewer/MAIN_REVIEW.md',
    ('Fresh-context Verifier','auxiliary'):PREFIX+'verifier/SUPPORT_VERIFIER_REPORT.md',
    ('Fresh-context Verifier','main'):PREFIX+'verifier/main/MAIN_VERIFIER_REPORT.md',
}
report_bindings=[]
for entry in gate['reports']:
    path=mapping[(entry['role'],entry['scope'])]
    assert sha(get(path))==entry['sha256']
    expected='97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8' if entry['scope']=='main' else '4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25'
    assert entry['manuscript_sha256']==expected
    report_bindings.append({'role':entry['role'],'scope':entry['scope'],'archive_path':path,'sha256':entry['sha256'],'manuscript_sha256':expected})
assert len(report_bindings)==4
assert obj(PREFIX+'proof_bindings.json')==core['proof_bindings']

# Retained run source/output hashes and actual inner exit codes.
run_records=[]
for run in ['auxiliary_v1','main_v1','main_v2']:
    base=PREFIX+'reviewer/runs/'+run+'/'
    metadata=obj(base+'execution.json')
    for filename,expected in metadata['source_sha256'].items():
        assert sha(get(base+'source/'+filename))==expected
    for stream in ['stdout','stderr']:
        assert sha(get(base+stream+'.txt'))==metadata[stream+'_sha256']
    assert metadata['exit_code']==(1 if run=='main_v1' else 0)
    run_records.append({'role':'Reviewer','run':run,'exit_code':metadata['exit_code'],'source_and_stream_binding':True})
for run in ['run_01','run_02_odd_merge','run_03_odd_merge','run_04_odd_merge']:
    base=PREFIX+'author/root_short_supports/'+run+'/'
    metadata=obj(base+'execution.json')
    command=metadata.get('argv',metadata.get('command'))
    script=Path(command[-1]).name
    expected=metadata.get('code_sha256',metadata.get('script_sha256'))
    assert sha(get(base+script))==expected
    for stream in ['stdout','stderr']:
        assert sha(get(base+stream+'.txt'))==metadata[stream+'_sha256']
    assert int(get(base+'exit_code.txt'))==metadata['exit_code']
    assert metadata['exit_code']==(1 if run in {'run_02_odd_merge','run_03_odd_merge'} else 0)
    run_records.append({'role':'root author','run':run,'exit_code':metadata['exit_code'],'source_and_stream_binding':True})
base=PREFIX+'author/terminal/runs/AUTHOR_01/'
metadata=obj(base+'execution.json')
assert sha(get(base+'check_m34_supports.py'))==metadata['executed_script_sha256']==metadata['frozen_copy_sha256']
for stream in ['stdout','stderr']:
    assert sha(get(base+stream+'.txt'))==metadata[stream+'_sha256']
assert int(get(base+'exit_code.txt'))==metadata['exit_code']==0
run_records.append({'role':'terminal author','run':'AUTHOR_01','exit_code':0,'source_and_stream_binding':True})
for filename in ['named_m34_initial_run.json','a_merge_supports_run.json','a_common_supports_run.json','a_m23_zero_route_run.json','a_m23_even_route_run.json','final_literal_tables_run.json']:
    path=PREFIX+'author/main/'+filename
    metadata=obj(path)
    script=Path(metadata['command'][-1]).name
    expected=metadata.get('started_script_sha256',metadata.get('checker_sha256'))
    assert sha(get(PREFIX+'author/main/'+script))==expected,(filename,script,expected)
    assert metadata['exit_code']==0 and isinstance(metadata['stdout'],str) and isinstance(metadata['stderr'],str)
    run_records.append({'role':'main author','run':filename,'exit_code':0,'source_and_embedded_stream_binding':True})
terminal_early=get(PREFIX+'author/terminal/named_tables_v1.log').decode()
assert 'exit_code: 0\nstdout:\n' in terminal_early and terminal_early.endswith('stderr:\n')
run_records.append({'role':'terminal author','run':'named_tables_v1.log','exit_code':0,'binding':'original raw transcript and source retained under terminal seal; not rewritten into a newer metadata schema'})

# Public records are static data only; this verifier makes no external call.
for name in ['external_status.json','external_refresh.json']:
    metadata=obj(PREFIX+name)
    pr=metadata['pull_request']
    assert pr['head_sha']==COMMIT and pr['draft'] is True and pr['merged'] is False and pr['state']=='open'
    assert pr['head_ref']=='crim4-staircase-sg-20261129' and pr['comments']==0
    assert metadata['actual_main_sha']=='f82d7321cad795548e12c22adcfe503092250e91'

result={
    'purpose':'publication-only byte/scope/link binding; no new mathematical decision',
    'core_sha256':SHA,
    'preserved_existing_material':['Q Sections 1-26 byte-identical','Q research-hygiene body byte-identical after heading 27->28','proof-plan prefix before current checkpoint byte-identical','original-parent ledger Status and proof body byte-identical'],
    'current_scope':{'odd_d_at_least_5':{'closed':13,'open':5,'open_rows':expected_open},'d3':{'closed':12,'open':6,'open_rows':['D3','D4','D5','D7','M23','M45']},'only_new_original_parent_closure':'M34','summary_reply_rows_match_sealed_L_ledger':len(q_reply_rows)},
    'local_navigation_links_checked':len(links),'navigation_links':links,
    'external_urls_not_network_checked':external,
    'excluded_link_scopes':['byte-preserved root historical tail with two known missing historical targets','raw archived old/source manuscripts whose original relative links remain historical','future declared publication artifacts not yet appended to this core'],
    'role_seal_members':seal_bindings,'report_gate_bindings':report_bindings,
    'retained_nonverifier_run_records_checked':run_records,
    'post_decision_exposure':'Other-role seals, report scope and run metadata/output were first accessed in this publication phase after the verifier main and support mathematical decisions were sealed. They are not evidence for those earlier decisions.',
    'external_services_accessed':False,'mathematical_programs_executed':False,
}
out=ROOT/'scope_links_provenance_observations_v1.json'
assert not out.exists()
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items() if key not in {'navigation_links','external_urls_not_network_checked'}},indent=2))
