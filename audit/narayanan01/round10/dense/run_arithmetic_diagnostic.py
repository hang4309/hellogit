#!/usr/bin/env python3
"""Run the public arithmetic diagnostic and retain exact output and metadata."""

import datetime
import json
from pathlib import Path
import subprocess
import sys


root = Path(__file__).resolve().parent
command = [sys.executable, str(root / "arithmetic_diagnostic.py")]
start = datetime.datetime.now(datetime.timezone.utc).isoformat()
result = subprocess.run(command, cwd=root, capture_output=True, check=False)
end = datetime.datetime.now(datetime.timezone.utc).isoformat()
(root / "arithmetic_diagnostic.rawstdout.txt").write_bytes(result.stdout)
(root / "arithmetic_diagnostic.rawstderr.txt").write_bytes(result.stderr)
record = {
    "scope": "Author-side exact rational arithmetic only; no graph enumeration.",
    "command": command,
    "cwd": str(root),
    "start_utc": start,
    "end_utc": end,
    "exit_code": result.returncode,
    "stdout_file": "arithmetic_diagnostic.rawstdout.txt",
    "stderr_file": "arithmetic_diagnostic.rawstderr.txt",
}
(root / "arithmetic_diagnostic.run.json").write_text(
    json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(json.dumps(record, ensure_ascii=False))
raise SystemExit(result.returncode)
