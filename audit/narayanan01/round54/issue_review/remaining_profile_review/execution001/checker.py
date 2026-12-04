#!/usr/bin/env python3
"""One explicit prospective {4,4,28} source, not an admitted R54 domain."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,importlib.util,json
p=Path('audit/narayanan01/round54/issue_review/case202_v1_review/independent_202_check.py')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='20397d0db19ac2da06d555ed2e5093ade052928e8aed24c9530d7320626a3a6c'
spec=importlib.util.spec_from_file_location('own_r54_geometry',p);r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
e=28
# Engine's constructor determines the ordinary count as argument-3.
# Here the graph has q=e+1; the ACTUAL cycles below have lengths 4,4,e.
en=r.Engine(e+4);o=en.O
R1=o[:4];R2=o[4:8]
S=(1,o[8],2,o[9],3,o[10],4,o[11],5,o[12],6,o[13],11)+o[14:]
assert len(en.V)==61 and len(o)==29 and len(S)==e
assert all(r.op.valid_cycle(en.F,c) for c in (R1,R2,S))
s=en.source([(10,o[2],o[3])]+list(en.SAT),[R2,S],[(0,8),(7,9),(o[0],o[1])])
K,W,channels=en.metrics(s);rows=en.forward(s);loss,pools=en.loss(s)
A=r.op.phi((R1,R2,S))
assert A==Q(50,27) and K==W==Q(63,50) and len(rows)==28
assert len(pools)==4 and loss==Q(1,7)
for p in pools:
    assert p['h']=='1' and p['rho']=='1' and Q(p['H'])>0 and Q(p['normalized'])==Q(1,28)
    assert p['target'][0]==10 and tuple(sorted(len(c) for c in p['target'][2]))==(4,4,28)
assert sum(c['degree'] for c in channels)==28
print(json.dumps({'scope':'Prospective new demand only: this profile is not already in the R54 union.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'e':e,'q':len(o),'n':len(en.V),
 'source':s,'A':A,'original_K':K,'complete_W':W,'all_channels':channels,'actual_output_count':len(rows),
 'prospective_pool_entries':pools,'prospective_combined_loss':loss},indent=2,default=str))
