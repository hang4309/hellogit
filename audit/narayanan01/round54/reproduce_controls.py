#!/usr/bin/env python3
"""Replay four unchanged independently authored R54 scientific controls.

The execution fixture contains only the five pinned source files. Every
named control emits its complete rational ledger, which must match the
already sealed independent output byte for byte. These are fixed-core
and named-graph controls, not a proof by varying e or graph order.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = "audit/narayanan01/round54/issue_review/"
INPUTS = {
    "independent_issue_controls.py": "18bb190586789afb9d209749fb40e2a2d96b714b24f9f162d99011359e76c4e3",
    "allcore_v1_review/independent_allcore_check.py": "ca45273fe0e47914a556c9c09bfb416afe929c50f82f4442e7c8bdd856ddb90a",
    "case202_v1_review/independent_202_check.py": "20397d0db19ac2da06d555ed2e5093ade052928e8aed24c9530d7320626a3a6c",
    "long_v1_review/independent_long_check.py": "a7a71e59173dc08a65d2ddcf7a25bb2a1b7022d04ee4ecd3a87263f6e4c009f8",
    "case211_v2_review/independent_211_check.py": "afdb394f59037c5cd031e55c3cb700bfd15b419dd437b0c2e069211319987ff1",
}
CONTROLS = [
    ("01_312", "allcore_v1_review/independent_allcore_check.py",
     "allcore_v1_review/execution001/stdout.json",
     "1b26df0c347f48fdc30d7f45f4b31e9839a71ce12eeffcd0ce29518151998b55"),
    ("02_202", "case202_v1_review/independent_202_check.py",
     "case202_v1_review/execution001/stdout.json",
     "54e48ae816ee8b53606e69aab381b8a0136bde08d45ab36aa15f96b265df4729"),
    ("03_long", "long_v1_review/independent_long_check.py",
     "long_v1_review/execution002/stdout.json",
     "2e8eb6f5201c5a854696aed441aaf135c14d62c62478982a597aa243c0698414"),
    ("04_211", "case211_v2_review/independent_211_check.py",
     "case211_v2_review/execution001/stdout.json",
     "a498dd955c2dd706d2e74e750217b680359045b36a89d49f5771fa70efc438ae"),
]


def digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_json(p: Path, obj: object) -> None:
    p.open("x").write(json.dumps(obj, indent=2) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(Path(__file__).resolve(), out / "driver.py")
    fixture = out / "fixture"
    fixture.mkdir()
    expected_dir = out / "expected"
    expected_dir.mkdir()
    receipt = {
        "started_utc": utc(), "passed": False,
        "driver_sha256": digest(Path(__file__).resolve()),
        "python": sys.version, "source_inputs": {}, "expected_outputs": {},
        "records": [],
        "scope": "Four unchanged independent fixed-core/named-graph controls; no graph-to-Lean or main-conjecture claim.",
    }
    code = 1
    try:
        receipt["git_head"] = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        for relative, expected in INPUTS.items():
            source = ROOT / PREFIX / relative
            actual = digest(source)
            if actual != expected:
                raise ValueError("Independent scientific source changed: " + relative)
            target = fixture / PREFIX / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            receipt["source_inputs"][PREFIX + relative] = {
                "expected_sha256": expected, "actual_sha256": actual,
                "fixture_sha256": digest(target), "bytes": source.stat().st_size}
        for name, _, relative, expected in CONTROLS:
            source = ROOT / PREFIX / relative
            actual = digest(source)
            if actual != expected:
                raise ValueError("Sealed expected scientific output changed: " + relative)
            target = expected_dir / (name + ".stdout.json")
            shutil.copyfile(source, target)
            receipt["expected_outputs"][name] = {
                "path": PREFIX + relative, "sha256": actual,
                "bytes": source.stat().st_size}
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        for name, relative, _, expected in CONTROLS:
            argv = [sys.executable, str(fixture / PREFIX / relative)]
            start = utc()
            process = subprocess.run(argv, cwd=fixture, env=env, capture_output=True)
            stdout = out / (name + ".stdout.json")
            stderr = out / (name + ".stderr.txt")
            stdout.open("xb").write(process.stdout)
            stderr.open("xb").write(process.stderr)
            actual = digest(stdout)
            same = process.stdout == (expected_dir / (name + ".stdout.json")).read_bytes()
            record = {"name": name, "argv": argv, "cwd": str(fixture),
                      "started_utc": start, "completed_utc": utc(),
                      "returncode": process.returncode, "stdout_sha256": actual,
                      "stderr_sha256": digest(stderr), "expected_stdout_sha256": expected,
                      "stdout_byte_identical": same, "stderr_empty": not process.stderr}
            receipt["records"].append(record)
            write_json(out / (name + ".command.json"), record)
            if process.returncode or not same or process.stderr:
                raise ValueError("Scientific replay failed: " + name)
        post = {relative: digest(fixture / PREFIX / relative) for relative in INPUTS}
        receipt["post_execution_fixture_hashes"] = post
        if post != INPUTS:
            raise ValueError("A scientific source changed during execution.")
        receipt["passed"] = True
        code = 0
    except Exception as error:
        receipt["error"] = repr(error)
    finally:
        receipt["completed_utc"] = utc()
        write_json(out / "receipt.json", receipt)
    print(json.dumps({"passed": receipt["passed"],
                      "completed_control_count": len(receipt["records"]),
                      "source_input_count": len(INPUTS),
                      "byte_identical_outputs": sum(r["stdout_byte_identical"] for r in receipt["records"]),
                      "error": receipt.get("error"),
                      "receipt": str(out / "receipt.json")}, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
