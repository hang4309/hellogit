#!/usr/bin/env python3
"""Verify R47 published bytes and lossless archive structure, not the theorem."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

lines = (HERE / "SHA256SUMS.txt").read_text().splitlines()
assert lines, "Empty seal"
names = set()
for line in lines:
    expected, name = line.split("  ", 1)
    assert name not in names, ("Duplicate seal entry", name)
    names.add(name)
    assert digest((ROOT / name).read_bytes()) == expected, ("Changed bytes", name)
evidence = {str(p.relative_to(ROOT)) for p in HERE.rglob("*")
            if p.is_file() and p.name != "SHA256SUMS.txt"}
assert evidence <= names, ("Unsealed evidence", sorted(evidence - names))

implementation = json.loads((HERE / "lean_implementation_archive.json").read_text())
assert digest((HERE / "lean_implementation_manifest.txt").read_bytes()) == implementation["manifest_sha256"]
fresh = json.loads((HERE / "fresh_lean/archive_mapping.json").read_text())
assert digest((HERE / "fresh_lean/manifest.sha256.json").read_bytes()) == fresh["manifest_sha256"]
for mapping in (implementation, fresh):
    for entry in mapping["entries"]:
        if entry["kind"] == "reproducible_binary_not_archived":
            assert entry["archived"] is None
            continue
        assert digest((ROOT / entry["archived"]).read_bytes()) == entry["sha256"], entry["original"]

control = HERE / "fresh_control"
mapping = json.loads((control / "archive_mapping.json").read_text())
assert digest((control / "manifest.sha256.json").read_bytes()) == mapping["original_manifest_sha256"]
for entry in mapping["entries"]:
    if entry["kind"] == "pinned_repository_original":
        data = subprocess.check_output(["git", "show", entry["pinned_object"]], cwd=ROOT)
    else:
        data = (control / entry["archived"]).read_bytes()
        if entry["kind"] == "lossless_gzip":
            data = gzip.decompress(data)
    assert digest(data) == entry["sha256"], entry["original"]

raw = gzip.decompress((control / "finite_control.ledger.json.gz").read_bytes())
assert digest(raw) == mapping["ledger_uncompressed_sha256"]
ledger = json.loads(raw)
summary = ledger["summary"]
assert len(ledger["ALL_formal_inverse_slots"]) == summary["formal_inverse_slots"]
assert len(ledger["ALL_actual_inverse_rows"]) == summary["structurally_legal_actual_directed_rows"]
ci = HERE / "remote_ci"
runs = json.loads((ci / "proof_head_runs.json").read_text())
logs = json.loads((ci / "log_manifest.json").read_text())
assert runs["proof_head"] == logs["proof_head"]
assert len(runs["runs"]) == len(logs["logs"]) == 4
for run in runs["runs"]:
    assert run["head_sha"] == runs["proof_head"]
    assert run["status"] == "completed" and run["conclusion"] == "success"
    for job in run["jobs"]:
        assert job["status"] == "completed" and job["conclusion"] == "success"
        assert all(s["status"] == "completed" and s["conclusion"] == "success" for s in job["steps"])
for entry in logs["logs"]:
    zipped = (ci / entry["archive"]).read_bytes()
    assert digest(zipped) == entry["archive_sha256"]
    decoded = gzip.decompress(zipped)
    assert digest(decoded) == entry["decoded_sha256"]
    assert len(decoded) == entry["decoded_utf8_bytes"]
    assert runs["proof_head"] in decoded.decode()
print(json.dumps({"sealed_files_verified": len(names),
    "uncompressed_ledger_sha256": digest(raw),
    "formal_direction_slots": summary["formal_inverse_slots"],
    "actual_inverse_rows": summary["structurally_legal_actual_directed_rows"],
    "changed_rows": summary["changed_actual_directed_rows"],
    "successful_ci_runs_with_complete_logs": 4,
    "scope": "Byte integrity, lossless archive and stored-record structure only; no new graph computation or infinite proof."}, indent=2))
