from pathlib import Path
import hashlib,json
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification');REPO=ROOT.parent/'open-math-research'
rel='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
data=(REPO/rel).read_bytes()
manifest=json.loads((REPO/'audit/crim4_q_d4_reduction/publication_core_manifest.json').read_text())
item=next(x for x in manifest['files'] if x['path']==rel)
assert hashlib.sha256(data).hexdigest()==item['sha256']
print(data.decode().split('### Current Q checkpoint:')[1])
