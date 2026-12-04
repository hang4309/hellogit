from pathlib import Path
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

scratch = Path('/workspace/scratch/b2c15bdc70ea')
repo = scratch / 'open-math-research'
source = repo / 'Narayanan49MissingSlotUnion.lean'
here = scratch / 'r49_lean_impl'
toolbin = scratch / 'toolchain/lean-4.36.0-linux/bin'
attempt = here / sys.argv[1]
attempt.mkdir(exist_ok=False)
shutil.copy2(source, attempt / source.name)
shutil.copy2(repo / 'lakefile.lean', attempt / 'lakefile.lean')
env = os.environ.copy()
env['PATH'] = str(toolbin) + os.pathsep + env.get('PATH', '')
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
record = {
    'source_sha256': sha(source),
    'lakefile_sha256': sha(repo / 'lakefile.lean'),
    'approved_spec_sha256': sha(scratch / 'r49_slot_union_spec.md'),
    'check_sha256': sha(here / 'ImplementationCheck.lean'),
    'unchanged_old_source_sha256': {name: sha(repo / name) for name in
        ['Narayanan44RootWord.lean', 'Narayanan45RowRestoration.lean',
         'Narayanan46RowRestoration.lean', 'Narayanan47MatchingExclusivity.lean',
         'Narayanan48MatchingConflicts.lean']},
    'steps': [],
}

def run(label, command):
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    proc = subprocess.run(command, cwd=repo, env=env, text=True, capture_output=True)
    end = datetime.datetime.now(datetime.timezone.utc).isoformat()
    (attempt / (label + '.stdout.txt')).write_text(proc.stdout)
    (attempt / (label + '.stderr.txt')).write_text(proc.stderr)
    record['steps'].append({'label': label, 'command': [str(x) for x in command],
        'cwd': str(repo), 'started_utc': start, 'finished_utc': end,
        'exit_status': proc.returncode})
    (attempt / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
    print(label, 'actual exit', proc.returncode, flush=True)
    if proc.returncode:
        print(proc.stdout, flush=True)
        print(proc.stderr, flush=True)
        raise SystemExit(proc.returncode)
    return proc

run('version', [toolbin / 'lean', '--version'])
deps = run('dependency_path', [toolbin / 'lake', 'env', 'printenv', 'LEAN_PATH'])
record['LEAN_PATH'] = deps.stdout.strip().split(os.pathsep)
run('build', [toolbin / 'lake', 'build', 'Narayanan49MissingSlotUnion'])
result = run('public_prints_axioms', [toolbin / 'lake', 'env', 'lean', here / 'ImplementationCheck.lean'])
print(result.stdout[-2500:], flush=True)
