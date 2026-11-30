#!/usr/bin/env python3
"""Record explicit-argument executions of the five independent review scripts.
This orchestration records real stdout, stderr, return codes and hashes.
It also checks that the I/O-only revision preserves every assertion AST
and every function definition from the pre-portability frozen scripts.
"""
import argparse
import ast
from datetime import datetime,timezone
import difflib
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
DEFAULT=Path('/workspace/scratch/41e6a1a96562')
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--repo',type=Path,default=DEFAULT/'open-math-research')
p.add_argument('--terminal',type=Path,default=DEFAULT/'draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md')
p.add_argument('--four-zero',type=Path,default=DEFAULT/'draft_od6_root/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md')
p.add_argument('--middle',type=Path,default=DEFAULT/'draft_od6_middle/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md')
p.add_argument('--first-decrement',type=Path,default=DEFAULT/'draft_od6_second/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md')
p.add_argument('--even',type=Path,default=DEFAULT/'draft_od6_even/CRIM4_Q_O_EVEN_GAP_REPLY.md')
p.add_argument('--history-dir',type=Path,default=HERE/'historical_before_portable')
p.add_argument('--output-dir',type=Path,default=HERE/'portable_runs')
a=p.parse_args()
a.output_dir.mkdir(parents=True,exist_ok=True)
def sha(data):return hashlib.sha256(data).hexdigest()
def stamp():return datetime.now(timezone.utc).isoformat()
jobs=[
    ('terminal','independent_review.py','independent_observations.json',a.terminal,[]),
    ('four_zero','four_zero_review.py','four_zero_review.json',a.four_zero,[]),
    ('middle','middle_review.py','middle_review.json',a.middle,['--companion',str(a.four_zero),'--companion-review',str(a.history_dir/'REVIEW_FOUR_ZERO.md')]),
    ('first_decrement','first_decrement_review.py','first_decrement_review.json',a.first_decrement,[]),
    ('even','even_reply_review.py','even_reply_review.json',a.even,['--companion',str(a.terminal)]),
]
preservation=[];diffs=[]
for name,script,outname,manuscript,extra in jobs:
    old=(a.history_dir/script).read_text();new=(HERE/script).read_text()
    old_tree=ast.parse(old);new_tree=ast.parse(new)
    old_asserts=[ast.dump(n,include_attributes=False) for n in ast.walk(old_tree) if isinstance(n,ast.Assert)]
    new_asserts=[ast.dump(n,include_attributes=False) for n in ast.walk(new_tree) if isinstance(n,ast.Assert)]
    old_functions=[ast.dump(n,include_attributes=False) for n in old_tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]
    new_functions=[ast.dump(n,include_attributes=False) for n in new_tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]
    assert old_asserts==new_asserts,(script,'assertion changed')
    assert old_functions==new_functions,(script,'function changed')
    preservation.append({'script':script,'old_sha256':sha(old.encode()),'final_sha256':sha(new.encode()),'assertion_count':len(new_asserts),'all_assertion_ASTs_identical':True,'function_count':len(new_functions),'all_function_ASTs_identical':True})
    diffs.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='historical_before_portable/'+script,tofile=script))
(HERE/'portability_assertion_preservation.json').write_text(json.dumps(preservation,indent=2)+'\n')
(HERE/'portable_io_changes.diff').write_text(''.join(diffs))

runs=[]
for name,script,outname,manuscript,extra in jobs:
    directory=a.output_dir/name;directory.mkdir(parents=True,exist_ok=True)
    output=directory/'observations';output.mkdir(exist_ok=True)
    argv=[sys.executable,str(HERE/script),'--repo',str(a.repo),'--manuscript',str(manuscript),'--output-dir',str(output),*extra]
    start=stamp()
    result=subprocess.run(argv,cwd=a.repo,capture_output=True,text=True)
    finish=stamp()
    (directory/'stdout.txt').write_text(result.stdout)
    (directory/'stderr.txt').write_text(result.stderr)
    (directory/'exit_code.txt').write_text(str(result.returncode)+'\n')
    record={'name':name,'argv':argv,'cwd':str(a.repo),'started_at':start,'finished_at':finish,'exit_code':result.returncode,'script_sha256':sha((HERE/script).read_bytes()),'manuscript_sha256':sha(manuscript.read_bytes()),'stdout_sha256':sha(result.stdout.encode()),'stderr_sha256':sha(result.stderr.encode())}
    if result.returncode==0:
        fresh=(output/outname).read_bytes();old=(a.history_dir/outname).read_bytes()
        record['observations_file']=str(output/outname)
        record['observations_sha256']=sha(fresh)
        record['identical_to_pre_portability_observations']=fresh==old
    (directory/'execution.json').write_text(json.dumps(record,indent=2)+'\n')
    runs.append(record)
    (a.output_dir/'executions.json').write_text(json.dumps(runs,indent=2)+'\n')
    print(json.dumps({'run':name,'exit_code':result.returncode,'observations_sha256':record.get('observations_sha256'),'identical_observations':record.get('identical_to_pre_portability_observations')},ensure_ascii=False),flush=True)
    assert result.returncode==0,(name,result.stderr)
    assert record['identical_to_pre_portability_observations'],(name,'output changed after I/O-only revision')
print(json.dumps({'executed_runs':len(runs),'all_exit_codes_zero':all(r['exit_code']==0 for r in runs),'all_observations_byte_identical':all(r['identical_to_pre_portability_observations'] for r in runs),'all_assertions_and_functions_preserved':True},indent=2))
