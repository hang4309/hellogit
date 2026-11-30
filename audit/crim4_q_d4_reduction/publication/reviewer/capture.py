"""Capture publication-only review commands and exact subprocess streams."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
name,*command=sys.argv[1:]
assert name and command and "/" not in name
run=ROOT/"runs"/name
run.mkdir(parents=True,exist_ok=False)
(run/"command.json").write_text(json.dumps(command,indent=2)+"\n")
if len(command)>1 and command[0].endswith("python"):
    source=Path(command[1])
    if source.is_file():
        (run/"source.py").write_bytes(source.read_bytes())
        (run/"source.sha256").write_text(hashlib.sha256(source.read_bytes()).hexdigest()+"\n")
result=subprocess.run(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
(run/"stdout.txt").write_bytes(result.stdout)
(run/"stderr.txt").write_bytes(result.stderr)
(run/"status.json").write_text(json.dumps({"exit_code":result.returncode},indent=2)+"\n")
sys.stdout.buffer.write(result.stdout)
sys.stderr.buffer.write(result.stderr)
raise SystemExit(result.returncode)
