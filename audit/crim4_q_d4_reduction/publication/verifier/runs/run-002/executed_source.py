from pathlib import Path
import hashlib,json,re,subprocess
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification');REPO=ROOT.parent/'open-math-research'
HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
mp=REPO/'audit/crim4_q_d4_reduction/publication_core_manifest.json'
data=mp.read_bytes();assert hashlib.sha256(data).hexdigest()=='cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b';m=json.loads(data)
for item in m['files']:
 p=REPO/item['path'];b=p.read_bytes();assert len(b)==item['bytes'] and hashlib.sha256(b).hexdigest()==item['sha256'],item['path']
print('ALL_CORE_FILES_VERIFIED',len(m['files']),'BYTES',sum(x['bytes'] for x in m['files']))
print('FOUR_EXISTING_FILE_DIFF\n'+subprocess.check_output(['git','-C',str(REPO),'diff','--unified=3',HEAD,'--',*m['modified_existing']],text=True))
for item in m['proof_body_bindings']:
 p=REPO/item['path'];text=p.read_text();print('\nCURRENT_FRONTMATTER',item['path'],'\n'+text[:text.index(item['body_marker'])])
print('SMALL_CURRENT_BINDINGS')
for path in ['audit/crim4_q_d4_reduction/accepted_reports.json','audit/crim4_q_d4_reduction/publication_bindings.json']:
 p=REPO/path
 if p.exists():print('FILE',path,'\n'+p.read_text())
manifests=[x['path'] for x in m['files'] if re.search(r'(manifest|sha256|seal|binding)',Path(x['path']).name,re.I)]
print('MANIFEST_PATHS\n'+'\n'.join(manifests))
print('ROOT_ASSEMBLY_LOG_FILES')
for run in ['assembly_run_001','assembly_run_002']:
 p=ROOT.parent/'q_d4_publication'/run
 print(run,sorted(x.name for x in p.iterdir()) if p.exists() else 'MISSING')
