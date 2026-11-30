from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_o_two_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
specs={
'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'CRIM4_Q_FOUR_LEFT_BASE_D3.md':'d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd',
'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
}
def sha(x):return hashlib.sha256(x).hexdigest()
records=[]
dst=base/'inputs/accepted';dst.mkdir(parents=True,exist_ok=True)
for filename,expected in specs.items():
 argv=['git','show',commit+':research/'+filename]
 p=subprocess.run(argv,cwd=repo,capture_output=True)
 (dst/(filename+'.stderr')).write_bytes(p.stderr)
 (dst/(filename+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(repo),'exit_code':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)},indent=2)+'\n')
 assert p.returncode==0 and sha(p.stdout)==expected
 (dst/filename).write_bytes(p.stdout)
 records.append({'path':'research/'+filename,'commit':commit,'sha256':sha(p.stdout),'bytes':len(p.stdout),'expected':expected})
companion=[
('/workspace/scratch/e844b1884790/q30_o_review/inputs/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md','50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'),
('/workspace/scratch/e844b1884790/q30_o_review/REPORT_O.md','da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50'),
]
dst=base/'inputs/accepted_terminal';dst.mkdir(parents=True,exist_ok=True)
for path,expected in companion:
 source=Path(path);raw=source.read_bytes();assert sha(raw)==expected
 (dst/source.name).write_bytes(raw)
 records.append({'path':path,'sha256':sha(raw),'bytes':len(raw),'expected':expected,'already_separately_accepted_terminal_input':True})
(base/'ACCEPTED_SOURCE_READS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
