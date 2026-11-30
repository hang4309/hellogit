#!/usr/bin/env python3
from pathlib import Path
import subprocess,hashlib,json
base=Path(__file__).resolve().parent
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='629f24039300527772a9952a8ee9517f85623701'
for name in ['CRIM4_Q_FIRST_ZERO_LAST_REPLY.md','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','CRIM4_Q_SECOND_ZERO_LAST_REPLY.md']:
    command=['git','show',fixed+':research/'+name]
    p=subprocess.run(command,cwd=repo,capture_output=True)
    out=base/'sources/research'/name
    out.write_bytes(p.stdout)
    out.with_name(out.name+'.stderr').write_bytes(p.stderr)
    out.with_name(out.name+'.status.json').write_text(json.dumps({'command':command,'exit_code':p.returncode})+'\n')
    assert p.returncode==0
    print('SOURCE',name,hashlib.sha256(p.stdout).hexdigest())
    text=p.stdout.decode()
    if 'POSITIVE' in name:
        start=text.find('## 3.')
        end=text.find('## 4.',start)
        print(text[start:end])
    else:
        print(text)
