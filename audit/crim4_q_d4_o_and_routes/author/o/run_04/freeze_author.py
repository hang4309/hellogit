#!/usr/bin/env python3
"""Freeze the mathematical author text and its existing evidence bytes."""
import hashlib
import json
import pathlib
import shutil

root=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_author')
name='CRIM4_Q_D4_O_TERMINAL_REPLY.md'
frozen=root/'frozen'
frozen.mkdir(exist_ok=False)
accepted=frozen/'accepted'
accepted.mkdir()
inputs=json.loads((root/'accepted/manifest.json').read_text())
used={
 'research/CRIM4_COMPOSITION_GAME.md',
 'research/crim4_family_automaton_check.py',
 'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
 'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
}
bindings=[]
for entry in inputs:
    if entry['path'] not in used:continue
    source=root/'accepted'/pathlib.Path(entry['path']).name
    actual=hashlib.sha256(source.read_bytes()).hexdigest()
    assert actual==entry['sha256'],(source,actual,entry['sha256'])
    shutil.copyfile(source,accepted/source.name)
    bindings.append(entry)
assert len(bindings)==5
shutil.copyfile(root/name,frozen/name)
digest=hashlib.sha256((frozen/name).read_bytes()).hexdigest()
evidence=[]
for run in ('run_01','run_02','run_03'):
    for path in sorted((root/run).iterdir()):
        if path.is_file():evidence.append({'path':str(path.relative_to(root)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
manifest={'object':str(frozen/name),'sha256':digest,'fixed_input':'629f24039300527772a9952a8ee9517f85623701','status':'author frozen; independent acceptance pending','mathematical_source_bindings':bindings,'evidence_bindings':evidence}
(frozen/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'object':manifest['object'],'sha256':digest,'source_count':len(bindings),'evidence_file_count':len(evidence),'status':manifest['status']},indent=2))
