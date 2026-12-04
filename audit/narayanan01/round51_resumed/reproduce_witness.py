#!/usr/bin/env python3
"""Replay the single frozen N=60 witness, without changing archived evidence."""
from pathlib import Path
import argparse, gzip, hashlib, json, shutil, subprocess, sys

HERE=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def decoded(p): return gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    original=HERE/'candidate_review'/'independent_control.py'
    run=out/'independent_control.py'
    shutil.copyfile(original,run)
    before=sha(run)
    proc=subprocess.run([sys.executable,str(run)],capture_output=True)
    (out/'stdout.txt').write_bytes(proc.stdout)
    (out/'stderr.txt').write_bytes(proc.stderr)
    checks={}
    if proc.returncode==0:
        for name in ['summary.json','columns.json','complete_sources.json.gz','inverse_slots.json.gz']:
            frozen=HERE/'candidate_review'/name
            actual=out/name
            a,b=decoded(frozen),decoded(actual)
            checks[name]={'decoded_equal':a==b,
                         'frozen_decoded_sha256':hashlib.sha256(a).hexdigest(),
                         'replayed_decoded_sha256':hashlib.sha256(b).hexdigest()}
    result={'command':[sys.executable,str(run)],'returncode':proc.returncode,
            'source_sha256_before':before,'source_sha256_after':sha(run),
            'source_equals_frozen':before==sha(original),
            'comparisons':checks,
            'scope':'Only the named N=60 shifted-root control, not the >=128 or >=130 theorem'}
    result['passed']=(proc.returncode==0 and not proc.stderr and before==sha(run)==sha(original)
                      and len(checks)==4 and all(v['decoded_equal'] for v in checks.values()))
    (out/'replay_receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 0 if result['passed'] else 1
if __name__=='__main__': raise SystemExit(main())
