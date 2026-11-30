#!/usr/bin/env python3
"""Freeze the authored object and read-only source bindings; no mathematics."""
import hashlib
import json
import pathlib
import shutil
import subprocess

root=pathlib.Path('/workspace/scratch/e844b1884790/d4_cgap_author')
repo=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
old='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
published='e4f01b60ba7d5db1d141c203be992667b8ca277f'
sources={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':'39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
 'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md':'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd',
 'CRIM4_Q_SIX_LEFT_D4_ODD_B.md':'98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f',
 'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
}
frozen=root/'frozen'
frozen.mkdir(exist_ok=False)
accepted=frozen/'accepted'
accepted.mkdir()
bindings=[]
for name,expected in sources.items():
    revision=published if name=='CRIM4_Q_ORIGINAL_D4_REDUCTION.md' else old
    command=['git','show',f'{revision}:research/{name}']
    result=subprocess.run(command,cwd=repo,capture_output=True)
    (accepted/(name+'.command.json')).write_text(json.dumps(command,indent=2)+'\n')
    (accepted/(name+'.status.json')).write_text(json.dumps({'returncode':result.returncode},indent=2)+'\n')
    (accepted/(name+'.stderr.txt')).write_bytes(result.stderr)
    (accepted/name).write_bytes(result.stdout)
    assert result.returncode==0,(name,result.returncode)
    actual=hashlib.sha256(result.stdout).hexdigest()
    assert actual==expected,(name,actual,expected)
    bindings.append({'path':'research/'+name,'revision':revision,'sha256':actual})

companion=pathlib.Path('/workspace/scratch/e844b1884790/d4_short_gap_author/frozen/CRIM4_Q_D4_U1_OBSTRUCTION.md')
companion_hash=hashlib.sha256(companion.read_bytes()).hexdigest()
assert companion_hash=='a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02'
shutil.copyfile(companion,accepted/companion.name)
bindings.append({'path':str(companion),'sha256':companion_hash,'status':'separately frozen, independent acceptance pending'})

name='CRIM4_Q_D4_CGAP_OBSTRUCTION.md'
shutil.copyfile(root/name,frozen/name)
digest=hashlib.sha256((frozen/name).read_bytes()).hexdigest()
manifest={'object':str(frozen/name),'sha256':digest,'source_bindings':bindings,'mathematical_runs':['run_01','run_02'],'status':'author frozen; not independently certified'}
(frozen/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'object':manifest['object'],'sha256':digest,'source_bindings':len(bindings),'status':manifest['status']},indent=2))
