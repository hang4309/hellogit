#!/usr/bin/env python3
"""Record fixed accepted mathematical scope bytes before displaying their content."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
    a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
    pin='ad41ccec394051a4014da064dd8f3180041d728f';rows=[]
    for name in ['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','CRIM4_Q_D4_O_TWO_REDUCTION.md']:
        command=['git','show',pin+':research/'+name]
        start=datetime.datetime.now(datetime.timezone.utc).isoformat()
        r=subprocess.run(command,cwd=a.repo,capture_output=True)
        row={'source':'research/'+name,'pin':pin,'command':command,'utc_started':start,
             'utc_ended':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':r.returncode,
             'stderr':r.stderr.decode(),'sha256':hashlib.sha256(r.stdout).hexdigest(),'bytes':len(r.stdout)}
        assert r.returncode==0,row
        (out/name).write_bytes(r.stdout);rows.append(row);print(json.dumps(row))
    (out/'source_hash_ledger.json').write_text(json.dumps(rows,indent=2)+'\n')

if __name__=='__main__':main()
