"""Hash-first intake of the manuscript and two fixed accepted sources only."""
from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_o_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
def sha(x):return hashlib.sha256(x).hexdigest()
records=[]
source=Path('/workspace/scratch/e844b1884790/q30_o_author/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md')
raw=source.read_bytes();expected='50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
assert sha(raw)==expected
(base/'inputs/frozen').mkdir(parents=True,exist_ok=True)
(base/'inputs/frozen'/source.name).write_bytes(raw)
records.append({'path':str(source),'sha256':sha(raw),'bytes':len(raw),'expected':expected})
for filename,expected in [('CRIM4_Q_ORIGINAL_D4_REDUCTION.md','e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2'),('CRIM4_Q_D4_CGAP_OBSTRUCTION.md','b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1')]:
 argv=['git','show',commit+':research/'+filename]
 p=subprocess.run(argv,cwd=repo,capture_output=True)
 dst=base/'inputs/accepted';dst.mkdir(parents=True,exist_ok=True)
 (dst/(filename+'.stderr')).write_bytes(p.stderr)
 (dst/(filename+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(repo),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)},indent=2)+'\n')
 assert p.returncode==0 and sha(p.stdout)==expected
 (dst/filename).write_bytes(p.stdout)
 records.append({'path':'research/'+filename,'commit':commit,'sha256':sha(p.stdout),'bytes':len(p.stdout),'expected':expected})
(base/'INITIAL_INPUT_BINDINGS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
