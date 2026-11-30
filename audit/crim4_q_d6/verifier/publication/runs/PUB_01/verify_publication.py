"""Publication bytes and documentary scope only. No mathematical program runs."""
from pathlib import Path
import difflib
import hashlib
import json
import re
from urllib.parse import unquote

ROOT=Path('/workspace/scratch/ed9e1de5dec9/d6_verify/publication')
LOCAL=ROOT.parent
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
AUDIT=REPO/'audit/crim4_q_d6'
FINAL_CORE_SHA='82125ec17cc6a268c732569aa83eea06ddd54b42511c7386057fea3252323c44'
OLD_CORE_SHA='591127147cf9ac3640266c68068225d920b5d5bedc4b4bc7a42bca0bfa4217d0'
EXPECTED_COMMIT='6eacee8f915d56d170e84354bb65e81f395f6e90'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def read_json(path):
    return json.loads(path.read_text())

core_raw=(AUDIT/'publication_core_manifest.json').read_bytes()
assert sha(core_raw)==FINAL_CORE_SHA
assert core_raw==(ROOT/'snapshot_r2/audit/crim4_q_d6/publication_core_manifest.json').read_bytes()
core=json.loads(core_raw)
assert core['fixed_input']==EXPECTED_COMMIT
assert len(core['files'])==136
records={entry['path']:entry for entry in core['files']}
assert len(records)==136
for name,entry in records.items():
    p=REPO/name
    assert p.is_file(),name
    raw=p.read_bytes()
    assert len(raw)==entry['bytes'] and sha(raw)==entry['sha256'],name
print(json.dumps({'core_sha256':FINAL_CORE_SHA,'core_file_hashes_matched':len(records)},sort_keys=True))

old_raw=(ROOT/'snapshot/audit/crim4_q_d6/publication_core_manifest.json').read_bytes()
assert sha(old_raw)==OLD_CORE_SHA
old=json.loads(old_raw)
old_records={row['path']:row for row in old['files']}
assert len(old_records)==134
changed=[name for name in old_records if old_records[name]!=records[name]]
added=sorted(set(records)-set(old_records))
assert changed==['audit/CRIM4_Q_D6_REVIEW.md']
assert added==['audit/crim4_q_d6/integration/revisions/audit_exposure_revision.diff',
               'audit/crim4_q_d6/integration/revisions/publication_core_r0.json']
assert (REPO/added[1]).read_bytes()==old_raw
assert records[changed[0]]['sha256']=='156573ba91890cc51dbfa5fde0126f09977a9e0fca8625ac8fd9cee6c35a67f6'
old_audit=(ROOT/'snapshot/audit/CRIM4_Q_D6_REVIEW.md').read_text()
audit=(REPO/changed[0]).read_text()
exposure_diff=''.join(difflib.unified_diff(old_audit.splitlines(keepends=True),audit.splitlines(keepends=True),
                       fromfile='audit/CRIM4_Q_D6_REVIEW.md.before',tofile='audit/CRIM4_Q_D6_REVIEW.md.after'))
assert exposure_diff.strip()==(REPO/added[0]).read_text().strip()
(ROOT/'independent_diffs/audit_exposure_revision.independent.diff').write_text(exposure_diff)

bindings=read_json(AUDIT/'proof_bindings.json')
assert bindings==core['proof_bindings'] and len(bindings)==2
new_status=('**Status:** independently reviewed for the stated scope. See the\n'
            '[D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) for separate\n'
            'Reviewer and fresh-context Verifier judgments. Frozen author\n'
            'statements below are retained as historical provenance; the\n'
            'current result and remaining obligations are in\n'
            '[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026).')
