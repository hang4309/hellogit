#!/usr/bin/env python3
"""Record publication-only checks. Never invoke any mathematical program."""
from pathlib import Path
import datetime,hashlib,json,subprocess,sys,time
ROOT=Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification/publication')
run,filename=sys.argv[1:3]
program=ROOT/'frozen'/filename
assert program.parent==ROOT/'frozen'
assert not (ROOT/'runs'/(run+'.meta.json')).exists()
raw=program.read_bytes()
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
t=time.monotonic()
p=subprocess.run([sys.executable,str(program)],cwd=ROOT,capture_output=True)
duration=time.monotonic()-t
finish=datetime.datetime.now(datetime.timezone.utc).isoformat()
(ROOT/'runs'/(run+'.stdout.txt')).write_bytes(p.stdout)
(ROOT/'runs'/(run+'.stderr.txt')).write_bytes(p.stderr)
meta={'run':run,'argv':[sys.executable,str(program)],'cwd':str(ROOT),'started_utc':start,'finished_utc':finish,'elapsed_seconds':duration,'exit_code':p.returncode,'source_sha256_before':hashlib.sha256(raw).hexdigest(),'source_sha256_after':hashlib.sha256(program.read_bytes()).hexdigest(),'recorder_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest()}
(ROOT/'runs'/(run+'.meta.json')).write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
print(p.stdout.decode(errors='replace'))
if p.stderr:print(p.stderr.decode(errors='replace'),file=sys.stderr)
raise SystemExit(p.returncode)
