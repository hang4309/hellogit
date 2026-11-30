#!/usr/bin/env python3
"""Capture each fresh author execution without replacing its real exit status."""
import json
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).resolve().parent
run_name, script_name = sys.argv[1:]
run_dir = root / run_name
run_dir.mkdir(parents=True, exist_ok=False)
source = root / script_name
(run_dir / source.name).write_bytes(source.read_bytes())
command = [sys.executable, str(run_dir / source.name)]
(run_dir / 'command.json').write_text(json.dumps(command, indent=2) + '\n')
result = subprocess.run(command, text=True, capture_output=True, cwd=root)
(run_dir / 'stdout.txt').write_text(result.stdout)
(run_dir / 'stderr.txt').write_text(result.stderr)
(run_dir / 'status.json').write_text(json.dumps({'returncode': result.returncode}, indent=2) + '\n')
print(json.dumps({'run': run_name, 'returncode': result.returncode, 'stdout': str(run_dir / 'stdout.txt'), 'stderr': str(run_dir / 'stderr.txt')}))
sys.exit(result.returncode)
