"""Read the remaining fixed accepted mathematical sources; do not execute them."""
from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_o_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
specs={
'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':'1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
}
def sha(x):return hashlib.sha256(x).hexdigest()
records=[]
for filename,expected in specs.items():
 argv=['git','show',commit+':research/'+filename]
 p=subprocess.run(argv,cwd=repo,capture_output=True)
 dst=base/'inputs/accepted'
 (dst/(filename+'.stderr')).write_bytes(p.stderr)
 (dst/(filename+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(repo),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)},indent=2)+'\n')
 assert p.returncode==0 and sha(p.stdout)==expected
 (dst/filename).write_bytes(p.stdout)
 records.append({'path':'research/'+filename,'commit':commit,'sha256':sha(p.stdout),'bytes':len(p.stdout),'expected':expected})
(base/'ACCEPTED_SOURCE_READS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
