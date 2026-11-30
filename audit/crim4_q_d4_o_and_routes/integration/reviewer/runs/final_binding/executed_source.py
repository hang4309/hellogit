from pathlib import Path
from hashlib import sha256
import json

root=Path(__file__).resolve().parent
records=json.loads((root/'INPUT_BINDINGS.json').read_text())['inputs']
checks=[]
for record in records:
    src=Path(record['source']).read_bytes()
    copy=(root/record['copy']).read_bytes()
    assert src==copy
    assert sha256(src).hexdigest()==record['sha256']
    assert len(src)==record['bytes']
    checks.append({'copy':record['copy'],'sha256':record['sha256'],'source_copy_equal':True})
fixed=json.loads((root/'FIXED_CONTEXT_BINDINGS.json').read_text())
for record in fixed:
    copy=root/'inputs'/'fixed_context'/Path(record['path']).name
    data=copy.read_bytes()
    assert sha256(data).hexdigest()==record['sha256']
    assert len(data)==record['bytes']
    checks.append({'copy':str(copy.relative_to(root)),'sha256':record['sha256'],'fixed_commit':'629f24039300527772a9952a8ee9517f85623701'})
result={'kind':'final byte binding only; not mathematical validation','all_match':True,'bound_input_files':len(checks),'checks':checks}
(root/'FINAL_BINDING_CHECK.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'all_match':True,'bound_input_files':len(checks),'mathematical_executions':0}))
