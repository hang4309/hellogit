#!/usr/bin/env python3
"""Read pinned source bytes and compare working bytes; no old code execution."""
import hashlib
import json
import pathlib
import subprocess

root=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_author')
repo=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
revision='629f24039300527772a9952a8ee9517f85623701'
paths=[
 'HANDOFF.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',
 'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
 'research/CRIM4_Q_D4_TERMINAL_SUPPORTS.md','research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
 'research/CRIM4_Q_D4_U1_OBSTRUCTION.md','research/CRIM4_Q_D4_U2_OBSTRUCTION.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
 'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md','research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
 'research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md','research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',
 'research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py',
]
accepted=root/'accepted'
accepted.mkdir(exist_ok=False)
records=[]
for path in paths:
    name=pathlib.Path(path).name
    command=['git','show',revision+':'+path]
    result=subprocess.run(command,cwd=repo,capture_output=True)
    (accepted/(name+'.command.json')).write_text(json.dumps(command,indent=2)+'\n')
    (accepted/(name+'.stderr.txt')).write_bytes(result.stderr)
    (accepted/(name+'.status.json')).write_text(json.dumps({'returncode':result.returncode},indent=2)+'\n')
    (accepted/name).write_bytes(result.stdout)
    assert result.returncode==0,(path,result.returncode)
    working=(repo/path).read_bytes()
    expected=hashlib.sha256(result.stdout).hexdigest()
    actual=hashlib.sha256(working).hexdigest()
    assert result.stdout==working,(path,expected,actual)
    records.append({'path':path,'revision':revision,'sha256':expected,'working_sha256':actual,'working_equals_pinned':True})
known={
 'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
 'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
}
for record in records:
    if record['path'] in known: assert record['sha256']==known[record['path']]
(accepted/'manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
