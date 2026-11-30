from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_r_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
def sha(b):return hashlib.sha256(b).hexdigest()
proof=Path('/workspace/scratch/e844b1884790/q30_r_author/frozen/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md')
expected='31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48'
raw=proof.read_bytes();assert sha(raw)==expected
(base/'inputs/frozen').mkdir(parents=True,exist_ok=True)
(base/'inputs/frozen'/proof.name).write_bytes(raw)
records=[{'path':str(proof),'sha256':sha(raw),'expected':expected,'bytes':len(raw)}]
filename='CRIM4_Q_ORIGINAL_D4_REDUCTION.md'
expected='e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2'
argv=['git','show',commit+':research/'+filename]
p=subprocess.run(argv,cwd=repo,capture_output=True)
dst=base/'inputs/accepted';dst.mkdir(parents=True,exist_ok=True)
(dst/(filename+'.stderr')).write_bytes(p.stderr)
(dst/(filename+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(repo),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)},indent=2)+'\n')
assert p.returncode==0 and sha(p.stdout)==expected
(dst/filename).write_bytes(p.stdout)
records.append({'path':'research/'+filename,'commit':commit,'sha256':sha(p.stdout),'expected':expected,'bytes':len(p.stdout)})
(base/'INITIAL_INPUT_BINDINGS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
