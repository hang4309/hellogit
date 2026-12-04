#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parents[4]
EXPECTED='ce8208b8da546b77b2dbc6425d03e62eb7b0b6d80cfbd2d494289e9b9a0e2b8d'

def mass(S,w):return sum((w[i] for i in S),F(0))

def finite_case(name,U,L,Q,C,w,W,a,k):
    assert C<=Q<=L<=U and mass(U,w)==1 and all(w[i]>=0 for i in U)
    assert all(W[i]>=1 for i in Q) and 0<=a and 1+a<=k and all(W[i]>=k for i in C)
    d={i:a*w[i]/W[i] if i in C else F(0) for i in Q}
    H=sum((w[i]/W[i] for i in Q),F(0));D=mass(Q,d)
    S0=mass(U-L,w);SK=mass(L-Q,w)
    SW=sum((w[i]*(1-1/W[i]) for i in Q),F(0))
    assert 1-H==S0+SK+SW and min(S0,SK,SW,H)>=0 and H<=1
    assert all(w[i]/W[i]+d[i]<=w[i] for i in Q)
    margin=(1-(1+a)/k)*mass(C,w)
    assert D<=SW and H+D<=1-margin<=1
    return {'case':name,'H':str(H),'Delta':str(D),'S0':str(S0),'SK':str(SK),
            'SW':str(SW),'claimed_margin':str(margin),'final_load':str(H+D)}

def main():
    p=ROOT/'audit/narayanan01/round52/public_spec.md';actual=hashlib.sha256(p.read_bytes()).hexdigest()
    assert actual==EXPECTED
    cases=[]
    cases.append(finite_case('heterogeneous short W=1 retained; exact margin',set(range(4)),set(range(4)),set(range(4)),{0,1,2},
        {0:F(1,10),1:F(2,10),2:F(3,10),3:F(4,10)}, {0:F(3),1:F(3),2:F(3),3:F(1)},F(1),F(3)))
    cases.append(finite_case('legal and qualification exclusions',set(range(4)),{0,1,2},{0,1},{0},
        {0:F(1,10),1:F(2,10),2:F(3,10),3:F(4,10)}, {0:F(3),1:F(1)},F(1),F(3)))
    cases.append(finite_case('empty selected set',set(range(2)),{0,1},{0,1},set(),
        {0:F(1,3),1:F(2,3)}, {0:F(1),1:F(7)},F(0),F(1)))
    cases.append(finite_case('empty qualified set',{0},{0},set(),set(),{0:F(1)},{},F(0),F(1)))
    cases.append(finite_case('zero raw weight selected',{0,1},{0,1},{0,1},{0},
        {0:F(0),1:F(1)}, {0:F(3),1:F(1)},F(2),F(3)))
    U=set(range(6));L=Q=C={0,1};Z={2,3,4,5};c=F(1,6)
    w={i:c for i in U};W={i:F(1) for i in Q};d={i:c for i in Q}
    H=sum(w[i]/W[i] for i in Q);D=mass(Q,d);S0=mass(U-L,w)
    assert C<=Q<=L<=U and Z<=U-L and len(C)<=2 and len(Z)>=4
    assert D<=2*c and 4*c<=S0 and H+D<=1-2*c
    checks=0
    for x0 in (190,191,1000):
        x=F(x0);ub=(8*x-2)/(3*(x-1));k=(9*x-117)/(8*x-2)
        for ell in (x-1,x+13):
            for m in (F(3),F(6)):
                for r in (F(0),F(36)):
                    for A in (ub,ub/2):
                        assert k<=max(F(0),m-r/ell)/A;checks+=1
    for x0 in (38,39,1000):
        x=F(x0);ub=(7*x-4)/(6*(x-1));k=(18*x-234)/(7*x-4)
        a=8/(x-25);mu=(11*x*x-561*x+5782)/((18*x-234)*(x-25))
        assert 1-(1+a)/k==mu>0
        for ell in (x-1,x+13):
            for m in (F(3),F(6)):
                for r in (F(0),F(36)):
                    for A in (ub,ub/2):
                        assert k<=max(F(0),m-r/ell)/A;checks+=1
    for A in (F(8,3)+F(1,1000000),F(3),F(100)):
        for r in (F(2),F(9),F(100)):
            assert max(F(0),3-r/3)/A<F(7,8);checks+=1
    assert F(18*38-234,7*38-4)==F(225,131)
    assert F(11*38**2-561*38+5782,(18*38-234)*(38-25))==F(58,975)
    print(json.dumps({'spec_sha256':actual,'finite_cases':cases,
      'shared_set_case':{'H':str(H),'Delta':str(D),'missingSlack':str(S0),'c':str(c),'final_load':str(H+D),'bound':str(1-2*c)},
      'exact_rational_gate_controls':checks,
      'two_circle_polynomial_identity':'11*x^2-561*x+5782=(x-38)*(11*x-143)+348',
      'verification_scope':'diagnostic controls plus independent symbolic proof review; no Lean execution'},indent=2))

if __name__=='__main__':main()