changes={
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':[
  ('**Status:** frozen author manuscript, awaiting separate independent review\n'
   'and fresh-context verification. Author transcription checks are provenance,\n'
   'not an independent acceptance decision.',new_status),
  ('does not assume the value of the older shared D5/D6 candidate. The other',
   'does not assume the value of the literal common D5/D6 child defined in Section 6. The other'),
  ('## 6. The exact OAE reply and the older shared candidate',
   '## 6. The exact OAE reply and the literal common child'),
  ('The old shared D5/D6 candidate',
   'The literal common child of original D5 and original D6'),
  ('can decrement its final 1 to T5_d. Thus its value is different from',
   'is given this local label only; no historical candidate attribution is\n'
   'asserted. It can decrement its final 1 to T5_d, so its value is different from'),
 ],
 'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':[
  ('**Status:** frozen auxiliary author draft, awaiting independent review.\n'
   'The author execution records are provenance, not an independent verdict.',new_status),
 ],
}
proof_diffs=[]
proof_results=[]
for binding in bindings:
    name=Path(binding['frozen_path']).name
    frozen=(REPO/binding['frozen_path']).read_bytes()
    published=(REPO/binding['published_path']).read_bytes()
    assert sha(frozen)==binding['frozen_sha256']
    assert sha(published)==binding['published_sha256']
    assert frozen==(LOCAL/'frozen_inputs'/name).read_bytes()
    transformed=frozen.decode()
    for before,after in changes[name]:
        assert transformed.count(before)==1,(name,before)
        transformed=transformed.replace(before,after)
    assert transformed.encode()==published,(name,'unapproved proof-byte change')
    delta=''.join(difflib.unified_diff(frozen.decode().splitlines(keepends=True),published.decode().splitlines(keepends=True),
                  fromfile='frozen/'+name,tofile=binding['published_path']))
    proof_diffs.append(delta)
    proof_results.append({'name':name,'frozen_sha256':sha(frozen),'published_sha256':sha(published),
                          'approved_literal_replacements':len(changes[name]),'all_other_bytes_unchanged':True})
assert ''.join(proof_diffs).strip()==(AUDIT/'proof_publication.diff').read_text().strip()
(ROOT/'independent_diffs/proof_publication.independent.diff').write_text(''.join(proof_diffs))
print(json.dumps({'proof_bindings':proof_results},sort_keys=True))

# Preserve this verifier's complete mathematical seal and archived bytes.
own_seal=LOCAL/'MATHEMATICAL_EVIDENCE_SEAL.json'
assert sha(own_seal.read_bytes())=='89df589d7783180fa982c253a3930e31cf59a24e033c7f92f53f6a57cd77614f'
own_files=read_json(own_seal)['files']
for name,expected in own_files.items():
    raw=(LOCAL/name).read_bytes()
    assert sha(raw)==expected,name
    assert raw==(AUDIT/'verifier'/name).read_bytes(),('verifier archive differs',name)
for name,expected in {
 'MATHEMATICAL_EVIDENCE_SEAL.json':'89df589d7783180fa982c253a3930e31cf59a24e033c7f92f53f6a57cd77614f',
 'SHA256SUMS.txt':'31456228b7c53134422a51c0190714a49be9555fc55ebc554495d00d92253aa5',
 'AUXILIARY_JUDGMENT_SEAL.json':'39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a',
}.items():
    raw=(LOCAL/name).read_bytes()
    assert sha(raw)==expected and raw==(AUDIT/'verifier'/name).read_bytes(),name
for line in (LOCAL/'SHA256SUMS.txt').read_text().splitlines():
    expected,name=line.split('  ',1)
    assert sha((LOCAL/name).read_bytes())==expected

# Reviewer evidence is post-judgment hash verification only, never executed.
reviewer=AUDIT/'reviewer'
reviewer_source=LOCAL.parent/'d6_review'
reviewer_seal=read_json(reviewer/'MATHEMATICAL_REVIEW_SEAL.json')
reviewer_manifest_raw=(reviewer/'MATHEMATICAL_REVIEW_MANIFEST.json').read_bytes()
assert sha(reviewer_manifest_raw)==reviewer_seal['manifest_sha256']
reviewer_manifest=json.loads(reviewer_manifest_raw)
assert len(reviewer_manifest['files'])==reviewer_seal['manifest_file_count']==41
for name,entry in reviewer_manifest['files'].items():
    raw=(reviewer/name).read_bytes()
    assert len(raw)==entry['bytes'] and sha(raw)==entry['sha256'],name
    assert raw==(reviewer_source/name).read_bytes(),('reviewer original differs',name)
for name in ['MATHEMATICAL_REVIEW_MANIFEST.json','MATHEMATICAL_REVIEW_SEAL.json']:
    assert (reviewer/name).read_bytes()==(reviewer_source/name).read_bytes()
