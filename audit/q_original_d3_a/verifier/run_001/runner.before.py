#!/usr/bin/env python3
"""Capture the exact script before execution and preserve actual process output."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, indent=2)
        f.write("\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--script", type=Path, required=True)
    p.add_argument("--repo", type=Path, required=True)
    p.add_argument("--proof-dir", type=Path, required=True)
    p.add_argument("--run-dir", type=Path, required=True)
    args = p.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=False)
    source = args.script.read_bytes()
    frozen = args.run_dir / "script.before.py"
    frozen.write_bytes(source)
    runner = Path(__file__).read_bytes()
    (args.run_dir / "runner.before.py").write_bytes(runner)
    output = args.run_dir / "evidence.json"
    argv = [sys.executable, "-B", str(frozen), "--repo", str(args.repo),
            "--proof-dir", str(args.proof_dir), "--output", str(output)]
    start = dict(start_utc=now(), argv=argv, original_script=str(args.script),
                 script_sha256_before=sha(source), frozen_script=str(frozen),
                 frozen_script_sha256=sha(frozen.read_bytes()),
                 runner_sha256_before=sha(runner), recorder_argv=sys.argv)
    write_json(args.run_dir / "run_started.json", start)
    tick = time.monotonic()
    proc = subprocess.run(argv, capture_output=True)
    elapsed = time.monotonic() - tick
    (args.run_dir / "stdout.raw.txt").write_bytes(proc.stdout)
    (args.run_dir / "stderr.raw.txt").write_bytes(proc.stderr)
    (args.run_dir / "script.after.py").write_bytes(args.script.read_bytes())
    finish = dict(start, end_utc=now(), duration_seconds=elapsed,
                  actual_exit_code=proc.returncode,
                  stdout_sha256=sha(proc.stdout), stderr_sha256=sha(proc.stderr),
                  original_script_sha256_after=sha(args.script.read_bytes()),
                  frozen_script_sha256_after=sha(frozen.read_bytes()),
                  runner_sha256_after=sha(Path(__file__).read_bytes()),
                  result_sha256=sha(output.read_bytes()) if output.exists() else None)
    write_json(args.run_dir / "execution.json", finish)
    print(proc.stdout.decode(), end="")
    print(proc.stderr.decode(), end="", file=sys.stderr)
    print("CAPTURE " + str(args.run_dir / "execution.json"))
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
