#!/usr/bin/env python3
"""Capture one real reviewer execution without modifying its inputs."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

def sha(data):return hashlib.sha256(data).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()

p=argparse.ArgumentParser();p.add_argument('--script',required=True);p.add_argument('--repo',required=True);p.add_argument('--run',required=True)
a=p.parse_args();run=Path(a.run).resolve();run.mkdir(parents=True,exist_ok=False)
script=Path(a.script).resolve();before=script.read_bytes();(run/'script.before.py').write_bytes(before)
argv=[sys.executable,str(script),'--repo',str(Path(a.repo).resolve()),'--output',str(run/'observations.json')]
record={'started_utc':now(),'argv':argv,'cwd':str(Path.cwd()),'script_sha256_before':sha(before),'recorder_sha256':sha(Path(__file__).read_bytes())}
(run/'execution.json').write_text(json.dumps(record,indent=2)+'\n')
with (run/'stdout.txt').open('wb') as out,(run/'stderr.txt').open('wb') as err:
    process=subprocess.run(argv,stdout=out,stderr=err,check=False)
record.update({'ended_utc':now(),'exit_code':process.returncode,'script_sha256_after':sha(script.read_bytes()),'stdout_sha256':sha((run/'stdout.txt').read_bytes()),'stderr_sha256':sha((run/'stderr.txt').read_bytes())})
record['script_unchanged']=record['script_sha256_before']==record['script_sha256_after']
if (run/'observations.json').is_file():record['observations_sha256']=sha((run/'observations.json').read_bytes())
(run/'execution.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
sys.exit(process.returncode if record['script_unchanged'] else 97)
