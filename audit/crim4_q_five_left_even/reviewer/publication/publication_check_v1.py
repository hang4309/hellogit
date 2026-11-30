#!/usr/bin/env python3
"""Independent publication-only binding check; NO mathematical execution.

Reads published prose for scope, SHA manifests for membership, and opaque
bytes for sealed evidence. Never imports or runs any author/review program.
All subprocess calls are read-only git identity/blob/name queries.
"""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import difflib
import json
import posixpath
import re
import subprocess

ROOT=Path('/workspace/scratch/261f044369bd')
REPO=ROOT/'open-math-research'
CANDIDATE=ROOT/'even5_candidates'
CORE=ROOT/'even5_publication_inputs.json'
CORE_HASH='b4a6371b4e22c40993a13b9c2c1af6cbcaf06b659400e0298da48848c849b988'
HEAD='afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
TREE='dde220f768b717173269001afb4a360e2593fb7d'
ARCHIVE='audit/crim4_q_five_left_even'
REVIEW_MANIFEST='36026b3d15c1a6d44579aeec18b19f7d0b862532e2d399f7d7932e6213f5ade0'
VERIFY_MANIFEST='cdd34d9028791c22b180589498886e30f8efe8aa1ae71978dddb032f6a2c4b7a'
HISTORY_HASH='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'

def log(kind,**data):
    print(json.dumps({'kind':kind,**data},ensure_ascii=False),flush=True)

def check(condition,message,**data):
    if not condition:
        log('FAIL',message=message,**data)
        raise AssertionError(message)

def digest(data):return sha256(data).hexdigest()

def safe_path(base,relative):
    p=PurePosixPath(relative)
    check(not p.is_absolute() and '..' not in p.parts and str(p)==relative,
          'Unsafe/noncanonical relative path',path=relative)
    result=base/relative
    check(result.resolve().is_relative_to(base.resolve()),'Resolved path escapes root',path=relative)
    for ancestor in [result,*result.parents]:
        if ancestor==base.parent:break
        check(not ancestor.is_symlink(),'Symlink in bound publication path',path=str(ancestor))
    return result

core_bytes=CORE.read_bytes()
check(digest(core_bytes)==CORE_HASH,'Core handoff digest mismatch')
core=json.loads(core_bytes)
check(core['fixed_head']==HEAD and core['fixed_tree']==TREE and core['candidate_root']==str(CANDIDATE),
      'Unexpected source checkpoint or candidate root')
def git(*args):
    check(args[0] in {'rev-parse','show','ls-tree'},'Forbidden git operation')
    return subprocess.check_output(['git',*args],cwd=REPO)
check(git('rev-parse','HEAD').decode().strip()==HEAD,'Repository HEAD differs from fixed checkpoint')
check(git('rev-parse',f'{HEAD}^{{tree}}').decode().strip()==TREE,'Fixed git tree mismatch')
log('core_handoff',sha256=CORE_HASH,fixed_head=HEAD,fixed_tree=TREE)

bound={}
check(len(core['files'])==78,'Expected exactly 78 core records')
for record in core['files']:
    path=record['path']
    check(path not in bound,'Duplicate core path',path=path)
    file=safe_path(CANDIDATE,path)
    check(file.is_file(),'Core file missing',path=path)
    data=file.read_bytes()
    check(len(data)==record['bytes'] and digest(data)==record['sha256'],
          'Core byte binding mismatch',path=path,actual_bytes=len(data),actual_sha256=digest(data))
    bound[path]=data
    log('core_file',path=path,bytes=len(data),sha256=digest(data),match=True)

template_record=core['handoff_template']
check(template_record['path']=='HANDOFF.template.md','Unexpected template path')
template=safe_path(CANDIDATE,template_record['path']).read_bytes()
check(digest(template)==template_record['sha256'],'Root template hash mismatch')
check(template==bound[f'{ARCHIVE}/HANDOFF.template.md'],'Archived/root HANDOFF templates differ')
check(template.count(b'__EVEN5_SHA__')==2 and template.count(b'__EVEN5_SHORT__')==1,
      'HANDOFF placeholder counts differ from authorized substitution contract')
