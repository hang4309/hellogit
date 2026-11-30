from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT=Path('/workspace/scratch/e844b1884790/q30_publication_verify')
source=ROOT/'validate_publication.py'
run=ROOT/'run_01'
run.mkdir(exist_ok=False)
data=source.read_bytes()
(run/'executed_source.py').write_bytes(data)
command=[sys.executable,str(source),'--manifest','/workspace/scratch/ed9e1de5dec9/open-math-research/audit/crim4_q_d4_o_and_routes/PUBLICATION_INPUT_SHA256SUMS.txt','--manifest-sha256','4d8b6be09981d0fc5731bd3fea3e2a25a7d3c0fc1b26cac63e6df4762b104084','--run-dir','run_01/checks']
p=subprocess.run(command,cwd=ROOT,capture_output=True)
(run/'stdout.txt').write_bytes(p.stdout)
(run/'stderr.txt').write_bytes(p.stderr)
(run/'exit.txt').write_text(str(p.returncode)+'\n')
metadata={'command':command,'cwd':str(ROOT),'source_sha256':hashlib.sha256(data).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest(),'exit':p.returncode}
(run/'execution.json').write_text(json.dumps(metadata,indent=2)+'\n')
print(json.dumps(metadata,indent=2))
for line in p.stdout.decode().splitlines():
    try: row=json.loads(line)
    except json.JSONDecodeError: continue
    if row.get('ok') is False or 'completed_checks' in row:
        print(json.dumps(row,ensure_ascii=False))
if p.stderr: sys.stderr.write(p.stderr.decode())
sys.exit(p.returncode)
