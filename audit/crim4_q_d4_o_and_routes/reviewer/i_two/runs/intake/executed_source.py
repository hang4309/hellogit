from pathlib import Path
import hashlib,json
base=Path('/workspace/scratch/e844b1884790/q30_iodd_two_review')
source=Path('/workspace/scratch/e844b1884790/q30_iodd_two_author/frozen/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md')
expected='0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9'
raw=source.read_bytes();actual=hashlib.sha256(raw).hexdigest();assert actual==expected
(base/'inputs/frozen').mkdir(parents=True,exist_ok=True)
(base/'inputs/frozen'/source.name).write_bytes(raw)
record={'source':str(source),'sha256':actual,'expected':expected,'bytes':len(raw),'author_other_files_read':False}
(base/'INITIAL_INPUT_BINDINGS.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