check(set(re.findall(rb'__[A-Z0-9_]+__',template))=={b'__EVEN5_SHA__',b'__EVEN5_SHORT__'},
      'Unexpected HANDOFF substitution token')
log('handoff_template',sha256=digest(template),bytes=len(template),archived_copy_identical=True,
    authorized_final_edit={'__EVEN5_SHA__':2,'__EVEN5_SHORT__':1})

deferred_exact={f'{ARCHIVE}/publication_inputs.json',f'{ARCHIVE}/publication_roles.json',f'{ARCHIVE}/archive_manifest.json'}
deferred_prefixes=(f'{ARCHIVE}/publication/reviewer/',f'{ARCHIVE}/publication/verifier/',
                   f'{ARCHIVE}/reviewer/publication/',f'{ARCHIVE}/verifier/publication/')
actual_paths={p.relative_to(CANDIDATE).as_posix() for p in CANDIDATE.rglob('*') if p.is_file()}
extras=actual_paths-set(bound)-{'HANDOFF.template.md'}
check(all(p in deferred_exact or p.startswith(deferred_prefixes) for p in extras),
      'Unexpected candidate file outside frozen core/declared append-only evidence',extras=sorted(extras))
log('candidate_membership',core_paths=len(bound),separate_templates=1,
    observed_declared_append_only_extras=sorted(extras),future_evidence_not_missing_mathematical_input=True)

def text(path):
    check(path in bound,'Text read not bound by reviewed core',path=path)
    return bound[path].decode()

# Four mathematical texts are byte-bound to the earlier accepted originals.
# Only the initial status/navigation block may differ.
expected_proofs={
 'm45_support':('even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md',
                'research/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md',
                'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb'),
 'odd_zero':('even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md',
             'research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md',
             'f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3'),
 'even_interface':('even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',
                   'research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',
                   'fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c'),
 'central_application':('even5_assembly_author/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md',
                       'research/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md',
                       '66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278')}
bindings=json.loads(text(f'{ARCHIVE}/proof_bindings.json'))
check(bindings['fixed_source_commit']==HEAD,'Proof binding checkpoint differs')
check(set(p['label'] for p in bindings['proofs'])==set(expected_proofs) and len(bindings['proofs'])==4,
      'Proof binding membership mismatch')
status=(
 '**Status:** independently reviewed for the stated new support lemmas,\n'
 'odd terminal-zero and even-interface values, and the scoped central\n'
 'application. The parent X5(6,2)=2 remains unproved. See the\n'
 '[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).\n'
 'Review requirements in the preserved author body have been met for\n'
 'its stated scope; the original frozen hashes and evidence are archived.\n')
proof_diffs=[]
for item in bindings['proofs']:
    label=item['label']; original_path,published_path,expected=expected_proofs[label]
    original=(ROOT/original_path).read_bytes()
    frozen=bound[item['frozen_path']]
    published=bound[item['published_path']]
    check(item['published_path']==published_path and item['frozen_sha256']==expected,
          'Proof binding semantic identity mismatch',label=label)
    check(digest(original)==expected and frozen==original and digest(published)==item['published_sha256'],
          'Proof frozen/source/publication bytes differ',label=label)
    old=original.decode();new=published.decode()
    marker='Fixed accepted repository checkpoint:' if label=='even_interface' else '**Fixed accepted-source checkpoint:**'
    old_prefix,old_body=old.split(marker,1)
    new_prefix,new_body=new.split(marker,1)
    check(old_body==new_body,'Mathematical body changed after status block',label=label)
    title=old.split('\n\n',1)[0]
    check(new_prefix==title+'\n\n'+status,'Unexpected replacement status/navigation block',label=label)
    actual_diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
                            fromfile=item['frozen_path'],tofile=published_path))
    proof_diffs.append(actual_diff)
    log('proof_status_only',label=label,original=original_path,frozen=item['frozen_path'],published=published_path,
        frozen_sha256=expected,published_sha256=digest(published),suffix_after_checkpoint_identical=True,title_identical=True)
