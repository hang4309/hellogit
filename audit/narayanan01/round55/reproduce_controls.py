#!/usr/bin/env python3
"""Replay four independently authored R55 controls in a fresh fixture.

The fixed-core and named e=28 checks are diagnostics, not the unbounded
proof. Sources and expected exact JSON are pinned; failed attempts are
preserved and an existing output directory is never reused.
"""
from pathlib import Path
import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
INPUT = HERE / 'independent_math_review'
PINNED = {
    'check_double_ordinary.py': 'ac0503a7c4fea8ef29c02bcf4a2fffba1f7db9b083035860b39242f4236d81bf',
    'double_ordinary_control_results.json': '7533a364a85cc24920f2d3fd9b632b076649673674b954d950c11ceda2d39cdd',
    'check_short_core_cases.py': 'e87a7316c4a5210a3457a79009a7170098f4d47b604e9a68907e72975d8958f7',
    'short_core_cases_results.json': '549f05a5d131781d942b9931a758da92239744c334b473f71c0539b5f0cba559',
    'check_double_channel.py': '07b776c7b8e6b8d9edded61cd6814893c55cb9a1256edbb098185382e20850ae',
    'double_channel_control_results.json': '3e084b49cccb336ea0882dfffc9622241dfcb3543bc35665d88c906bbe20324f',
    'check_long_symbols.py': '60c51295606cc153ecb9aa1568a1113c7b4a509f98b863919aedca1ba224e020',
    'long_symbol_results.json': 'ccee21a99ce4f0886c3c1363f1c9962987833cf9a487cd6d60c9950fa99d5ac3',
}
CASES = [
    ('check_double_ordinary.py', 'double_ordinary_control_results.json'),
    ('check_short_core_cases.py', 'short_core_cases_results.json'),
    ('check_double_channel.py', 'double_channel_control_results.json'),
    ('check_long_symbols.py', 'long_symbol_results.json'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_json(path, value):
    with path.open('x') as f:
        f.write(json.dumps(value, indent=2)+'\n')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    fixture=out/'fixture'
    fixture.mkdir()
    records=[]
    receipt=dict(started_utc=utc(),passed=False,records=records,
        scope='Four independently authored fixed-core/named controls and exact symbolic identities; not the unbounded graph proof.')
    rc=1
    try:
        import sympy
        receipt['sympy_version']=sympy.__version__
        if sympy.__version__!='1.14.0':
            raise ValueError('Expected pinned sympy 1.14.0')
        receipt['git_head']=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
        receipt['runner_sha256']=sha(Path(__file__).resolve())
        receipt['input_hashes']={}
        for name,digest in PINNED.items():
            p=INPUT/name
            actual=sha(p)
            receipt['input_hashes'][name]=actual
            if actual!=digest:
                raise ValueError('Frozen independent input mismatch: '+name)
            if name.endswith('.py'):
                (fixture/name).write_bytes(p.read_bytes())
        env=os.environ.copy()
        env['PYTHONDONTWRITEBYTECODE']='1'
        env['PYTHONHASHSEED']='0'
        for script,result in CASES:
            argv=[sys.executable,str(fixture/script)]
            rec=dict(script=script,argv=argv,cwd=str(fixture),started_utc=utc())
            records.append(rec)
            p=subprocess.run(argv,cwd=fixture,env=env,capture_output=True)
            stdout=out/(script+'.stdout.txt')
            stderr=out/(script+'.stderr.txt')
            stdout.write_bytes(p.stdout);stderr.write_bytes(p.stderr)
            rec.update(completed_utc=utc(),returncode=p.returncode,
                       stdout_sha256=sha(stdout),stderr_sha256=sha(stderr))
            if p.returncode:
                raise RuntimeError('Control failed: '+script)
            produced=fixture/result
            got=json.loads(produced.read_text())
            expected=json.loads((INPUT/result).read_text())
            printed=json.loads(p.stdout)
            rec.update(result_sha256=sha(produced),expected_sha256=PINNED[result],
                       exact_json_matches=(got==expected),stdout_matches=(printed==got))
            if got!=expected or printed!=got:
                raise ValueError('Independent exact result mismatch: '+script)
            write_json(out/(script+'.command.json'),rec)
        receipt['passed']=True
        rc=0
    except Exception as exc:
        receipt['error']=str(exc)
    finally:
        receipt['completed_utc']=utc()
        write_json(out/'receipt.json',receipt)
        print(json.dumps(receipt,indent=2))
    return rc


if __name__=='__main__':
    raise SystemExit(main())
