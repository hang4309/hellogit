from pathlib import Path
import hashlib,json
base=Path('/workspace/scratch/e844b1884790/q30_o_two_review')
source=Path('/workspace/scratch/e844b1884790/q30_o_two_author/frozen_revision1/CRIM4_Q_D4_O_TWO_REDUCTION.md')
expected='7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe'
raw=source.read_bytes();actual=hashlib.sha256(raw).hexdigest();assert actual==expected
(base/'inputs/frozen').mkdir(parents=True,exist_ok=True)
(base/'inputs/frozen'/source.name).write_bytes(raw)
record={'source':str(source),'sha256':actual,'expected':expected,'bytes':len(raw),'revision':'revision1 only; earlier manuscript not read','author_other_files_read':False}
(base/'INITIAL_INPUT_BINDINGS.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
