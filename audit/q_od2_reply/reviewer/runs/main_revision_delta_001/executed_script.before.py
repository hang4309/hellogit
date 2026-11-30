#!/usr/bin/env python3
"""Bind the retained original and the author's naming-only revision before comparing."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--repo',required=True);p.add_argument('--proof-dir',required=True);p.add_argument('--output-dir',required=True)
a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
name='CRIM4_Q_O_D2_REPLY_TWO.md'
old=(Path(__file__).resolve().parent/'frozen_proofs'/name).read_bytes()
new=(Path(a.proof_dir)/name).read_bytes()
old_sha=hashlib.sha256(old).hexdigest();new_sha=hashlib.sha256(new).hexdigest()
assert old_sha=='4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696'
assert new_sha=='1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16'
before=b'its J4 ending in 2';after=b'its J_d=(1,0,0,0,0,1,d,2)'
assert old.count(before)==1
assert new==old.replace(before,after)
delta=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='retained_original',tofile='author_revision'))
(out/'revision.diff').write_text(delta)
row={'original_sha256':old_sha,'revised_sha256':new_sha,'original_bytes':len(old),'revised_bytes':len(new),
     'exact_single_replacement':{'before':before.decode(),'after':after.decode()},
     'all_other_bytes_identical':True,'resolved_finding':'P2 non-premise naming cross-reference'}
(out/'revision_delta.json').write_text(json.dumps(row,indent=2)+'\n')
print(json.dumps(row));print(delta)
