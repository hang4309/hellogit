#!/usr/bin/env python3
"""Verify only the declared single-line editorial change; no mathematics run."""
import hashlib,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
old=ROOT/'inputs/PLAN_CURRENT.md'
source=pathlib.Path('/workspace/scratch/e844b1884790/q30_integration/draft/PLAN_CURRENT.md')
def sha(data):return hashlib.sha256(data).hexdigest()
oldbytes=old.read_bytes();assert sha(oldbytes)=='f90f99965ec9bc65cc8ab534e75bdd9c8aadf354975145439dd10443d9904dfd'
newbytes=source.read_bytes();expected='e70d94dcf53de59ca27b2b9100cffa344ba56600df4aa2fdb6127936d9b6f774'
assert sha(newbytes)==expected,{'expected':expected,'actual':sha(newbytes)}
before=b'on the larger domain;';after=b'for odd d>=5;'
assert oldbytes.count(before)==1
assert oldbytes.replace(before,after)==newbytes,'undeclared additional edit'
dest=ROOT/'inputs/PLAN_CURRENT_FINAL.md';assert not dest.exists();dest.write_bytes(newbytes)
original=json.loads((ROOT/'input_provenance.json').read_text())
final=[entry for entry in original if pathlib.Path(entry['source']).name!='PLAN_CURRENT.md']
final.append({'source':str(source),'local':str(dest),'sha256':expected,'bytes':len(newbytes),'review':'only declared single-line delta from retained f90f object; no new mathematical execution'})
(ROOT/'final_input_binding.json').write_text(json.dumps(final,indent=2)+'\n')
print(json.dumps({'old_sha256':sha(oldbytes),'final_sha256':expected,'exact_only_change':{'before':before.decode(),'after':after.decode()},'initial_P2_wording_resolved':True,'mathematical_execution_repeated':False,'old_input_retained':str(old),'final_input':str(dest)},indent=2))
