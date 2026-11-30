from pathlib import Path
import hashlib,json,shutil
W=Path('/workspace/scratch/e844b1884790');R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research');A=R/'audit/crim4_q_d4_o_and_routes'
entries=[('o_two','q30_o_two_author','frozen_revision1','CRIM4_Q_D4_O_TWO_REDUCTION.md','7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe','**Fixed repository input:**'),('i_two','q30_iodd_two_author','frozen','CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md','0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9','**Fixed accepted input:**')]
records=[]
for tag,dn,sub,fn,sha,marker in entries:
 raw=(W/dn/sub/fn).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
 t=raw.decode();body=t[t.index(marker):]
 header='**Status:** frozen author object undergoing separate Reviewer and Verifier checks. The proposed value-two equality is not established. This research copy changes only its status header; all mathematical bytes below remain bound to the frozen object.'
 if tag=='i_two':header+=' Its local L means the M45 reply L^{M45}=(1,1,1,2,1,d,1); its I=(1^5,d,1) differs from J^O in the O reduction.'
 s=t.split('\n',1)[0]+'\n\n'+header+'\n\n'+body
 (R/'research'/fn).write_text(s);(A/'frozen'/fn).write_bytes(raw)
 shutil.copytree(W/dn,A/'author'/tag,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 records.append({'path':'research/'+fn,'frozen_sha256':sha,'body_marker':marker,'body_sha256':hashlib.sha256(body.encode()).hexdigest(),'published_status':'pending until both independent verdicts actually arrive'})
shutil.copy2(W/'q30_integration/extend_frontiers.py',A/'assembly/extend_frontiers.py')
shutil.copy2(W/'q30_integration/assemble_frontiers.py',A/'assembly/assemble_frontiers.py')
(A/'FRONTIER_ASSEMBLY_SCOPE.json').write_text(json.dumps({'new_bindings':records,'old_o_two_frozen_preserved_in_author_archive':'09704d9cbea968ded76eea1fdc2d21b22f5a554f3be3d354a977153479508574','revision1_changes':'qualify zero-merge child J^O; clarify d3 count and exploratory evidence scope; no mathematical rerun'},indent=2)+'\n')
print(json.dumps({'frontier_files':records,'author_archive_complete':True},indent=2))
