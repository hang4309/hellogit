#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,subprocess
base=Path(__file__).resolve().parent
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='629f24039300527772a9952a8ee9517f85623701'
expect={
    'CRIM4_Q_D4_U1_OBSTRUCTION.md':'144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
    'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
    'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
}
for name,h in expect.items():
    raw=(base/'sources'/'research'/name).read_bytes()
    actual=hashlib.sha256(raw).hexdigest()
    assert actual==h,(name,actual)
    print('SOURCE_BOUND',name,h)
for name in ['research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md','research/crim4_family_automaton_check.py','research/CRIM4_COMPOSITION_GAME.md']:
    command=['git','show',fixed+':'+name]
    p=subprocess.run(command,cwd=repo,capture_output=True)
    out=base/'sources'/name
    out.write_bytes(p.stdout)
    out.with_name(out.name+'.stderr').write_bytes(p.stderr)
    out.with_name(out.name+'.status.json').write_text(json.dumps({'command':command,'exit_code':p.returncode})+'\n')
    assert p.returncode==0,(command,p.stderr)
    print('SOURCE_BOUND',name,hashlib.sha256(p.stdout).hexdigest())
    if 'CGAP' in name:
        assert hashlib.sha256(p.stdout).hexdigest()=='b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1'
        print(p.stdout.decode())
q=(base/'sources'/'research'/'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md').read_text()
print('## 29.'+q.split('## 29.',1)[1])
orig=(base/'sources'/'research'/'CRIM4_Q_ORIGINAL_D4_REDUCTION.md').read_text()
print('## 9.'+orig.split('## 9.',1)[1].split('## 10.',1)[0])
