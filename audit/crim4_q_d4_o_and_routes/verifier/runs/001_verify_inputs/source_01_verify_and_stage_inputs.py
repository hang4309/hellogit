#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD = '629f24039300527772a9952a8ee9517f85623701'
TARGET = pathlib.Path('/workspace/scratch/e844b1884790/q30_o_author/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md')
EXPECT = '50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
OLD = {
    'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md': 'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
    'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
}

def sha(data): return hashlib.sha256(data).hexdigest()

target = TARGET.read_bytes()
assert sha(target) == EXPECT, {'target': str(TARGET), 'expected': EXPECT, 'actual': sha(target)}
actual_head = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', 'HEAD'], text=True).strip()
assert actual_head == HEAD, {'expected_head': HEAD, 'actual_head': actual_head}
out = ROOT / 'inputs'
out.mkdir(exist_ok=False)
(out / TARGET.name).write_bytes(target)
provenance = [{'source': str(TARGET), 'local': str(out / TARGET.name), 'sha256': sha(target), 'match': True}]
for path, expected in OLD.items():
    data = subprocess.check_output(['git', '-C', str(REPO), 'show', HEAD + ':' + path])
    actual = sha(data)
    assert actual == expected, {'path': path, 'expected': expected, 'actual': actual}
    local = out / pathlib.Path(path).name
    local.write_bytes(data)
    provenance.append({'source': HEAD + ':' + path, 'local': str(local), 'sha256': actual, 'match': True})
(ROOT / 'input_provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')
print(json.dumps({'head': actual_head, 'inputs': provenance}, indent=2))
print('\n=== VERIFIED TARGET TEXT ===\n')
print(target.decode())
