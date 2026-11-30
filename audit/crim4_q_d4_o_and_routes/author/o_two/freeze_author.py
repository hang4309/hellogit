#!/usr/bin/env python3
"""Seal author text and byte bindings; does not certify mathematics."""
import hashlib
import json
from pathlib import Path

root = Path.cwd()
out = root / 'frozen'
out.mkdir(exist_ok=False)

def digest(data):
    return hashlib.sha256(data).hexdigest()

name = 'CRIM4_Q_D4_O_TWO_REDUCTION.md'
body = (root / name).read_bytes()
(out / name).write_bytes(body)

inputs = [
    'CRIM4_COMPOSITION_GAME.md',
    'crim4_family_automaton_check.py',
    'CRIM4_Q_FOUR_LEFT_BASE_D3.md',
    'CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
    'CRIM4_Q_D4_O_TERMINAL_REPLY.md',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
]
source_manifest = json.loads((root / 'accepted' / 'manifest.json').read_text())
by_name = {Path(item['path']).name: item for item in source_manifest}
frozen_inputs = []
(out / 'accepted').mkdir()
for filename in inputs:
    data = (root / 'accepted' / filename).read_bytes()
    actual_hash = digest(data)
    assert actual_hash == by_name[filename]['sha256']
    (out / 'accepted' / filename).write_bytes(data)
    frozen_inputs.append({'file': 'accepted/' + filename,
                          'sha256': actual_hash,
                          'source': by_name[filename]})

evidence = []
for run_name in ('run_01', 'run_02', 'run_03'):
    run = root / run_name
    status = json.loads((run / 'status.json').read_text())
    assert status['returncode'] == 0
    for path in sorted(run.iterdir()):
        if path.is_file():
            evidence.append({'file': str(path.relative_to(root)),
                             'sha256': digest(path.read_bytes())})
for filename in ('capture.py', 'freeze_author.py'):
    evidence.append({'file': filename,
                     'sha256': digest((root / filename).read_bytes())})

diagnostic = root / 'right_coauthor' / 'frozen' / 'RIGHT_CANDIDATE_DIAGNOSTIC.md'
diagnostic_hash = digest(diagnostic.read_bytes())
assert diagnostic_hash == '9fdb894a6d4bcbb34051e328da30ece332021f96fa9e90658004dd4a755ca0a1'
(out / diagnostic.name).write_bytes(diagnostic.read_bytes())

manifest = {
    'role': 'Author only; independent review and fresh verification pending',
    'repository_revision': '629f24039300527772a9952a8ee9517f85623701',
    'mathematical_object': {'file': name, 'sha256': digest(body)},
    'scope': ['O value two remains open', 'O1=2', 'O>=2 at odd d>=3',
              'common zero-merge child avoids two',
              'ten pointwise and nine full-domain residual conditions',
              'short candidate K1 is not two'],
    'accepted_inputs': frozen_inputs,
    'prior_actual_runs': evidence,
    'separate_coauthor_diagnostic': {
        'file': diagnostic.name, 'sha256': diagnostic_hash,
        'role': 'bounded diagnostic, not independent review',
        'core_reduction_depends_on_diagnostic_inventory': False},
    'sealing_run': 'run_04; actual stdout/stderr/status retained after this script exits'
}
(out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(json.dumps({'object': str(out / name), 'sha256': digest(body),
                  'manifest': str(out / 'manifest.json'),
                  'verdict': 'none: author sealing only'}, indent=2))
