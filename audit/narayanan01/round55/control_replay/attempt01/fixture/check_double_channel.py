#!/usr/bin/env python3
"""Independent check of the e=28 simultaneous two-short positive witness.

Imports only this reviewer's separately written literal-graph engine.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
from check_double_ordinary import Control, CORE, matching, serial

c=Control(28);e=c.e;o=lambda i:12+i
C1=(0,8,o(2),o(3));C2=(5,6,o(4),o(5))
L=(1,o(6),2,o(7),3,o(8),4,o(9),11,o(10))+tuple(o(i) for i in range(11,e+1))
t=c.target(10,((7,9),(o(0),o(1))),(C1,C2,L))
all_parts=((10,),)+t[1]+t[2]+c.sats
assert len(set(a for p in all_parts for a in p))==sum(map(len,all_parts))==e+33
assert all(c.legal_cycle(p) for p in t[2]+c.sats)
assert all(c.edge(*p) for p in t[1])
rows={
    'T':c.row((10,o(2),o(3)),((0,8),(7,9),(o(0),o(1))),(C2,L)),
    'V':c.row((10,o(4),o(5)),((5,6),(7,9),(o(0),o(1))),(C1,L))
}
expected_h={'T':F(1),'V':F(1,2)}
results={};total_increment=F()
for name,s in rows.items():
    K,W,beta,r,J,deg=c.data(s)
    assert (r,J,deg)==(2,0,28) and K==W and K>=1 and beta/W==F(1,28)
    pools=[p for p in c.outputs(s) if c.pool_h(p,ordinary_only=False)]
    assert len(pools)==4 and all(c.pool_h(p,ordinary_only=False)==expected_h[name] for p in pools)
    ledgers=[c.ledger(p) for p in pools]
    assert len(set(d['H'] for d in ledgers))==1
    H=ledgers[0]['H'];rho=max(F(),H+expected_h[name]-1)/H
    loss=4*rho*beta/W
    total_increment+=loss/2
    if name=='T':assert loss==F(1,7)
    else:
        assert H==F(1478139301,2856688380)
        assert loss==F(49795111,10346975107)
        long_types=Counter();invalid_blocks=[]
        for size,w,rs,legal in c.inverse_slots(min(pools)):
            if size!=e:continue
            p=next(p for p in rs[1] if p not in min(pools)[1])
            if not legal:
                invalid_blocks.append(p);continue
            k,ww,bb,rr,jj,dd=c.data(rs)
            assert k>=1
            long_types[(rr,jj,dd)]+=1
        assert len(invalid_blocks)==16
        assert set(invalid_blocks)==set(map(lambda p:tuple(sorted(p)),[(1,o(6)),(o(6),2),(2,o(7)),(o(7),3),(3,o(8)),(o(8),4),(o(9),11),(o(e-1),o(e))]))
        assert long_types=={(21,10,12*e-76):2,(19,10,12*e-68):2,(18,7,12*e-70):2,(18,11,12*e-62):4,(18,9,12*e-66):2*(e-13)}
        results['V_long_inverse_types']={str(k):v for k,v in long_types.items()}
        exact=F(31,84)+F(2,12*e-76)+F(2,12*e-68)+F(2,12*e-70)+F(4,12*e-62)+F(2*(e-13),12*e-66)
        assert H==exact
    assert t in c.outputs(s)
    results[name]=dict(K=K,W=W,f=beta/W,pool_count=len(pools),pool_h=expected_h[name],pool_ledger=ledgers[0],rho=rho,exact_loss=loss)
ledger=c.ledger(t)
arriving=[]
for size,w,s,legal in c.inverse_slots(t):
    if size!=4 or not legal or c.data(s)[0]<1:continue
    pools=[p for p in c.outputs(s) if c.pool_h(p,ordinary_only=False)]
    if pools:
        arriving.append(s)
assert len(arriving)==4
assert total_increment==F(763967206,10346975107)
assert ledger['H']==F(10407790787,37349295984)
assert ledger['S0']==F(11,25) and ledger['SK']==F(9,50) and ledger['SW']==F(94623542173,933732399600)
assert ledger['H']+total_increment==F(19460398498702348559,55207462258631867184)<1
results['shared_receiver']=dict(ledger=ledger,actual_short_arrivals=len(arriving),exact_increment=total_increment,final_load=ledger['H']+total_increment)
p=Path(__file__).resolve().parent/'double_channel_control_results.json'
p.write_text(json.dumps(serial(results),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(serial(results),ensure_ascii=False,indent=2))
