#!/usr/bin/env python3
"""Read-only intake and hashes; this script performs no mathematical check."""
import hashlib,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
BASE=pathlib.Path('/workspace/scratch/e844b1884790')
def sha(data):return hashlib.sha256(data).hexdigest()
assert sha((BASE/'q30_o_two_fresh_verify/O2_SEAL.json').read_bytes())=='bd17a80b38792cb73f16c5e9cb357d2e113059afa1ec054879f491d589874a48'
specs=[
 ('q30_integration/draft/Q30.md','65c57a11a27b091315a07d4a48b14e00fcd591d49b598476c5f72d8fa47f45ad'),
 ('q30_integration/draft/HANDOFF_CURRENT.md','2e0c82f28c52ac8cdb1e1a16b7fe20e0e85d605b148bc10df07d5550e299c9bc'),
 ('q30_integration/draft/PLAN_CURRENT.md','f90f99965ec9bc65cc8ab534e75bdd9c8aadf354975145439dd10443d9904dfd'),
 ('q30_integration/PUBLIC_ISSUES_16_17.json','b1041d8377d2c12d733c76a5e4f7870e5c34ec19e6ff32e437184ff0e3bd25a8'),
 ('q30_final_external_refresh/status.json','577b6b4d7be5680a754f53bd1e03d30a28a22e1c360f8929de30a319db57d7fc'),
]
out=ROOT/'inputs';out.mkdir(exist_ok=False);records=[]
for path,expected in specs:
    source=BASE/path;data=source.read_bytes();actual=sha(data);assert actual==expected,(path,actual,expected)
    local=out/source.name;local.write_bytes(data)
    records.append({'source':str(source),'local':str(local),'sha256':actual,'bytes':len(data)})
(ROOT/'input_provenance.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'O2_sealed_before_navigation_access':True,'final_Q30_hash_supersedes_unread_9caa_object':True,'inputs':records},indent=2))
for entry in records:
    p=pathlib.Path(entry['local'])
    if p.suffix=='.md':
        print('\n=== COMPLETE NAVIGATION TARGET',p.name,'===\n');print(p.read_text())
    else:
        obj=json.loads(p.read_text())
        if isinstance(obj,dict):print('JSON_STRUCTURE',p.name,{k:type(v).__name__ for k,v in obj.items()})
        else:print('JSON_STRUCTURE',p.name,type(obj).__name__,len(obj))
