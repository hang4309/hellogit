#!/usr/bin/env python3
"""Only seven named legal edges and three exact OAE prefix checks."""
from pathlib import Path
import hashlib,json
from inventory_send import form,one_step,expr
base=Path(__file__).resolve().parent
print('NEW_HELPER_SHA256',hashlib.sha256((base/'inventory_send.py').read_bytes()).hexdigest())
d=(1,0)
plus=(1,1)
edges=[
    ('S_D8_child_M12',form(1,1,0,1,1,d,1,0),'M12',form(2,0,1,1,d,1,0)),
    ('S_M12_child_D7',form(2,0,1,1,d,1,1),'D7',form(2,0,1,1,d,1,0)),
    ('S_M23_child_D7',form(1,1,1,1,d,1,1),'D7',form(1,1,1,1,d,1,0)),
    ('P_D1_child_D5',form(1,1,d,1,1),'D5',form(1,1,d,1,0)),
    ('P_D4_child_D7',form(1,0,1,0,d,1,1),'D7',form(1,0,1,0,d,1,0)),
    ('P_M34_child_D6',form(1,0,2,d,1,1),'D6',form(1,0,2,d,1,0)),
    ('P_M56_child_D6',form(1,0,1,1,plus,1),'D6',form(1,0,1,1,plus,0)),
]
for label,start,operation,target in edges:
    raw,_=one_step(start,3)
    assert dict(raw)[operation]==target,(label,raw)
    print('LEGAL_EDGE',label,expr(start),operation,expr(target))

# Direct row/column inequalities, not an inference from a DFA state.
prefixes=[(2,0,1,1),(1,1,1,1),(1,1)]
for prefix in prefixes:
    total=0;bottom=[]
    for x in prefix:
        total+=x;bottom.append(total)
    rows=list(reversed(bottom))
    cols=[sum(r>=j for r in rows) for j in range(1,max(rows)+1)]
    assert all(v%2==0 for v in rows[::2])
    assert all(v%2==0 for v in cols[::2])
    print('OAE_PREFIX',prefix,'TOP_ROWS',rows,'COLUMN_HEIGHTS',cols)
print('Seven named reply edges and three exact OAE prefixes checked. No SG evaluator was used.')
