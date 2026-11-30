"""Independent PUBLICATION-ONLY checker.

This program reads bytes, hashes, publication metadata and public summary
text. It never imports/runs any mathematical checker, author self-test,
old proof code or DFA code. Other-role mathematical files are opaque bytes.
"""
from pathlib import Path, PurePosixPath
import difflib
import hashlib
import json
import posixpath
import re
import subprocess
import sys

BASE=Path('/workspace/scratch/261f044369bd')
REPO=BASE/'open-math-research'
CANDIDATE=BASE/'even5_candidates'
MANIFEST=BASE/'even5_publication_inputs.json'
EXPECTED_MANIFEST='b4a6371b4e22c40993a13b9c2c1af6cbcaf06b659400e0298da48848c849b988'
FIXED_HEAD='afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
FIXED_TREE='dde220f768b717173269001afb4a360e2593fb7d'
AUDIT_ROOT='audit/crim4_q_five_left_even'
OWN_SEAL='cdd34d9028791c22b180589498886e30f8efe8aa1ae71978dddb032f6a2c4b7a'
OTHER_SEAL='36026b3d15c1a6d44579aeec18b19f7d0b862532e2d399f7d7932e6213f5ade0'
HISTORY_BYTES=17004
HISTORY_HASH='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Audit:
    def __init__(self):
        self.count=0
        self.failures=[]
    def check(self,condition,label,observed):
        self.count+=1
        print(f'{"PASS" if condition else "FAIL"} {self.count:04d} {label}: {observed}',flush=True)
        if not condition:
            self.failures.append((label,str(observed)))
        return bool(condition)
    def finish(self):
        print(f'TOTAL publication_assertions={self.count} failures={len(self.failures)}',flush=True)
        for label,observed in self.failures:
            print(f'RETAINED_FAILURE {label}: {observed}',flush=True)
        return 0 if not self.failures else 1


A=Audit()
cache={}
fixed_cache={}


def safe_relative(value):
    p=PurePosixPath(value)
    return bool(value) and not p.is_absolute() and '..' not in p.parts and str(p)==value


def read_hashed(path,expected,label):
    raw=path.read_bytes()
    if not A.check(sha(raw)==expected,label,sha(raw)):
        raise RuntimeError('Hash mismatch before semantic decoding')
    return raw


