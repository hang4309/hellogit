#!/usr/bin/env python3
import hashlib
import json
import pathlib
import shutil
root=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_two_author/right_coauthor')
frozen=root/'frozen';frozen.mkdir(exist_ok=False)
name='RIGHT_CANDIDATE_DIAGNOSTIC.md'
shutil.copyfile(root/name,frozen/name)
digest=hashlib.sha256((frozen/name).read_bytes()).hexdigest()
evidence=[]
for path in sorted((root/'run_01').iterdir()):
    if path.is_file():evidence.append({'path':str(path.relative_to(root)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
manifest={'object':str(frozen/name),'sha256':digest,'status':'bounded coauthor diagnostic; independent acceptance pending','source_bindings':json.loads((root/'accepted/manifest.json').read_text()),'evidence_bindings':evidence}
(frozen/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'object':str(frozen/name),'sha256':digest},indent=2))
