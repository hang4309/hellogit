#!/usr/bin/env python3
"""R-only execution recorder; all files stay in this separate subdirectory."""
import hashlib
import json
import pathlib
import subprocess
import sys

ROOT=pathlib.Path(__file__).resolve().parent
def digest(data): return hashlib.sha256(data).hexdigest()

name=sys.argv[1]
assert sys.argv[2]=='--' and all(c in 'abcdefghijklmnopqrstuvwxyz0123456789_-' for c in name)
record=ROOT/'runs'/name
record.mkdir(parents=True,exist_ok=False)
argv=sys.argv[3:]
sources=[]
seen=set()
for p in [pathlib.Path(__file__).resolve()]+[pathlib.Path(x).resolve() for x in argv if pathlib.Path(x).is_file()]:
    if str(p) in seen: continue
    seen.add(str(p))
    data=p.read_bytes()
    saved=record/('source_%02d_'%len(sources)+p.name)
    saved.write_bytes(data)
    sources.append({'original':str(p),'saved':str(saved),'sha256':digest(data)})
(record/'command.json').write_text(json.dumps({'argv':argv,'cwd':str(ROOT),'outer_invocation':[sys.executable,str(__file__),*sys.argv[1:]],'sources':sources},ensure_ascii=False,indent=2)+'\n')
result=subprocess.run(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
(record/'stdout.txt').write_bytes(result.stdout)
(record/'stderr.txt').write_bytes(result.stderr)
(record/'exit.json').write_text(json.dumps({'returncode':result.returncode})+'\n')
hashes={p.name:digest(p.read_bytes()) for p in sorted(record.iterdir()) if p.is_file()}
(record/'record_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n')
sys.stdout.buffer.write(result.stdout)
sys.stderr.buffer.write(result.stderr)
print(json.dumps({'record':str(record),'returncode':result.returncode,'record_hashes_sha256':digest((record/'record_hashes.json').read_bytes())}),flush=True)
raise SystemExit(result.returncode)
