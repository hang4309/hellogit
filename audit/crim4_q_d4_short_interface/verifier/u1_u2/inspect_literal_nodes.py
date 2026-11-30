import ast
from pathlib import Path

p = Path('/workspace/scratch/e844b1884790/d4_obstruction_verifier/inputs/old/crim4_family_automaton_check.py')
for node in ast.parse(p.read_text()).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ('TRANSITIONS', 'ACCEPTING'):
        print(node.targets[0].id, ast.dump(node.value))
