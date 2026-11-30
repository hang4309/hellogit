#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess
ROOT=pathlib.Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
iseal=pathlib.Path('/workspace/scratch/e844b1884790/q30_iodd_two_fresh_verify/I_SEAL.json')
assert sha(iseal.read_bytes())=='499baec95a0266fc85eab541ec8793fdf48f6da131c218d0b0be99b6fd9d2178'
target=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_two_author/frozen_revision1/CRIM4_Q_D4_O_TWO_REDUCTION.md')
expected='7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe'
data=target.read_bytes();assert sha(data)==expected,{'expected':expected,'actual':sha(data)}
o=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_fresh_verify/inputs/CRIM4_Q_D4_O_TERMINAL_REPLY.md')
odata=o.read_bytes();assert sha(odata)=='50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
oseal=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_fresh_verify/O_SEAL.json')
assert sha(oseal.read_bytes())=='d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389'
out=ROOT/'inputs';out.mkdir(exist_ok=False);records=[]
for src,content in [(target,data),(o,odata)]:
    local=out/src.name;local.write_bytes(content)
    records.append({'source':str(src),'local':str(local),'sha256':sha(content)})
(ROOT/'input_provenance.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'target_revision1_sha256':sha(data),'O_terminal_input_sha256':sha(odata),'I_sealed_before_O2_access':True,'old_rejected_draft_read':False},indent=2))
print('\n=== HASH-VERIFIED O2 REVISION1 ===\n');print(data.decode())
