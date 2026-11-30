#!/usr/bin/env python3
from pathlib import Path
import subprocess,hashlib,json
base=Path(__file__).resolve().parent
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='629f24039300527772a9952a8ee9517f85623701'
for name,lo,hi in [('CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md',1,149),('CRIM4_Q_D4_TERMINAL_SUPPORTS.md',1,96)]:
    command=['git','show',fixed+':research/'+name]
    p=subprocess.run(command,cwd=repo,capture_output=True)
    out=base/'sources/research'/name
    out.write_bytes(p.stdout)
    out.with_name(out.name+'.stderr').write_bytes(p.stderr)
    out.with_name(out.name+'.status.json').write_text(json.dumps({'command':command,'exit_code':p.returncode})+'\n')
    assert p.returncode==0
    print('SOURCE',name,hashlib.sha256(p.stdout).hexdigest())
    print('\n'.join(p.stdout.decode().splitlines()[lo-1:hi]))
old=(base/'sources/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md').read_text()
print('\n'.join(old.splitlines()[58:87]))
