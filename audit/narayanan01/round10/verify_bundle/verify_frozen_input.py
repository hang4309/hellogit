#!/usr/bin/env python3
"""Verify the supplied anchor before reading any manifest member contents."""
import hashlib
import json
from pathlib import Path
import re
import sys

REPO = Path('/workspace/scratch/narayanan-round3-20261201/open-math-research')
MANIFEST = REPO / 'audit/narayanan01/round10/REVIEW_INPUT_SHA256SUMS.txt'
ANCHOR = '257a0c53e339522c2548188db737ed95afd950eda978c0c9e03b208fa86a2c32'
EXPECTED_COUNT = 125


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest_bytes = MANIFEST.read_bytes()
actual_anchor = hashlib.sha256(manifest_bytes).hexdigest()
if actual_anchor != ANCHOR:
    print(json.dumps({'anchor': 'FAIL', 'expected': ANCHOR, 'actual': actual_anchor}, indent=2))
    sys.exit(1)

entries = []
seen = set()
for number, line in enumerate(manifest_bytes.decode('utf-8').splitlines(), 1):
    if not line:
        continue
    match = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
    if not match:
        raise ValueError(f'Malformed manifest line {number}')
    expected, relative = match.groups()
    if relative in seen:
        raise ValueError(f'Duplicate manifest path {relative}')
    seen.add(relative)
    path = REPO / relative
    if not path.resolve().is_relative_to(REPO.resolve()):
        raise ValueError(f'Out-of-repository path {relative}')
    actual = digest(path) if path.is_file() else None
    entries.append({'path': relative, 'expected_sha256': expected, 'actual_sha256': actual, 'pass': actual == expected})

result = {
    'scope': 'Frozen review-input manifest and every listed member only',
    'manifest_path': str(MANIFEST.relative_to(REPO)),
    'expected_anchor_sha256': ANCHOR,
    'actual_anchor_sha256': actual_anchor,
    'anchor_pass': actual_anchor == ANCHOR,
    'expected_entries': EXPECTED_COUNT,
    'actual_entries': len(entries),
    'entries': entries,
    'pass': len(entries) == EXPECTED_COUNT and all(row['pass'] for row in entries),
}
print(json.dumps(result, indent=2, ensure_ascii=False))
sys.exit(0 if result['pass'] else 1)
