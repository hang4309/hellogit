#!/usr/bin/env python3
"""Seal an editorial revision without repeating mathematical execution."""
import hashlib
import json
from pathlib import Path

root = Path.cwd()
out = root / 'frozen_revision1'
out.mkdir(exist_ok=False)
name = 'CRIM4_Q_D4_O_TWO_REDUCTION.md'

def sha(data):
    return hashlib.sha256(data).hexdigest()

previous = (root / 'frozen' / name).read_bytes()
assert sha(previous) == '09704d9cbea968ded76eea1fdc2d21b22f5a554f3be3d354a977153479508574'
manifest = json.loads((root / 'frozen' / 'manifest.json').read_text())
body = (root / name).read_bytes()
(out / name).write_bytes(body)
(out / 'accepted').mkdir()
for item in manifest['accepted_inputs']:
    source = root / 'frozen' / item['file']
    data = source.read_bytes()
    assert sha(data) == item['sha256']
    (out / item['file']).write_bytes(data)
diagnostic = manifest['separate_coauthor_diagnostic']
data = (root / 'frozen' / diagnostic['file']).read_bytes()
assert sha(data) == diagnostic['sha256']
(out / diagnostic['file']).write_bytes(data)
manifest['revision'] = 1
manifest['previous_author_object'] = {
    'file': str(root / 'frozen' / name), 'sha256': sha(previous),
    'preserved': True,
    'changes': 'scoped J^O symbol; d=3 opening status; evidence boundary only'
}
manifest['mathematical_object'] = {'file': name, 'sha256': sha(body)}
manifest['mathematical_execution_repeated_for_revision'] = False
for path in sorted((root / 'run_04').iterdir()):
    if path.is_file():
        manifest['prior_actual_runs'].append({
            'file': str(path.relative_to(root)), 'sha256': sha(path.read_bytes())})
manifest['prior_actual_runs'].append({
    'file': 'freeze_revision1.py',
    'sha256': sha((root / 'freeze_revision1.py').read_bytes())})
manifest['sealing_run'] = 'run_05; actual stdout/stderr/status retained after this script exits'
(out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(json.dumps({'object': str(out / name), 'sha256': sha(body),
                  'manifest': str(out / 'manifest.json'),
                  'previous_sha256': sha(previous),
                  'verdict': 'none: author editorial revision only'}, indent=2))
