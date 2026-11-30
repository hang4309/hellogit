from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT=Path('/workspace/scratch/e844b1884790/q30_staging_warning_verify')
source=ROOT/'check_staging_warning.py'
data=source.read_bytes()
(ROOT/'executed_source.py').write_bytes(data)
command=[sys.executable,str(source)]
p=subprocess.run(command,cwd=ROOT,capture_output=True)
(ROOT/'stdout.txt').write_bytes(p.stdout)
(ROOT/'stderr.txt').write_bytes(p.stderr)
(ROOT/'exit.txt').write_text(str(p.returncode)+'\n')
meta={'command':command,'cwd':str(ROOT),'source_sha256':hashlib.sha256(data).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest(),'exit':p.returncode}
(ROOT/'execution.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
for line in p.stdout.decode().splitlines():
    row=json.loads(line)
    if row.get('ok') is False or row.get('check') in {'cached check actual exit and diagnostic classes','no conflict-marker diagnostics','no unmerged index entries','pre-attachment staged scope has 1278 paths','provisional final inventory staged bytes equal working bytes','provisional final inventory exactly covers staged paths except itself','copied publication seal exact file set'} or 'completed_checks' in row:
        print(json.dumps(row,ensure_ascii=False))
if p.stderr:sys.stderr.write(p.stderr.decode())
sys.exit(p.returncode)
