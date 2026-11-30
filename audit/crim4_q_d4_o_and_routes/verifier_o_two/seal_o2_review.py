#!/usr/bin/env python3
import hashlib,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
OLD=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_fresh_verify')
IDIR=pathlib.Path('/workspace/scratch/e844b1884790/q30_iodd_two_fresh_verify')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (ROOT/'O2_SEAL.json').exists();prior={}
for base,seal,digest,inventory in [
 (OLD,'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389','O_EVIDENCE_SHA256SUMS.txt'),
 (OLD/'r_logic','R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2','R_EVIDENCE_SHA256SUMS.txt'),
 (OLD/'s_logic','S_SEAL.json','4ce8e99aa4ef9442a7a82a31fe386b850857808af83472c736335f53c298f0a1','S_EVIDENCE_SHA256SUMS.txt'),
 (IDIR,'I_SEAL.json','499baec95a0266fc85eab541ec8793fdf48f6da131c218d0b0be99b6fd9d2178','I_EVIDENCE_SHA256SUMS.txt'),
]:
    assert sha(base/seal)==digest,seal
    for line in (base/inventory).read_text().splitlines():
        expected,path=line.split('  ',1);assert sha(base/path)==expected,(seal,path)
    prior[seal]=digest
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='005_seal_o2':continue
    for name,expected in json.loads((run/'record_hashes.json').read_text()).items():assert sha(run/name)==expected,(run.name,name)
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==4 and set(statuses.values())=={0}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(ROOT)
    if rel.parts[:2]==('runs','005_seal_o2') or str(rel) in {'O2_SEAL.json','O2_EVIDENCE_SHA256SUMS.txt'}:continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'O2_EVIDENCE_SHA256SUMS.txt';manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'O2_VERIFIER_REPORT.md'
seal={'target_revision1_sha256':'7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe','accepted_source_commit':'629f24039300527772a9952a8ee9517f85623701','accepted_O_terminal_sha256':'50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206','verdict':'ACCEPT equations1-9 and their exact conditional scopes','P0':0,'P1':0,'P2':'nine unresolved noncentral inequalities; central condition unconditional only at d3; no O>=3-parameter equality or parent closure','report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'prior_seals_unchanged':prior,'sealing_run_exclusion':'runs/005_seal_o2 is separately logged to avoid self-reference'}
(ROOT/'O2_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files:assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2));print('O2_SEAL_SHA256',sha(ROOT/'O2_SEAL.json'))
