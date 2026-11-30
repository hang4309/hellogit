#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess

ROOT=pathlib.Path(__file__).resolve().parent
O=ROOT.parent
REPO=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD='629f24039300527772a9952a8ee9517f85623701'
TARGET=pathlib.Path('/workspace/scratch/e844b1884790/q30_r_author/frozen/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md')
EXPECTED='31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48'
def sha(data): return hashlib.sha256(data).hexdigest()

# Ordering is substantive: verify the existing O seal before accessing R.
assert sha((O/'O_SEAL.json').read_bytes())=='d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389'
oseal=json.loads((O/'O_SEAL.json').read_text())
assert sha((O/oseal['report']['path']).read_bytes())==oseal['report']['sha256']
assert sha((O/oseal['evidence_inventory']['path']).read_bytes())==oseal['evidence_inventory']['sha256']
for line in (O/'O_EVIDENCE_SHA256SUMS.txt').read_text().splitlines():
    expected,path=line.split('  ',1)
    assert sha((O/path).read_bytes())==expected,path
target=TARGET.read_bytes()
assert sha(target)==EXPECTED,{'expected':EXPECTED,'actual':sha(target)}
head=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()
assert head==HEAD,head
out=ROOT/'inputs'
out.mkdir(exist_ok=False)
(out/TARGET.name).write_bytes(target)
records=[{'source':str(TARGET),'sha256':sha(target),'local':str(out/TARGET.name)}]
for path,expected in [
 ('research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2'),
 ('research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md','b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1'),
 ('research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',None),
]:
    data=subprocess.check_output(['git','-C',str(REPO),'show',HEAD+':'+path])
    digest=sha(data)
    if expected is not None: assert digest==expected,(path,expected,digest)
    local=out/pathlib.Path(path).name
    local.write_bytes(data)
    records.append({'source':HEAD+':'+path,'sha256':digest,'local':str(local)})
(ROOT/'r_input_provenance.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'O_seal_verified_before_R_access':True,'head':head,'inputs':records},indent=2))
print('\n=== HASH-VERIFIED R MANUSCRIPT ===\n')
print(target.decode())
