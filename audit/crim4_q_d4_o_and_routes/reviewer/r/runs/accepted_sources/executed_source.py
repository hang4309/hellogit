from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_r_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
specs={
'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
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
companions=[
 ('/workspace/scratch/e844b1884790/q30_o_review/inputs/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md','50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'),
 ('/workspace/scratch/e844b1884790/q30_o_review/REPORT_O.md','da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50'),
]
(base/'inputs/new_companion').mkdir(parents=True,exist_ok=True)
for source,expected in companions:
 p=Path(source);raw=p.read_bytes();assert sha(raw)==expected
 (base/'inputs/new_companion'/p.name).write_bytes(raw)
 records.append({'path':source,'sha256':sha(raw),'bytes':len(raw),'expected':expected,'read_after_O_verdict_sealed':True})
(base/'ACCEPTED_SOURCE_READS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
