from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path('/workspace/scratch/e844b1884790/d4_obstruction_verifier')
HERE = ROOT / 'cgap'
REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
jobs = [
  ('CRIM4_Q_D4_CGAP_OBSTRUCTION.md', ['cat','/workspace/scratch/e844b1884790/d4_cgap_author/frozen/CRIM4_Q_D4_CGAP_OBSTRUCTION.md'], 'f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2'),
  ('CRIM4_Q_ORIGINAL_D4_REDUCTION_FROZEN.md', ['cat',str(REPO / 'audit/crim4_q_d4_reduction/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md')], 'c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75'),
  ('CRIM4_Q_SECOND_ZERO_LAST_REPLY.md', ['git','show','b7084d4cd0c3bdc12126109f3278a7b51a7d896c:research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md'], 'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd'),
  ('CRIM4_Q_ORIGINAL_D4_REDUCTION_PUBLISHED.md', ['git','show','e4f01b60ba7d5db1d141c203be992667b8ca277f:research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md'], 'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2'),
]
(HERE / 'inputs').mkdir(parents=True,exist_ok=True)
(HERE / 'capture').mkdir(parents=True,exist_ok=True)
records=[]
for name, command, expected in jobs:
    p=subprocess.run(command,cwd=REPO,capture_output=True)
    (HERE/'capture'/f'{name}.stdout').write_bytes(p.stdout)
    (HERE/'capture'/f'{name}.stderr').write_bytes(p.stderr)
    actual=hashlib.sha256(p.stdout).hexdigest()
    rec={'name':name,'command':command,'cwd':str(REPO),'exit':p.returncode,'sha256':actual,'expected':expected}
    records.append(rec)
    print(json.dumps(rec))
    assert p.returncode==0 and actual==expected
    (HERE/'inputs'/name).write_bytes(p.stdout)
(HERE/'capture/manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print('Captured only the specified Cgap mathematical body and listed old mathematical dependencies.')