check(''.join(proof_diffs)==text(f'{ARCHIVE}/proof_publication.diff'),'Stored proof diff differs from actual byte diff')
log('proof_diff_binding',exact_generated_diff=True,changes='top status and review navigation only')

# Mathematical evidence packages remain opaque; read only their SHA manifests.
role_metadata=json.loads(text(f'{ARCHIVE}/role_packages.json'))
check({r['role'] for r in role_metadata}=={'reviewer','verifier'} and len(role_metadata)==2,'Role package set differs')
role_sources={'reviewer':(ROOT/'even5_reviewer',REVIEW_MANIFEST,17),
              'verifier':(ROOT/'even5_fresh_verifier',VERIFY_MANIFEST,23)}
for item in role_metadata:
    role=item['role'];origin,manifest_hash,count=role_sources[role]
    source_manifest=origin/'SHA256SUMS.txt'
    source_bytes=source_manifest.read_bytes()
    archive_manifest=f'{ARCHIVE}/{role}/SHA256SUMS.txt'
    check(item['manifest']==f'{role}/SHA256SUMS.txt' and item['sha256']==manifest_hash and item['files']==count,
          'Role metadata does not match original handoff',role=role)
    check(digest(source_bytes)==manifest_hash and bound[archive_manifest]==source_bytes,
          'Mathematical role manifest changed or was not copied exactly',role=role)
    entries=[]
    for line in source_bytes.decode().splitlines():
        if not line.strip():continue
        expected,relative=line.split('  ',1)
        check(re.fullmatch('[0-9a-f]{64}',expected) is not None,'Malformed role hash')
        src=safe_path(origin,relative)
        destination=f'{ARCHIVE}/{role}/{relative}'
        check(destination in bound,'Sealed role item omitted from core',role=role,path=relative)
        data=src.read_bytes()
        check(digest(data)==expected and bound[destination]==data,'Role evidence changed or nonexact copy',role=role,path=relative)
        entries.append(relative)
        log('opaque_role_copy',role=role,path=relative,sha256=expected,bytes=len(data),source_equal_archive=True,semantic_content_not_used=True)
    check(len(entries)==count and len(set(entries))==count,'Role manifest count/duplicates mismatch',role=role)
    sealed_paths={f'{ARCHIVE}/{role}/{x}' for x in entries}|{archive_manifest}
    actual_role={p for p in bound if p.startswith(f'{ARCHIVE}/{role}/')}
    check(actual_role==sealed_paths,'Core contains omitted/unsealed role package members',role=role)
    log('role_manifest',role=role,sha256=manifest_hash,sealed_files=count,mathematical_programs_executed=False)

# Original author evidence is provenance, not independent mathematical evidence.
author_metadata=json.loads(text(f'{ARCHIVE}/author_evidence_manifest.json'))
author_origins={'odd_zero':ROOT/'even5_zero_author','even_interface':ROOT/'even5_interface_author',
                'central_application':ROOT/'even5_assembly_author'}
author_paths=[]
for item in author_metadata:
    path=item['path'];parts=PurePosixPath(path).parts
    check(len(parts)>=3 and parts[0]=='author' and parts[1] in author_origins,'Unexpected author mapping',path=path)
    source=safe_path(author_origins[parts[1]],'/'.join(parts[2:]))
    archive_path=f'{ARCHIVE}/{path}'
    data=source.read_bytes()
    check(digest(data)==item['sha256'] and len(data)==item['bytes'] and bound[archive_path]==data,
          'Author provenance differs from source bytes',path=path)
    author_paths.append(archive_path)
    log('opaque_author_copy',path=path,sha256=digest(data),bytes=len(data),source_equal_archive=True,not_executed=True)
