#!/usr/bin/env python3
"""Preserve the actual child command, pre-execution source, streams and exit."""
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import sys

def sha(data):
    return hashlib.sha256(data).hexdigest()

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

if len(sys.argv) < 4 or sys.argv[2] != '--':
    raise SystemExit('usage: record_run.py RUN_DIRECTORY -- SCRIPT [ARGS...]')
run = Path(sys.argv[1]).resolve()
run.mkdir(parents=True, exist_ok=False)
script = Path(sys.argv[3]).resolve()
source = script.read_bytes()
(run / 'pre_execution_script.py').write_bytes(source)
wrapper_source = Path(__file__).read_bytes()
(run / 'pre_execution_recorder.py').write_bytes(wrapper_source)
argv = [sys.executable, str(script), *sys.argv[4:]]
record = {'started_utc': now(), 'argv': argv, 'cwd': str(Path.cwd()),
          'script_sha256_before': sha(source),
          'recorder_sha256': sha(wrapper_source)}
(run / 'execution.json').write_text(json.dumps(record, indent=2)+'\n')
with (run / 'stdout.txt').open('wb') as out, (run / 'stderr.txt').open('wb') as err:
    result = subprocess.run(argv, stdout=out, stderr=err, check=False)
record.update({'ended_utc': now(), 'exit_code': result.returncode,
               'script_sha256_after': sha(script.read_bytes()),
               'stdout_sha256': sha((run/'stdout.txt').read_bytes()),
               'stderr_sha256': sha((run/'stderr.txt').read_bytes())})
record['script_unchanged'] = record['script_sha256_before'] == record['script_sha256_after']
(run / 'execution.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))
sys.exit(result.returncode if record['script_unchanged'] else 90)
