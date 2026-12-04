#!/usr/bin/env python3
"""Fresh project-object compilation and frozen public-contract verification."""
from pathlib import Path
import argparse, hashlib, json, os, subprocess, sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
CONTRACT=HERE/'formal_audit'/'new_contract'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--lean')
    ap.add_argument('--dependency-path')
    args=ap.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    objects=out/'objects'; objects.mkdir()
    freeze=json.loads((CONTRACT/'freeze_receipt.json').read_text())
    adapter=json.loads((CONTRACT/'adapter_change_record.json').read_text())
    expected={CONTRACT/name:digest for name,digest in freeze['frozen_files'].items()}
    expected[HERE/'public_spec.md']=freeze['spec_sha256']
    expected[CONTRACT/'FrozenContractAdapter.lean']=adapter['adapter_wrapper_sha256']
    integrity={str(p.relative_to(ROOT)):{'expected':digest,'actual':sha(p)}
               for p,digest in expected.items()}
    (out/'frozen_input_hashes.json').write_text(json.dumps(integrity,indent=2)+'\n')
    if any(v['actual']!=v['expected'] for v in integrity.values()):
        raise SystemExit('Frozen specification/definition/contract/checker hash mismatch')
    lean=args.lean or subprocess.check_output(['lake','env','which','lean'],cwd=ROOT,text=True).strip()
    dep=args.dependency_path or subprocess.check_output(['lake','env','printenv','LEAN_PATH'],cwd=ROOT,text=True).strip()
    project_build=(ROOT/'.lake/build').resolve()
    retained=[];removed=[]
    for entry in dep.split(os.pathsep):
        if not entry: continue
        resolved=(ROOT/entry).resolve()
        if resolved==project_build or project_build in resolved.parents:
            removed.append(entry)
        else: retained.append(str(resolved))
    env=os.environ.copy();env['LEAN_PATH']=os.pathsep.join([str(objects),*retained])
    records=[]
    def run(name,argv):
        p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True)
        stdout=out/(name+'.stdout.txt');stderr=out/(name+'.stderr.txt')
        stdout.write_bytes(p.stdout);stderr.write_bytes(p.stderr)
        rec={'argv':argv,'cwd':str(ROOT),'LEAN_PATH':env['LEAN_PATH'],
             'returncode':p.returncode,'stdout_sha256':sha(stdout),'stderr_sha256':sha(stderr)}
        command=out/(name+'.command.json');command.write_text(json.dumps(rec,indent=2)+'\n')
        records.append({'name':name,**rec})
        if p.returncode: print(p.stdout.decode(errors='replace'));print(p.stderr.decode(errors='replace'),file=sys.stderr)
        return p.returncode,stdout,command
    files=[
      ('01_r50',ROOT/'Narayanan50CoupledRestoration.lean','Narayanan50CoupledRestoration'),
      ('02_r51',ROOT/'Narayanan51ShiftedRoot.lean','Narayanan51ShiftedRoot'),
      ('03_definitions',CONTRACT/'IndependentDefinitions.lean','IndependentDefinitions'),
      ('04_contract',CONTRACT/'FrozenContractAdapter.lean','FrozenContractAdapter')]
    inputs={str(p.relative_to(ROOT)):sha(p) for _,p,_ in files}
    rc=0
    for name,p,module in files:
        rc,stdout,command=run(name,[lean,'-o',str(objects/(module+'.olean')),str(p)])
        if rc: break
    if rc==0:
        rc,_,_=run('05_axiom_gate',[sys.executable,str(CONTRACT/'check_axioms.py'),
             '--stdout',str(stdout),'--command',str(command),'--output',str(out/'axioms.json')])
    result={'git_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            'project_objects_initially_empty':True,'input_sha256':inputs,'records':records,
            'frozen_input_hashes':integrity,'removed_project_build_paths':removed,
            'retained_dependency_paths':retained,
            'passed':rc==0,
            'scope':'Fresh R50/R51 local finite algebra contracts; no encoded graph theorem'}
    (out/'receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'git_head':result['git_head'],'passed':result['passed'],
                      'input_sha256':inputs,'commands':len(records)},indent=2))
    return rc
if __name__=='__main__':raise SystemExit(main())