check(set(author_paths)=={p for p in bound if p.startswith(f'{ARCHIVE}/author/')},'Author evidence manifest is not complete')

revision=json.loads(text(f'{ARCHIVE}/author/central_application/revision_note.json'))
earlier=bound[f'{ARCHIVE}/author/central_application/pre_handoff_coordinate_typo.md']
corrected=bound[f'{ARCHIVE}/frozen/central_application_author.md']
check(revision['original_sha256']==digest(earlier) and revision['review_input_sha256']==digest(corrected)
      and revision['stage']=='before independent handoff','Revision provenance does not bind actual versions')
old_line=b'seven, and their sixth coordinates are respectively c and c+1.'
new_line=b'seven, and their fifth coordinates are respectively 1 and c+1.'
check(earlier.count(old_line)==1 and earlier.replace(old_line,new_line)==corrected,
      'Pre-handoff revision includes undisclosed changes')
revision_diff=''.join(difflib.unified_diff(earlier.decode().splitlines(True),corrected.decode().splitlines(True),
                           fromfile='pre_handoff_coordinate_typo.md',tofile='CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md'))
check(revision_diff==text(f'{ARCHIVE}/author/central_application/pre_handoff_coordinate_fix.diff'),
      'Archived pre-handoff diff does not equal source diff')
log('author_revision_provenance',old_sha256=digest(earlier),accepted_sha256=digest(corrected),
    only_recorded_sentence_changed=True,retained_original_and_diff=True,no_new_mathematical_judgment=True)

# Preserve the previously accepted prose exactly, aside from declared current
# navigation and research-hygiene section numbering.
q_path='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
plan_path='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
old_q=git('show',f'{HEAD}:{q_path}')
old_plan=git('show',f'{HEAD}:{plan_path}')
old_handoff=git('show',f'{HEAD}:HANDOFF.md')
new_q=bound[q_path];new_plan=bound[plan_path]
q1=b'## 1.';old_hygiene=b'## 23. Research hygiene';new_hygiene=b'## 24. Research hygiene'
new_section=b'## 23. The even five-left interface closes the central child (30 November 2026)'
old_body=old_q[old_q.index(q1):old_q.index(old_hygiene)]
new_body=new_q[new_q.index(q1):new_q.index(new_section)]
check(old_body==new_body,'Old Q proof sections 1-22 changed')
old_hygiene_body=old_q[old_q.index(old_hygiene)+len(old_hygiene):]
new_hygiene_body=new_q[new_q.index(new_hygiene)+len(new_hygiene):]
check(old_hygiene_body==new_hygiene_body,'Research hygiene content changed beyond section number')
plan_marker=b'### Current Q checkpoint:'
old_plan_prefix=old_plan[:old_plan.index(plan_marker)]
new_plan_prefix=new_plan[:new_plan.index(plan_marker)]
check(old_plan_prefix==new_plan_prefix,'Old proof-plan prefix changed')
check(len(template)>=17004 and template[-17004:]==old_handoff[-17004:] and digest(template[-17004:])==HISTORY_HASH,
      'HANDOFF historical 17004-byte tail differs')
history_start='## 以下完整保留原有总交接（历史快照）'.encode()
check(template[-17004:].startswith(history_start),'Historical tail boundary not at declared historical section')
log('old_prose_preservation',Q_sections_1_to_22_bytes=len(old_body),Q_sections_1_to_22_sha256=digest(old_body),
    Q_sections_1_to_22_identical=True,research_hygiene_only_renumbered_23_to_24=True,
    old_plan_prefix_bytes=len(old_plan_prefix),old_plan_prefix_sha256=digest(old_plan_prefix),
    old_plan_prefix_identical=True,HANDOFF_history_bytes=17004,HANDOFF_history_sha256=HISTORY_HASH,
    HANDOFF_history_equals_fixed_commit=True)

