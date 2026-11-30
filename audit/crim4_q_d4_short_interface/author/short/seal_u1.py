from pathlib import Path
import hashlib,json
base=Path('/workspace/scratch/e844b1884790/d4_short_gap_author')
dep=Path('/workspace/scratch/ed9e1de5dec9/open-math-research/audit/crim4_q_d4_reduction/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md')
raw=dep.read_bytes()
hash_dep=hashlib.sha256(raw).hexdigest()
assert hash_dep=='c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b'
print('CONDITIONAL_ODD_GAP_DEPENDENCY_SHA256',hash_dep)
frozen=base/'frozen'
frozen.mkdir(exist_ok=True)
name='CRIM4_Q_D4_U1_OBSTRUCTION.md'
raw=(base/name).read_bytes()
(frozen/name).write_bytes(raw)
h=hashlib.sha256(raw).hexdigest()
print('FROZEN_U1_BODY_SHA256',h)
(frozen/'SHA256SUMS.txt').write_text(h+'  '+name+'\n')
print('PROOF_STATUS author draft, pending independent review')
