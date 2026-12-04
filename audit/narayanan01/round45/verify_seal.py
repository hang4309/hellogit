#!/usr/bin/env python3
"""Verify the R45 publication bytes and lossless archive; no mathematical verdict."""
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
all_evidence = {str(path.relative_to(ROOT)) for path in HERE.rglob("*")
                if path.is_file() and path.name != "SHA256SUMS.txt"}
assert all_evidence <= seen, ("Unsealed round-45 evidence", sorted(all_evidence - seen))
raw = gzip.decompress((HERE / "r45_fresh_block_ledger.jsonl.gz").read_bytes())
manifest = json.loads((HERE / "r45_fresh_manifest.json").read_text())
expected = manifest["artifact_hashes"]["r45_fresh_block_ledger.jsonl"]["sha256"]
assert hashlib.sha256(raw).hexdigest() == expected, "Uncompressed original ledger changed"
records = [json.loads(line) for line in raw.splitlines()]
assert len(records) == 4988
assert sum(record["directions"] for record in records) == 9976
print(json.dumps({"sealed_files_verified": len(entries), "uncompressed_ledger_sha256": expected,
                  "block_records": len(records), "direction_incidences": 9976,
                  "scope": "Byte integrity and lossless archive structure only; not a proof or new computation."}, indent=2))
