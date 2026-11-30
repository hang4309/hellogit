#!/usr/bin/env python3
"""Read accepted source bytes, without executing source programs."""
import hashlib,json,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
fixed='629f24039300527772a9952a8ee9517f85623701'
names=[
    'CRIM4_COMPOSITION_GAME.md',
    'crim4_family_automaton_check.py',
    'CRIM4_Q_D4_U2_OBSTRUCTION.md',
    'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md',
    'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md',
    'CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
]
for name in names:
    command=['git','show',fixed+':research/'+name]
    r=subprocess.run(command,cwd=repo,capture_output=True)
    path=base/'sources'/name; path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(r.stdout); path.with_name(name+'.stderr').write_bytes(r.stderr)
    path.with_name(name+'.status.json').write_text(json.dumps({'command':command,'exit_code':r.returncode})+'\n')
    assert r.returncode==0,(command,r.stderr)
    print('SOURCE',name,hashlib.sha256(r.stdout).hexdigest())
    if name in ['CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md','CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md']:
        print('\n'.join(r.stdout.decode().splitlines()[:92]))
