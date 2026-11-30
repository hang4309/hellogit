#!/usr/bin/env python3
import hashlib
import json
import pathlib

ROOT=pathlib.Path(__file__).resolve().parent
O=ROOT.parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (ROOT/'R_SEAL.json').exists()
assert sha(O/'O_SEAL.json')=='d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389'
for line in (O/'O_EVIDENCE_SHA256SUMS.txt').read_text().splitlines():
    expected,path=line.split('  ',1)
    assert sha(O/path)==expected,('O seal changed',path)
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='005_seal_r': continue
    hashes=json.loads((run/'record_hashes.json').read_text())
    for name,expected in hashes.items(): assert sha(run/name)==expected,(run.name,name)
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==4 and set(statuses.values())=={0}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    rel=p.relative_to(ROOT)
    if rel.parts[:2]==('runs','005_seal_r') or str(rel) in {'R_SEAL.json','R_EVIDENCE_SHA256SUMS.txt'}: continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'R_EVIDENCE_SHA256SUMS.txt'
manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'R_VERIFIER_REPORT.md'
seal={'target_sha256':'31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48','accepted_head':'629f24039300527772a9952a8ee9517f85623701','verdict':'ACCEPT within exact domain and conditional scope','P0':0,'P1':0,'P2':'d=3 retained C candidate; witnesses and four no-two obligations unresolved','report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'prior_O_seal_unchanged':sha(O/'O_SEAL.json'),'sealing_run_exclusion':'runs/005_seal_r is independently logged to avoid self-reference'}
(ROOT/'R_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files: assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2))
print('R_SEAL_SHA256',sha(ROOT/'R_SEAL.json'))
