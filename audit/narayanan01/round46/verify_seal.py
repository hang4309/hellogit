#!/usr/bin/env python3
"""Verify published bytes and the one lossless archive; not a mathematical proof."""
from pathlib import Path
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
entries = (HERE / "SHA256SUMS.txt").read_text().splitlines()
assert entries, "Empty seal"
seen = set()
for line in entries:
    expected, name = line.split("  ", 1)
    assert name not in seen, (name, "duplicate seal entry")
    seen.add(name)
    path = ROOT / name
    assert path.is_file(), (name, "missing artifact")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    assert actual == expected, (name, "hash mismatch", actual, expected)
all_evidence = {str(p.relative_to(ROOT)) for p in HERE.rglob("*")
                if p.is_file() and p.name != "SHA256SUMS.txt"}
assert all_evidence <= seen, ("Unsealed R46 artifact", sorted(all_evidence - seen))
mapping = json.loads((HERE / "r46_archive_mapping.json").read_text())
assert hashlib.sha256((HERE / "r46_fresh_manifest.json").read_bytes()).hexdigest() == mapping["manifest_sha256"]
for item in mapping["archived"]:
    data = (HERE / item["archived_path"]).read_bytes()
    if item["kind"] == "lossless_gzip":
        assert hashlib.sha256(data).hexdigest() == item["archive_sha256"]
        data = gzip.decompress(data)
        expected = item["uncompressed_sha256"]
    else:
        expected = item["sha256"]
    assert hashlib.sha256(data).hexdigest() == expected, item["original_path"]
raw = gzip.decompress((HERE / "r46_fresh_ledger.json.gz").read_bytes())
ledger = json.loads(raw)
target = ledger["named_target_ledger"]
assert target["formal_slot_count"] == len(target["inverse_slots"]) == 20
assert len(ledger["complete_actual_inverse_row_ledgers"]) == 8
assert len(ledger["selected_row_ids"]) == 2
print(json.dumps({"sealed_files_verified": len(entries),
    "uncompressed_ledger_sha256": hashlib.sha256(raw).hexdigest(),
    "formal_direction_slots": 20, "actual_inverse_rows": 8, "selected_rows": 2,
    "scope": "Byte integrity, lossless archiving and archived record structure only; no new numerical or infinite proof."}, indent=2))
