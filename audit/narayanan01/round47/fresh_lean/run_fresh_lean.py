from pathlib import Path
import os, subprocess, json, hashlib, sys

base=Path('/workspace/scratch/b2c15bdc70ea/r47_fresh/lean')
repo=Path('/workspace/scratch/b2c15bdc70ea/open-math-research')
source=Path('/workspace/scratch/b2c15bdc70ea/Narayanan47MatchingExclusivity.lean')
expected='968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752'
raw=source.read_bytes()
actual=hashlib.sha256(raw).hexdigest()
assert actual==expected,(actual,expected)
(base/source.name).write_bytes(raw)
bindir=Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin')
env=os.environ.copy();env['PATH']=str(bindir)+':'+env.get('PATH','')
records=[{'argv':['lake','env','lean','--help'],'cwd':str(repo),'exit_code':127,'stdout':'','stderr':'/bin/bash: line 1: lake: command not found\n','note':'Real initial environment probe before explicit toolchain PATH; no claim of compile failure.'}]

def run(name,args,override=None):
 e=env.copy()
 if override:e.update(override)
 p=subprocess.run(args,cwd=repo,env=e,text=True,capture_output=True)
 record={'name':name,'argv':args,'cwd':str(repo),'PATH_prepend':str(bindir),'environment_overrides':override or {},'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
 records.append(record)
 (base/f'{name}.stdout.txt').write_text(p.stdout)
 (base/f'{name}.stderr.txt').write_text(p.stderr)
 (base/'actual_executions.json').write_text(json.dumps(records,indent=2)+'\n')
 print(json.dumps(record,indent=2),flush=True)
 if p.returncode:raise SystemExit(p.returncode)
 return p.stdout

run('version',[str(bindir/'lake'),'env','lean','--version'])
run('compile_new_module',[str(bindir/'lake'),'env','lean',f'--root={base}','-o',str(base/'Narayanan47MatchingExclusivity.olean'),str(base/'Narayanan47MatchingExclusivity.lean')])
leanpath=run('read_lean_path',[str(bindir/'lake'),'env','printenv','LEAN_PATH']).strip()
# Absolute output dir is prepended so wrapper imports the freshly compiled module.
run('check_public_types_and_axioms',[str(bindir/'lean'),f'--root={base}','-o',str(base/'FreshTypesAndAxioms.olean'),str(base/'FreshTypesAndAxioms.lean')],{'LEAN_PATH':str(base)+':'+leanpath})
manifest={'input_source':{'path':str(source),'sha256_before_read':expected,'sha256_on_copy':actual},'artifacts':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(base.iterdir()) if p.is_file() and p.name!='manifest.sha256.json'},'scope':'Only the new module and independent public-type/axiom wrapper were freshly compiled; imported existing Mathlib artifacts were used. No whole-project build or CI.'}
(base/'manifest.sha256.json').write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
