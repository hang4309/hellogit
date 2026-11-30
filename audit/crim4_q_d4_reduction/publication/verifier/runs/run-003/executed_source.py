from pathlib import Path
import hashlib,json,re
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification');REPO=ROOT.parent/'open-math-research'
manifest=json.loads((ROOT/'publication_work/inspection.json').read_text())['manifest']
for rel in ['audit/CRIM4_Q_D4_REDUCTION_REVIEW.md','audit/crim4_q_d4_reduction/author_seal_readback.json','audit/crim4_q_d4_reduction/publication_body_binding.json']:
 print('\nFILE',rel,'\n'+(REPO/rel).read_text())
for rel in [x['path'] for x in manifest['files'] if Path(x['path']).name in ('AUTHOR_MANIFEST.json','EXPLORATION_MANIFEST.json','AUDIT_MANIFEST.json','MATH_BINDING.json')]:
 data=(REPO/rel).read_bytes();obj=json.loads(data);print('\nMETADATA',rel,'SHA256',hashlib.sha256(data).hexdigest())
 for k,v in obj.items():
  if isinstance(v,list):print(k,'LIST',len(v),'FIRST',v[:2],'LAST',v[-1:])
  elif isinstance(v,dict):print(k,'DICT',len(v),'FIRST',list(v.items())[:3])
  else:print(k,v)
for run in ['assembly_run_001','assembly_run_002']:
 p=ROOT.parent/'q_d4_publication'/run
 print('\nASSEMBLY',run)
 for n in ['status.json','command.json','stderr.txt']:
  q=p/n
  if q.exists():print(n,'\n'+q.read_text())
 code=(p/'executed_source.py').read_text();print('SOURCE_BEGIN\n'+'\n'.join(code.splitlines()[:45]))
 print('STDOUT_BYTES',(p/'stdout.txt').stat().st_size)
