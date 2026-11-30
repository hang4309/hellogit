#!/usr/bin/env python3
import hashlib
import json
import pathlib

ROOT=pathlib.Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

assert not (ROOT/'O_SEAL.json').exists(), 'refusing to replace an existing seal'
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='008_seal_o': continue
    hashes=json.loads((run/'record_hashes.json').read_text())
    for name,expected in hashes.items():
        assert sha(run/name)==expected, (str(run/name),'run-record hash mismatch')
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==7 and set(statuses.values())=={0},statuses

exclusions={'O_SEAL.json','O_EVIDENCE_SHA256SUMS.txt'}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file(): continue
    rel=p.relative_to(ROOT)
    if rel.parts[0]=='r_logic' or rel.parts[:2]==('runs','008_seal_o'): continue
    if str(rel) in exclusions: continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'O_EVIDENCE_SHA256SUMS.txt'
manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'O_VERIFIER_REPORT.md'
seal={'target_sha256':'50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206','accepted_head':'629f24039300527772a9952a8ee9517f85623701','verdict':'ACCEPT within exact stated domain and residual boundary','P0':0,'P1':0,'P2':'explicit residual obligations and input-contract boundary','report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'sealing_run_exclusion':'runs/008_seal_o is recorded separately to avoid self-referential checksums'}
(ROOT/'O_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files: assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2))
print('O_SEAL_SHA256',sha(ROOT/'O_SEAL.json'))
