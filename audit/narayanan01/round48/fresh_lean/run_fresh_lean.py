#!/usr/bin/env python3
"""Compile verified source and independent wrapper with no project olean fallback."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--wrapper-sha256',required=True)
    a=ap.parse_args();base=Path(__file__).resolve().parent
    src=base/'source';obj=base/'objects';logs=base/'logs'
    repo=Path('/workspace/scratch/b2c15bdc70ea/open-math-research')
    bindir=Path('/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin')
    inputs={'PUBLIC_SPEC.md':'f3be3774ef637fea91bd63d6747cb99ad81a67cd7b56f5c6fd5bd165e16cdc46',
            'Narayanan48MatchingConflicts.lean':'694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc',
            'Narayanan47MatchingExclusivity.lean':'968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752',
            'R48FreshPublicWrapper.lean':a.wrapper_sha256}
    for name,wanted in inputs.items():
        if sha(src/name)!=wanted:raise RuntimeError('source hash gate failed: '+name)
    if any(obj.iterdir()):raise RuntimeError('fresh object directory is not empty')
    original=(base/'probe/dependency_path.stdout').read_text().strip()
    excluded=str(repo/'.lake/build/lib/lean')
    deps=[p for p in original.split(os.pathsep) if p!=excluded]
    dependency_path=os.pathsep.join([str(obj)]+deps)
    env=os.environ.copy();env['PATH']=str(bindir)+os.pathsep+env.get('PATH','')
    env['LEAN_PATH']=dependency_path
    receipts={'inputs':inputs,'cwd':str(repo),'original_dependency_path':original,
              'removed_repository_project_object_directory':excluded,
              'actual_LEAN_PATH':dependency_path,'fresh_object_directory':str(obj),
              'runner_sha256':sha(Path(__file__).resolve()),'commands':[],
              'scope':'Necessary matching signature theorems only; no graph flow theorem or branch CI.'}
    def command(name,argv,input_name):
        rec={'name':name,'command':argv,'cwd':str(repo),'LEAN_PATH':dependency_path,
             'source_file':str(src/input_name),'source_sha256':sha(src/input_name),'start_utc':now()}
        p=subprocess.run(argv,cwd=repo,env=env,capture_output=True)
        rec['end_utc']=now();rec['exit_code']=p.returncode
        for channel,data in (('stdout',p.stdout),('stderr',p.stderr)):
            filename=name+'.'+channel;(logs/filename).write_bytes(data)
            rec[channel+'_file']='logs/'+filename;rec[channel+'_sha256']=hashlib.sha256(data).hexdigest()
            rec[channel+'_bytes']=len(data)
        receipts['commands'].append(rec)
        (base/'EXECUTION_RECEIPT.json').write_text(json.dumps(receipts,sort_keys=True,indent=2)+'\n')
        print(json.dumps({'stage':name,'exit_code':p.returncode,'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr)}),flush=True)
        if p.returncode:raise RuntimeError('actual Lean command failed; full evidence preserved: '+name)
        return p.stdout.decode()
    try:
        for stem in ('Narayanan47MatchingExclusivity','Narayanan48MatchingConflicts','R48FreshPublicWrapper'):
            command('compile_'+stem,[str(bindir/'lean'),'-R',str(src),'-o',str(obj/(stem+'.olean')),
                                     '-i',str(obj/(stem+'.ilean')),str(src/(stem+'.lean'))],stem+'.lean')
        dep48=command('deps_new_source',[str(bindir/'lean'),'-R',str(src),'--deps',str(src/'Narayanan48MatchingConflicts.lean')],
                      'Narayanan48MatchingConflicts.lean')
        depwrapper=command('deps_wrapper',[str(bindir/'lean'),'-R',str(src),'--deps',str(src/'R48FreshPublicWrapper.lean')],
                          'R48FreshPublicWrapper.lean')
        if str(obj/'Narayanan47MatchingExclusivity.olean') not in dep48:
            raise RuntimeError('new source did not resolve the fresh R47 dependency')
        if str(obj/'Narayanan48MatchingConflicts.olean') not in depwrapper:
            raise RuntimeError('wrapper did not resolve the freshly compiled R48 object')
        receipts['resolved_fresh_R47_and_R48']=True
        receipts['object_hashes']={str(p.relative_to(base)):sha(p) for p in sorted(obj.iterdir()) if p.is_file()}
        receipts['status']='All actual compiler and dependency-resolution commands exited zero'
    finally:
        (base/'EXECUTION_RECEIPT.json').write_text(json.dumps(receipts,sort_keys=True,indent=2)+'\n')
        files=[p for p in base.rglob('*') if p.is_file() and p!=base/'SHA256SUMS.txt']
        (base/'SHA256SUMS.txt').write_text(''.join(sha(p)+'  '+str(p.relative_to(base))+'\n' for p in sorted(files)))


if __name__=='__main__':main()
