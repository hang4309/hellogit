#!/usr/bin/env python3
"""Implementation-side text comparison, not an independent verifier."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path('/workspace/scratch/e891c16bba0c/open-math-research')
spec_bytes = (ROOT / 'audit/narayanan01/round53/PUBLIC_SPEC.md').read_bytes()
assert hashlib.sha256(spec_bytes).hexdigest() == '7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d'
spec = spec_bytes.decode()
source_bytes = (ROOT / 'Narayanan53CoreC4.lean').read_bytes()
source = source_bytes.decode()
blocks = re.findall(r'```lean\n(.*?)```', spec, re.S)
definition_block = next(block for block in blocks if block.startswith('noncomputable def Phi'))
declaration_start = re.compile(r'^(?:(?:noncomputable )?def|(?:private )?theorem) (\w+)', re.M)

def definitions(text):
    starts = list(declaration_start.finditer(text))
    result = {}
    for index, match in enumerate(starts):
        if not match.group(0).startswith(('def ', 'noncomputable def ')):
            continue
        end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
        result[match.group(1)] = text[match.start():end].strip()
    return result

expected_definitions = definitions(definition_block)
actual_definitions = definitions(source)
definition_checks = {name: body.split() == actual_definitions[name].split()
                     for name, body in expected_definitions.items()}
theorem_checks = {}
for block in blocks:
    if not block.startswith('theorem '):
        continue
    name = re.match(r'theorem (\w+)', block).group(1)
    actual = re.search(r'^theorem ' + name + r'\b.*? := by', source, re.M | re.S).group(0)
    theorem_checks[name] = block.strip().split() == actual.removesuffix(' := by').split()

report = {
    'role': 'implementation-side exact public-text comparison; not independent verification',
    'source_sha256': hashlib.sha256(source_bytes).hexdigest(),
    'public_spec_sha256': hashlib.sha256(spec_bytes).hexdigest(),
    'exact_definition_bodies_modulo_whitespace': definition_checks,
    'exact_full_theorem_signatures_modulo_whitespace': theorem_checks,
    'definition_count': len(re.findall(r'^(?:noncomputable )?def ', source, re.M)),
    'public_theorem_count': len(re.findall(r'^theorem ', source, re.M)),
    'forbidden_proof_tokens': re.findall(r'\b(?:sorry|admit|axiom|native_decide|ofReduceBool)\b', source),
}
print(json.dumps(report, indent=2))
assert len(definition_checks) == 9 and all(definition_checks.values())
assert len(theorem_checks) == 5 and all(theorem_checks.values())
assert report['definition_count'] == 9 and report['public_theorem_count'] == 5
assert not report['forbidden_proof_tokens']
