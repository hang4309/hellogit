#!/usr/bin/env python3
"""Hash first, then copy frozen mathematical texts and pinned old contracts."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

PIN='ad41ccec394051a4014da064dd8f3180041d728f'
PROOFS={
 'draft_od2_main/CRIM4_Q_O_D2_REPLY_TWO.md':'4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696',
 'draft_od2_root/CRIM4_Q_O_D2_SHORT_SUPPORT.md':'010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255',
 'draft_od2_left/CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md':'559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391',
 'draft_od2_left/CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md':'4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be',
 'draft_od2_right/CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md':'9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622',
 'draft_od2_right/CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md':'ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15',
}
p=argparse.ArgumentParser()
p.add_argument('--repo', required=True)
p.add_argument('--proof-dir', required=True)
p.add_argument('--output-dir', required=True)
a=p.parse_args()
root=Path(a.repo).resolve().parent
proof_dir=Path(a.proof_dir); proof_dir.mkdir(parents=True,exist_ok=True)
output_dir=Path(a.output_dir); output_dir.mkdir(parents=True,exist_ok=True)
records=[]; source_hashes={}
for relative, expected in PROOFS.items():
    src=root/relative
    data=src.read_bytes(); actual=hashlib.sha256(data).hexdigest()
    assert actual==expected, ('STOP proof hash',str(src),expected,actual)
    dest=proof_dir/src.name
    assert not dest.exists() or dest.read_bytes()==data, ('refuse replacement',str(dest))
    dest.write_bytes(data)
    records.append({'source':str(src),'sha256':actual,'copy':str(dest)})
    # Only mathematical text, never author's script or evidence.
    for name, expected_source in re.findall(r'\|\s*`?([A-Za-z0-9_]+\.(?:md|py))`?\s*\|\s*`?([0-9a-f]{64})`?\s*\|',data.decode()):
        assert name not in source_hashes or source_hashes[name]==expected_source
        source_hashes[name]=expected_source
source_dir=output_dir/'pinned_sources'; source_dir.mkdir(exist_ok=True)
sources=[]
for name, expected in sorted(source_hashes.items()):
    command=['git','-C',a.repo,'show',PIN+':research/'+name]
    r=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
    actual=hashlib.sha256(r.stdout).hexdigest()
    assert r.returncode==0 and actual==expected, ('STOP source hash',name,r.returncode,expected,actual,r.stderr.decode())
    (source_dir/name).write_bytes(r.stdout)
    sources.append({'path':'research/'+name,'sha256':actual,'argv':command,'exit':r.returncode})
(output_dir/'input_identity.json').write_text(json.dumps({'pin':PIN,'proofs':records,'sources':sources},indent=2)+'\n')
print(json.dumps({'proofs_verified':len(records),'pinned_sources_verified':len(sources),'proof_hashes':records,'source_hashes':sources},indent=2))
dfa_source=(source_dir/'crim4_family_automaton_check.py').read_text()
tree=ast.parse(dfa_source)
literal={}
for node in tree.body:
    if isinstance(node,(ast.Assign,ast.AnnAssign)):
        try:
            value=ast.literal_eval(node.value)
        except (ValueError,TypeError):
            continue
        names=[x.id for x in node.targets if isinstance(x,ast.Name)] if isinstance(node,ast.Assign) else [node.target.id] if isinstance(node.target,ast.Name) else []
        for name in names:
            if name.lower() in ('trans','transitions','accept','accepting','accepts','p_states','accept_states'):
                literal[name]=sorted(value) if isinstance(value,set) else value
print('DFA literal assignments:',json.dumps(literal))
