#!/usr/bin/env python3
"""Replay only the named N=52 control and compare every scientific byte."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "witness/control.py"
EXPECTED_SCRIPT = "c92aa680289c3971e81db0373be54647396ea5a774aea96cb0714f779097880e"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    out = args.output.resolve()
    assert not out.exists(), "Use a new output directory; never overwrite evidence"
    assert sha(SCRIPT) == EXPECTED_SCRIPT, "Frozen control source changed"
    original = HERE / "witness/control_N52"
    expected = json.loads((original / "receipt.json").read_text())
    assert expected["source_sha256"] == EXPECTED_SCRIPT
    for item in expected["files"]:
        path = original / item["path"]
        assert path.stat().st_size == item["bytes"] and sha(path) == item["sha256"], item
    out.mkdir(parents=True)
    shutil.copy2(SCRIPT, out / "control.py")
    command = [sys.executable, str(out / "control.py")]
    begin = datetime.now(timezone.utc).isoformat()
    run = subprocess.run(command, cwd=out, capture_output=True)
    end = datetime.now(timezone.utc).isoformat()
    (out / "stdout.txt").write_bytes(run.stdout)
    (out / "stderr.txt").write_bytes(run.stderr)
    record = {"command": command, "started_utc": begin, "ended_utc": end,
              "returncode": run.returncode, "source_sha256": EXPECTED_SCRIPT,
              "single_input_N": 52, "comparisons": []}
    (out / "replay_receipt.json").write_text(json.dumps(record, indent=2) + "\n")
    if run.returncode:
        raise SystemExit(run.returncode)
    for item in expected["files"]:
        actual = out / "control_N52" / item["path"]
        actual_sha = sha(actual)
        comparison = {"path": item["path"], "expected_sha256": item["sha256"],
                      "actual_sha256": actual_sha,
                      "byte_identical": actual_sha == item["sha256"]}
        record["comparisons"].append(comparison)
        assert comparison["byte_identical"], comparison
    record["all_scientific_files_byte_identical"] = True
    (out / "replay_receipt.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
