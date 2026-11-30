from pathlib import Path
import hashlib,json,subprocess
ROOT=Path('/workspace/scratch/e844b1884790/d4_u1_review')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
inputs=[('u1',Path('/workspace/scratch/e844b1884790/d4_short_gap_author/frozen/CRIM4_Q_D4_U1_OBSTRUCTION.md'),'a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02'),('odd_gap',REPO/'audit/crim4_q_d4_reduction/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md','c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b')]
expected={'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e','CRIM4_Q_TERMINAL_TWO_SUPPORT.md':'63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f','crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'}
binding={'fixed_accepted_commit':HEAD,'inputs':{},'accepted_sources':{},'policy':'Only frozen U1 manuscript, separately frozen odd-gap mathematical text, and b7084d4 accepted source blobs. No new author checker/output/provenance or other new review read.'}
(ROOT/'frozen_inputs').mkdir(exist_ok=True);(ROOT/'accepted').mkdir(exist_ok=True)
for label,p,h in inputs:
 b=p.read_bytes();actual=hashlib.sha256(b).hexdigest()
 assert actual==h,(label,actual,h)
 dest=ROOT/'frozen_inputs'/p.name;dest.write_bytes(b)
 binding['inputs'][label]={'original':str(p),'snapshot':str(dest.relative_to(ROOT)),'sha256':actual,'bytes':len(b)}
for name,h in expected.items():
 argv=['git','show',HEAD+':research/'+name]
 p=subprocess.run(argv,cwd=REPO,capture_output=True)
 rec={'argv':argv,'cwd':str(REPO),'exit_code':p.returncode,'stderr':p.stderr.decode()}
 assert p.returncode==0,rec
 actual=hashlib.sha256(p.stdout).hexdigest();assert actual==h,(name,actual,h)
 dest=ROOT/'accepted'/name;dest.write_bytes(p.stdout)
 rec.update({'sha256':actual,'bytes':len(p.stdout),'snapshot':str(dest.relative_to(ROOT))})
 binding['accepted_sources'][name]=rec
(ROOT/'INPUT_BINDINGS.json').write_text(json.dumps(binding,indent=2)+'\n')
print(json.dumps(binding,indent=2))
