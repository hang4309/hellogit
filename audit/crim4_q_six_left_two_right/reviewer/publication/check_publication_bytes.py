"""Publication bytes/provenance/scope only. Never imports or runs math code."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess

OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
CANDIDATE=Path('/workspace/scratch/261f044369bd/six2_candidates')
REPO=Path('/workspace/scratch/261f044369bd/open-math-research')
MANIFEST=Path('/workspace/scratch/261f044369bd/six2_publication_manifest.json')
MANIFEST_HASH='c2d733301494a7ec6aa0be5025414f04a08efdc9618d90ddb8d27a3ce775b815'
MATH_SEAL='37b0eacd55dfa08773376d61c7e44d3d75e5f625c77570681bac4346de565b07'
HEAD='5275716774783ba7434176e07e4f6d64d6062fac'
TREE='ba591606d5a04b2e5ab88d547b242a4ff7981800'
BASE=Path('audit/crim4_q_six_left_two_right')
OBS={'check_kind':'bytes_diff_scope_only','input_manifest_sha256':MANIFEST_HASH,'files':[],'proof_bindings':[]}

def digest(data): return hashlib.sha256(data).hexdigest()
def emit(name,value): print(name+' '+json.dumps(value,ensure_ascii=False,sort_keys=True))
def old_file(rel): return subprocess.check_output(['git','show',HEAD+':'+rel],cwd=REPO)
def verify_seal(directory,seal_file):
    records=[]
    for line in seal_file.read_text().splitlines():
        expected,rel=line.split('  ',1)
        assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
        path=directory/rel
        assert path.is_file() and digest(path.read_bytes())==expected,rel
        records.append({'path':rel,'sha256':expected})
    return records

assert digest(MANIFEST.read_bytes())==MANIFEST_HASH
(OUT/'publication_manifest.frozen.json').write_bytes(MANIFEST.read_bytes())
m=json.loads(MANIFEST.read_text())
assert m['fixed_head']==HEAD and m['fixed_tree']==TREE
assert subprocess.check_output(['git','rev-parse',HEAD+'^{tree}'],cwd=REPO,text=True).strip()==TREE
assert digest((ROOT/'SHA256SUMS.txt').read_bytes())==MATH_SEAL
own_seal=verify_seal(ROOT,ROOT/'SHA256SUMS.txt')
assert len(own_seal)==62
OBS['unchanged_local_math_seal']={'sha256':MATH_SEAL,'files_verified_by_bytes':len(own_seal)}
emit('UNCHANGED_MATH_PACKAGE',OBS['unchanged_local_math_seal'])

listed={}
for row in m['files']:
    rel=row['path']; assert rel not in listed
    data=(CANDIDATE/rel).read_bytes()
    assert len(data)==row['bytes'] and digest(data)==row['sha256'],rel
    listed[rel]=row
    OBS['files'].append(row)
    emit('MANIFEST_FILE_BOUND',row)
assert len(listed)==111
handoff_rel=m['handoff_template']['path']
handoff=(CANDIDATE/handoff_rel).read_bytes()
assert digest(handoff)==m['handoff_template']['sha256']=='4b8a9dd34d6b0eb414033469f6f39aa7ea7eeddba4e9ad61d614b676048b8479'
assert handoff==(CANDIDATE/BASE/'HANDOFF.template.md').read_bytes()
actual={path.relative_to(CANDIDATE).as_posix() for path in CANDIDATE.rglob('*') if path.is_file()}
assert actual==set(listed)|{handoff_rel}
OBS['candidate_inventory']={'listed_files':111,'separately_bound_template':handoff_rel,'actual_files':112,'unlisted_files':[]}
emit('EXACT_FILE_INVENTORY',OBS['candidate_inventory'])

# The original reviewer and verifier packages are checked only as sealed bytes.
roles=json.loads((CANDIDATE/BASE/'role_packages.json').read_text())
OBS['role_packages']=[]
for role in roles:
    seal_path=CANDIDATE/BASE/role['manifest']
    assert digest(seal_path.read_bytes())==role['sha256']
    records=verify_seal(seal_path.parent,seal_path)
    assert len(records)==role['files']
    if role['role']=='reviewer':
        assert role['sha256']==MATH_SEAL
        for row in records:
            assert (seal_path.parent/row['path']).read_bytes()==(ROOT/row['path']).read_bytes()
    OBS['role_packages'].append({'role':role['role'],'seal_sha256':role['sha256'],'verified_files':len(records)})
emit('SEALED_ROLE_COPIES',OBS['role_packages'])

bindings=json.loads((CANDIDATE/BASE/'proof_bindings.json').read_text())
assert bindings['fixed_source_commit']==HEAD
final_inputs=json.loads((ROOT/'FINAL_INPUT_MANIFEST.json').read_text())
accepted_hashes={x['sha256'] for x in final_inputs['accepted_drafts']}
assert len(bindings['proofs'])==5
uniform=('**Status:** independently reviewed for the stated auxiliary lemmas,\n'
 'conditional reductions and certificate obstructions. The target\n'
 'X5(6,2)=2 remains unproved. See the\n'
 '[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).\n'
 'Review requirements in the preserved author body have been met for\n'
 'this stated scope; frozen originals and revisions remain archived.\n')
status={
 'parent':'**Author draft — not yet independently reviewed.**\n',
 'central_r2':'**Status:** author draft, not yet independently accepted.\n',
 'first_merge':'**Status:** frozen author proof of conditional reductions and the stated\nterminal-zero support lemmas; independent review required.\n',
 'interface_r2':'**Status:** author-frozen R2 reduction, not a proof of the unresolved M45 exclusion.\n',
 'delta':'**Status:** author-frozen proof candidate, pending independent review.\n'}
full_diff=''
for item in bindings['proofs']:
    frozen=(CANDIDATE/item['frozen_path']).read_bytes();published=(CANDIDATE/item['published_path']).read_bytes()
    assert digest(frozen)==item['frozen_sha256'] in accepted_hashes
    assert digest(published)==item['published_sha256']
    a,b=frozen.decode(),published.decode();old_status=status[item['label']]
    assert a.count(old_status)==1 and a.replace(old_status,uniform,1)==b
    full_diff+=''.join(difflib.unified_diff(a.splitlines(keepends=True),b.splitlines(keepends=True),fromfile=item['frozen_path'],tofile=item['published_path']))
    OBS['proof_bindings'].append({**item,'exact_change':'one allowed status/navigation/provenance block; mathematical body byte-identical'})
assert full_diff==(CANDIDATE/BASE/'proof_publication.diff').read_text()
(OUT/'independent_proof_publication.diff').write_text(full_diff)
emit('FIVE_STATUS_ONLY_BINDINGS',OBS['proof_bindings'])

# R1->R2 is a separately archived proof precision revision, never a status diff.
r1=(CANDIDATE/BASE/'frozen/central_r1_author.md').read_text()
r2=(CANDIDATE/BASE/'frozen/central_r2_author.md').read_text()
before='The total word is shorter by two letters, so strong induction on that\nlength gives a value-one reply.'
after='The total word is shorter by at least two letters; trimming can remove\nadditional leading Ns. Strong induction on the total word length therefore\ngives a value-one reply.'
assert r1.count(before)==1 and r1.replace(before,after)==r2
revision=json.loads((CANDIDATE/BASE/'central_revision_note.json').read_text())
assert revision['r1']['sha256']==digest(r1.encode())=='87a6b927b991a388f986a58dd428273a9e5f01991828e6ca57fc7907189e5381'
assert revision['r2']['sha256']==digest(r2.encode())=='fea226a348761d6acffeed8a9efbbbb30c37bf187f4cb2f423194dad0c72e26a'
OBS['central_revision']={'R1':revision['r1']['sha256'],'R2':revision['r2']['sha256'],'sole_text_replacement':True,'historical_R1_retained':True,'not_part_of_status_diff':True}

qrel='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
oldq=old_file(qrel);newq=(CANDIDATE/qrel).read_bytes()
oldmark=b'## 22. Research hygiene';newmark=b'## 22. Six-left, two-right:'
old_index=oldq.index(oldmark);new_index=newq.index(newmark)
section_one=b'## 1. Single-spike notation and partition form'
old_one=oldq.index(section_one);new_one=newq.index(section_one)
assert oldq[old_one:old_index]==newq[new_one:new_index]
frontmatter_diff=''.join(difflib.unified_diff(oldq[:old_one].decode().splitlines(keepends=True),newq[:new_one].decode().splitlines(keepends=True),fromfile='old_Q_current_frontmatter',tofile='new_Q_current_frontmatter'))
(OUT/'Q_current_frontmatter.diff').write_text(frontmatter_diff)
assert b'X5(6,2)=2\nand general Q remain unproved.' in newq[:new_one]
newhyg=newq.index(b'## 23. Research hygiene')
assert oldq[old_index:].replace(oldmark,b'## 23. Research hygiene',1)==newq[newhyg:]
q_addition=newq[new_index:newhyg].decode()
OBS['Q_history']={'sections_1_to_21_identical':True,'unchanged_section_bytes':old_index-old_one,'section_sha256':digest(oldq[old_one:old_index]),'current_frontmatter_updated_separately':True,'frontmatter_diff_sha256':digest(frontmatter_diff.encode()),'only_old_hygiene_edit':'heading 22 -> 23'}

planrel='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
oldplan=old_file(planrel);newplan=(CANDIDATE/planrel).read_bytes()
anchor=b'### Current Q checkpoint:'
oldpi=oldplan.index(anchor);newpi=newplan.index(anchor)
assert oldplan[:oldpi]==newplan[:newpi]
plan_current=newplan[newpi:].decode()
OBS['plan_history']={'earlier_sections_byte_identical':True,'unchanged_prefix_bytes':oldpi,'prefix_sha256':digest(oldplan[:oldpi]),'changed_scope':'current Q checkpoint only'}

oldhandoff=old_file('HANDOFF.md')
assert handoff[-17004:]==oldhandoff[-17004:]
assert digest(handoff[-17004:])=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
handoff_header=handoff[:-17004].decode()
assert handoff_header.count('__SIX2_SHORT__')==1 and handoff_header.count('__SIX2_SHA__')==2
OBS['handoff']={'template_sha256':digest(handoff),'history_bytes':17004,'history_sha256':digest(handoff[-17004:]),'history_unchanged':True,'permitted_later_substitutions':{'__SIX2_SHORT__':1,'__SIX2_SHA__':2}}
emit('HISTORY_AND_SUMMARY_BOUNDARIES',{'Q':OBS['Q_history'],'plan':OBS['plan_history'],'handoff':OBS['handoff']})

# Scope checks pin the manually reviewed qualifications; no game mathematics runs.
audit=(CANDIDATE/'audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md').read_text()
scope_tests={
 'Q_parent_still_open':'Neither the conditional\nreductions below nor the old zero/one witnesses prove X5(6,2)=2.' in q_addition,
 'Q_central_threshold':'for every even c>=4' in q_addition,
 'Q_no_false_equivalence':'does not assert that the latter exclusion of 2 is equivalent to' in q_addition,
 'Q_I_candidate_only':'but is still unproved' in q_addition,
 'Q_M45_open':'this note does not close M45' in q_addition,
 'Q_lower_bound_not_exact_two':'not promoted to exact SG 2' in q_addition,
 'plan_conditional_only':'Both are exact conditional statements, not completed parent exclusions.' in plan_current,
 'plan_I_not_input':'It is neither an accepted input nor a compulsory' in plan_current,
 'handoff_parent_open':'尚未证明其 SG=2' in handoff_header,
 'handoff_M12_open':'原父 M12 的排二仍开放' in handoff_header,
 'handoff_I_not_input':'不要把 I_d 当已证输入' in handoff_header,
 'audit_parent_open':'They do not establish G(X5(6,2))=2.' in audit,
 'audit_no_necessity_upgrade':'not claimed necessary for that weaker exclusion' in audit,
 'audit_draft_open':'PR #5 Draft' in audit,
}
assert all(scope_tests.values()),scope_tests
OBS['scope_checks']=scope_tests
emit('SUMMARY_SCOPE_QUALIFICATIONS',scope_tests)

# Only execution provenance is read, never verifier mathematics/observations/code.
failure_dir=CANDIDATE/BASE/'reviewer/failed_runs/prefix_parser_v1'
assert (failure_dir/'prefix_exit_code.txt').read_text().strip()=='1'
assert b'KeyError' in (failure_dir/'prefix_raw.log').read_bytes()
assert b'P_i meld(d' in (failure_dir/'prefix_raw.log').read_bytes()
assert 'slice from six rows to five' in (ROOT/'FINAL_MATHEMATICAL_REVIEW.md').read_text()
assert (CANDIDATE/BASE/'reviewer/prefix_exit_code.txt').read_text().strip()=='0'
verifier=CANDIDATE/BASE/'verifier'
assert (verifier/'RUN_01.exit_code.txt').read_text().strip()=='0'
assert not (verifier/'RUN_01.stderr.txt').read_bytes()
preliminary=(verifier/'PRELIMINARY_AST_LITERAL_FAILURE.txt').read_bytes()
assert b'ValueError' in preliminary and b'Call' in preliminary
assert 'preliminary literal-data reader' in audit and 'exit 1' in audit and 'KeyError' in audit
OBS['execution_history_publication']={'reviewer_parser_failure_preserved':True,'reviewer_corrected_exit':0,'verifier_full_run_exit_file':0,'verifier_preparatory_literal_reader_failure_preserved':True,'no_execution_claim_retested':True}

external=json.loads((CANDIDATE/BASE/'external_status.json').read_text())
assert external['personal_mail']['new_messages_read']==0 and external['work_mail_accessed'] is False and external['outgoing_messages'] is False
assert set(external['personal_mail'])=={'identity','query','result_count','no_next_page','message_id_set_unchanged_from_previous_turn','new_messages_read'}
email=re.compile(rb'[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,}')
email_hits=[rel for rel in sorted(actual) if email.search((CANDIDATE/rel).read_bytes())]
assert not email_hits,email_hits
OBS['privacy_and_external_scope']={'email_address_matches_in_112_candidate_files':0,'personal_mail_record_has_no_actual_address_or_account_or_message_identifiers':True,'work_mail_accessed_record':False,'outgoing_messages_record':False,'external_state_review':'Bound archived read-only snapshot only; did not repeat live external checks.'}
emit('EXECUTION_PROVENANCE_AND_PRIVACY',{'execution':OBS['execution_history_publication'],'privacy':OBS['privacy_and_external_scope']})

assert digest((ROOT/'SHA256SUMS.txt').read_bytes())==MATH_SEAL
OBS['verdict']='PASS: candidate manifest bytes, five status-only proof copies, preserved mathematical packages/history, summary scope and failure/privacy provenance are bound. No mathematical checker was run.'
(OUT/'publication_observations.json').write_text(json.dumps(OBS,ensure_ascii=False,indent=2)+'\n')
emit('VERDICT',OBS['verdict'])
