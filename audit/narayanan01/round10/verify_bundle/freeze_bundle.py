#!/usr/bin/env python3
"""Seal existing verifier evidence; does not rerun any verification or diagnostic."""
import datetime
import hashlib
import json
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent
MANIFEST = BUNDLE / 'SHA256SUMS.txt'
FREEZE = BUNDLE / 'FREEZE.json'
if MANIFEST.exists() or FREEZE.exists():
    raise FileExistsError('This bundle already has a seal; refusing to overwrite')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

freeze = {
    'frozen_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'verdict': 'Mechanical publication acceptance with four disclosed P2 archived-link failures; not an unconditional all-checks pass',
    'scope': 'Mechanical publication only, not mathematical proof, novelty, external peer review, Lean or CI certification',
    'review_input_manifest_sha256': '257a0c53e339522c2548188db737ed95afd950eda978c0c9e03b208fa86a2c32',
    'report': 'report.md',
    'report_sha256': digest(BUNDLE / 'report.md'),
    'seal_manifest': 'SHA256SUMS.txt',
    'manifest_scope': 'All files in this verifier bundle except SHA256SUMS.txt itself; paths relative to bundle root',
    'public_command_count': 3,
    'public_command_runs': 'public_commands.results.json',
    'static_result': 'static_publication.results.json',
    'static_result_overall_boolean': False,
    'unresolved_archive_links': 4,
    'no_further_check_rerun_after_disposition': True,
}
FREEZE.write_text(json.dumps(freeze, indent=2, ensure_ascii=False) + '\n')
files = sorted(path for path in BUNDLE.rglob('*') if path.is_file() and path != MANIFEST)
MANIFEST.write_text(''.join(f'{digest(path)}  {path.relative_to(BUNDLE).as_posix()}\n' for path in files))
print(json.dumps({
    'report_path': str(BUNDLE / 'report.md'),
    'report_sha256': digest(BUNDLE / 'report.md'),
    'manifest_path': str(MANIFEST),
    'manifest_sha256': digest(MANIFEST),
    'manifest_entries': len(files),
}, indent=2))
