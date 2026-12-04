#!/usr/bin/env python3
"""Independent exact-rational boundary probes; not a proof over the real domain."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib,json

def A(x): return F(2,3)+x/(2*(x-1))
def K(x,m,a,b): return max(F(0),F(a+b-m,3))/A(x)
def masses(m,a,b,c,t):
    return (F(1,2*(m+c+1+t)),F(1,2*(m+a+1+t)),
            F(1,a+b+4+2*t) if a+b+t>=m+1 else F(0),
            F(1,b+c+4+2*t) if b+c+t>=m+1 else F(0))
def factors(t,h):
    a,b,c=h
    return (F(0),F(0),b+2*a/F(1+t),b+2*c/F(1+t))

gate_count=0
for x,m,a,b in product((F(28),F(57,2),F(2000001,2)),(3,4,20),range(26),range(26)):
    assert (K(x,m,a,b)>=1)==(a+b>=m+4)
    gate_count+=1

scalar_count=0; maximum=F(0); witness=None
for m,a,b,c,t in product((3,4,9),range(7),range(7),range(7),range(2)):
    hs=[(F(0),F(0),F(0))]
    if a==2 and b<=2: hs.append((F(1),F(0),F(0)))
    if b==2 and a<=2 and c<=2: hs.append((F(0),F(1),F(0)))
    if c==2 and b<=2: hs.append((F(0),F(0),F(1)))
    for h in hs:
        val=sum((1+p)*u for p,u in zip(factors(t,h),masses(m,a,b,c,t)))
        assert val<=F(2,3)
        scalar_count+=1
        if val>maximum: maximum=val;witness=(m,a,b,c,t,h)
assert maximum==F(2,3)

zero=[]
for x in (F(6),F(13,2),F(28),F(1000000)):
    k=tuple(max(F(0),3-F(r,3))/A(x) for r in (5,6,10,9))
    w=(F(3,2)/A(x),F(4,3)/A(x),F(5,6)/A(x),F(5,6)/A(x))
    assert tuple(v>=1 for v in k)==(True,False,False,False)
    assert k[1]<1<w[1]
    short=2*F(1,12)/A(x)/w[0]
    assert short==F(1,9)
    excess_margin=1-short-F(2,5)-3*x/(7*x-4)
    assert excess_margin==(19*x-88)/(45*(7*x-4))>=F(13,855)
    zero.append({'x':x,'K':k,'W':w,'complete_short':short,'minimum_margin':excess_margin})

counted=[]
for c in (0,2,3):
    b=F(1,2*c+4);C=(0,1);Z=tuple(range(2,2+2*c));last=2+2*c
    U=C+Z+(last,);Q=C+(last,)
    weights={i:(2*b if i==last else b) for i in U}
    W={i:(F(3) if i==last else F(1)) for i in Q}
    delta={i:(c*b if i in C else F(0)) for i in Q}
    H=sum(weights[i]/W[i] for i in Q);D=sum(delta.values());S0=sum(weights[i] for i in Z)
    SW=sum(weights[i]*(1-1/W[i]) for i in Q)
    assert sum(weights.values())==1 and D==2*c*b==S0 and 1-H==S0+SW and H+D<=1
    counted.append({'c':c,'H':H,'Delta':D,'missing':S0,'normal':SW,'H_plus_Delta':H+D})

columns=[]
for x,heterogeneous in ((F(28),False),(F(57,2),True)):
    aa=A(x);raw_short=F(1,12)/aa;raw_long=x/(2*(x-1)*aa)
    kappa=6*(3*x-23)/(7*x-4);alpha=5/(x-16)
    # A formal 8-short + 2-long column. Long weights may vary under the contract.
    short_W=(F(2)/aa,F(2)/aa,F(4,3)/aa,F(4,3)/aa)
    short_f=factors(0,(F(0),F(1),F(0)))
    Hs=sum(2*raw_short/ww for ww in short_W)
    Ds=sum(2*raw_short/ww*f for ww,f in zip(short_W,short_f))
    long_w=(raw_long/F(3),2*raw_long/F(3))
    long_W=(kappa,2*kappa if heterogeneous else kappa)
    Hl=sum(w/ww for w,ww in zip(long_w,long_W));Dl=alpha*Hl
    SWs=sum(2*raw_short*(1-1/ww) for ww in short_W)
    SWl=sum(w*(1-1/ww) for w,ww in zip(long_w,long_W))
    bound=F(2,3)+x*(x-11)/(2*(x-16)*(3*x-23))
    assert Hs+Ds==F(2,3) and 8*raw_short+raw_long==1
    assert 1-Hs-Hl==SWs+SWl
    assert Hs+Hl+Ds+Dl<=bound<=F(121,122)
    assert Ds+Dl+F(1,122)<=SWs+SWl
    if x==28: assert Hs+Hl+Ds+Dl==F(121,122)
    columns.append({'x':x,'heterogeneous_long_W':heterogeneous,'H_short':Hs,'Delta_short':Ds,
                    'H_long':Hl,'Delta_long':Dl,'full_H_plus_Delta':Hs+Hl+Ds+Dl,'bound':bound,
                    'one_full_ledger_slack':SWs+SWl})

print(json.dumps({'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Finite exact boundary probes only; analytic universal review is separate.',
 'original_gate_cases':gate_count,'scalar_simplex_vertex_cases':scalar_count,
 'diagnostic_maximum':maximum,'maximum_witness':witness,'zero_loss_pools':zero,
 'counted_missing_columns':counted,'complete_common_columns':columns},indent=2,default=str))
