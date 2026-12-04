#!/usr/bin/env python3
"""One-shot capture for the additional independent same-graph control."""
from datetime import datetime, timezone
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = "FRESH_WITNESS_CROSS_"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_original_seal():
    for line in (HERE / "FRESH_WITNESS_SHA256SUMS.txt").read_text().splitlines():
        expected, name = line.split("  ", 1)
        assert sha(HERE / name) == expected, name


def utc():
    return datetime.now(timezone.utc).isoformat()


check_original_seal()
analysis = HERE / "CROSS_SHARED_ANALYSIS.md"
main_note = ROOT / "research/NARAYANAN_01_ROUND43.md"
assert sha(analysis) == "694664ead2fdc3f125272300dde3cb9a84af6fddbe731df8be0ceda73abf8996"
assert sha(main_note) == "63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2"
script = HERE / (PREFIX + "reconstruct.py")
input_path = HERE / (PREFIX + "input.json")
output = HERE / (PREFIX + "results.json.gz")
stdout = HERE / (PREFIX + "stdout.txt")
stderr = HERE / (PREFIX + "stderr.txt")
execution = HERE / (PREFIX + "execution.json")
assert not any(p.exists() for p in (output, stdout, stderr, execution))
argv = [sys.executable, "-I", "-B", str(script), "--input", str(input_path), "--output", str(output)]
input_paths = [analysis, main_note, script, input_path, Path(__file__).resolve(),
               HERE / "FRESH_WITNESS_reconstruct.py", HERE / "FRESH_WITNESS_input.json", HERE / "FRESH_WITNESS_SHA256SUMS.txt"]
inputs = {str(p.relative_to(ROOT)): sha(p) for p in input_paths}
start = utc()
tick = time.monotonic()
run = subprocess.run(argv, cwd=ROOT, capture_output=True)
elapsed = time.monotonic() - tick
end = utc()
stdout.write_bytes(run.stdout)
stderr.write_bytes(run.stderr)
check_original_seal()
record = {"argv": argv, "cwd": str(ROOT), "python_version": sys.version,
          "started_utc": start, "ended_utc": end, "elapsed_seconds": elapsed,
          "exit_code": run.returncode, "input_and_code_sha256": inputs,
          "output_sha256": {str(p.relative_to(ROOT)): sha(p) for p in (output, stdout, stderr) if p.exists()},
          "stdout_bytes": len(run.stdout), "stderr_bytes": len(run.stderr),
          "execution_count": 1, "original_seal_verified_before_and_after": True}
if output.exists():
    raw = gzip.decompress(output.read_bytes())
    record["raw_result_sha256"] = hashlib.sha256(raw).hexdigest()
    record["raw_result_bytes"] = len(raw)
execution.write_text(json.dumps(record, indent=2) + "\n")
sys.stdout.buffer.write(run.stdout)
sys.stderr.buffer.write(run.stderr)
print(json.dumps({"execution_record": str(execution), "exit_code": run.returncode,
                  "elapsed_seconds": elapsed, "stderr_bytes": len(run.stderr)}, indent=2))
raise SystemExit(run.returncode)
