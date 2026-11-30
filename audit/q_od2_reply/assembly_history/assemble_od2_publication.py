"""Assemble only hash-bound, independently accepted O-D2 artifacts."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

B=Path('/workspace/scratch/41e6a1a96562')
R=B/'open-math-research'
PIN='ad41ccec394051a4014da064dd8f3180041d728f'
A='audit/q_od2_reply'
cfg=json.loads((B/'od2_release_config.json').read_text())


def digest(data):
    return sha256(data).hexdigest()


def checked(path,want):
    data=path.read_bytes()
    assert digest(data)==want,str(path)
    return data


def git(*args):
    return subprocess.check_output(['git','-C',str(R),*args],text=True).strip()


assert cfg['fixed_input']==PIN==git('rev-parse','HEAD')
assert git('rev-parse','HEAD^{tree}')=='8afa81cd789f07a100f3eb48ed823cbf20cf67b8'
assert git('branch','--show-current')=='crim4-staircase-sg-20261129'
assert not git('status','--porcelain')
nav=json.loads(checked(B/'od2_navigation_preview_manifest.json',cfg['navigation_manifest_sha256']))
proofs=json.loads((B/'od2_frozen_input_hashes.json').read_text())
gate=json.loads(checked(B/'od2_acceptance_gate.json',cfg['acceptance_gate_sha256']))
assert gate['proof_sha256']==proofs
assert gate['reviewer']['accepted_all_six'] and gate['fresh_verifier']['accepted_all_six']
assert gate['noncentral_O_residuals']==['M89']
paths=set()
bindings=[]


def put(source,rel,role,want=None,source_package=None,source_relative=None):
    data=source.read_bytes()
    if want:assert digest(data)==want,str(source)
    dest=R/rel
    if rel in paths:
        assert dest.read_bytes()==data,rel
    else:
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(data);paths.add(rel)
    bindings.append({'role':role,'source_package':source_package or source.parent.name,
        'source_relative':source_relative or source.name,'published_path':rel,
        'sha256':digest(data),'bytes':len(data)})


for item in cfg['navigation_files']:
    put(B/'od2_publication_preview'/item['path'],item['path'],'navigation',
        item['sha256'],'od2_publication_preview',item['path'])
for name,want in proofs.items():
    put(B/'od2_frozen_math'/name,'research/'+name,'accepted_mathematics',want,'od2_frozen_math',name)

for pkg in cfg['packages']:
    root=B/pkg['source_folder']
    raw=checked(root/pkg['manifest_name'],pkg['manifest_sha256'])
    if pkg['manifest_kind']=='sha256':
        entries=[line.split(maxsplit=1) for line in raw.decode().splitlines() if line.strip()]
        entries=[(name.lstrip('*'),want) for want,name in entries]
    elif pkg['manifest_kind']=='json':
        entries=[(name,value['sha256']) for name,value in json.loads(raw)['files'].items()]
    else:
        raise AssertionError('Unknown manifest kind')
    assert len(entries)==pkg['covered_files'],pkg['source_folder']
    for name,want in entries:
        assert '..' not in Path(name).parts and not Path(name).is_absolute()
        rel=('research/'+name if pkg['is_author'] and name in proofs
             else A+'/'+pkg['destination']+'/'+name)
        put(root/name,rel,pkg['destination'],want,pkg['source_folder'],name)
    output_mf=('original_delivery_'+pkg['manifest_name'] if pkg['is_author'] else pkg['manifest_name'])
    put(root/pkg['manifest_name'],A+'/'+pkg['destination']+'/'+output_mf,
        pkg['destination']+'_manifest',pkg['manifest_sha256'],pkg['source_folder'],pkg['manifest_name'])

for source,rel,role,key in [
    ('od2_audit_record.md','audit/CRIM4_Q_O_D8_REVIEW.md','root_audit','audit_sha256'),
    ('od2_evidence_readme.md',A+'/README.md','root_evidence_guide','readme_sha256'),
    ('od2_acceptance_gate.json',A+'/acceptance_gate.json','independent_acceptance','acceptance_gate_sha256'),
    ('od2_remote_incremental.json',A+'/remote_incremental.json','remote_incremental','remote_incremental_sha256'),
    ('od2_navigation_preview_manifest.json',A+'/navigation_preview_manifest.json','navigation_input_binding','navigation_manifest_sha256'),
    ('od2_navigation_preview_review.md',A+'/navigation_preview_review.md','independent_navigation_preview','navigation_review_sha256')]:
    put(B/source,rel,role,cfg[key])

marker='## 以下完整保留原有总交接（历史快照）'.encode()
handoff=(R/'HANDOFF.md').read_bytes();tail=handoff[handoff.index(marker):]
assert len(tail)==17004 and digest(tail)=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
for record in bindings:
    assert digest((R/record['published_path']).read_bytes())==record['sha256']

(B/'od2_assembly_bindings.json').write_text(json.dumps(bindings,ensure_ascii=False,indent=2)+'\n')
(B/'od2_publication_paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'assembled_files':len(paths),'bindings':len(bindings),'sealed_packages':len(cfg['packages']),
    'proof_count':len(proofs),'history_bytes':len(tail),'repo_head':git('rev-parse','HEAD')},indent=2))
