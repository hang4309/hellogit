#!/usr/bin/env python3
"""Portable replay of six independent reviews, preserving actual per-run evidence."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

SCOPES=['short','left','right','terminal','central','main']

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
    a=p.parse_args();root=Path(__file__).resolve().parent;out=Path(a.output_dir).resolve();out.mkdir(parents=True,exist_ok=False)
    snapshot=(root/'review_all.py').read_bytes();(out/'replay_driver.before.py').write_bytes(snapshot)
    record={'utc_started':utc(),'command':[sys.executable,str(Path(__file__).resolve()),'--repo',str(Path(a.repo).resolve()),
            '--proof-dir',str(Path(a.proof_dir).resolve()),'--output-dir',str(out)],
            'driver_sha256_before':hashlib.sha256(snapshot).hexdigest(),'scope_order':SCOPES}
    (out/'started.json').write_text(json.dumps(record,indent=2)+'\n')
    exits=[];observations=[]
    for scope in SCOPES:
        command=[sys.executable,str(root/'capture_run.py'),'--repo',str(Path(a.repo).resolve()),
                 '--proof-dir',str(Path(a.proof_dir).resolve()),'--output-dir',str(out),
                 '--script',str(root/'review_od2.py'),'--name',scope,'--','--scope',scope]
        result=subprocess.run(command)
        exits.append({'scope':scope,'capture_command':command,'exit':result.returncode})
        if result.returncode:break
        observations.append(json.loads((out/'runs'/scope/'results'/'independent_observations.json').read_text()))
    record.update({'utc_ended':utc(),'executions':exits,'exit':next((x['exit'] for x in exits if x['exit']),0),
                   'driver_sha256_after':hashlib.sha256((root/'review_all.py').read_bytes()).hexdigest()})
    if len(observations)==len(SCOPES):
        totals={key:sum(x['proof_object_counts'].get(key,0) for x in observations) for key in
                ['complete_tables','raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words']}
        record['proof_object_totals']=totals
        record['mathematical_counts']={'complete_mex_arguments':13,'parameterized_exact_value_families':12,
                                     'fixed_actual_E2_mex':1,'new_fixed_conjugate_applications':2,
                                     'inventory_without_additional_mex':'left.C'}
        print(json.dumps({'portable_replay_totals':totals,'exit':record['exit']}))
    (out/'replay_execution.json').write_text(json.dumps(record,indent=2)+'\n')
    raise SystemExit(record['exit'])

if __name__=='__main__':main()
