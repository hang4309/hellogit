#!/usr/bin/env python3
import json
import pathlib
import subprocess
import sys
root=pathlib.Path(__file__).resolve().parent
run_name,script_name=sys.argv[1:]
target=root/run_name
target.mkdir(exist_ok=False)
source=root/script_name
(target/source.name).write_bytes(source.read_bytes())
command=[sys.executable,str(target/source.name)]
(target/'command.json').write_text(json.dumps(command,indent=2)+'\n')
result=subprocess.run(command,cwd=root,text=True,capture_output=True)
(target/'stdout.txt').write_text(result.stdout)
(target/'stderr.txt').write_text(result.stderr)
(target/'status.json').write_text(json.dumps({'returncode':result.returncode},indent=2)+'\n')
print(json.dumps({'run':run_name,'returncode':result.returncode}))
sys.exit(result.returncode)