summary_metadata=json.loads(text(f'{ARCHIVE}/summary_author_manifest.json'))
check(summary_metadata['fixed_commit']==HEAD and summary_metadata['history_bytes']==17004
      and summary_metadata['history_sha256']==HISTORY_HASH,'Summary provenance checkpoint/tail mismatch')
for path,expected in summary_metadata['candidate_sha256'].items():
    data=template if path=='HANDOFF.template.md' else bound[path]
    check(digest(data)==expected,'Summary candidate digest mismatch',path=path)
summary_diff=''.join(''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),
                                 fromfile='a/'+path,tofile='b/'+path))
                       for path,old,new in [(q_path,old_q,new_q),(plan_path,old_plan,new_plan),('HANDOFF.md',old_handoff,template)])
check(summary_diff==text(f'{ARCHIVE}/summary_publication.diff'),'Stored summary diff differs from actual fixed-commit diff')
log('summary_diff_binding',exact_generated_diff=True,old_source_commit=HEAD)

# These are statement/label comparisons against the already sealed Reviewer
# result, not a recomputation of those mathematical statements.
q_front=new_q[:new_q.index(q1)].decode()
q_current=new_q[new_q.index(new_section):new_q.index(new_hygiene)].decode()
plan_current=new_plan[new_plan.index(plan_marker):].decode()
handoff_current=template[:-17004].decode()
audit_path='audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md'
audit=text(audit_path)
def normalize(s):return re.sub(r'\s+',' ',s).replace('、',',').replace('≠','!=')
required={
 'q_front':(q_front,['G(X_c(5,1))=1 for even c>=4','G(X_c(5,2))>=3 and G(X_c(6,2))=1',
                     'I_d=1 is refuted for all odd d>=3','Its exact value and general Q remain unproved']),
 'q_section23':(q_current,['G(X_c(5,1))=1 for every even c>=4',r'G(I_d)\ne1',
                           'G(X_c(5,2))>=3, without asserting equality to 3.',
                           'For odd d>=5, original D7 is exactly X_(d-1)(6,2)',
                           'No new D7 closure at d=3 and no new even-interface value at c=2 is claimed.',
                           'X5(6,2)=2 is still open.']),
 'plan_current':(plan_current,['G(X_c(5,1))=1 for even c>=4','G(X_c(5,2))>=3',
                              'G(X_c(6,2))=1','original D7 is closed for odd d>=5; c=2/d=3 is not extended.',
                              'refutes the old candidate I_d=(1^5,d,1)=1','No exact value of I_d follows.',
                              'Old zero and one witnesses do not complete the parent mex while these remain.']),
 'handoff_current':(handoff_current,['G(X_c(5,1))=1 与 G(X_c(6,2))=1，域为偶 c>=4',
                                    'G(X_c(5,2))>=3','G(I_d)≠1','对全部奇 d>=5',
                                    '父 X5(6,2)=2 仍开放。','d=3 会落到 c=2，本轮没有扩域',
                                    'I_d≠1 不会自动决定该条件或 M12 的值。']),
 'audit':(audit,['for even c>=4. Original parent D7 is closed for odd d>=5.',
                 'The old candidate I_d=1 is now refuted for every odd d>=3',
                 'At d=3, c=d-1=2 lies outside this new application',
                 'The exact remaining set is D3,D4,D5,D6,D8,M12,M23,M34,M45.',
                 'Neither the parent equality X5(6,2)=2 nor general Q, exact Q=3 or the staircase theorem is claimed.'])}
