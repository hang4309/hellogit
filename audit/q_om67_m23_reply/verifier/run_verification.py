#!/usr/bin/env python3
"""Capture the fresh verifier's actual argv, streams, exit status, and hashes."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

def sha(data):
    return hashlib.sha256(data).hexdigest()

def now():
    return datetime.now(timezone.utc).isoformat()

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--repo',type=Path,required=True)
p.add_argument('--proof-dir',type=Path,required=True)
p.add_argument('--output-dir',type=Path,required=True)
args=p.parse_args()
args.output_dir.mkdir(parents=True,exist_ok=True)
script=Path(__file__).with_name('verify_om67.py').resolve()
argv=[sys.executable,str(script),'--repo',str(args.repo.resolve()),'--proof-dir',str(args.proof_dir.resolve()),'--output-dir',str(args.output_dir.resolve())]
before=sha(script.read_bytes())
start=now()
r=subprocess.run(argv,capture_output=True)
end=now()
(args.output_dir/'stdout.txt').write_bytes(r.stdout)
(args.output_dir/'stderr.txt').write_bytes(r.stderr)
record={'launcher_argv':sys.argv,'actual_verifier_argv':argv,'start_utc':start,'end_utc':end,'exit_status':r.returncode,'stdout':{'path':'stdout.txt','bytes':len(r.stdout),'sha256':sha(r.stdout)},'stderr':{'path':'stderr.txt','bytes':len(r.stderr),'sha256':sha(r.stderr)},'script_sha256_before':before,'script_sha256_after':sha(script.read_bytes()),'launcher_sha256':sha(Path(__file__).read_bytes())}
out=args.output_dir/'verification.json'
if out.exists():
    record['verification_json_sha256']=sha(out.read_bytes())
(args.output_dir/'execution_record.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
print(r.stdout.decode(),end='')
print(r.stderr.decode(),end='',file=sys.stderr)
sys.exit(r.returncode)
