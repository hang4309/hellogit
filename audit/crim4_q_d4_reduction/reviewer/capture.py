"""Record every reviewer subprocess source and all result streams, including failures."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
name, *command = sys.argv[1:]
if not name or not command or "/" in name:
    raise SystemExit("usage: capture.py RUN_NAME COMMAND ...")
run = ROOT / "runs" / name
run.mkdir(parents=True, exist_ok=False)
(run / "command.json").write_text(json.dumps(command, ensure_ascii=False, indent=2) + "\n")
source = Path(command[1]) if len(command) > 1 and command[0].endswith("python") else None
if source is not None and source.is_file():
    data = source.read_bytes()
    (run / "source.py").write_bytes(data)
    (run / "source.sha256").write_text(hashlib.sha256(data).hexdigest() + "\n")
result = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
(run / "stdout.txt").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
(run / "status.json").write_text(json.dumps({"exit_code": result.returncode}, indent=2) + "\n")
sys.stdout.buffer.write(result.stdout)
sys.stderr.buffer.write(result.stderr)
raise SystemExit(result.returncode)
