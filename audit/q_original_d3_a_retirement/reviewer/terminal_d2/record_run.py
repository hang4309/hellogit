#!/usr/bin/env python3
"""Preserve one actual run, including failure; refuse replacement."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    for name in ["script", "repo", "proof", "run"]:
        parser.add_argument("--" + name, required=True)
    args = parser.parse_args()
    dest = Path(args.run)
    dest.mkdir(parents=True, exist_ok=False)
    script, proof = Path(args.script), Path(args.proof)
    initial = script.read_bytes()
    (dest / "script.before.py").write_bytes(initial)
    argv = [sys.executable, str(script), "--repo", args.repo, "--proof", str(proof),
            "--output", str(dest / "observations.json")]
    record = {"argv": argv, "started_utc": datetime.now(timezone.utc).isoformat(),
              "script_sha256_before": digest(initial), "proof_sha256_before": digest(proof.read_bytes()),
              "recorder_sha256": digest(Path(__file__).read_bytes())}
    with (dest / "stdout.txt").open("wb") as stdout, (dest / "stderr.txt").open("wb") as stderr:
        run = subprocess.run(argv, stdout=stdout, stderr=stderr, check=False)
    record.update({"ended_utc": datetime.now(timezone.utc).isoformat(), "exit_code": run.returncode,
                   "script_sha256_after": digest(script.read_bytes()), "proof_sha256_after": digest(proof.read_bytes()),
                   "stdout_sha256": digest((dest / "stdout.txt").read_bytes()),
                   "stderr_sha256": digest((dest / "stderr.txt").read_bytes())})
    result = dest / "observations.json"
    record["result_sha256"] = digest(result.read_bytes()) if result.is_file() else None
    (dest / "execution.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))
    sys.exit(run.returncode)


if __name__ == "__main__":
    main()
