#!/usr/bin/env python3
"""Run exactly the three README publication commands; preserve actual streams."""
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from capture_run import capture_run

REPO = Path('/workspace/scratch/narayanan-round3-20261201/open-math-research')
BUNDLE = Path(__file__).resolve().parent
ROUND = REPO / 'audit/narayanan01/round10'
commands = [
    ('public_bridge', ['python', 'audit/narayanan01/round10/bridge/arithmetic_diagnostic.py'], ROUND / 'bridge/arithmetic_diagnostic.rawstdout.txt'),
    ('public_dense', ['python', 'audit/narayanan01/round10/dense/arithmetic_diagnostic.py'], ROUND / 'dense/arithmetic_diagnostic.rawstdout.txt'),
    ('public_cut', ['python', 'audit/narayanan01/round10/cut_extension/local_capacity_diagnostic.py'], None),
]
results = []
for label, argv, frozen_stdout in commands:
    result = capture_run(label, argv, REPO, BUNDLE / 'raw')
    if frozen_stdout is not None:
        actual = (BUNDLE / 'raw' / f'{label}.stdout').read_bytes()
        expected = frozen_stdout.read_bytes()
        result['frozen_author_stdout'] = str(frozen_stdout.relative_to(REPO))
        result['frozen_author_stdout_sha256'] = hashlib.sha256(expected).hexdigest()
        result['stdout_exact_byte_match'] = actual == expected
    else:
        result['record_scope'] = 'Fresh publication reproduction only; no earlier author raw stdout file was invented or reconstructed.'
    result['pass'] = result['exit_code'] == 0 and result['stderr_bytes'] == 0 and result.get('stdout_exact_byte_match', True)
    results.append(result)

report = {'commands': results, 'public_command_count': len(results), 'pass': all(r['pass'] for r in results)}
output = BUNDLE / 'public_commands.results.json'
with output.open('x') as file:
    file.write(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(report, indent=2, ensure_ascii=False))
sys.exit(0 if report['pass'] else 1)
