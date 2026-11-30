from pathlib import Path
import json
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
folder=ROOT.parent/'open-math-research/audit/crim4_q_d4_reduction/author/even_gap'
manifest=json.loads((folder/'AUTHOR_MANIFEST.json').read_text())
print('MANIFESTED_PATHS',[x['path'] for x in manifest['artifacts']])
for item in manifest['artifacts']:
 p=folder/item['path']
 if p.suffix=='.json' and p.name not in ('AUTHOR_MANIFEST.json',):
  obj=json.loads(p.read_text()) if p.stat().st_size else None
  print('JSON',item['path'],'TYPE',type(obj).__name__,'VALUE',obj if p.stat().st_size<15000 else list(obj) if isinstance(obj,dict) else 'large list')
 if p.name=='AUTHOR_PROVENANCE.md' or item['path']=='run03/stderr.txt':print('TEXT',item['path'],'\n'+p.read_text())
