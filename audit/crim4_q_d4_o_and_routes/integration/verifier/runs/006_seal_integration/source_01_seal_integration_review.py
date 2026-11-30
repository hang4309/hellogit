#!/usr/bin/env python3
"""Administrative content seal; no mathematical execution."""
import hashlib,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
BASE=pathlib.Path('/workspace/scratch/e844b1884790')
OLD=BASE/'q30_o_fresh_verify'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (ROOT/'INTEGRATION_SEAL.json').exists();prior={}
for base,seal,digest,inventory in [
 (OLD,'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389','O_EVIDENCE_SHA256SUMS.txt'),
 (OLD/'r_logic','R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2','R_EVIDENCE_SHA256SUMS.txt'),
 (OLD/'s_logic','S_SEAL.json','4ce8e99aa4ef9442a7a82a31fe386b850857808af83472c736335f53c298f0a1','S_EVIDENCE_SHA256SUMS.txt'),
 (BASE/'q30_iodd_two_fresh_verify','I_SEAL.json','499baec95a0266fc85eab541ec8793fdf48f6da131c218d0b0be99b6fd9d2178','I_EVIDENCE_SHA256SUMS.txt'),
 (BASE/'q30_o_two_fresh_verify','O2_SEAL.json','bd17a80b38792cb73f16c5e9cb357d2e113059afa1ec054879f491d589874a48','O2_EVIDENCE_SHA256SUMS.txt'),
]:
    assert sha(base/seal)==digest,seal
    for line in (base/inventory).read_text().splitlines():
        expected,path=line.split('  ',1);assert sha(base/path)==expected,(seal,path)
    prior[seal]=digest
inputs=json.loads((ROOT/'final_input_binding.json').read_text())
for entry in inputs:
    assert sha(pathlib.Path(entry['source']))==entry['sha256'],('source changed',entry['source'])
    assert sha(pathlib.Path(entry['local']))==entry['sha256'],entry['local']
statuses={}
for run in sorted((ROOT/'runs').iterdir()):
    if run.name=='006_seal_integration':continue
    for name,expected in json.loads((run/'record_hashes.json').read_text()).items():assert sha(run/name)==expected,(run.name,name)
    statuses[run.name]=json.loads((run/'exit.json').read_text())['returncode']
assert len(statuses)==5 and set(statuses.values())=={0}
files=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(ROOT)
    if rel.parts[:2]==('runs','006_seal_integration') or str(rel) in {'INTEGRATION_SEAL.json','INTEGRATION_EVIDENCE_SHA256SUMS.txt'}:continue
    files.append((str(rel),sha(p)))
manifest=ROOT/'INTEGRATION_EVIDENCE_SHA256SUMS.txt';manifest.write_text(''.join(digest+'  '+name+'\n' for name,digest in files))
report=ROOT/'INTEGRATION_VERIFIER_REPORT.md'
seal={'verdict':'ACCEPT final three navigation texts within logical and supplied-snapshot verification scope','P0':0,'P1':0,'P2':'initial domain wording corrected; no remaining correction requested','final_targets':{pathlib.Path(e['source']).name:e['sha256'] for e in inputs if e['source'].endswith('.md')},'external_snapshot_inputs':{pathlib.Path(e['source']).name:e['sha256'] for e in inputs if e['source'].endswith('.json')},'report':{'path':report.name,'sha256':sha(report)},'evidence_inventory':{'path':manifest.name,'sha256':sha(manifest),'files':len(files)},'execution_exit_codes':statuses,'new_mathematical_execution':False,'external_live_queries_reperformed':False,'prior_seals_unchanged':prior,'sealing_run_exclusion':'runs/006_seal_integration is separately logged to avoid self-reference'}
(ROOT/'INTEGRATION_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n')
for name,digest in files:assert sha(ROOT/name)==digest
print(json.dumps(seal,ensure_ascii=False,indent=2));print('INTEGRATION_SEAL_SHA256',sha(ROOT/'INTEGRATION_SEAL.json'))
