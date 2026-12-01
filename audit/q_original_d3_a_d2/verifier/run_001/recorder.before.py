#!/usr/bin/env python3
"""Record a real execution of fresh verify_f.py. --output is a NEW DIRECTORY.

This wrapper writes the checker snapshot and pre-execution record BEFORE the
checker subprocess starts. The executed file is exactly that snapshot.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, sort_keys=True)
        stream.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--proof-dir", required=True)
    parser.add_argument("--output", required=True, help="new execution DIRECTORY")
    args = parser.parse_args()
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    wrapper = Path(__file__).resolve()
    checker = wrapper.with_name("verify_f.py")
    source_bytes = checker.read_bytes()
    wrapper_bytes = wrapper.read_bytes()
    snapshot = output / "script.before.py"
    snapshot.write_bytes(source_bytes)
    (output / "recorder.before.py").write_bytes(wrapper_bytes)
    proof_name = "CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md"
    proof_path = Path(args.proof_dir).resolve() / proof_name
    proof_bytes = proof_path.read_bytes()
    (output / "proof.input.md").write_bytes(proof_bytes)
    result_path = output / "evidence.json"
    argv = [sys.executable, str(snapshot), "--repo", str(Path(args.repo).resolve()), "--proof-dir", str(Path(args.proof_dir).resolve()), "--output", str(result_path)]
    pre = {"schema": "fresh-F-execution-v1", "snapshot_written_utc": utc(), "cwd": str(Path.cwd()), "wrapper_argv": [sys.executable, *sys.argv], "checker_argv": argv, "checker_source_path": str(checker), "checker_snapshot_path": str(snapshot), "checker_sha256_before_execution": sha(source_bytes), "recorder_sha256": sha(wrapper_bytes), "proof_source_path": str(proof_path), "proof_sha256_before_execution": sha(proof_bytes)}
    write_json(output / "pre_execution.json", pre)
    started = utc()
    completed = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    finished = utc()
    (output / "stdout.txt").write_bytes(completed.stdout)
    (output / "stderr.txt").write_bytes(completed.stderr)
    (output / "script.after.py").write_bytes(snapshot.read_bytes())
    files = {}
    for path in sorted(output.iterdir()):
        if path.is_file():
            content = path.read_bytes()
            files[path.name] = {"sha256": sha(content), "bytes": len(content)}
    status = {"schema": "fresh-F-execution-v1", "pre_execution": pre, "actual_started_utc": started, "actual_finished_utc": finished, "actual_argv": argv, "actual_return_code": completed.returncode, "actual_stdout_file": "stdout.txt", "actual_stderr_file": "stderr.txt", "actual_stdout_sha256": sha(completed.stdout), "actual_stderr_sha256": sha(completed.stderr), "checker_source_unchanged": checker.read_bytes() == source_bytes, "executed_snapshot_unchanged": snapshot.read_bytes() == source_bytes, "recorder_source_unchanged": wrapper.read_bytes() == wrapper_bytes, "proof_source_unchanged": proof_path.read_bytes() == proof_bytes, "result_file_exists": result_path.is_file(), "artifact_hashes": files}
    write_json(output / "execution.json", status)
    sys.stdout.buffer.write(completed.stdout)
    sys.stderr.buffer.write(completed.stderr)
    print(json.dumps({"execution_directory": str(output), "actual_return_code": completed.returncode, "execution_json_sha256": sha((output / "execution.json").read_bytes())}, sort_keys=True))
    return completed.returncode


if __name__ == "__main__":
    sys.exit(main())