for key,name in [('main_report_sha256','MAIN_REVIEW.md'),('combined_acceptance_sha256','COMBINED_ACCEPTANCE.md'),
                 ('auxiliary_review_unchanged_sha256','AUXILIARY_REVIEW.md')]:
    assert sha((reviewer/name).read_bytes())==reviewer_seal[key]
reviewer_aux_seal=read_json(reviewer/'AUXILIARY_REVIEW.seal.json')
assert sha((reviewer/reviewer_aux_seal['report']).read_bytes())==reviewer_aux_seal['sha256']
accepted_reports=read_json(AUDIT/'accepted_reports.json')
assert accepted_reports['fixed_input']==EXPECTED_COMMIT
assert accepted_reports['reviewer_accepts'] is True and accepted_reports['fresh_verifier_accepts'] is True
assert accepted_reports['verifier_mathematical_findings']=={'P0':0,'P1':0,'P2':0}
assert accepted_reports['reviewer_findings']=={'P0':0,'P1':0,'P2_nonblocking_provenance_label':1}
for report in accepted_reports['reports']:
    assert sha((REPO/report['published_path']).read_bytes())==report['sha256']
print(json.dumps({'verifier_seal_files_preserved':len(own_files),'reviewer_manifest_files_preserved':41,
                  'accepted_report_bindings':len(accepted_reports['reports']),'mathematics_rerun':False},sort_keys=True))

def baseline(name):
    return (ROOT/'baseline'/name).read_text()

def current(name):
    return (REPO/name).read_text()

q_name='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
q=current(q_name)
oldq=baseline(q_name)
q_start='## 1. Single-spike notation and partition form'
new_heading='## 26. Complete zero-gap replies close original D6 (30 November 2026)'
old_q_body,old_hygiene=oldq.split(q_start,1)[1].split('## 26. Research hygiene',1)
new_q_body,q_tail=q.split(q_start,1)[1].split(new_heading,1)
q26,new_hygiene=q_tail.split('## 27. Research hygiene',1)
assert old_q_body==new_q_body and old_hygiene==new_hygiene
assert 'D1,D2,D6,D7,D8,D9,M12,M56,M67,M78,M89' in q26
assert r'\boxed{D3,D4,D5,M23,M34,M45.}' in q26
assert 'At d=3, eleven exclusions are closed and seven remain: add\noriginal D7' in q26
assert 'The parent equality X_d(6,2)=2, general Q exclusion of 2,\nexact Q=3 and the staircase conclusion remain unproved.' in q26
assert 'No old c>=4 theorem is extended to c=2.' in q26

parent_name='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'
parent=current(parent_name)
assert parent.split('**Status:**',1)[1]==baseline(parent_name).split('**Status:**',1)[1]
parent_header=parent.split('**Status:**',1)[0]
assert 'twelve closed\nexclusions and six open: D3,D4,D5,M23,M34,M45.' in parent_header
assert 'At d=3\noriginal D7 additionally remains open.' in parent_header

plan_name='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
plan=current(plan_name)
assert plan.split('### Current Q checkpoint:',1)[0]==baseline(plan_name).split('### Current Q checkpoint:',1)[0]
plan_checkpoint=plan.split('### Current Q checkpoint:',1)[1]
assert 'D1,D2,D6,D7,D8,D9,M12,M56,M67,M78,M89 and final deletion.' in plan_checkpoint
assert 'The six still open are D3,D4,D5,M23,M34,M45.' in plan_checkpoint
assert 'giving eleven closed and seven\nopen.' in plan_checkpoint
assert 'The parent equality, general Q!=2, exact Q=3 and the\nstaircase conclusion remain open.' in plan_checkpoint

handoff_raw=(REPO/'HANDOFF.md').read_bytes()
old_handoff=(ROOT/'baseline/HANDOFF.md').read_bytes()
tail=core['historical_tail']
assert tail['bytes']==17004
assert handoff_raw[-17004:]==old_handoff[-17004:]
assert sha(handoff_raw[-17004:])==tail['sha256']=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
handoff_header=handoff_raw[:-17004].decode()
assert 'D1、D2、D6、D7、D8、D9、M12、M56、M67、M78、M89 和末项删除。' in handoff_header
assert '仍需排二的六项恰为：D3、D4、D5、M23、M34、M45。' in handoff_header
assert 'd=3 有十一项闭合、七项待证：上述六项再加原父 D7=(1^6,2,1,1)。' in handoff_header
assert '父局面的 SG=2、一般 Q 排二、精确 Q=3 和阶梯结论仍未证明。' in handoff_header
assert 'their evidence appendices. The Reviewer saw the auxiliary embedded\nassertions;' in audit
assert 'accepted-source hash rows while withholding the author-run material.' in audit
assert 'The Verifier encountered embedded assertions while reading the frozen\nproofs. Neither role used those assertions as evidence.' in audit
assert 'twelve closed exclusions and six\nopen: D3,D4,D5,M23,M34,M45.' in audit
assert 'eleven closed and seven open.' in audit

