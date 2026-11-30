from pathlib import Path
import hashlib,json,subprocess
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
WORK=ROOT/'publication_work';REPO=ROOT.parent/'open-math-research'
path=REPO/'audit/crim4_q_d4_reduction/publication_core_manifest.json'
data=path.read_bytes();digest=hashlib.sha256(data).hexdigest()
print('CORE_MANIFEST_SHA256',digest)
assert digest=='cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b'
manifest=json.loads(data)
print('TOP_LEVEL_KEYS',list(manifest))
for k,v in manifest.items():
 if isinstance(v,list) and len(v)>30: print('MANIFEST_FIELD',k,'LENGTH',len(v),'FIRST',v[:3],'LAST',v[-3:])
 elif isinstance(v,dict) and len(v)>30: print('MANIFEST_FIELD',k,'LENGTH',len(v),'FIRST',list(v.items())[:3],'LAST',list(v.items())[-3:])
 else:print('MANIFEST_FIELD',k,json.dumps(v,indent=2))
head=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()
print('CURRENT_HEAD',head)
print('TRACKED_CHANGES\n'+subprocess.check_output(['git','-C',str(REPO),'diff','--name-status','b7084d4cd0c3bdc12126109f3278a7b51a7d896c'],text=True))
print('WORKTREE_STATUS\n'+subprocess.check_output(['git','-C',str(REPO),'status','--short'],text=True))
untracked=subprocess.check_output(['git','-C',str(REPO),'ls-files','--others','--exclude-standard'],text=True).splitlines()
print('UNTRACKED_COUNT',len(untracked))
print('UNTRACKED_NON_AUDIT',[x for x in untracked if not x.startswith('audit/crim4_q_d4_reduction/')])
(WORK/'inspection.json').write_text(json.dumps({'manifest_sha256':digest,'manifest':manifest,'current_head':head,'untracked':untracked},indent=2)+'\n')