def git_read(rel):
    if rel not in fixed_cache:
        result=subprocess.run(['git','show',FIXED_HEAD+':'+rel],cwd=REPO,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        fixed_cache[rel]=result.stdout
    return fixed_cache[rel]


def metadata(rel):
    # All cache entries have first matched the bound core manifest.
    return json.loads(cache[rel].decode())


def compact(text):
    for old,new in [('\\ge','>='),('\\ne','!='),('≥','>='),('≠','!='),('−','-'),('、',',')]:
        text=text.replace(old,new)
    return ''.join(text.split())


def diff_bytes(before,after,left,right):
    return ''.join(difflib.unified_diff(before.decode().splitlines(keepends=True),after.decode().splitlines(keepends=True),fromfile=left,tofile=right)).encode()


def future_evidence_path(path):
    exact={AUDIT_ROOT+'/publication_roles.json',AUDIT_ROOT+'/publication_inputs.json',AUDIT_ROOT+'/archive_manifest.json'}
    prefixes=(AUDIT_ROOT+'/reviewer/publication/',AUDIT_ROOT+'/verifier/publication/')
    return path in exact or path.startswith(prefixes)


def run():
    print('METHOD publication-only; no mathematical code, SG/DFA operations, game moves, proof re-evaluation or parameter tests. Other-role mathematics remains opaque.',flush=True)
    raw_manifest=read_hashed(MANIFEST,EXPECTED_MANIFEST,'hash-first core manifest')
    data=json.loads(raw_manifest.decode())
    A.check(data['fixed_head']==FIXED_HEAD and data['fixed_tree']==FIXED_TREE,'bound accepted commit and tree',(data['fixed_head'],data['fixed_tree']))
    A.check(data['candidate_root']==str(CANDIDATE),'bound candidate root',data['candidate_root'])
    tree=subprocess.run(['git','rev-parse',FIXED_HEAD+'^{tree}'],cwd=REPO,text=True,capture_output=True,check=True).stdout.strip()
    A.check(tree==FIXED_TREE,'fixed git tree resolves as bound',tree)
    items=data['files']
    paths=[item['path'] for item in items]
    A.check(len(items)==78 and len(set(paths))==78,'core membership count and uniqueness',f'entries={len(items)}, unique={len(set(paths))}')
    A.check(data['handoff_template']['path']=='HANDOFF.template.md','separate HANDOFF binding path',data['handoff_template']['path'])
    for item in items+[data['handoff_template']]:
        rel=item['path']
        if not A.check(safe_relative(rel),'safe bound relative path',rel):
            raise RuntimeError('Unsafe candidate path')
        p=CANDIDATE/rel
        A.check(p.is_file() and not p.is_symlink(),'bound path is regular file',rel)
        raw=read_hashed(p,item['sha256'],'candidate bytes '+rel)
        if 'bytes' in item:
            A.check(len(raw)==item['bytes'],'candidate size '+rel,len(raw))
        cache[rel]=raw
    present={str(p.relative_to(CANDIDATE)) for p in CANDIDATE.rglob('*') if p.is_file()}
    unexpected=present-set(cache)
    A.check(all(future_evidence_path(p) for p in unexpected),'candidate inventory admits only declared future append-only categories',sorted(unexpected))
    A.check(set(cache)<=present,'all bound files are present',len(set(cache)&present))
    A.check(cache['HANDOFF.template.md']==cache[AUDIT_ROOT+'/HANDOFF.template.md'],'root and archived templates byte-identical',sha(cache['HANDOFF.template.md']))

    bindings=metadata(AUDIT_ROOT+'/proof_bindings.json')
    A.check(bindings['fixed_source_commit']==FIXED_HEAD,'proof bindings fixed source',bindings['fixed_source_commit'])
    A.check(bindings['allowed_publication_changes']==['status','review navigation','draft-review provenance'],'proof bindings limit edit classes',bindings['allowed_publication_changes'])
    published_status=(
      '**Status:** independently reviewed for the stated new support lemmas,\n'
      'odd terminal-zero and even-interface values, and the scoped central\n'
      'application. The parent X5(6,2)=2 remains unproved. See the\n'
      '[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).\n'
      'Review requirements in the preserved author body have been met for\n'
      'its stated scope; the original frozen hashes and evidence are archived.\n'
    ).encode()
    proof_sources={
      'm45_support':('even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md','eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb',b'**Status:** frozen author support proof; independent review required.\n'),
      'odd_zero':('even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md','f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3',b'**Status:** frozen author proof; independent review required together\nwith its separately frozen short M45 support.\n'),
      'even_interface':('even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md','fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c',b'**Author draft; not an independent review.**\n'),
      'central_application':('even5_assembly_author/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md','66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278',b'**Status:** frozen author application; independent review required.\n'),
    }
    A.check({p['label'] for p in bindings['proofs']}==set(proof_sources) and len(bindings['proofs'])==4,'exact four frozen mathematical labels',[p['label'] for p in bindings['proofs']])
    assembled_diff=b''
    published_headers={}
    for entry in bindings['proofs']:
        label=entry['label']; source_rel,frozen_hash,old_status=proof_sources[label]
        original=read_hashed(BASE/source_rel,frozen_hash,'frozen original remains sealed '+label)
        frozen=cache[entry['frozen_path']]; published=cache[entry['published_path']]
        A.check(entry['frozen_sha256']==frozen_hash and sha(frozen)==frozen_hash and frozen==original,'frozen archive maps to original '+label,frozen_hash)
        A.check(sha(published)==entry['published_sha256'],'published hash agrees with binding '+label,sha(published))
        A.check(frozen.count(old_status)==1,'unique exact status edit location '+label,frozen.count(old_status))
        A.check(published==frozen.replace(old_status,published_status,1),'all proof bytes unchanged except enumerated status/navigation replacement '+label,f'original={len(frozen)} bytes; published={len(published)} bytes')
        assembled_diff+=diff_bytes(frozen,published,entry['frozen_path'],entry['published_path'])
        published_headers[entry['published_path']]=published_status.decode()
    A.check(assembled_diff==cache[AUDIT_ROOT+'/proof_publication.diff'],'archived proof diff is exact reconstruction',sha(assembled_diff))

    packages=metadata(AUDIT_ROOT+'/role_packages.json')
    A.check({x['role'] for x in packages}=={'reviewer','verifier'} and len(packages)==2,'two distinct sealed role packages',[x['role'] for x in packages])
    source_roots={'reviewer':BASE/'even5_reviewer','verifier':BASE/'even5_fresh_verifier'}
    seals={'reviewer':OTHER_SEAL,'verifier':OWN_SEAL}
    counts={'reviewer':17,'verifier':23}
    for package in packages:
        role=package['role']; role_root=source_roots[role]
        original_manifest=read_hashed(role_root/'SHA256SUMS.txt',seals[role],role+' original mathematical seal unchanged')
        archived_manifest=cache[AUDIT_ROOT+'/'+package['manifest']]
        A.check(package['sha256']==seals[role] and archived_manifest==original_manifest,role+' manifest copied byte-for-byte',seals[role])
        entries=[]
        for line in original_manifest.decode().splitlines():
            digest,rel=line.split('  ',1)
            if not A.check(bool(re.fullmatch('[0-9a-f]{64}',digest)) and safe_relative(rel),role+' safe sealed member',rel):
                raise RuntimeError('Malformed sealed package entry')
            entries.append(rel)
            original=(role_root/rel).read_bytes()
            archived=cache[AUDIT_ROOT+'/'+role+'/'+rel]
            A.check(sha(original)==digest and sha(archived)==digest and original==archived,role+' opaque byte-for-byte original member '+rel,digest)
        A.check(len(entries)==len(set(entries))==package['files']==counts[role],role+' manifest member count',len(entries))
        bound_members={p[len(AUDIT_ROOT+'/'+role+'/'):] for p in cache if p.startswith(AUDIT_ROOT+'/'+role+'/')}
        A.check(bound_members==set(entries)|{'SHA256SUMS.txt'},role+' full archived mathematics package membership',len(bound_members))
    print('ROLE_SEPARATION: only manifest metadata and byte hashes of the other role were inspected; its mathematical report, code and observations were not semantically read.',flush=True)

    author_map={'odd_zero':BASE/'even5_zero_author','even_interface':BASE/'even5_interface_author','central_application':BASE/'even5_assembly_author'}
    author_manifest=metadata(AUDIT_ROOT+'/author_evidence_manifest.json')
    A.check(len(author_manifest)==17,'bound author provenance entry count',len(author_manifest))
    for item in author_manifest:
        rel=item['path']; parts=PurePosixPath(rel).parts
        A.check(parts[0]=='author' and parts[1] in author_map and safe_relative(rel),'author provenance safe source mapping',rel)
        original=(author_map[parts[1]]/Path(*parts[2:])).read_bytes()
        archived=cache[AUDIT_ROOT+'/'+rel]
        A.check(original==archived and sha(archived)==item['sha256'] and len(archived)==item['bytes'],'author provenance opaque exact original bytes '+rel,sha(archived))
    revision=metadata(AUDIT_ROOT+'/author/central_application/revision_note.json')
    old_revision=cache[AUDIT_ROOT+'/author/central_application/pre_handoff_coordinate_typo.md']
    final_revision=cache[AUDIT_ROOT+'/frozen/central_application_author.md']
    A.check(sha(old_revision)==revision['original_sha256'] and sha(final_revision)==revision['review_input_sha256'],'pre-handoff revision binds retained original and review input',(sha(old_revision),sha(final_revision)))
    old_sentence=b'seven, and their sixth coordinates are respectively c and c+1.'
    new_sentence=b'seven, and their fifth coordinates are respectively 1 and c+1.'
    A.check(old_revision.count(old_sentence)==1 and final_revision==old_revision.replace(old_sentence,new_sentence,1),'pre-handoff correction changes only the stated explanatory sentence','sixth c/c+1 -> fifth 1/c+1; all other bytes identical')
    expected_revision_diff=diff_bytes(old_revision,final_revision,'pre_handoff_coordinate_typo.md','CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md')
    A.check(expected_revision_diff==cache[AUDIT_ROOT+'/author/central_application/pre_handoff_coordinate_fix.diff'],'retained pre-handoff diff matches exact byte change',sha(expected_revision_diff))

    q_rel='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    plan_rel='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    q_old=git_read(q_rel); q_new=cache[q_rel]
    plan_old=git_read(plan_rel); plan_new=cache[plan_rel]
    handoff_old=git_read('HANDOFF.md'); handoff_new=cache['HANDOFF.template.md']
    q_start=b'## 1. Single-spike notation and partition form'
    old_end=b'## 23. Research hygiene'
    new_start=b'## 23. The even five-left interface closes the central child (30 November 2026)'
    new_end=b'## 24. Research hygiene'
    q_old_body=q_old[q_old.index(q_start):q_old.index(old_end)]
    q_new_body=q_new[q_new.index(q_start):q_new.index(new_start)]
    A.check(q_old_body==q_new_body,'old Q Sections 1-22 preserved byte-for-byte',f'bytes={len(q_old_body)}, sha256={sha(q_old_body)}')
    A.check(q_old.split(old_end,1)[1]==q_new.split(new_end,1)[1],'Research hygiene content unchanged after heading renumbering',sha(q_old.split(old_end,1)[1]))
    target=b'**Target:** prove `G(Q(a,b))=3` for `a,b>=0`, `a+b` odd, `a+b>=5`, where `Q(a,b)=(1^a,4,1^b)`.'
    A.check(target in q_old[:q_old.index(q_start)] and target in q_new[:q_new.index(q_start)],'original Q target unchanged','same target bytes')
    p_marker=b'### Current Q checkpoint:'
    A.check(plan_old.split(p_marker,1)[0]==plan_new.split(p_marker,1)[0],'old proof-plan prefix preserved byte-for-byte',f'bytes={len(plan_old.split(p_marker,1)[0])}; sha256={sha(plan_old.split(p_marker,1)[0])}')
    history=handoff_new[-HISTORY_BYTES:]
    A.check(history==handoff_old[-HISTORY_BYTES:] and sha(history)==HISTORY_HASH,'HANDOFF historical tail preserved exact 17004 bytes',f'bytes={len(history)}, sha256={sha(history)}')
    A.check(history.startswith('## 以下完整保留原有总交接（历史快照）'.encode()),'history boundary is the declared heading',history[:3].decode())
    A.check(handoff_new.count(b'__EVEN5_SHA__')==2 and handoff_new.count(b'__EVEN5_SHORT__')==1,'HANDOFF exact substitution-token multiplicities','full SHA=2, short SHA=1')
    A.check(b'__EVEN5_' not in history,'all future substitutions lie outside history','history contains no substitution tokens')
    synthetic_sha='0123456789abcdef0123456789abcdef01234567'
    rendered=handoff_new.replace(b'__EVEN5_SHA__',synthetic_sha.encode()).replace(b'__EVEN5_SHORT__',synthetic_sha[:7].encode())
    A.check(rendered[-HISTORY_BYTES:]==history and b'__EVEN5_' not in rendered,'future HANDOFF contract is exactly three in-memory token substitutions','no output or candidate file was changed')
    summary_manifest=metadata(AUDIT_ROOT+'/summary_author_manifest.json')
    A.check(summary_manifest['fixed_commit']==FIXED_HEAD and summary_manifest['history_bytes']==HISTORY_BYTES and summary_manifest['history_sha256']==HISTORY_HASH,'summary source and history metadata agree',summary_manifest['fixed_commit'])
    for rel,digest in summary_manifest['candidate_sha256'].items():
        A.check(rel in cache and sha(cache[rel])==digest,'summary manifest candidate binding '+rel,digest)
    summary_diff=(diff_bytes(q_old,q_new,'a/'+q_rel,'b/'+q_rel)+diff_bytes(plan_old,plan_new,'a/'+plan_rel,'b/'+plan_rel)+diff_bytes(handoff_old,handoff_new,'a/HANDOFF.md','b/HANDOFF.md'))
    A.check(summary_diff==cache[AUDIT_ROOT+'/summary_publication.diff'],'summary diff exactly reconstructs all three changes',sha(summary_diff))

    audit_rel='audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md'
    summaries={
      'Q23':q_new[q_new.index(new_start):q_new.index(new_end)].decode(),
      'plan-current':plan_new[plan_new.index(p_marker):].decode(),
      'HANDOFF-current':handoff_new[:-HISTORY_BYTES].decode(),
      'publication-audit':cache[audit_rel].decode(),
    }
    closed='D1,D2,D7,D9,M56,M67,M78,M89'
    remaining='D3,D4,D5,D6,D8,M12,M23,M34,M45'
    # This approved scope comes from this verifier's already sealed mathematics;
    # it does not use the other role's report as a source of mathematical facts.
    for label,text in summaries.items():
        c=compact(text)
        for formula in ('G(1^5,d,0)=1','G(X_c(5,1))=1','G(X_c(5,2))>=3','G(X_c(6,2))=1'):
            A.check(formula in c,label+' carries the accepted scoped conclusion',formula)
        for boundary in ('d>=3','c>=4','d>=5','c=2','d=3'):
            occurs=boundary in c or (boundary=='c=2' and 'c=d-1=2' in c)
            A.check(occurs,label+' retains parameter-domain boundary',boundary)
        A.check(closed in c,label+' exact closed-label sequence',closed+' + final deletion')
        A.check(remaining in c,label+' exact remaining-nine sequence',remaining)
        A.check(('refut' in text.lower() or '否定' in text or '反证' in text),label+' old odd-I candidate is superseded','refutation is explicit')
        A.check(('Draft' in text) and ('Q=3' in text) and ('staircase' in text or '阶梯' in text),label+' retains open global scope and draft status','Q/staircase unproved; Draft remains')
    A.check('X5(6,2)=2 is still open.' in summaries['Q23'],'Q23 does not claim parent completion','explicit still-open sentence')
    A.check('parent mex while these remain' in summaries['plan-current'],'plan does not claim parent completion','explicit remaining-obligations limitation')
    A.check('父 X5(6,2)=2 仍开放' in summaries['HANDOFF-current'],'HANDOFF does not claim parent completion','explicit open parent')
    A.check('Neither the parent equality' in summaries['publication-audit'] and 'is claimed.' in summaries['publication-audit'],'audit does not claim parent/global completion','explicit nonconclusions')
    A.check('without asserting equality to 3' in summaries['Q23'] and '不把前一下界写成精确 3' in summaries['HANDOFF-current'],'lower bound is not promoted to exact 3','both explicit limiting statements retained')
    A.check('its residual is still open' in summaries['Q23'] and 'remains unproved' in summaries['plan-current'] and '其剩余条件仍未证明' in summaries['HANDOFF-current'],'first-merge residual remains open in current navigation','M12 is not closed by refuting I')
    A.check('d=3' in summaries['Q23'] and 'including D7' in summaries['Q23'],'Q23 explicitly preserves d=3 open D7','old eight closed/ten open')
    A.check('only at d=c-1>=3' in summaries['publication-audit'] and 'no reverse dependency' in summaries['publication-audit'],'audit preserves one-way new Z dependency','only E/D6 at c-1')
    old_r2=git_read('research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md').decode()
    A.check('The parent\'s D8 child K_d=(1^6,d,0,1) remains open. It has seventeen\nraw operations and sixteen distinct children;' in old_r2,'next D8 navigation cites existing accepted ledger text only','17 operations / 16 distinct; not recomputed')

    external=metadata(AUDIT_ROOT+'/external_status.json')
    A.check(external['fixed_head']==FIXED_HEAD and external['pr']['head']==FIXED_HEAD,'external record is a fixed-head snapshot',external['fixed_head'])
    A.check(external['pr']['state']=='open' and external['pr']['draft'] is True and external['pr']['merged'] is False,'external snapshot retains open Draft unmerged state',external['pr'])
    A.check(external['main']=='f82d7321cad795548e12c22adcfe503092250e91' and external['outgoing_messages'] is False and external['work_mail_accessed'] is False,'external snapshot and public navigation agree on boundaries','main unchanged in record; no outgoing/work-mail claim')
    print('EXTERNAL_LIMIT: this check binds the supplied read-only snapshot; it does not independently refresh GitHub or email.',flush=True)

    fixed_names=set(subprocess.run(['git','ls-tree','-r','--name-only',FIXED_HEAD],cwd=REPO,text=True,capture_output=True,check=True).stdout.splitlines())
    link_texts={q_rel:summaries['Q23']+q_new[:q_new.index(q_start)].decode(),plan_rel:summaries['plan-current'],'HANDOFF.md':summaries['HANDOFF-current'],audit_rel:summaries['publication-audit'],**published_headers}
    future_links=set()
    checked_links=set()
    for from_path,text in link_texts.items():
        for target in re.findall(r'\[[^\]\n]*\]\(([^\s)]+)\)',text):
            if target.startswith(('https://','http://')):
                continue
            path_part,sep,fragment=target.partition('#')
            resolved=posixpath.normpath(posixpath.join(posixpath.dirname(from_path),path_part)) if path_part else from_path
            if (from_path,target) in checked_links:
                continue
            checked_links.add((from_path,target))
            valid_path=not resolved.startswith('../') and not resolved.startswith('/')
            exists=resolved in cache or resolved in fixed_names
            future=future_evidence_path(resolved)
            A.check(valid_path and (exists or future),'publication relative link target',f'{from_path} -> {target} -> {resolved}; exists={exists}; declared_append_only={future}')
            if future and not exists:
                future_links.add(resolved)
            if fragment and exists:
                target_bytes=cache.get(resolved)
                if target_bytes is None:
                    target_bytes=git_read(resolved)
                headings=re.findall(r'^#{1,6}\s+(.+)$',target_bytes.decode(),flags=re.M)
                slugs={re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings}
                A.check(fragment in slugs,'publication heading anchor resolves',f'{resolved}#{fragment}')
    A.check(future_links<={AUDIT_ROOT+'/publication_inputs.json',AUDIT_ROOT+'/publication_roles.json'},'all currently unresolved links are declared future evidence bindings',sorted(future_links))
    print('APPEND_ONLY_CONTRACT: future additions limited to two role publication packages, publication_roles.json, unchanged core manifest copy publication_inputs.json, and derived archive_manifest.json. These are declared later evidence, not missing mathematical/core inputs.',flush=True)
    final_own=(BASE/'even5_fresh_verifier/SHA256SUMS.txt').read_bytes()
    A.check(sha(final_own)==OWN_SEAL,'own mathematical seal unchanged at end',sha(final_own))
    A.check(sha(MANIFEST.read_bytes())==EXPECTED_MANIFEST,'bound core manifest unchanged at end',EXPECTED_MANIFEST)
    print('SCOPE_ACCEPT_IF_NO_FAILURES: bound 78-file core plus separately bound HANDOFF template; four status-only proof mappings; unchanged mathematics packages; retained provenance/history; current summaries agree with this verifier\'s sealed scope. No candidate or repository mutations.',flush=True)
    return A.finish()


if __name__=='__main__':
    sys.exit(run())
