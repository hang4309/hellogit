#!/usr/bin/env python3
import hashlib
import json
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent
O=ROOT.parent
R=O/'r_logic'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (ROOT/'S_SEAL.json').exists()
prior={}
for base,name,expected,inventory in [
 (O,'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389','O_EVIDENCE_SHA256SUMS.txt'),
 (R,'R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2','R_EVIDENCE_SHA256SUMS.txt'),
]:
    assert sha(base/name)==expected,name
    for line in (base/inventory).read_text().splitlines():
        digest,path=line.split('  ',1)
        assert sha(base/path)==digest,(name,path)
    prior[name]=expected
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='006_seal_s': continue
    hashes=json.loads((run/'record_hashes.json').read_text())
    for name,expected in hashes.items(): assert sha(run/name)==expected,(run.name,name)
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==5 and set(statuses.values())=={0}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    rel=p.relative_to(ROOT)
    if rel.parts[:2]==('runs','006_seal_s') or str(rel) in {'S_SEAL.json','S_EVIDENCE_SHA256SUMS.txt'}: continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'S_EVIDENCE_SHA256SUMS.txt'
manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'S_VERIFIER_REPORT.md'
seal={'target_sha256':'b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5','accepted_head':'629f24039300527772a9952a8ee9517f85623701','verdict':'ACCEPT exact conditional reductions for all odd d>=3','P0':0,'P1':0,'P2':'S/P residual candidates remain unresolved; no parent closure or positive assignment','report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'prior_seals_unchanged':prior,'sealing_run_exclusion':'runs/006_seal_s has its own record and is excluded to avoid self-reference'}
(ROOT/'S_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files: assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2))
print('S_SEAL_SHA256',sha(ROOT/'S_SEAL.json'))
