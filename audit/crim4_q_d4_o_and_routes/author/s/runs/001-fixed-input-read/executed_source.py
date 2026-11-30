#!/usr/bin/env python3
"""Fixed-commit source reads only."""
from pathlib import Path
import hashlib
import json
import subprocess

repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
base=Path(__file__).resolve().parent
fixed='629f24039300527772a9952a8ee9517f85623701'
names=[
    'HANDOFF.md',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
    'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
    'research/CRIM4_Q_D4_U1_OBSTRUCTION.md',
    'research/CRIM4_Q_D4_U2_OBSTRUCTION.md',
    'research/CRIM4_Q_D4_CGAP_ONE.md',
]
for name in names:
    command=['git','show',fixed+':'+name]
    p=subprocess.run(command,cwd=repo,capture_output=True)
    out=base/'sources'/name
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_bytes(p.stdout)
    out.with_name(out.name+'.stderr').write_bytes(p.stderr)
    out.with_name(out.name+'.status.json').write_text(json.dumps({'command':command,'exit_code':p.returncode})+'\n')
    print('SOURCE',name,'SHA256',hashlib.sha256(p.stdout).hexdigest(),'EXIT',p.returncode)
    if p.returncode:
        print(p.stderr.decode())
        continue
    text=p.stdout.decode()
    if name=='HANDOFF.md':
        print(text)
    elif name.endswith('CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'):
        part=text.split('## 29.',1)
        print(('## 29.'+part[1]) if len(part)>1 else 'SECTION_29_NOT_FOUND')
    elif name.endswith('CRIM4_Q_ORIGINAL_D4_REDUCTION.md'):
        part=text.split('## 9.',1)
        print(('## 9.'+part[1].split('## 10.',1)[0]) if len(part)>1 else 'SECTION_9_NOT_FOUND')
    else:
        print(text)
