#!/usr/bin/env python3
"""Check actual fresh Lean output against the pre-implementation R52 manifest."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
DEFINITIONS = ['rawMass', 'missingSlack', 'gateSlack', 'normalSlack',
               'mixedK', 'ordinaryAlpha', 'mixedMargin', 'twoCircleK',
               'twoCircleMargin', 'twoCircleFullBound', 'twoCircleFullMargin']
THEOREMS = ['exact_slot_ledger', 'selective_normalization_repair',
            'shared_missing_slot_repair', 'short_gate_exclusion',
            'mixed_original_gate', 'mixed_parameter_certificate',
            'two_circle_original_gate', 'two_circle_parameter_certificate',
            'threshold_values', 'pure_ordinary_short_baseline',
            'two_circle_complete_repair', 'two_circle_full_parameter_certificate']
PUBLIC_DEFS = ['Narayanan52MixedProfiles.' + name for name in DEFINITIONS]
PUBLIC_THEOREMS = ['Narayanan52MixedProfiles.' + name for name in THEOREMS]
INDEPENDENT_DEFS = ['Narayanan52IndependentSpec.' + name for name in DEFINITIONS]
EQUALITIES = ['Narayanan52IndependentAudit.' + name + '_rfl' for name in DEFINITIONS]
WRAPPERS = ['Narayanan52IndependentAudit.' + name + '_contract' for name in THEOREMS]
EXPECTED = set(PUBLIC_DEFS + PUBLIC_THEOREMS + INDEPENDENT_DEFS + EQUALITIES + WRAPPERS)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect(stdout: Path, command: Path) -> dict:
    output = stdout.read_text()
    receipt = json.loads(command.read_text())
    manifest_path = HERE / 'expected_declarations.json'
    manifest = json.loads(manifest_path.read_text())
    matches = re.findall(r"^'([^']+)' depends on axioms: \[(.*?)\]", output, re.M | re.S)
    entries = [(name, [a.strip() for a in body.split(',') if a.strip()])
               for name, body in matches]
    entries += [(name, []) for name in re.findall(
        r"^'([^']+)' does not depend on any axioms", output, re.M)]
    closures = dict(entries)
    duplicates = sorted({name for name, _ in entries
                         if sum(candidate == name for candidate, _ in entries) > 1})
    unexpected_axioms = {name: sorted(set(axioms) - ALLOWED)
                         for name, axioms in closures.items()
                         if set(axioms) - ALLOWED}
    missing_types = sorted(name for name in EXPECTED if not re.search(
        r'^' + re.escape(name) + r'(?:\.\{|\s|:)', output, re.M))
    missing_bodies = sorted(name for name in PUBLIC_DEFS + INDEPENDENT_DEFS
                           if not re.search(
                               r'^(?:noncomputable\s+)?def\s+' + re.escape(name)
                               + r'(?:\.\{|\s|:)', output, re.M))
    manifest_consistent = (
        manifest['public_definitions'] == PUBLIC_DEFS
        and manifest['public_theorems'] == PUBLIC_THEOREMS
        and manifest['independent_definitions'] == INDEPENDENT_DEFS
        and manifest['rfl_equalities'] == EQUALITIES
        and manifest['full_typed_wrappers'] == WRAPPERS
        and manifest['all_declarations'] == (
            PUBLIC_DEFS + PUBLIC_THEOREMS + INDEPENDENT_DEFS + EQUALITIES + WRAPPERS)
        and manifest['expected_axiom_closure_count'] == len(EXPECTED) == 57
        and set(manifest['allowed_axioms']) == ALLOWED
        and manifest['public_spec_sha256'] ==
        '4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc'
    )
    output_sha256 = sha(stdout)
    result = {
        'compiler_returncode': receipt['returncode'],
        'stdout_sha256': output_sha256,
        'stdout_matches_command_receipt': output_sha256 == receipt['stdout_sha256'],
        'command_receipt_sha256': sha(command),
        'manifest_sha256': sha(manifest_path),
        'manifest_consistent': manifest_consistent,
        'expected_closure_count': len(EXPECTED),
        'actual_closure_count': len(closures),
        'missing_closures': sorted(EXPECTED - set(closures)),
        'unexpected_closures': sorted(set(closures) - EXPECTED),
        'duplicate_closures': duplicates,
        'unexpected_axioms': unexpected_axioms,
        'missing_type_prints': missing_types,
        'missing_definition_body_prints': missing_bodies,
        'closures': closures,
        'diagnostic_error_lines': [line for line in output.splitlines()
                                   if re.search(r'\berror(?:\(|:)', line)],
    }
    result['passed'] = (
        receipt['returncode'] == 0
        and result['stdout_matches_command_receipt']
        and manifest_consistent
        and set(closures) == EXPECTED
        and not duplicates
        and not unexpected_axioms
        and not missing_types
        and not missing_bodies
        and not result['diagnostic_error_lines']
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--stdout', type=Path, required=True)
    parser.add_argument('--command', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = inspect(args.stdout, args.command)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in [
        'compiler_returncode', 'manifest_consistent', 'expected_closure_count',
        'actual_closure_count', 'missing_closures', 'unexpected_closures',
        'duplicate_closures', 'unexpected_axioms', 'missing_type_prints',
        'missing_definition_body_prints', 'passed']}, indent=2))
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
