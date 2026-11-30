"""Capture actual execution evidence for this verifier's own new scripts only."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys

root=Path('/workspace/scratch/ed9e1de5dec9/d6_verify')
script_name, run_name=sys.argv[1:]
assert script_name in {'verify_auxiliary.py','verify_main.py','verify_publication.py'}
assert run_name.replace('_','').isalnum()
script=root/script_name
folder=root/'runs'/run_name
folder.mkdir(parents=True,exist_ok=False)
frozen=folder/script_name
frozen.write_bytes(script.read_bytes())
command=[sys.executable,str(frozen)]
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
run=subprocess.run(command,cwd=root,capture_output=True)
finished=datetime.datetime.now(datetime.timezone.utc).isoformat()
(folder/'stdout.txt').write_bytes(run.stdout)
(folder/'stderr.txt').write_bytes(run.stderr)
(folder/'exit_code.txt').write_text(str(run.returncode)+'\n')
receipt={'command':command,'cwd':str(root),'started_utc':started,'finished_utc':finished,
         'exit_code':run.returncode,'checker_sha256':hashlib.sha256(frozen.read_bytes()).hexdigest(),
         'stdout_sha256':hashlib.sha256(run.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(run.stderr).hexdigest()}
(folder/'execution.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
sys.stdout.flush()
sys.stdout.buffer.write(run.stdout)
sys.stdout.buffer.flush()
sys.stderr.buffer.write(run.stderr)
sys.stderr.buffer.flush()
raise SystemExit(run.returncode)
