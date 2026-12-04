#!/usr/bin/env python3
"""Replay frozen R53 named columns and the fixed-core incidence control.

The independent and drafter controls use the same e=28 family with different
vertex labels and long receiver choices. No graph-order/length sweep occurs.
Original checker bytes and expected scientific outputs remain unchanged.
"""
from pathlib import Path
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FROZEN = {
    "core_geometry/DRAFT_ONE_CORE_C4_V1.md":
        "f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca",
    "core_geometry/check_named_e28.py":
        "8aed923985ed5ceaac05ddd50cfc70e53c69fee0b2adc425bf814d1686e216cf",
    "core_geometry/check_named_e28.stdout.json":
        "240a5afdac96b88882bd77c456f17b721e645c71a06c41ca3f33134ab66c8a07",
    "core_geometry/named_e28_full_ledgers.json":
        "e0c133bc85835e0d50d6239eda345e61ba4548656a936ac3c41f24435747ea67",
    "issue_review/draft_review/check_v1_named_graph.py":
        "e4e50a6029823d1abc71eed0e8efed656ba9b651368d9c697b85fa2ecf7d080c",
    "issue_review/draft_review/draft_v1_reviewed.md":
        "f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca",
    "issue_review/draft_review/execution001/stdout.json":
        "2ecc2c58b7b9ac7a2456c348f13afb0b411125d4c34f565f4b178b1bd8633ce5",
    "issue_review/draft_review/further_handoffs/check_fixed_core_independently.py":
        "a09d7da646a3d0e53bf0934376b293451d48aa55298608e50929e2cdd888f31f",
    "issue_review/draft_review/further_handoffs/core_execution001/stdout.json":
        "fe5797beb787107f5fdb6a252fb813edd75a7cdf9db41ef695312f007b96e125",
    "root_classification/DRAFT_GENERAL_SHORT_CLASSIFICATION.md":
        "63238ee48cd3afa58cefbc928f58286eb3b439906d78ce2d2ff26aaca4ed2acb",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    started = utc()
    integrity = {
        name: {"expected": expected, "actual": sha(HERE / name)}
        for name, expected in FROZEN.items()
    }
    (out / "frozen_inputs.json").write_text(json.dumps(integrity, indent=2) + "\n")
    if any(row["expected"] != row["actual"] for row in integrity.values()):
        raise SystemExit("Frozen R53 named-control input mismatch")

    fixture = out / "fixture"
    fixture_round = fixture / "audit/narayanan01/round53"
    for name in FROZEN:
        if name.endswith(".py") or name.endswith(".md"):
            target = fixture_round / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(HERE / name, target)
            if sha(target) != FROZEN[name]:
                raise SystemExit("Checker/source changed while snapshotting")

    controls = (
        ("independent_e28_complete_columns",
         "issue_review/draft_review/check_v1_named_graph.py",
         "issue_review/draft_review/execution001/stdout.json"),
        ("drafter_e28_complete_columns", "core_geometry/check_named_e28.py",
         "core_geometry/check_named_e28.stdout.json"),
        ("independent_fixed_twelve_core",
         "issue_review/draft_review/further_handoffs/check_fixed_core_independently.py",
         "issue_review/draft_review/further_handoffs/core_execution001/stdout.json"),
    )
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    records = []
    passed = True
    for label, script, expected_file in controls:
        argv = [sys.executable, str(fixture_round / script)]
        run_started = utc()
        proc = subprocess.run(argv, cwd=fixture, env=env, capture_output=True)
        stdout = out / (label + ".stdout.json")
        stderr = out / (label + ".stderr.txt")
        stdout.write_bytes(proc.stdout)
        stderr.write_bytes(proc.stderr)
        equal = proc.returncode == 0 and proc.stdout == (HERE / expected_file).read_bytes()
        record = {
            "label": label, "argv": argv, "cwd": str(fixture),
            "started_utc": run_started, "completed_utc": utc(),
            "returncode": proc.returncode,
            "script_sha256": sha(fixture_round / script),
            "stdout_sha256": sha(stdout), "stderr_sha256": sha(stderr),
            "expected_output_sha256": FROZEN[expected_file],
            "scientific_output_byte_identical": equal,
        }
        if label == "drafter_e28_complete_columns" and proc.returncode == 0:
            generated = fixture_round / "core_geometry/named_e28_full_ledgers.json"
            copied = out / "drafter_e28_full_ledgers.json"
            shutil.copyfile(generated, copied)
            record["full_ledger_sha256"] = sha(copied)
            record["full_ledger_byte_identical"] = (
                copied.read_bytes() == (HERE / "core_geometry/named_e28_full_ledgers.json").read_bytes()
            )
            equal = equal and record["full_ledger_byte_identical"]
        records.append(record)
        passed = passed and equal
        if not equal:
            print(proc.stderr.decode(errors="replace"), file=sys.stderr)
            break

    receipt = {
        "started_utc": started, "completed_utc": utc(),
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "driver_sha256": sha(Path(__file__).resolve()),
        "passed": passed, "records": records, "frozen_inputs": integrity,
        "named_long_length": 28,
        "complete_receivers_per_graph_control": 3,
        "scope": "Independent and drafter realizations of one named e=28 family, with different long receivers; plus the exact fixed 12-core incidence control. No varied graph order or long length; no unbounded theorem inferred from sampling.",
    }
    (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"passed": passed, "controls": len(records),
                      "scientific_output_sha256": [r["stdout_sha256"] for r in records]}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
