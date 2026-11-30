"""Publication assembly only. Never imports/runs mathematical checkers."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess
BASE=Path('/workspace/scratch/ed9e1de5dec9')
ROOT=BASE/'open-math-research'
HERE=BASE/'q_d4_publication'
FIXED='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
AUD=ROOT/'audit/crim4_q_d4_reduction'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
assert git('rev-parse','HEAD').decode().strip()==FIXED
assert not git('status','--porcelain').strip(),'Unexpected pre-existing repository changes'
gate=json.loads((HERE/'accepted_reports.json').read_text())
assert gate['fixed_input']==FIXED and gate['reviewer_all_accepted'] and gate['fresh_verifier_all_accepted']
for item in gate['reports']:
    p=BASE/item['source'];assert sha(p.read_bytes())==item['sha256'],str(p)
def write(rel,data):
    p=ROOT/rel;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(data.encode() if isinstance(data,str) else data)
def copy_json_archive(folder,manifest,dest):
    src=BASE/folder;obj=json.loads((src/manifest).read_text())
    entries=obj.get('files',obj.get('artifacts'))
    for item in entries:
        rel=item['path'];p=(src/rel).resolve();assert p.is_relative_to(src)
        data=p.read_bytes();assert sha(data)==item['sha256'] and len(data)==item['bytes']
        assert '__pycache__' not in p.parts
        data.decode('utf-8')
        write(f'audit/crim4_q_d4_reduction/{dest}/{rel}',data)
    write(f'audit/crim4_q_d4_reduction/{dest}/{manifest}',(src/manifest).read_bytes())
def copy_checksum_archive(spec,dest):
    src=BASE/spec['directory'];mf=src/spec['manifest']
    assert sha(mf.read_bytes())==spec['manifest_sha256']
    copied=set()
    for line in mf.read_text().splitlines():
        if not line.strip():continue
        mt=re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)',line);assert mt,line
        h,rel=mt.groups();p=(src/rel).resolve();assert p.is_relative_to(src),rel
        data=p.read_bytes();assert sha(data)==h,rel
        assert '__pycache__' not in p.parts
        data.decode('utf-8')
        write(f'audit/crim4_q_d4_reduction/{dest}/{rel}',data);copied.add(rel)
    if spec['manifest'] not in copied:write(f'audit/crim4_q_d4_reduction/{dest}/{spec["manifest"]}',mf.read_bytes())
    if spec.get('manifest_hash_file'):
        hp=src/spec['manifest_hash_file']
        assert hp.read_text().split()[0]==spec['manifest_sha256']
        write(f'audit/crim4_q_d4_reduction/{dest}/{spec["manifest_hash_file"]}',hp.read_bytes())
    return len(copied)
for folder,manifest,dest in [
 ('q_d4_author','AUTHOR_MANIFEST.json','author/main'),
 ('q_d4_gap_author','AUTHOR_MANIFEST.json','author/even_gap'),
 ('q_d4_terminal_author','AUTHOR_MANIFEST.json','author/terminal'),
 ('q_d4_odd_gap_author','AUTHOR_MANIFEST.json','author/odd_gap'),
 ('q_m45_author','EXPLORATION_MANIFEST.json','author/m45_exploration'),
 ('q_continue_audit','AUDIT_MANIFEST.json','source_audit')]:copy_json_archive(folder,manifest,dest)
role_counts={role:copy_checksum_archive(gate[role],role) for role in ('reviewer','verifier')}
receipt=BASE/'q_d4_fresh_verification/runs/run-011'
for p in sorted(receipt.iterdir()):
    if p.is_file():write('audit/crim4_q_d4_reduction/verifier_seal_receipt/'+p.name,p.read_bytes())

anchor='28-original-d4-complete-reductions-and-two-short-gap-conditions-30-november-2026'
status=('**Status:** independently reviewed for the exact support and conditional scopes. '
        'See the [D4 review record](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and '
        f'[current Q Section 28](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#{anchor}). '
        'Original D4 remains open. The frozen mathematical body below is preserved. '
        'Earlier five- and three-condition Bgap statements are valid intermediate stages; '
        'the [odd-gap supplement](CRIM4_Q_D4_ODD_GAP_REPLIES.md) gives the current two-condition test.\n\n')
proofs=[
 ('q_d4_terminal_author','CRIM4_Q_D4_TERMINAL_SUPPORTS.md','77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df'),
 ('q_d4_gap_author','CRIM4_Q_D4_GAP_S_SUPPORT.md','d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c'),
 ('q_d4_author','CRIM4_Q_ORIGINAL_D4_REDUCTION.md','c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75'),
 ('q_d4_odd_gap_author','CRIM4_Q_D4_ODD_GAP_REPLIES.md','c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b')]
bindings=[]
marker=b'**Fixed accepted input:**'
for folder,name,h in proofs:
    data=(BASE/folder/'frozen'/name).read_bytes();assert sha(data)==h
    body=data[data.index(marker):]
    published=data.split(b'\n',1)[0]+b'\n\n'+status.encode()+body
    assert published[published.index(marker):]==body
    write('research/'+name,published);write('audit/crim4_q_d4_reduction/frozen/'+name,data)
    bindings.append({'path':'research/'+name,'frozen_path':'audit/crim4_q_d4_reduction/frozen/'+name,'frozen_sha256':h,'published_sha256':sha(published),'body_marker':marker.decode(),'body_bytes':len(body),'body_sha256':sha(body)})

old_hand=git('show',FIXED+':HANDOFF.md');tail_marker='## 以下完整保留原有总交接（历史快照）'.encode()
tail=old_hand[old_hand.index(tail_marker):]
assert len(tail)==17004 and sha(tail)=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
write('HANDOFF.md',(HERE/'handoff_prefix.md').read_bytes()+tail)
qpath='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
old_q=git('show',FIXED+':'+qpath);qbody=old_q[old_q.index(b'## 1. Single-spike'):old_q.index(b'## 28. Research hygiene')]
hyg=old_q[old_q.index(b'## 28. Research hygiene')+len(b'## 28. Research hygiene'):]
write(qpath,(HERE/'q_header.md').read_bytes()+qbody+(HERE/'q_section.md').read_bytes()+b'\n## 29. Research hygiene'+hyg)
ppath='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md';old_plan=git('show',FIXED+':'+ppath)
plan_prefix=old_plan[:old_plan.index(b'### Current Q checkpoint:')]
write(ppath,plan_prefix+(HERE/'plan_block.md').read_bytes())
lpath='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md';old_ledger=git('show',FIXED+':'+lpath)
ledger_body=old_ledger[old_ledger.index(b'**Status:**'):]
write(lpath,(HERE/'parent_header.md').read_bytes()+ledger_body)

judge=['| Independent role and scope | Sealed report | Report SHA-256 |','|---|---|---|']
for r in gate['reports']:
    judge.append(f'| {r["label"]} | [{r["report_name"]}](crim4_q_d4_reduction/{r["archive_report"]}) | `{r["sha256"]}` |')
audit=(HERE/'audit_text.md').read_text().replace('{{JUDGMENT_TABLE}}','\n'.join(judge)).replace('{{INDEPENDENT_EXECUTION_HISTORY}}',gate['independent_execution_history'])
assert '{{' not in audit
write('audit/CRIM4_Q_D4_REDUCTION_REVIEW.md',audit)
write('audit/crim4_q_d4_reduction/accepted_reports.json',(HERE/'accepted_reports.json').read_bytes())
write('audit/crim4_q_d4_reduction/author_seal_readback.json',(HERE/'AUTHOR_SEAL_READBACK.json').read_bytes())
for n in ['external_status.json','external_refresh.json']:write('audit/crim4_q_d4_reduction/'+n,(HERE/n).read_bytes())
preservation={'handoff_tail':{'marker':tail_marker.decode(),'bytes':len(tail),'sha256':sha(tail)},'q_sections_1_27_sha256':sha(qbody),'q_hygiene_body_sha256':sha(hyg),'plan_before_current_sha256':sha(plan_prefix),'parent_ledger_body_sha256':sha(ledger_body)}
write('audit/crim4_q_d4_reduction/publication_body_binding.json',json.dumps({'fixed_input':FIXED,'proofs':bindings,'preserved':preservation},indent=2)+'\n')

modified=git('diff','--name-only').decode().splitlines()
expected_old=['HANDOFF.md',qpath,ppath,lpath]
assert set(modified)==set(expected_old),modified
new=git('ls-files','--others','--exclude-standard').decode().splitlines()
for p in new:assert p.startswith('audit/crim4_q_d4_reduction/') or p=='audit/CRIM4_Q_D4_REDUCTION_REVIEW.md' or p in ['research/'+v[1] for v in proofs],p
files=[]
for rel in sorted(modified+new):
    b=(ROOT/rel).read_bytes();b.decode('utf-8');files.append({'path':rel,'bytes':len(b),'sha256':sha(b)})
core={'fixed_input':FIXED,'scope':'Q original D4 support and conditional reductions; no original-parent closure','modified_existing':sorted(modified),'new_paths':sorted(new),'files':files,'total_bytes':sum(x['bytes'] for x in files),'proof_body_bindings':bindings,'preservation':preservation,'sealed_role_file_counts':role_counts,'declared_post_core_supplement_paths':['audit/crim4_q_d4_reduction/publication/reviewer/','audit/crim4_q_d4_reduction/publication/verifier/','audit/crim4_q_d4_reduction/publication/root/','audit/crim4_q_d4_reduction/publication_acceptance.json'],'planned_current_forward_links':['audit/crim4_q_d4_reduction/publication_acceptance.json']}
cb=(json.dumps(core,indent=2)+'\n').encode();write('audit/crim4_q_d4_reduction/publication_core_manifest.json',cb)
(HERE/'CORE_MANIFEST_SHA256.txt').write_text(sha(cb)+'\n')
print(json.dumps({'core_files':len(files),'core_bytes':core['total_bytes'],'core_manifest_sha256':sha(cb),'modified':modified,'new':len(new),'role_file_counts':role_counts},indent=2))
