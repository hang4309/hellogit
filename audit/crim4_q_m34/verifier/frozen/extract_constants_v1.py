#!/usr/bin/env python3
"""AST/literal extraction only. Never import or execute the old program."""
from pathlib import Path
import ast
import hashlib
import json

ROOT = Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification')
path = ROOT / 'accepted' / 'crim4_family_automaton_check.py'
raw = path.read_bytes()
expected = '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
assert hashlib.sha256(raw).hexdigest() == expected
tree = ast.parse(raw.decode(), filename=str(path))
selected = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        value = node.value
    elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        names = [node.target.id]
        value = node.value
    else:
        continue
    for name in names:
        if name in {'TRANSITIONS', 'ACCEPTING'}:
            assert name not in selected
            literal = ast.literal_eval(value)
            selected[name] = sorted(literal) if isinstance(literal, (set, frozenset)) else literal
assert set(selected) == {'TRANSITIONS', 'ACCEPTING'}
payload = {'accepted_source_sha256': expected, 'constants': selected}
target = ROOT / 'accepted' / 'dfa_constants.json'
assert not target.exists()
target.write_text(json.dumps(payload, indent=2, sort_keys=True) + '\n')
print(json.dumps(payload, indent=2, sort_keys=True))
print('Only the two literal constants were extracted; no old program was imported or executed.')
