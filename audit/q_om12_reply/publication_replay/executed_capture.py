#!/usr/bin/env python3
"""Capture the actual execution and immutable-before-run verifier bytes."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", type=Path, required=True)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--proof-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    script = args.script.resolve()
    before = script.read_bytes()
    (out / "executed_script.before.py").write_bytes(before)
    argv = [sys.executable, str(script), "--repo", str(args.repo.resolve()),
            "--proof-dir", str(args.proof_dir.resolve()), "--output-dir", str(out / "results")]
    record = {"capture_argv": sys.argv, "actual_subprocess_argv": argv, "cwd": str(Path.cwd()),
              "python_executable": sys.executable, "script_path": str(script),
              "script_sha256_before": sha256(before).hexdigest(), "utc_start": utc()}
    (out / "run_started.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    record["utc_end"] = utc()
    record["exit_code"] = result.returncode
    (out / "stdout.raw.txt").write_bytes(result.stdout)
    (out / "stderr.raw.txt").write_bytes(result.stderr)
    after = script.read_bytes()
    (out / "executed_script.after.py").write_bytes(after)
    record.update({"script_sha256_after": sha256(after).hexdigest(),
                   "script_bytes_unchanged": before == after,
                   "stdout_sha256": sha256(result.stdout).hexdigest(),
                   "stderr_sha256": sha256(result.stderr).hexdigest()})
    (out / "run_record.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(record, ensure_ascii=False, indent=2))
    print(result.stdout.decode("utf-8", errors="replace"))
    if result.stderr:
        print(result.stderr.decode("utf-8", errors="replace"), file=sys.stderr)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
