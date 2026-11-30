#!/usr/bin/env python3
import hashlib
import json
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent
PRIOR=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_fresh_verify')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (ROOT/'I_SEAL.json').exists()
prior_seals={}
for base,seal,expected,inventory in [
 (PRIOR,'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389','O_EVIDENCE_SHA256SUMS.txt'),
 (PRIOR/'r_logic','R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2','R_EVIDENCE_SHA256SUMS.txt'),
 (PRIOR/'s_logic','S_SEAL.json','4ce8e99aa4ef9442a7a82a31fe386b850857808af83472c736335f53c298f0a1','S_EVIDENCE_SHA256SUMS.txt'),
]:
    assert sha(base/seal)==expected,seal
    for line in (base/inventory).read_text().splitlines():
        digest,path=line.split('  ',1);assert sha(base/path)==digest,(seal,path)
    prior_seals[seal]=expected
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='005_seal_i':continue
    for name,expected in json.loads((run/'record_hashes.json').read_text()).items():assert sha(run/name)==expected,(run.name,name)
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==4 and set(statuses.values())=={0}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(ROOT)
    if rel.parts[:2]==('runs','005_seal_i') or str(rel) in {'I_SEAL.json','I_EVIDENCE_SHA256SUMS.txt'}:continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'I_EVIDENCE_SHA256SUMS.txt';manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'I_VERIFIER_REPORT.md'
seal={'target_sha256':'0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9','accepted_source_commit':'629f24039300527772a9952a8ee9517f85623701','verdict':'ACCEPT unconditional I>=2 and exact scoped no-two equivalences','P0':0,'P1':0,'P2':'U/V/W residuals and d3 Kstar unresolved; L/R consequences remain conditional','report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'prior_seals_unchanged':prior_seals,'sealing_run_exclusion':'runs/005_seal_i is separately logged to avoid self-reference'}
(ROOT/'I_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files:assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2));print('I_SEAL_SHA256',sha(ROOT/'I_SEAL.json'))
