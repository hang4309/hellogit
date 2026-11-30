"""Publication-only identity and summary binding. No mathematics is run."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

p=argparse.ArgumentParser()
p.add_argument('--repo',type=Path,required=True)
a=p.parse_args()
root=a.repo.resolve()
base='bbcba53eadbdbf393d2c3e1cd2e00e1507aeb28d'
fixed='e3bf7bd655826ed87601ad3cf81e2b456bc33f2b'
manifest_path='audit/crim4_q_m12/publication_core_manifest.json'
manifest_hash='3a06c6f57846041440f21a492625922d78f0e7e401600a0726258704688bc368'

def sha(x): return hashlib.sha256(x).hexdigest()
def emit(label,**facts): print(json.dumps({'check':label,**facts},ensure_ascii=False),flush=True)
def read(path): return (root/path).read_bytes()
def gitread(path,ref=base):
    return subprocess.check_output(['git','show',f'{ref}:{path}'],cwd=root)

mraw=read(manifest_path)
emit('before-read manifest hash',actual=sha(mraw),expected=manifest_hash)
assert sha(mraw)==manifest_hash
manifest=json.loads(mraw)
assert manifest['base_commit']==base and manifest['fixed_mathematical_input']==fixed
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()==base

names=set()
for item in manifest['files']:
    path=item['path']; q=PurePosixPath(path)
    assert not q.is_absolute() and '..' not in q.parts and str(q)==path
    assert path not in names
    names.add(path)
    file=root/path
    assert file.resolve().is_relative_to(root) and file.is_file() and not file.is_symlink()
    data=file.read_bytes()
    emit('core member',path=path,actual_bytes=len(data),expected_bytes=item['bytes'],
         actual_sha256=sha(data),expected_sha256=item['sha256'])
    assert len(data)==item['bytes'] and sha(data)==item['sha256']
assert len(names)==50

bound={
 'CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md':
  ('888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7',
   '**Status:** author candidate, requiring independent mathematical review.'),
 'CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md':
  ('6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3',
   '**Status:** author candidate, requiring independent review before use.'),
}
replacement=('**Status:** independently reviewed for the stated domains. See the\n'
 '[M12 review record](../audit/CRIM4_Q_M12_REVIEW.md) for the separate\n'
 'Reviewer and fresh-context Verifier evidence. Review requirements\n'
 'in the preserved author body below have been met for this scope.')
bindings=json.loads(read('audit/crim4_q_m12/proof_bindings.json'))
diff=[]
for item in bindings:
    fname=PurePosixPath(item['published_path']).name
    expected,old_status=bound[fname]
    frozen=read(item['frozen_path']); public=read(item['published_path'])
    assert sha(frozen)==item['frozen_sha256']==expected
    assert sha(public)==item['published_sha256']
    text=frozen.decode()
    assert text.count(old_status)==1
    assert public.decode()==text.replace(old_status,replacement,1)
    diff.extend(difflib.unified_diff(text.splitlines(keepends=True),
                 public.decode().splitlines(keepends=True),
                 fromfile='frozen/'+fname,tofile=item['published_path']))
    emit('accepted mathematical bytes preserved',name=fname,
         frozen_sha256=expected,published_sha256=sha(public),change='exact status replacement only')
assert ''.join(diff).encode()==read('audit/crim4_q_m12/proof_publication.diff')

role_seals={
 'reviewer':('MATHEMATICAL_REVIEW_SHA256SUMS.txt','33fa3e101fd8c2cdad4f1efba16c429fd2f062d022ca28e488e315c1e5fd455d'),
 'verifier':('SHA256SUMS.txt','40f08bcb55780fcc525fde756f111f41606ab52ea344d247982ca21500c6d8b6'),
}
for role,(seal_name,expected) in role_seals.items():
    prefix=f'audit/crim4_q_m12/{role}/'
    seal=read(prefix+seal_name)
    assert sha(seal)==expected
    count=0
    for line in seal.decode().splitlines():
        digest,name=line.split('  ',1)
        assert sha(read(prefix+name))==digest
        count+=1
    emit('sealed mathematical evidence retained',role=role,manifest_hash=expected,members=count)

reports=json.loads(read('audit/crim4_q_m12/accepted_reports.json'))
assert reports['fixed_mathematical_input']==fixed
assert reports['reviewer_accepts'] is True and reports['fresh_verifier_accepts'] is True
for report in reports['reports']:
    assert sha(read(report['archived_path']))==report['sha256']

history='## 以下完整保留原有总交接（历史快照）'.encode()
handoff=read('HANDOFF.md')
tail=history+handoff.split(history,1)[1]
old_tail=history+gitread('HANDOFF.md').split(history,1)[1]
assert tail==old_tail and len(tail)==17004
assert sha(tail)=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
correction=read('audit/crim4_q_m12/handoff_correction_frozen.md')
assert sha(correction)=='5fab72ec215f3029ba53ce2bfd60f6cd94807f04fb2c61e7b89b75ed1d48fa2a'
assert correction==gitread('HANDOFF.md')
emit('historical handoff',tail_bytes=len(tail),tail_sha256=sha(tail),base_correction_exact=True)

q_path='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
oldq=gitread(q_path); newq=read(q_path)
old_body=oldq.split(b'## 1. ',1)[1].split(b'## 24. Research hygiene',1)[0]
new_body=newq.split(b'## 1. ',1)[1].split(b'## 24. Odd terminal support',1)[0]
assert old_body==new_body
assert oldq.split(b'## 24. Research hygiene',1)[1]==newq.split(b'## 25. Research hygiene',1)[1]
emit('old Q sections retained',bytes=len(old_body),sha256=sha(old_body),hygiene_only_renumbered=True)

plan_path='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
assert gitread(plan_path).split(b'### Current Q checkpoint:',1)[0]==read(plan_path).split(b'### Current Q checkpoint:',1)[0]
for path in ['research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
             'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md']:
    old=gitread(path); new=read(path)
    assert old.splitlines()[0]==new.splitlines()[0]
    assert old.split(b'**Status:**',1)[1]==new.split(b'**Status:**',1)[1]
    assert b'**Current update:**' in new.split(b'**Status:**',1)[0]
    emit('old ledger body retained',path=path,sha256=sha(old.split(b'**Status:**',1)[1]))

summary_paths=['HANDOFF.md',plan_path,q_path,
 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md']
actual_diff=subprocess.check_output(['git','diff',base,'--']+summary_paths,cwd=root)
assert actual_diff==read('audit/crim4_q_m12/summary_publication.diff')
emit('summary diff exact',bytes=len(actual_diff),sha256=sha(actual_diff))

# Check statements and navigation in the current summaries only; old snapshots
# deliberately retain their historical counts and unsuccessful candidates.
sections={
 'HANDOFF':handoff.split(history,1)[0].decode(),
 'Q24':newq.decode().split('## 24. Odd terminal support',1)[1].split('## 25. Research hygiene',1)[0],
 'plan':read(plan_path).decode().split('### Current Q checkpoint:',1)[1],
 'audit':read('audit/CRIM4_Q_M12_REVIEW.md').decode(),
}
for name,s in sections.items():
    compact=' '.join(s.split())
    assert 'd>=3' in compact and ('d>=5' in compact or 'd\\ge5' in compact)
    assert 'd=3' in compact
    assert ('D3,D4,D5,D6,D8,M23,M34,M45' in compact
            or 'D3、D4、D5、D6、D8、M23、M34、M45' in compact)
    assert 'Draft' in compact
    emit('current summary scope',surface=name,odd3_M12=True,odd5_D7=True,
         d3_D7_exception=True,selected_parent_open=True)

inherited_link='research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md'
assert ('('+inherited_link+')').encode() in old_tail
assert not (root/inherited_link).is_file()
assert not subprocess.check_output(['git','ls-tree','--name-only',base,'--',inherited_link],cwd=root)
emit('inherited historical navigation observation',path=inherited_link,
     existed_in_base_handoff=True,absent_from_base_branch=True,
     disposition='Nonblocking inherited P2; preserve frozen historical tail, no new M12 dependency.')

link_surfaces={
 'HANDOFF.md':sections['HANDOFF'],
 'audit/CRIM4_Q_M12_REVIEW.md':sections['audit'],
 q_path:newq.decode().split('## 1. ',1)[0]+sections['Q24'],
 plan_path:sections['plan'],
}
for item in bindings:
    link_surfaces[item['published_path']]=read(item['published_path']).decode()
for path in summary_paths[3:]:
    link_surfaces[path]=read(path).decode().split('**Status:**',1)[0]
checked_links=0
for path,data in link_surfaces.items():
    for target in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',data):
        if '://' in target or target.startswith('#'):
            continue
        target=target.split('#',1)[0]
        if not target:
            continue
        assert (root/path).parent.joinpath(target).resolve().is_file(),(path,target)
        checked_links+=1
emit('relative source links',resolved=checked_links)

external=json.loads(read('audit/crim4_q_m12/external_status.json'))
assert external['fixed_mathematical_input']==fixed
assert external['branch']=='crim4-staircase-sg-20261129'
assert external['pr']['draft'] is True and external['pr']['merged'] is False
assert external['main']=='f82d7321cad795548e12c22adcfe503092250e91'
assert external['latest_branch_workflow']['head']=='6316eec00f5549f25352acb47615f04d34289a6a'
assert external['mail_scope']['work_mailbox_accessed'] is False
assert external['mail_scope']['outgoing_messages_sent'] is False
assert '@' not in read('audit/crim4_q_m12/external_status.json').decode()
emit('external snapshot scope',initial_head=fixed,
     workflow='historical, not current proof certification',mail='personal repository notifications only',
     independent_live_refresh=False)

assert sha(read(manifest_path))==manifest_hash
emit('publication-only scope',mathematical_programs_executed=0,
     SG_evaluations=0,CI_runs=0,accepted_core_files=len(names),manifest_sha256=manifest_hash)
