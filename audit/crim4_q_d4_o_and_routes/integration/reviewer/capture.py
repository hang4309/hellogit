from pathlib import Path
import hashlib, json, subprocess, sys, time

root = Path(__file__).resolve().parent
label, script = sys.argv[1:3]
script = Path(script).resolve()
run = root / 'runs' / label
run.mkdir(parents=True, exist_ok=False)
source = script.read_bytes()
(run / 'executed_source.py').write_bytes(source)
argv = [sys.executable, str(script), *sys.argv[3:]]
(run / 'command.json').write_text(json.dumps({'argv': argv, 'cwd': str(root)}, indent=2)+'\n')
start = time.time()
result = subprocess.run(argv, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
(run / 'stdout.txt').write_bytes(result.stdout)
(run / 'stderr.txt').write_bytes(result.stderr)
status = {'started_unix': start, 'finished_unix': time.time(), 'exit_code': result.returncode,
          'source_sha256': hashlib.sha256(source).hexdigest(),
          'stdout_sha256': hashlib.sha256(result.stdout).hexdigest(),
          'stderr_sha256': hashlib.sha256(result.stderr).hexdigest()}
(run / 'status.json').write_text(json.dumps(status, indent=2)+'\n')
print(json.dumps(status, indent=2))
print(result.stdout.decode(), end='')
print(result.stderr.decode(), end='', file=sys.stderr)
sys.exit(result.returncode)
