import argparse
from datetime import datetime, timezone
from pathlib import Path
from hashlib import sha256
import subprocess
import sys
import json

ap = argparse.ArgumentParser()
for name in ['repo', 'proof-dir', 'output-dir']:
    ap.add_argument('--' + name, required=True)
a = ap.parse_args()
out = Path(a.output_dir).resolve()
out.mkdir(parents=True, exist_ok=False)
snap = out / 'pre_execution'
snap.mkdir()
files = ['author_check.py', 'affine_author.py', 'accepted_sources.json', 'capture_author.py']
before = {}
for name in files:
    data = Path(__file__).with_name(name).read_bytes()
    (snap / name).write_bytes(data)
    before[name] = sha256(data).hexdigest()
argv = [sys.executable, str(snap / 'author_check.py'), '--repo', a.repo,
        '--proof-dir', a.proof_dir, '--output-dir', str(out / 'result')]
record = dict(utc_start=datetime.now(timezone.utc).isoformat(), argv=argv,
              cwd=str(Path.cwd()), script_sha256_before=before, capture_argv=sys.argv)
(out / 'invocation.json').write_text(json.dumps(record, indent=2) + '\n')
r = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
for name, data in [('stdout.txt', r.stdout), ('stderr.txt', r.stderr)]:
    (out / name).write_bytes(data)
record.update(utc_end=datetime.now(timezone.utc).isoformat(), exit_code=r.returncode,
              stdout_sha256=sha256(r.stdout).hexdigest(), stderr_sha256=sha256(r.stderr).hexdigest(),
              script_sha256_after={n:sha256(Path(__file__).with_name(n).read_bytes()).hexdigest() for n in files})
(out / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps(record, indent=2))
sys.stdout.buffer.write(r.stdout)
sys.stderr.buffer.write(r.stderr)
raise SystemExit(r.returncode)
