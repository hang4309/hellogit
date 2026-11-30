#!/usr/bin/env python3
"""Verify only package structure and exact relative-path SHA-256 bindings."""
import argparse
import hashlib
import json
from pathlib import Path
import re

p=argparse.ArgumentParser();p.add_argument('--root',required=True)
a=p.parse_args();root=Path(a.root).resolve();manifest=root/'SHA256SUMS'
entries={}
for line in manifest.read_text().splitlines():
    match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line)
    assert match,line
    digest,name=match.groups();relative=Path(name)
    assert not relative.is_absolute() and '..' not in relative.parts and name not in entries
    entries[name]=digest
actual={str(x.relative_to(root)) for x in root.rglob('*') if x.is_file() and x!=manifest}
assert actual==set(entries),{'missing':sorted(set(entries)-actual),'unexpected':sorted(actual-set(entries))}
for name,expected in entries.items():
    path=root/name;assert not path.is_symlink(),name
    digest=hashlib.sha256(path.read_bytes()).hexdigest();assert digest==expected,(name,expected,digest)
print(json.dumps({'files_verified':len(entries),'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),
                  'all_relative_hashes_match':True,'unexpected_files':0}))
