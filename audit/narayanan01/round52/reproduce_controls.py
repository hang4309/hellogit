#!/usr/bin/env python3
"""Replay the two fixed independent R52 graph controls, with frozen inputs."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
FROZEN = {
    "issue_review/check_r52_draft001.py":
        "78dcbd6c61130c6b025e01f2363ab905809af7fd33a1a62dd2c7988822359940",
    "issue_review/r52_draft001.stdout.json":
        "7bf4338b5e6eea9eb638571772ee74b04d24b5a6aacba9ac466cd3bbf0fdca95",
    "issue_review/check_two_circle_v2.py":
        "e161f5edb24df723aa5026dec815487776902f4cc8e6bde762a1f0504b8e6877",
    "issue_review/two_circle_v2.stdout.json":
        "cd1dd4b62521c36611593666057c3cd75458010913038a880538e56e6c94208b",
    "checkpoint/manuscript_reviewed.md":
        "c79cb2e6e9b9e72b37ff7e812dab53c24fcdc3c4ed8ec681261d971a28ae0294",
    "mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md":
        "138302fd6db6e0e6edce3777cdc936293b8b340f40dfc56b3e9cc606f296767a",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    integrity = {
        name: {"expected": expected, "actual": sha(HERE / name)}
        for name, expected in FROZEN.items()
    }
    (out / "frozen_inputs.json").write_text(json.dumps(integrity, indent=2) + "\n")
    if any(x["expected"] != x["actual"] for x in integrity.values()):
        raise SystemExit("Frozen independent control input mismatch")

    fixture = out / "fixture"
    review = fixture / "audit/narayanan01/round52/issue_review"
    review.mkdir(parents=True)
    (fixture / "research").mkdir()
    # Reconstruct precisely the reviewed fixture, without altering current files
    # or either independently authored checker. This is not a new graph/profile.
    shutil.copyfile(
        HERE / "checkpoint/manuscript_reviewed.md",
        fixture / "research/NARAYANAN_01_ROUND52.md",
    )
    draft_dir = fixture / "audit/narayanan01/round52/mixed_geometry"
    draft_dir.mkdir()
    shutil.copyfile(
        HERE / "mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md",
        draft_dir / "DRAFT_ORDINARY_C4_ONE_LONG_V2.md",
    )
    for name in ("check_r52_draft001.py", "check_two_circle_v2.py"):
        shutil.copyfile(HERE / "issue_review" / name, review / name)

    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    records = []
    passed = True
    for label, script, expected_file in (
        ("n190_one_receiver", "check_r52_draft001.py", "r52_draft001.stdout.json"),
        ("e38_two_receivers", "check_two_circle_v2.py", "two_circle_v2.stdout.json"),
    ):
        argv = [sys.executable, str(review / script)]
        result = subprocess.run(argv, cwd=fixture, env=env, capture_output=True)
        stdout = out / (label + ".stdout.json")
        stderr = out / (label + ".stderr.txt")
        stdout.write_bytes(result.stdout)
        stderr.write_bytes(result.stderr)
        equal = result.returncode == 0 and result.stdout == (
            HERE / "issue_review" / expected_file
        ).read_bytes()
        records.append({
            "label": label,
            "argv": argv,
            "cwd": str(fixture),
            "returncode": result.returncode,
            "script_sha256": sha(review / script),
            "stdout_sha256": sha(stdout),
            "stderr_sha256": sha(stderr),
            "expected_output_sha256": sha(HERE / "issue_review" / expected_file),
            "scientific_output_byte_identical": equal,
        })
        passed = passed and equal
        if not equal:
            print(result.stderr.decode(errors="replace"), file=sys.stderr)
            break

    receipt = {
        "git_head": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip(),
        "passed": passed,
        "records": records,
        "frozen_inputs": integrity,
        "named_graph_count": 2,
        "physical_columns": 3,
        "scope": (
            "One N=190 complete receiver and two e=38 complete receivers, "
            "reproducing prior independent controls exactly. "
            "No graph-order sweep and no proof by finite extrapolation."
        ),
    }
    (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({
        "passed": passed,
        "controls": len(records),
        "output_hashes": [r["stdout_sha256"] for r in records],
    }, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

