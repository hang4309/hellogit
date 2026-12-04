#!/usr/bin/env python3
"""Run the exact frozen author diagnostic in a separate output directory.

This is root reproduction, not an independent mathematical implementation.
"""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from time import monotonic

AUDIT = Path(__file__).resolve().parent
EXPECTED = "5ec519c62636260b3394ab5f1d6abafd4033aa844d13a5423bf13b420d967465"
original = AUDIT / "WITNESS_diagnostic.py"
data = original.read_bytes()
assert sha256(data).hexdigest() == EXPECTED
outdir = Path(tempfile.mkdtemp(prefix="round43_root_reproduction_"))
copy = outdir / original.name
copy.write_bytes(data)
argv = [sys.executable, "-B", str(copy)]
start = datetime.now(timezone.utc).isoformat()
clock = monotonic()
run = subprocess.run(argv, cwd=outdir, capture_output=True, text=True)
elapsed = monotonic() - clock
end = datetime.now(timezone.utc).isoformat()
result_path = outdir / "WITNESS_results.json"
result = result_path.read_bytes() if result_path.exists() else b""
author_stdout = json.loads((AUDIT / "WITNESS_stdout.txt").read_text())
actual_stdout = json.loads(run.stdout) if run.returncode == 0 else {}
author_stdout.pop("output", None)
actual_stdout.pop("output", None)
record = {
    "scope": "Exact author-script reproduction in separate output directory; not independent implementation.",
    "command": argv, "cwd": str(outdir), "started_utc": start,
    "finished_utc": end, "elapsed_seconds": elapsed,
    "exit_code": run.returncode, "script_sha256": EXPECTED,
    "script_copy_byte_identical": copy.read_bytes() == data,
    "frozen_original_script_unchanged": original.read_bytes() == data,
    "result_sha256": sha256(result).hexdigest(),
    "result_byte_identical": result == (AUDIT / "WITNESS_results.json").read_bytes(),
    "stdout_agrees_except_output_path": actual_stdout == author_stdout,
    "stdout": run.stdout, "stderr": run.stderr,
    "Lean_Lake_CI_run": False,
}
(AUDIT / "ROOT_REPRODUCTION.json").write_text(json.dumps(record, indent=2) + "\n")
assert run.returncode == 0 and not run.stderr
assert all(record[k] for k in ["script_copy_byte_identical", "frozen_original_script_unchanged",
                              "result_byte_identical", "stdout_agrees_except_output_path"])
print(json.dumps({k: v for k, v in record.items() if k not in ("stdout", "stderr")}, indent=2))
