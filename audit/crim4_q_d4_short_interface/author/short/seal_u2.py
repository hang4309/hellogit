#!/usr/bin/env python3
"""Hash binding only; this is not independent mathematical review."""
from pathlib import Path
import hashlib

base = Path(__file__).parent
u1 = base/'frozen'/'CRIM4_Q_D4_U1_OBSTRUCTION.md'
assert hashlib.sha256(u1.read_bytes()).hexdigest() == 'a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02'
print('FROZEN_U1_DEPENDENCY_SHA256',hashlib.sha256(u1.read_bytes()).hexdigest())
gap = Path('/workspace/scratch/ed9e1de5dec9/open-math-research/audit/crim4_q_d4_reduction/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md')
assert hashlib.sha256(gap.read_bytes()).hexdigest() == 'c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b'
print('FROZEN_ODD_GAP_DEPENDENCY_SHA256',hashlib.sha256(gap.read_bytes()).hexdigest())
name = 'CRIM4_Q_D4_U2_OBSTRUCTION.md'
raw = (base/name).read_bytes()
(base/'frozen'/name).write_bytes(raw)
h = hashlib.sha256(raw).hexdigest()
print('FROZEN_U2_BODY_SHA256',h)
with (base/'frozen'/'SHA256SUMS.txt').open('a') as out:
    out.write(h+'  '+name+'\n')
print('STATUS author draft, pending independent review')