# Check current/new navigation; historical unchanged links are deliberately
# outside the updated-publication navigation contract.
link_scopes={q_name:q.split(q_start,1)[0]+new_heading+q26,
             parent_name:parent_header,plan_name:plan_checkpoint,
             'HANDOFF.md':handoff_header,'audit/CRIM4_Q_D6_REVIEW.md':audit}
for binding in bindings:
    link_scopes[binding['published_path']]=current(binding['published_path'])

def heading_anchors(text):
    used={}
    anchors=set()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*\s*$',text,re.M):
        label=heading.lower().replace('`','')
        label=re.sub(r'[^\w\s-]','',label,flags=re.U)
        label=re.sub(r'\s','-',label)
        count=used.get(label,0)
        used[label]=count+1
        anchors.add(label+('-'+str(count) if count else ''))
    return anchors

links=[]
for source,text in link_scopes.items():
    for destination in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',text):
        if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',destination):
            continue
        decoded=unquote(destination)
        path,sep,fragment=decoded.partition('#')
        target=((REPO/source).parent/path).resolve() if path else (REPO/source)
        relative=str(target.relative_to(REPO))
        deferred=relative=='audit/crim4_q_d6/publication_acceptance.json'
        if deferred and not target.exists():
            status='explicitly deferred final acceptance binding'
        else:
            assert target.is_file(),(source,destination)
            if fragment:
                assert target.suffix=='.md' and fragment in heading_anchors(target.read_text()),(source,destination,'anchor')
            status='target and any fragment present'
        links.append({'source':source,'destination':destination,'resolved_path':relative,'status':status})
deferred_links=[x for x in links if x['status'].startswith('explicitly deferred')]
assert len(deferred_links)==1

evidence={'purpose':'Publication-only byte and documentary-scope binding; no mathematical verification rerun',
          'final_core_sha256':FINAL_CORE_SHA,'final_core_file_count':len(records),
          'initial_core_sha256':OLD_CORE_SHA,'initial_core_file_count':len(old_records),
          'revision':{'changed_existing_files':changed,'added_files':added,'old_core_archived_exactly':True},
          'proof_bindings':proof_results,
          'preserved_verifier_math_seal_sha256':sha(own_seal.read_bytes()),
          'preserved_auxiliary_seal_sha256':sha((LOCAL/'AUXILIARY_JUDGMENT_SEAL.json').read_bytes()),
          'preserved_reviewer_math_seal_sha256':sha((reviewer/'MATHEMATICAL_REVIEW_SEAL.json').read_bytes()),
          'preserved_reviewer_manifest_file_count':41,
          'historical_handoff_tail':{'bytes':17004,'sha256':sha(handoff_raw[-17004:]),'baseline_identical':True},
          'documentary_scope':{'new_result':'original D6 only; odd d>=3',
                               'odd_d_ge5':{'closed':12,'open':6,'open_rows':['D3','D4','D5','M23','M34','M45']},
                               'd_eq3':{'closed':11,'open':7,'additional_open_row':'D7'},
                               'Q_previous_sections_unchanged':True,'parent_original_body_unchanged':True,
                               'plan_prior_sections_unchanged':True},
          'links':links,'deferred_final_acceptance_link':deferred_links,
          'math_program_executions':0}
(ROOT/'publication_observations.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'historical_tail_bytes':17004,'current_document_scope':'12/6 for odd d>=5; 11/7 at d=3; original D6 only',
                  'local_link_occurrences':len(links),'present_local_link_occurrences':len(links)-len(deferred_links),
                  'explicitly_deferred_acceptance_links':len(deferred_links),'math_program_executions':0},sort_keys=True))
