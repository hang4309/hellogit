"""Preserves the exact initial AST-literal-reading approach, including its failure."""
import ast
import json
from pathlib import Path

p = Path('/workspace/scratch/e844b1884790/d4_obstruction_verifier/inputs/old/crim4_family_automaton_check.py')
t = ast.parse(p.read_text())
print(json.dumps({n.targets[0].id: ast.literal_eval(n.value) for n in t.body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('TRANSITIONS', 'ACCEPTING')}, default=sorted, indent=2))
