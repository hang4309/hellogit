#!/usr/bin/env python3
"""Record real execution bytes and status. No mathematical evaluation."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('name')
parser.add_argument('command',nargs=argparse.REMAINDER)
args = parser.parse_args()
command = args.command
if command and command[0] == '--':
    command = command[1:]
base = Path(__file__).resolve().parent
run = base/'runs'/args.name
run.mkdir(parents=True,exist_ok=False)
(run/'command.json').write_text(json.dumps(command,ensure_ascii=False,indent=2)+'\n')
if len(command)>=2 and command[0].startswith('python') and Path(command[1]).is_file():
    src=Path(command[1]).read_bytes()
    (run/'executed_source.py').write_bytes(src)
    (run/'source.sha256').write_text(hashlib.sha256(src).hexdigest()+'\n')
p=subprocess.run(command,capture_output=True)
(run/'stdout.txt').write_bytes(p.stdout)
(run/'stderr.txt').write_bytes(p.stderr)
(run/'status.json').write_text(json.dumps({'exit_code':p.returncode})+'\n')
print(p.stdout.decode(errors='replace'))
print('ACTUAL_STDERR:',p.stderr.decode(errors='replace'))
print('ACTUAL_EXIT:',p.returncode)
