#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,subprocess
base=Path(__file__).resolve().parent;repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='629f24039300527772a9952a8ee9517f85623701'
for name,parts in [
    ('CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',[(1,34),(458,482)]),
    ('CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',[(1,45),(300,343)]),
    ('CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',[(260,296)]),
    ('CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md',[(29,72)]),
]:
    cmd=['git','show',fixed+':research/'+name];r=subprocess.run(cmd,cwd=repo,capture_output=True)
    p=base/'sources'/name;p.write_bytes(r.stdout);p.with_name(name+'.stderr').write_bytes(r.stderr)
    p.with_name(name+'.status.json').write_text(json.dumps({'command':cmd,'exit_code':r.returncode})+'\n')
    assert r.returncode==0
    print('SOURCE',name,hashlib.sha256(r.stdout).hexdigest())
    lines=r.stdout.decode().splitlines()
    for lo,hi in parts:print('\n'.join(lines[lo-1:hi]))
