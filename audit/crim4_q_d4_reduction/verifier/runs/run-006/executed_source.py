from pathlib import Path
import hashlib
path=Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md')
data=path.read_bytes();actual=hashlib.sha256(data).hexdigest()
print('MAIN_INPUT_SHA256',actual)
assert actual=='c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75'
print(data.decode())
