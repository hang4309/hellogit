#!/usr/bin/env python3
"""Read-only independent source verification; all outputs stay beside this script."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import shlex
import subprocess
import sys

ROOT = Path('/workspace/scratch/3db789d8a59e')
REPO = ROOT / 'open-math-research'
MATHLIB = ROOT / 'mathlib4-narayanan'
HERE = ROOT / 'verify_lean_scope'
BIN = ROOT / 'lean-4.36.0-linux/bin'
EXPECTED_SOURCE = '7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9'
EXPECTED_MATHLIB = 'fc4f59e577feb1a4956671bc04ac18aaaf8cd842'
SOURCE = REPO / 'Narayanan01.lean'
STAMP = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
LOG = HERE / f'actual_compile_{STAMP}.log'
RESULT = HERE / f'result_{STAMP}.json'
ENV = dict(os.environ)
ENV['PATH'] = str(BIN) + os.pathsep + ENV.get('PATH', '')
HERE.mkdir(exist_ok=True)
(HERE / 'modules').mkdir(exist_ok=True)
steps = []

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def run(label, command, cwd=MATHLIB, env=ENV):
    proc = subprocess.run([str(x) for x in command], cwd=cwd, env=env,
                          text=True, capture_output=True)
    entry = {'label': label, 'command': [str(x) for x in command],
             'cwd': str(cwd), 'exit_code': proc.returncode,
             'stdout': proc.stdout, 'stderr': proc.stderr}
    steps.append(entry)
    with LOG.open('a') as out:
        out.write('\nLABEL: ' + label + '\nCOMMAND: ' + shlex.join(entry['command']) +
                  '\nCWD: ' + str(cwd) + '\nEXIT_CODE: ' + str(proc.returncode) +
                  '\nSTDOUT:\n' + (proc.stdout or '(empty)\n') +
                  '\nSTDERR:\n' + (proc.stderr or '(empty)\n'))
    print(label, 'EXIT_CODE:', proc.returncode, flush=True)
    if proc.returncode:
        print(proc.stdout, proc.stderr, flush=True)
        finish(False)
        raise SystemExit(proc.returncode)
    return proc.stdout.strip()

def finish(ok):
    result = {'success': ok, 'scope': 'encoding, existing lemmas, boundary fixtures only; no proof of Conjecture',
              'source_sha256': digest(SOURCE), 'source_expected_sha256': EXPECTED_SOURCE,
              'log': str(LOG), 'steps': steps}
    RESULT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print('LOG:', LOG, '\nRESULT:', RESULT, flush=True)

actual = digest(SOURCE)
LOG.write_text('Independent verification UTC: ' + STAMP + '\nSOURCE_SHA256: ' + actual + '\n')
assert actual == EXPECTED_SOURCE, (actual, EXPECTED_SOURCE)
rev = run('pinned_mathlib_commit', ['git', 'rev-parse', 'HEAD'])
assert rev == EXPECTED_MATHLIB, (rev, EXPECTED_MATHLIB)
run('lean_version', [BIN / 'lean', '--version'])
assert not run('mathlib_clean_status', ['git', 'status', '--short'])
run('source_compile_fresh_module', [BIN / 'lake', 'env', BIN / 'lean', '-R', REPO,
    '-o', HERE / 'modules/Narayanan01.olean', SOURCE])
base_path = run('lake_module_path', [BIN / 'lake', 'env', 'printenv', 'LEAN_PATH'])
fresh_env = dict(ENV)
fresh_env['LEAN_PATH'] = str(HERE / 'modules') + os.pathsep + base_path
with LOG.open('a') as out:
    out.write('\nIMPORT_LEAN_PATH: ' + fresh_env['LEAN_PATH'] + '\n')
run('supplied_axiom_audit_fresh_import', [BIN / 'lean', '-R', REPO,
    REPO / 'audit/narayanan01/lean_axioms.lean'], env=fresh_env)
names = re.findall(r'^(?:noncomputable )?(?:def|theorem)\s+(\w+)(?=\s*[:({])',
                   SOURCE.read_text(), re.M)
assert len(names) == 27, names
all_audit = HERE / 'AllDeclarations.lean'
all_audit.write_text('import Narayanan01\n\n' +
    '\n'.join('#print axioms Narayanan01.' + name for name in names) + '\n')
out = run('all_source_declaration_axioms', [BIN / 'lean', '-R', HERE, all_audit], env=fresh_env)
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
for axiom_list in re.findall(r'depends on axioms: \[([^\]]*)\]', out):
    found = {s.strip() for s in axiom_list.split(',') if s.strip()}
    assert found <= allowed, found - allowed
boundary_out = run('independent_boundary_and_exact_target_checks',
    [BIN / 'lean', '-R', HERE, HERE / 'ScopeChecks.lean'], env=fresh_env)
for axiom_list in re.findall(r'depends on axioms: \[([^\]]*)\]', boundary_out):
    found = {s.strip() for s in axiom_list.split(',') if s.strip()}
    assert found <= allowed, found - allowed
assert digest(SOURCE) == EXPECTED_SOURCE
finish(True)
