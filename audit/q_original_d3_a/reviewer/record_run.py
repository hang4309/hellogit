#!/usr/bin/env python3
"""Capture the actual independent run; refuse any overwrite."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--script", required=True)
    p.add_argument("--repo", required=True)
    p.add_argument("--proof", required=True)
    p.add_argument("--run", required=True)
    a = p.parse_args()
    run = Path(a.run)
    run.mkdir(parents=True, exist_ok=False)
    script = Path(a.script)
    before = script.read_bytes()
    (run / "script.before.py").write_bytes(before)
    argv = [sys.executable, str(script), "--repo", a.repo, "--proof", a.proof,
            "--output", str(run / "observations.json")]
    receipt = {"argv": argv, "started_utc": datetime.now(timezone.utc).isoformat(),
               "script_sha256_before": sha(before), "proof_sha256_before": sha(Path(a.proof).read_bytes()),
               "recorder_sha256": sha(Path(__file__).read_bytes())}
    with (run / "stdout.txt").open("wb") as out, (run / "stderr.txt").open("wb") as err:
        completed = subprocess.run(argv, stdout=out, stderr=err, check=False)
    receipt.update({"ended_utc": datetime.now(timezone.utc).isoformat(), "exit_code": completed.returncode,
                    "script_sha256_after": sha(script.read_bytes()),
                    "proof_sha256_after": sha(Path(a.proof).read_bytes()),
                    "stdout_sha256": sha((run / "stdout.txt").read_bytes()),
                    "stderr_sha256": sha((run / "stderr.txt").read_bytes())})
    result = run / "observations.json"
    receipt["result_sha256"] = sha(result.read_bytes()) if result.exists() else None
    (run / "execution.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))
    sys.exit(completed.returncode)


if __name__ == "__main__":
    main()
