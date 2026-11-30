#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess
ROOT=pathlib.Path(__file__).resolve().parent
O=ROOT.parent
R=O/'r_logic'
def sha(data): return hashlib.sha256(data).hexdigest()
for base,sealname,sealhash,manifest in [
 (O,'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389','O_EVIDENCE_SHA256SUMS.txt'),
 (R,'R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2','R_EVIDENCE_SHA256SUMS.txt'),
]:
    assert sha((base/sealname).read_bytes())==sealhash,sealname
    for line in (base/manifest).read_text().splitlines():
        expected,path=line.split('  ',1)
        assert sha((base/path).read_bytes())==expected,(sealname,path)
target=pathlib.Path('/workspace/scratch/e844b1884790/q30_send_author/frozen/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md')
expected='b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5'
data=target.read_bytes()
assert sha(data)==expected,{'expected':expected,'actual':sha(data)}
repo=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
head=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
assert head=='629f24039300527772a9952a8ee9517f85623701',head
out=ROOT/'inputs'
out.mkdir(exist_ok=False)
(out/target.name).write_bytes(data)
(ROOT/'s_input_provenance.json').write_text(json.dumps([{'source':str(target),'sha256':sha(data),'local':str(out/target.name)}],indent=2)+'\n')
print(json.dumps({'prior_O_R_seals_verified_before_S_access':True,'head':head,'target_sha256':sha(data)},indent=2))
print('\n=== HASH-VERIFIED S MANUSCRIPT ===\n')
print(data.decode())
