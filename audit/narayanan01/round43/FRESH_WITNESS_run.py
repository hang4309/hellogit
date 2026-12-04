#!/usr/bin/env python3
"""Capture one independent verification execution and its immutable evidence."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = "FRESH_WITNESS_"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.now(timezone.utc).isoformat()


script = HERE / (PREFIX + "reconstruct.py")
input_path = HERE / (PREFIX + "input.json")
output = HERE / (PREFIX + "results.json")
stdout = HERE / (PREFIX + "stdout.txt")
stderr = HERE / (PREFIX + "stderr.txt")
assert not any(p.exists() for p in (output, stdout, stderr, HERE / (PREFIX + "execution.json")))
argv = [sys.executable, "-I", "-B", str(script), "--input", str(input_path), "--output", str(output)]
sources = [ROOT / "research" / ("NARAYANAN_01_" + n + ".md") for n in ("ROUND21", "ROUND25", "ROUND36", "ROUND42")]
sources.append(HERE / "WITNESS_ANALYSIS.md")
inputs = {str(p.relative_to(ROOT)): sha(p) for p in sources + [script, input_path, Path(__file__).resolve()]}
assert inputs["audit/narayanan01/round43/WITNESS_ANALYSIS.md"] == "77df0314d2001118fb555929dd3267236604ced37557884850863c14fd9bbf0b"
started = utc()
tick = time.monotonic()
run = subprocess.run(argv, cwd=ROOT, capture_output=True)
elapsed = time.monotonic() - tick
ended = utc()
stdout.write_bytes(run.stdout)
stderr.write_bytes(run.stderr)
outputs = {str(p.relative_to(ROOT)): sha(p) for p in (output, stdout, stderr) if p.exists()}
record = {"argv": argv, "cwd": str(ROOT), "python_version": sys.version,
          "started_utc": started, "ended_utc": ended, "elapsed_seconds": elapsed,
          "exit_code": run.returncode, "input_and_code_sha256": inputs,
          "output_sha256": outputs, "stdout_bytes": len(run.stdout), "stderr_bytes": len(run.stderr),
          "execution_count": 1, "source_reads_by_verifier_program": [str(input_path)],
          "code_and_result_imports": "Python standard library only; no author/reviewer implementation or results"}
(HERE / (PREFIX + "execution.json")).write_text(json.dumps(record, indent=2) + "\n")
sys.stdout.buffer.write(run.stdout)
sys.stderr.buffer.write(run.stderr)
print(json.dumps({"execution_record": str(HERE / (PREFIX + "execution.json")), "exit_code": run.returncode,
                  "elapsed_seconds": elapsed, "stderr_bytes": len(run.stderr)}, indent=2))
raise SystemExit(run.returncode)
