from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT=Path('/workspace/scratch/e844b1884790/q30_publication_verify')
source=ROOT/'check_q30_boundary.py'
run=ROOT/'run_02_q30_boundary'
run.mkdir(exist_ok=False)
data=source.read_bytes()
(run/'executed_source.py').write_bytes(data)
(run/'revised_full_validator_source.py').write_bytes((ROOT/'validate_publication.py').read_bytes())
command=[sys.executable,str(source)]
p=subprocess.run(command,cwd=ROOT,capture_output=True)
(run/'stdout.txt').write_bytes(p.stdout)
(run/'stderr.txt').write_bytes(p.stderr)
(run/'exit.txt').write_text(str(p.returncode)+'\n')
metadata={'command':command,'cwd':str(ROOT),'source_sha256':hashlib.sha256(data).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest(),'exit':p.returncode}
(run/'execution.json').write_text(json.dumps(metadata,indent=2)+'\n')
print(json.dumps(metadata,indent=2))
sys.stdout.write(p.stdout.decode())
if p.stderr: sys.stderr.write(p.stderr.decode())
sys.exit(p.returncode)
