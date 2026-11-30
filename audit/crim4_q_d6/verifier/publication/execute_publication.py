"""Freeze and capture this publication-only checker's actual execution."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys

root=Path('/workspace/scratch/ed9e1de5dec9/d6_verify/publication')
run_name=sys.argv[1]
assert run_name.replace('_','').isalnum()
folder=root/'runs'/run_name
folder.mkdir(parents=True,exist_ok=False)
source=root/'verify_publication.py'
frozen=folder/source.name
frozen.write_bytes(source.read_bytes())
command=[sys.executable,str(frozen)]
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
run=subprocess.run(command,cwd=root,capture_output=True)
finished=datetime.datetime.now(datetime.timezone.utc).isoformat()
(folder/'stdout.txt').write_bytes(run.stdout)
(folder/'stderr.txt').write_bytes(run.stderr)
(folder/'exit_code.txt').write_text(str(run.returncode)+'\n')
receipt={'command':command,'cwd':str(root),'started_utc':started,'finished_utc':finished,
         'exit_code':run.returncode,'checker_sha256':hashlib.sha256(frozen.read_bytes()).hexdigest(),
         'stdout_sha256':hashlib.sha256(run.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(run.stderr).hexdigest(),
         'scope':'Publication bytes and documentary scope only; zero mathematical program executions'}
(folder/'execution.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
sys.stdout.flush()
sys.stdout.buffer.write(run.stdout)
sys.stdout.buffer.flush()
sys.stderr.buffer.write(run.stderr)
sys.stderr.buffer.flush()
raise SystemExit(run.returncode)
