#!/usr/bin/env python3
"""Archive the exact newly written verifier source and every execution result."""
from pathlib import Path
import hashlib, json, subprocess, sys, time
ROOT = Path(__file__).resolve().parent
source = Path(sys.argv[1]).resolve()
assert source.parent == ROOT, source
runs = ROOT / "runs"
runs.mkdir(exist_ok=True)
index = len(list(runs.glob("run-*"))) + 1
directory = runs / f"run-{index:03d}"
directory.mkdir()
payload = source.read_bytes()
(directory / "executed_source.py").write_bytes(payload)
(directory / "runner_source.py").write_bytes(Path(__file__).read_bytes())
argv = [sys.executable, str(directory / "executed_source.py"), *sys.argv[2:]]
started = time.time()
result = subprocess.run(argv, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
(directory / "stdout.txt").write_bytes(result.stdout)
(directory / "stderr.txt").write_bytes(result.stderr)
metadata = {"argv": argv, "cwd": str(ROOT), "source_original": str(source),
            "source_sha256": hashlib.sha256(payload).hexdigest(),
            "started_unix": started, "finished_unix": time.time(), "exit_status": result.returncode}
(directory / "status.json").write_text(json.dumps(metadata, indent=2) + "\n")
for artifact in ("independent_math_evidence.json", "main_math_evidence.json"):
    path = ROOT / artifact
    if path.exists() and path.stat().st_mtime >= started:
        (directory / artifact).write_bytes(path.read_bytes())
print(json.dumps(metadata, indent=2))
sys.stdout.buffer.write(result.stdout)
sys.stderr.buffer.write(result.stderr)
sys.exit(result.returncode)
