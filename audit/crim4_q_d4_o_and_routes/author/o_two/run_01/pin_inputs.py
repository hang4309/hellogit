#!/usr/bin/env python3
"""Read-only source capture, not mathematical source execution."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

root=Path('/workspace/scratch/e844b1884790/q30_o_two_author')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
revision='629f24039300527772a9952a8ee9517f85623701'
paths=[
 'research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py',
 'research/CRIM4_Q_FOUR_LEFT_BASE_D3.md','research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md',
 'research/CRIM4_Q_FIRST_LEFT_MERGE.md','research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
]
accepted=root/'accepted';accepted.mkdir(exist_ok=False)
bindings=[]
for path in paths:
    name=Path(path).name
    command=['git','show',revision+':'+path]
    result=subprocess.run(command,cwd=repo,capture_output=True)
    (accepted/(name+'.command.json')).write_text(json.dumps(command,indent=2)+'\n')
    (accepted/(name+'.status.json')).write_text(json.dumps({'returncode':result.returncode},indent=2)+'\n')
    (accepted/(name+'.stderr.txt')).write_bytes(result.stderr)
    (accepted/name).write_bytes(result.stdout)
    assert result.returncode==0,(path,result.returncode)
    working=(repo/path).read_bytes()
    assert result.stdout==working,path
    bindings.append({'path':path,'revision':revision,'sha256':hashlib.sha256(result.stdout).hexdigest(),'working_sha256':hashlib.sha256(working).hexdigest(),'working_equals_pinned':True})
terminal=Path('/workspace/scratch/e844b1884790/q30_o_author/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md')
digest=hashlib.sha256(terminal.read_bytes()).hexdigest()
assert digest=='50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
shutil.copyfile(terminal,accepted/terminal.name)
bindings.append({'path':str(terminal),'sha256':digest,'acceptance':'Parent task reports separate Reviewer and fresh Verifier ACCEPT; only T5=1 used'})
(accepted/'manifest.json').write_text(json.dumps(bindings,indent=2)+'\n')
print(json.dumps(bindings,indent=2))
