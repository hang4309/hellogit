#!/usr/bin/env python3
"""Execute the already frozen verifier once; preserve raw process evidence."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import platform
import subprocess
import sys

base = Path(__file__).resolve().parent
freeze = json.loads((base / "freeze.json").read_text())
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def now():
    return datetime.now(timezone.utc).isoformat()
assert digest(base / "verifier.py") == freeze["verifier_sha256"]
assert digest(base / "input.json") == freeze["input_sha256"]
assert digest(Path(__file__)) == freeze["runner_sha256"]
assert not (base / "stdout.txt").exists(), "do not overwrite any earlier execution evidence"
command = [sys.executable, "-u", str(base / "verifier.py")]
start = now()
started = {"started_utc": start, "command": command, "cwd": str(base),
           "freeze_sha256": digest(base / "freeze.json"), "python_version": sys.version,
           "platform": platform.platform(), "verifier_sha256": freeze["verifier_sha256"],
           "input_sha256": freeze["input_sha256"]}
(base / "run_started.json").write_text(json.dumps(started, indent=2) + "\n")
print(json.dumps({"started_utc": start, "frozen_verifier_sha256": freeze["verifier_sha256"]}), flush=True)
with (base / "stdout.txt").open("wb") as out, (base / "stderr.txt").open("wb") as err:
    proc = subprocess.run(command, cwd=base, stdout=out, stderr=err)
end = now()
manifest = {**started, "finished_utc": end, "exit_code": proc.returncode,
            "repo_head_after": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=freeze["repo"], text=True).strip(),
            "files": []}
for path in sorted(base.rglob("*")):
    if path.is_file() and path.name != "manifest.json":
        manifest["files"].append({"path": str(path.relative_to(base)), "bytes": path.stat().st_size,
                                  "sha256": digest(path)})
(base / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
print(json.dumps({"finished_utc": end, "exit_code": proc.returncode,
                  "manifest": str(base / "manifest.json"), "artifact_files": len(manifest["files"])}), flush=True)
sys.exit(proc.returncode)
