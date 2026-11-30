#!/usr/bin/env python3
import argparse
import hashlib
import json
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
p.add_argument('--filename',required=True);p.add_argument('--sha256',required=True)
a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
raw=(Path(a.proof_dir)/a.filename).read_bytes()
row={'filename':a.filename,'expected':a.sha256,'actual':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
row['matches']=row['actual']==row['expected']
(out/'handoff.json').write_text(json.dumps(row,indent=2)+'\n')
print(json.dumps(row));assert row['matches']
