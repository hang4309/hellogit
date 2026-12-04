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
evidence = scratch / 'r48_matching_implementation'
source = scratch / 'Narayanan48MatchingConflicts.lean'
toolbin = scratch / 'toolchain/lean-4.36.0-linux/bin'
build = evidence / 'build'
build.mkdir(exist_ok=True)

attempt = evidence / sys.argv[1]
attempt.mkdir(exist_ok=False)
shutil.copy2(source, attempt / source.name)
env = os.environ.copy()
env['PATH'] = str(toolbin) + os.pathsep + env.get('PATH', '')
record = {
    'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'spec_sha256': hashlib.sha256((scratch / 'r48_matching_public_spec.md').read_bytes()).hexdigest(),
    'steps': [],
}

def run(label, command, cwd):
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    proc = subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True)
    finished = datetime.datetime.now(datetime.timezone.utc).isoformat()
    (attempt / (label + '.stdout.txt')).write_text(proc.stdout)
    (attempt / (label + '.stderr.txt')).write_text(proc.stderr)
    record['steps'].append({
        'label': label, 'command': [str(arg) for arg in command], 'cwd': str(cwd),
        'started_utc': started, 'finished_utc': finished, 'exit_status': proc.returncode,
    })
    (attempt / 'execution.json').write_text(json.dumps(record, indent=2) + '\n')
    print(label, 'actual exit', proc.returncode, flush=True)
    if proc.returncode:
        print(proc.stdout, flush=True)
        print(proc.stderr, flush=True)
        raise SystemExit(proc.returncode)
    return proc

run('version', [toolbin / 'lean', '--version'], scratch)
path_result = run('dependency_path', [toolbin / 'lake', 'env', 'printenv', 'LEAN_PATH'], repo)
paths = []
for item in path_result.stdout.strip().split(os.pathsep):
    if item:
        p = Path(item)
        paths.append(str(p if p.is_absolute() else repo / p))
env['LEAN_PATH'] = os.pathsep.join([str(build)] + paths)
record['LEAN_PATH'] = [str(build)] + paths
run('compile_olean', [toolbin / 'lean', '--root', scratch,
    '-o', build / 'Narayanan48MatchingConflicts.olean', source], scratch)
check = evidence / 'ImplementationCheck.lean'
record['check_sha256'] = hashlib.sha256(check.read_bytes()).hexdigest()
run_result = run('check_axioms', [toolbin / 'lean', '--root', scratch, check], scratch)
print(run_result.stdout, flush=True)
