from pathlib import Path
import hashlib,json
base=Path('/workspace/scratch/e844b1884790/q30_send_review')
source=Path('/workspace/scratch/e844b1884790/q30_send_author/frozen/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md')
expected='b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5'
raw=source.read_bytes();actual=hashlib.sha256(raw).hexdigest();assert actual==expected
(base/'inputs/frozen').mkdir(parents=True,exist_ok=True)
(base/'inputs/frozen'/source.name).write_bytes(raw)
record={'source':str(source),'sha256':actual,'expected':expected,'bytes':len(raw),'author_other_files_read':False}
(base/'INITIAL_INPUT_BINDINGS.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
