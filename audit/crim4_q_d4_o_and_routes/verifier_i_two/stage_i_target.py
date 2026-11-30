#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess
ROOT=pathlib.Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
prior=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_fresh_verify')
for path,expected in [
 (prior/'O_SEAL.json','d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389'),
 (prior/'r_logic/R_SEAL.json','b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2'),
 (prior/'s_logic/S_SEAL.json','4ce8e99aa4ef9442a7a82a31fe386b850857808af83472c736335f53c298f0a1'),
]: assert sha(path.read_bytes())==expected,path
target=pathlib.Path('/workspace/scratch/e844b1884790/q30_iodd_two_author/frozen/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md')
expected='0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9'
data=target.read_bytes()
assert sha(data)==expected,{'expected':expected,'actual':sha(data)}
out=ROOT/'inputs';out.mkdir(exist_ok=False)
(out/target.name).write_bytes(data)
(ROOT/'input_provenance.json').write_text(json.dumps([{'source':str(target),'local':str(out/target.name),'sha256':sha(data)}],indent=2)+'\n')
repo='/workspace/scratch/ed9e1de5dec9/open-math-research'
fixed='629f24039300527772a9952a8ee9517f85623701'
actual=subprocess.check_output(['git','-C',repo,'rev-parse',fixed+'^{commit}'],text=True).strip()
assert actual==fixed
print(json.dumps({'frozen_target_sha256':sha(data),'fixed_source_commit_exists':actual,'prior_seals_unchanged':True},indent=2))
print('\n=== HASH-VERIFIED I MANUSCRIPT ===\n')
print(data.decode())
