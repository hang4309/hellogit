#!/usr/bin/env python3
"""Preserve the failed declaration scan; rerun corrected audit commands."""
from __future__ import annotations
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def stamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()

first = HERE / 'BaselineContractAudit.lean'
corrected = HERE / 'BaselineContractAuditCorrected.lean'
source = first.read_text()
bad_lines = '#check Narayanan01.or\n#print axioms Narayanan01.or\n'
assert source.count(bad_lines) == 1
source = source.replace(bad_lines, '')
source += '\n#print Narayanan49MissingSlotUnion.zeroWitnessDirections\n'
source += '#print Narayanan49MissingSlotUnion.clusterSlots\n'
defs = ['Narayanan01.Conjecture', 'Narayanan01.CountingConjecture',
        'Narayanan01.WeightConjecture',
        'Narayanan49MissingSlotUnion.zeroWitnessDirections',
        'Narayanan49MissingSlotUnion.clusterSlots',
        'Narayanan50CoupledRestoration.withdrawalFraction',
        'Narayanan50CoupledRestoration.totalLoss',
        'Narayanan50CoupledRestoration.uniformIncrement',
        'Narayanan50CoupledRestoration.updatedRow']
source += ''.join(f'#print axioms {name}\n' for name in defs)
corrected.write_text(source)
snapshot = HERE / 'baseline_sources' / corrected.name
snapshot.write_text(source)
baseline = json.loads((HERE / 'baseline_receipt.json').read_text())
argv = [baseline['lean_binary']['path'], '-o',
        str(HERE / 'baseline_objects' / 'BaselineContractAuditCorrected.olean'), corrected.name]
command = {'started_utc': stamp(), 'argv': argv, 'cwd': str(snapshot.parent),
           'environment': baseline['environment'],
           'failed_prior_attempt': 'baseline_logs/09_baseline_contract_and_axioms.command.json',
           'failure_reason': 'The declaration scan misread an English comment line beginning theorem or as a declaration named or. No contract or project-source changes were made.',
           'failed_wrapper_sha256': digest(first), 'corrected_wrapper_sha256': digest(corrected)}
result = subprocess.run(argv, cwd=snapshot.parent, env=baseline['environment'], capture_output=True)
out = HERE / 'baseline_logs' / '10_corrected_contract_and_axioms.stdout.txt'
err = HERE / 'baseline_logs' / '10_corrected_contract_and_axioms.stderr.txt'
out.write_bytes(result.stdout)
err.write_bytes(result.stderr)
output = result.stdout.decode()
closures = {name: [a.strip() for a in body.split(',') if a.strip()]
            for name, body in re.findall(r"'([^']+)' depends on axioms: \[(.*?)\]", output, re.S)}
for name in re.findall(r"'([^']+)' does not depend on any axioms", output):
    closures[name] = []
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
unexpected = {name: [a for a in axioms if a not in allowed]
              for name, axioms in closures.items() if not set(axioms) <= allowed}
expected = set(re.findall(r'^#print axioms (\S+)', source, re.M))
command.update({'finished_utc': stamp(), 'returncode': result.returncode,
                'stdout_sha256': digest(out), 'stderr_sha256': digest(err),
                'checked_theorem_count': 44, 'checked_definition_count': len(defs),
                'axiom_closure_count': len(closures),
                'expected_missing_closures': sorted(expected - set(closures)),
                'unexpected_closures': sorted(set(closures) - expected),
                'unexpected_axioms': unexpected,
                'axiom_closures': closures,
                'project_sources_unchanged_since_snapshot':
                   all(digest(Path(baseline['repository']) / p) == row['source_sha256']
                       for p, row in baseline['source_snapshots'].items())})
command['passed'] = (result.returncode == 0 and not unexpected and set(closures) == expected
    and command['project_sources_unchanged_since_snapshot'])
(HERE / 'corrected_contract_receipt.json').write_text(json.dumps(command, indent=2) + '\n')
print(json.dumps({k: command[k] for k in ['returncode', 'checked_theorem_count',
    'checked_definition_count', 'axiom_closure_count', 'expected_missing_closures',
    'unexpected_axioms', 'project_sources_unchanged_since_snapshot', 'passed']}, indent=2))
raise SystemExit(0 if command['passed'] else 1)
