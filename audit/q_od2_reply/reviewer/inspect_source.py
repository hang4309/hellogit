#!/usr/bin/env python3
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

p=argparse.ArgumentParser()
p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
p.add_argument('--filename',required=True);p.add_argument('--sha256',required=True)
a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
pin='ad41ccec394051a4014da064dd8f3180041d728f'
command=['git','show',pin+':research/'+a.filename]
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
r=subprocess.run(command,cwd=a.repo,capture_output=True)
row={'source':'research/'+a.filename,'pin':pin,'command':command,'utc_started':start,
     'utc_ended':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':r.returncode,
     'stderr':r.stderr.decode(),'expected':a.sha256,'sha256':hashlib.sha256(r.stdout).hexdigest(),'bytes':len(r.stdout)}
row['matches']=row['sha256']==row['expected']
(out/'source_hash_ledger.json').write_text(json.dumps(row,indent=2)+'\n')
print(json.dumps(row));assert r.returncode==0 and row['matches']
(out/a.filename).write_bytes(r.stdout)
