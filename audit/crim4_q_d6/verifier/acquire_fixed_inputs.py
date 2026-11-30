from pathlib import Path
import ast
import hashlib
import json
import subprocess

ROOT = Path('/workspace/scratch/ed9e1de5dec9/d6_verify')
REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
COMMIT = '6eacee8f915d56d170e84354bb65e81f395f6e90'
AUX = Path('/workspace/scratch/ed9e1de5dec9/d6_support_author/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md')
AUX_SHA = '45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de'
FILES = [
    'research/CRIM4_COMPOSITION_GAME.md',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
    'research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md',
    'research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',
    'research/crim4_family_automaton_check.py',
]

ROOT.mkdir(parents=True, exist_ok=True)
aux_bytes = AUX.read_bytes()
assert hashlib.sha256(aux_bytes).hexdigest() == AUX_SHA
frozen = ROOT / 'frozen_inputs'
frozen.mkdir(exist_ok=True)
(frozen / AUX.name).write_bytes(aux_bytes)
manifest = {'accepted_commit': COMMIT, 'drafts': {AUX.name: {'source': str(AUX), 'sha256': AUX_SHA}}, 'accepted_sources': {}}
for rel in FILES:
    run = subprocess.run(['git', 'show', COMMIT + ':' + rel], cwd=REPO, capture_output=True, check=True)
    path = frozen / 'accepted' / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(run.stdout)
    manifest['accepted_sources'][rel] = hashlib.sha256(run.stdout).hexdigest()
(ROOT / 'INPUT_HASH_MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')
tree = ast.parse((frozen / 'accepted/research/crim4_family_automaton_check.py').read_text())
literals = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        names = [x.id for x in node.targets if isinstance(x, ast.Name)]
        if 'TRANSITIONS' in names:
            literals['TRANSITIONS'] = ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            if isinstance(node.value, ast.Call):
                assert isinstance(node.value.func, ast.Name) and node.value.func.id == 'frozenset'
                assert len(node.value.args) == 1 and not node.value.keywords
                literals['ACCEPTING'] = sorted(ast.literal_eval(node.value.args[0]))
            else:
                literals['ACCEPTING'] = sorted(ast.literal_eval(node.value))
assert set(literals) == {'TRANSITIONS', 'ACCEPTING'}
print(json.dumps({'input_hashes': manifest, 'dfa_literals': literals}, indent=2))
