#!/usr/bin/env python3
"""Preserve exact subprocess streams and execution metadata, never overwrite a run."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


def capture_run(label, argv, cwd, raw_dir):
    raw_dir = Path(raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    paths = {kind: raw_dir / f"{label}.{kind}" for kind in ("stdout", "stderr", "metadata.json")}
    if any(path.exists() for path in paths.values()):
        raise FileExistsError(f"Refusing to overwrite run {label}")
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tick = time.monotonic()
    process = subprocess.run(argv, cwd=cwd, capture_output=True, check=False)
    elapsed = time.monotonic() - tick
    end = datetime.datetime.now(datetime.timezone.utc).isoformat()
    paths["stdout"].write_bytes(process.stdout)
    paths["stderr"].write_bytes(process.stderr)
    metadata = {
        "label": label,
        "argv": argv,
        "cwd": str(cwd),
        "start_utc": start,
        "end_utc": end,
        "elapsed_seconds": elapsed,
        "exit_code": process.returncode,
        "stdout_bytes": len(process.stdout),
        "stdout_sha256": hashlib.sha256(process.stdout).hexdigest(),
        "stderr_bytes": len(process.stderr),
        "stderr_sha256": hashlib.sha256(process.stderr).hexdigest(),
    }
    paths["metadata.json"].write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n")
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("label")
    parser.add_argument("cwd")
    parser.add_argument("raw_dir")
    parser.add_argument("argv", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    argv = args.argv[1:] if args.argv[:1] == ["--"] else args.argv
    if not argv:
        parser.error("A subprocess command is required")
    result = capture_run(args.label, argv, args.cwd, args.raw_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["exit_code"] == 0 else 1)
