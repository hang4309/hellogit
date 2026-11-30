from pathlib import Path
import hashlib
import json
import subprocess

ROOT=Path('/workspace/scratch/e844b1884790/d4_obstruction_verifier')
SOURCE=Path('/workspace/scratch/e844b1884790/d4_integration')
HERE=ROOT/'integration'
(HERE/'inputs').mkdir(parents=True,exist_ok=True)
(HERE/'capture').mkdir(parents=True,exist_ok=True)
items={
 'Q_SECTION_29.md':'a27b8a42343ac27f2b648634bad0a639296b4011407b7491dfc57def08482530',
 'HANDOFF_PREFIX.md':'fd2b90ad2a2148346dfba1bd5dd16147a305963d4ebf632da800debd8af63c55',
 'PLAN_CURRENT.md':'a959be3dc1d8cabedfa3cb2026a8cedbabfdaaf7b0f73a4d4e69c1d70bbbaebd',
}
records=[]
for name,expected in items.items():
    command=['sha256sum',str(SOURCE/name)]
    p=subprocess.run(command,capture_output=True)
    (HERE/'capture'/f'{name}.stdout').write_bytes(p.stdout)
    (HERE/'capture'/f'{name}.stderr').write_bytes(p.stderr)
    data=(SOURCE/name).read_bytes()
    actual=hashlib.sha256(data).hexdigest()
    assert p.returncode==0 and actual==expected
    rec={'name':name,'command':command,'exit':p.returncode,'sha256':actual,'expected':expected,'read_scope':'hash-only' if name=='PLAN_CURRENT.md' else 'specified section only'}
    records.append(rec)
    print(json.dumps(rec))
    (HERE/'inputs'/name).write_bytes(data)
for name,start,end,outname in [
 ('Q_SECTION_29.md','### 29.4 ','### 29.5 ','Q_SECTION_29_4_EXCERPT.md'),
 ('HANDOFF_PREFIX.md','## 4. ','## 5. ','HANDOFF_SECTION_4_EXCERPT.md'),
]:
    body=(HERE/'inputs'/name).read_text()
    a=body.index(start)
    b=body.index(end,a+len(start))
    excerpt=body[a:b]
    (HERE/outname).write_text(excerpt)
    print(outname,hashlib.sha256(excerpt.encode()).hexdigest())
(HERE/'capture/manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print('Only byte binding and section extraction; no mathematical code or previously completed check was run.')
