#!/usr/bin/env python3
import argparse,hashlib,json,subprocess
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('name'); p.add_argument('command',nargs=argparse.REMAINDER)
a=p.parse_args(); command=a.command[1:] if a.command[:1]==['--'] else a.command
base=Path(__file__).resolve().parent; run=base/'runs'/a.name
run.mkdir(parents=True,exist_ok=False)
(run/'command.json').write_text(json.dumps(command,ensure_ascii=False,indent=2)+'\n')
if len(command)>1 and command[0].startswith('python') and Path(command[1]).is_file():
    src=Path(command[1]).read_bytes(); (run/'executed_source.py').write_bytes(src)
    (run/'source.sha256').write_text(hashlib.sha256(src).hexdigest()+'\n')
r=subprocess.run(command,capture_output=True)
(run/'stdout.txt').write_bytes(r.stdout); (run/'stderr.txt').write_bytes(r.stderr)
(run/'status.json').write_text(json.dumps({'exit_code':r.returncode})+'\n')
print(r.stdout.decode(errors='replace')); print('ACTUAL_STDERR:',r.stderr.decode(errors='replace')); print('ACTUAL_EXIT:',r.returncode)
