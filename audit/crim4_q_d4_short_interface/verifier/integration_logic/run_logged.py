from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
source = (ROOT / sys.argv[1]).resolve()
label = sys.argv[2]
if ROOT not in source.parents or source.parent.name == 'old':
    raise SystemExit('Only verifier-owned new source may be executed.')
directory = ROOT / 'evidence' / label
directory.mkdir(parents=True, exist_ok=False)
data = source.read_bytes()
(directory / 'executed_source.py').write_bytes(data)
command = [sys.executable, str(source)]
p = subprocess.run(command, cwd=ROOT, capture_output=True)
(directory / 'stdout.txt').write_bytes(p.stdout)
(directory / 'stderr.txt').write_bytes(p.stderr)
(directory / 'exit.txt').write_text(str(p.returncode) + '\n')
meta = {'command': command, 'cwd': str(ROOT), 'source_sha256': hashlib.sha256(data).hexdigest(), 'stdout_sha256': hashlib.sha256(p.stdout).hexdigest(), 'stderr_sha256': hashlib.sha256(p.stderr).hexdigest(), 'exit': p.returncode}
(directory / 'run.json').write_text(json.dumps(meta, indent=2) + '\n')
print(json.dumps(meta, indent=2))
sys.stdout.write(p.stdout.decode())
sys.stderr.write(p.stderr.decode())
sys.exit(p.returncode)
