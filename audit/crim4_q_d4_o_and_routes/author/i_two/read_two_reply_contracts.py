#!/usr/bin/env python3
from pathlib import Path
import subprocess,hashlib,json
base=Path(__file__).resolve().parent;repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research');fixed='629f24039300527772a9952a8ee9517f85623701'
for name,lo,hi in [('CRIM4_Q_SECOND_ZERO_LAST_REPLY.md',1,25),('CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md',1,115),('CRIM4_Q_SIX_LEFT_EVEN_BASE.md',1,94)]:
    cmd=['git','show',fixed+':research/'+name];r=subprocess.run(cmd,cwd=repo,capture_output=True)
    p=base/'sources'/name;p.write_bytes(r.stdout);p.with_name(name+'.stderr').write_bytes(r.stderr)
    p.with_name(name+'.status.json').write_text(json.dumps({'command':cmd,'exit_code':r.returncode})+'\n')
    assert r.returncode==0
    print('SOURCE',name,hashlib.sha256(r.stdout).hexdigest());print('\n'.join(r.stdout.decode().splitlines()[lo-1:hi]))
f=(base/'sources/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md').read_text()
print('\n'.join(f.splitlines()[305:327]))