for label,(content,tokens) in required.items():
    normalized=normalize(content)
    for token in tokens:
        check(normalize(token) in normalized,'Published summary omits/mutates sealed scope',surface=label,token=token)
    if label!='q_front':
        check('D3,D4,D5,D6,D8,M12,M23,M34,M45' in normalized,'Nine-item remaining set differs',surface=label)
        check('D1,D2,D7,D9,M56,M67,M78,M89' in normalized,'Closed-label sequence differs',surface=label)
    log('scope_binding',surface=label,required_statements=tokens,
        matches_already_sealed_review=True,mathematical_claims_recomputed=False)

# Link targets resolve in the staged publication or at the fixed checkpoint.
# The declared append-only publication evidence is intentionally not a new
# mathematical premise and is not reported as a missing core input.
tracked=set(git('ls-tree','-r','--name-only',HEAD).decode().splitlines())
link_surfaces=[(q_path,q_front+q_current),(plan_path,plan_current),('HANDOFF.md',handoff_current),(audit_path,audit)]
link_surfaces.extend((item['published_path'],text(item['published_path'])) for item in bindings['proofs'])
link_count=0;deferred_links=[]
for origin,content in link_surfaces:
    for match in re.finditer(r'\[[^\]]*\]\(([^\s)]+)\)',content):
        target=match.group(1)
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:',target):continue
        path,_,anchor=target.partition('#')
        resolved=posixpath.normpath(posixpath.join(posixpath.dirname(origin),path)) if path else origin
        check(not resolved.startswith('../') and not resolved.startswith('/'),'Relative link escapes publication root',origin=origin,target=target)
        exists=resolved in bound or resolved in tracked or resolved=='HANDOFF.md'
        deferred=resolved in deferred_exact or resolved.startswith(deferred_prefixes)
        check(exists or deferred,'Unresolved publication link not declared append-only',origin=origin,target=target,resolved=resolved)
        if anchor=='23-the-even-five-left-interface-closes-the-central-child-30-november-2026':
            check(resolved==q_path and new_section in new_q,'Q Section 23 anchor target absent')
        if deferred and not exists:deferred_links.append(resolved)
        link_count+=1
log('publication_links',checked_relative_links=link_count,unresolved_core_links=0,
    declared_deferred_links=sorted(set(deferred_links)),external_URLs_not_refreshed_in_publication_check=True)

# External state is bound as a coordinator provenance snapshot only. This
# publication role does not access mail, GitHub, or any external account.
external=json.loads(text(f'{ARCHIVE}/external_status.json'))
check(external['fixed_head']==HEAD and external['pr']['head']==HEAD
      and external['pr']['state']=='open' and external['pr']['draft'] is True and external['pr']['merged'] is False,
      'External snapshot contradicts declared checkpoint/PR scope')
check(external['work_mail_accessed'] is False and external['outgoing_messages'] is False,
      'External provenance scope inconsistent')
log('external_provenance_scope',snapshot_sha256=digest(bound[f'{ARCHIVE}/external_status.json']),
    snapshot_fixed_head=HEAD,local_metadata_binding_only=True,mail_access_by_this_reviewer=False,
    live_external_state_independently_refreshed=False)

check(digest((ROOT/'even5_reviewer/SHA256SUMS.txt').read_bytes())==REVIEW_MANIFEST,
      'Original mathematical manifest changed during publication audit')
log('SUMMARY',status='PASS',core_files=78,separate_root_template=True,
    four_mathematical_bodies_unchanged=True,old_Q_sections_1_to_22_unchanged=True,
    old_plan_prefix_unchanged=True,HANDOFF_history_bytes=17004,HANDOFF_history_sha256=HISTORY_HASH,
    reviewer_mathematical_manifest_unchanged=REVIEW_MANIFEST,
    source_role_files_verified_as_opaque_bytes={'reviewer':17,'verifier':23},
    author_provenance_files=len(author_paths),old_and_new_mathematics_not_reexecuted=True,
    scope_no_widening=True,declared_future_append_only_evidence_separate=True,
    final_HANDOFF_only_substitution_contract={'__EVEN5_SHA__':2,'__EVEN5_SHORT__':1})
