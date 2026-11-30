"""Hash-pinned accepted source retrieval, never execution."""
from pathlib import Path
import hashlib,json,subprocess
base=Path('/workspace/scratch/e844b1884790/q30_send_review')
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
specs={
'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
'CRIM4_Q_FIRST_ZERO_LAST_REPLY.md':'329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a',
'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':'0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583',
'CRIM4_Q_D4_TERMINAL_SUPPORTS.md':'4e6ac4192d119a944fd372c759c36623fffd211910c5625dd5b23393c5890031',
'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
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
(base/'ACCEPTED_SOURCE_READS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
