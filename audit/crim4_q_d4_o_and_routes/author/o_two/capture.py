#!/usr/bin/env python3
"""Preserve one new author execution and its actual return code."""
import json
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
run_name,source_name=sys.argv[1:]
run=root/run_name
run.mkdir(exist_ok=False)
(run/source_name).write_bytes((root/source_name).read_bytes())
command=[sys.executable,str(run/source_name)]
(run/'command.json').write_text(json.dumps(command,indent=2)+'\n')
result=subprocess.run(command,cwd=root,text=True,capture_output=True)
(run/'stdout.txt').write_text(result.stdout)
(run/'stderr.txt').write_text(result.stderr)
(run/'status.json').write_text(json.dumps({'returncode':result.returncode},indent=2)+'\n')
print(json.dumps({'run':run_name,'returncode':result.returncode,'stdout':str(run/'stdout.txt'),'stderr':str(run/'stderr.txt')}))
sys.exit(result.returncode)
