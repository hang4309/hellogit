#!/usr/bin/env python3
"""Check one fresh FrozenContract compilation's recorded stdout and exit code."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
DEFINITIONS = ['ordinaryTriples', 'normalizedLoad', 'addedLoad', 'completeSlack',
               'kappa', 'alpha', 'margin']
THEOREMS = ['two_exit_three_halves_bound', 'ordinary_triples_count',
            'counted_uniform_increment', 'complete_weighted_column',
            'original_gate_arithmetic', 'long_circle_parameter_certificate',
            'threshold_values']
EXPECTED = ({'Narayanan51ShiftedRoot.' + name for name in DEFINITIONS + THEOREMS}
    | {'Narayanan51IndependentAudit.' + name + '_rfl' for name in DEFINITIONS}
    | {'Narayanan51IndependentAudit.' + name + '_contract' for name in THEOREMS})

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inspect(stdout: Path, command: Path) -> dict:
    text = stdout.read_text()
    receipt = json.loads(command.read_text())
    matches = re.findall(r"'([^']+)' depends on axioms: \[(.*?)\]", text, re.S)
    entries = [(name, [a.strip() for a in body.split(',') if a.strip()])
               for name, body in matches]
    entries += [(name, []) for name in re.findall(
        r"'([^']+)' does not depend on any axioms", text)]
    closures = dict(entries)
    duplicates = sorted({name for name, _ in entries
                         if sum(n == name for n, _ in entries) > 1})
    unexpected_axioms = {name: sorted(set(axioms) - ALLOWED)
                        for name, axioms in closures.items() if set(axioms) - ALLOWED}
    output_hash = digest(stdout)
    result = {'compiler_returncode': receipt['returncode'],
              'stdout_sha256': output_hash,
              'stdout_matches_command_receipt': output_hash == receipt['stdout_sha256'],
              'command_receipt_sha256': digest(command),
              'expected_closure_count': len(EXPECTED),
              'actual_closure_count': len(closures),
              'missing_closures': sorted(EXPECTED - set(closures)),
              'unexpected_closures': sorted(set(closures) - EXPECTED),
              'duplicate_closures': duplicates,
              'unexpected_axioms': unexpected_axioms,
              'closures': closures,
              'diagnostic_error_lines': [line for line in text.splitlines()
                  if re.search(r'\berror(?:\(|:)', line)]}
    result['passed'] = (receipt['returncode'] == 0
        and result['stdout_matches_command_receipt'] and set(closures) == EXPECTED
        and not unexpected_axioms and not duplicates and not result['diagnostic_error_lines'])
    return result

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--stdout', required=True, type=Path)
    parser.add_argument('--command', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    result = inspect(args.stdout, args.command)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ['compiler_returncode',
        'expected_closure_count', 'actual_closure_count', 'missing_closures',
        'unexpected_axioms', 'passed']}, indent=2))
    return 0 if result['passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
