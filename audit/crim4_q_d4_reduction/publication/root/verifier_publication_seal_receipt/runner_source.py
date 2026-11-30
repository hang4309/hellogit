#!/usr/bin/env python3
"""Publication-only execution recorder. No mathematical code is imported."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
WORK=ROOT/'publication_work'
WORK.mkdir(exist_ok=True)
source=Path(sys.argv[1]).resolve()
assert source.parent==ROOT
runs=WORK/'runs';runs.mkdir(exist_ok=True)
index=len(list(runs.glob('run-*')))+1;directory=runs/f'run-{index:03d}';directory.mkdir()
payload=source.read_bytes();(directory/'executed_source.py').write_bytes(payload)
(directory/'runner_source.py').write_bytes(Path(__file__).read_bytes())
argv=[sys.executable,str(directory/'executed_source.py'),*sys.argv[2:]]
started=time.time()
result=subprocess.run(argv,cwd=WORK,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
(directory/'stdout.txt').write_bytes(result.stdout);(directory/'stderr.txt').write_bytes(result.stderr)
metadata={'argv':argv,'cwd':str(WORK),'source_original':str(source),'source_sha256':hashlib.sha256(payload).hexdigest(),
          'started_unix':started,'finished_unix':time.time(),'exit_status':result.returncode}
(directory/'status.json').write_text(json.dumps(metadata,indent=2)+'\n')
for name in ('inspection.json','publication_evidence.json'):
 path=WORK/name
 if path.exists() and path.stat().st_mtime>=started:(directory/name).write_bytes(path.read_bytes())
print(json.dumps(metadata,indent=2))
sys.stdout.buffer.write(result.stdout);sys.stderr.buffer.write(result.stderr)
sys.exit(result.returncode)
