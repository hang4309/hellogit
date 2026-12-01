#!/usr/bin/env python3
"""Capture immutable real executions of one narrow author program."""
import datetime as dt
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: run_record.py SCRIPT [ARG ...]")
    program = pathlib.Path(sys.argv[1]).resolve()
    start = dt.datetime.now(dt.timezone.utc)
    run = ROOT / "runs" / start.strftime("%Y%m%dT%H%M%S.%fZ")
    run.mkdir(parents=True, exist_ok=False)
    script = run / program.name
    shutil.copyfile(program, script)
    shutil.copyfile(__file__, run / "run_record.py")
    argv = [sys.executable, str(script), *sys.argv[2:]]
    clock = time.monotonic()
    proc = subprocess.run(argv, cwd=ROOT, capture_output=True)
    finish = dt.datetime.now(dt.timezone.utc)
    (run / "stdout.txt").write_bytes(proc.stdout)
    (run / "stderr.txt").write_bytes(proc.stderr)
    record = {
        "started_utc": start.isoformat(), "finished_utc": finish.isoformat(),
        "duration_seconds": time.monotonic()-clock, "argv": argv,
        "cwd": str(ROOT), "exit_code": proc.returncode,
        "program_source_path": str(program),
        "program_sha256": digest(script),
        "runner_sha256": digest(run / "run_record.py"),
        "stdout_sha256": digest(run / "stdout.txt"),
        "stderr_sha256": digest(run / "stderr.txt")}
    (run / "execution.json").write_text(json.dumps(record, indent=2)+"\n")
    sys.stdout.buffer.write(proc.stdout)
    sys.stderr.buffer.write(proc.stderr)
    print("EXECUTION_RECORD", run / "execution.json")
    raise SystemExit(proc.returncode)

if __name__ == "__main__":
    main()
