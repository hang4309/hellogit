#!/usr/bin/env python3
"""Portable replay of the two already frozen R49 controls, with no graph parameters."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import argparse
import gzip
import json
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent


def now():
    return datetime.now(timezone.utc).isoformat()


def file_hash(path):
    h = sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def raw_hash(path, encoding):
    h = sha256()
    length = 0
    opener = gzip.open if encoding == "gzip" else open
    with opener(path, "rb") as stream:
        while chunk := stream.read(1 << 20):
            h.update(chunk)
            length += len(chunk)
    return h.hexdigest(), length


def save(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="reproduced_run", help="new output directory; must not already exist")
    args = parser.parse_args()
    destination = Path(args.output).resolve()
    if destination.exists():
        raise SystemExit(f"Refusing to overwrite existing output directory: {destination}")

    package = json.loads((ROOT / "package_manifest.json").read_text())
    for item in package["files"]:
        path = ROOT / item["path"]
        if file_hash(path) != item["sha256"] or path.stat().st_size != item["bytes"]:
            raise SystemExit(f"Package file does not match its recorded hash: {item['path']}")
    mapping = json.loads((ROOT / "archive_mapping.json").read_text())
    for item in mapping["files"]:
        observed_hash, observed_bytes = raw_hash(ROOT / item["archived_path"], item["encoding"])
        if observed_hash != item["original_sha256"] or observed_bytes != item["original_bytes"]:
            raise SystemExit(f"Lossless archive verification failed: {item['original_path']}")

    original = ROOT / "original_run"
    freeze = json.loads((original / "freeze.json").read_text())
    if file_hash(original / "verifier.py") != freeze["verifier_sha256"]:
        raise SystemExit("Frozen verifier hash mismatch")
    if file_hash(original / "input.json") != freeze["input_sha256"]:
        raise SystemExit("Frozen public input hash mismatch")
    destination.mkdir(parents=True)
    for name in ("verifier.py", "input.json", "freeze.json", "run_frozen.py"):
        shutil.copyfile(original / name, destination / name)
    shutil.copytree(original / "inputs", destination / "inputs")
    command = [sys.executable, "-u", str(destination / "verifier.py")]
    start = now()
    monotonic_start = time.monotonic()
    preflight = {
        "started_utc": start,
        "command": command,
        "cwd": str(destination),
        "driver_sha256": file_hash(Path(__file__)),
        "package_manifest_sha256": file_hash(ROOT / "package_manifest.json"),
        "original_execution_manifest_sha256": file_hash(original / "manifest.json"),
        "verifier_sha256": freeze["verifier_sha256"],
        "input_sha256": freeze["input_sha256"],
        "all_archived_original_payloads_verified": True,
        "repository_or_git_access_required": False,
        "only_controls": freeze["only_controls"],
        "parameter_overrides_supported": False,
        "python_version": sys.version,
    }
    save(destination / "reproduction_preflight.json", preflight)
    print(json.dumps({"event": "portable_reproduction_started", "started_utc": start,
                      "verifier_sha256": freeze["verifier_sha256"], "output": str(destination)}), flush=True)
    with (destination / "stdout.txt").open("wb") as stdout, (destination / "stderr.txt").open("wb") as stderr:
        process = subprocess.run(command, cwd=destination, stdout=stdout, stderr=stderr)

    comparisons = []
    for item in mapping["files"]:
        name = item["original_path"]
        if name.startswith("A/") or name.startswith("B/") or name == "README.md":
            path = destination / name
            actual = file_hash(path) if path.exists() else None
            comparisons.append({"path": name, "expected_original_sha256": item["original_sha256"],
                                "reproduced_sha256": actual, "exact_match": actual == item["original_sha256"]})
    summary_equal = False
    if (destination / "summary.json").exists():
        old_summary = json.loads((original / "summary.json").read_text())
        new_summary = json.loads((destination / "summary.json").read_text())
        old_summary.pop("elapsed_seconds", None)
        new_summary.pop("elapsed_seconds", None)
        summary_equal = old_summary == new_summary
    all_exact = all(item["exact_match"] for item in comparisons)
    receipt = {
        **preflight,
        "finished_utc": now(),
        "elapsed_seconds": time.monotonic() - monotonic_start,
        "exit_code": process.returncode,
        "stdout_sha256": file_hash(destination / "stdout.txt"),
        "stderr_sha256": file_hash(destination / "stderr.txt"),
        "stderr_bytes": (destination / "stderr.txt").stat().st_size,
        "all_scientific_output_files_byte_identical": all_exact,
        "summary_equal_except_runtime": summary_equal,
        "scientific_output_comparisons": comparisons,
        "comparison_scope": "Every A/ and B/ artifact and the result README are compared byte-for-byte to original recorded payload hashes; the overall summary is compared after removing elapsed_seconds only. Raw logs are preserved but have new execution timestamps.",
    }
    save(destination / "reproduction_receipt.json", receipt)
    files = []
    for path in sorted(destination.rglob("*")):
        if path.is_file():
            files.append({"path": str(path.relative_to(destination)), "bytes": path.stat().st_size, "sha256": file_hash(path)})
    save(destination / "reproduction_manifest.json", {"files": files, "receipt": "reproduction_receipt.json"})
    print(json.dumps({"event": "portable_reproduction_finished", "exit_code": process.returncode,
                      "all_scientific_output_files_byte_identical": all_exact,
                      "summary_equal_except_runtime": summary_equal,
                      "receipt": str(destination / "reproduction_receipt.json")}), flush=True)
    return process.returncode or (0 if all_exact and summary_equal else 2)


if __name__ == "__main__":
    raise SystemExit(main())
