#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parents[4]
EXPECTED='4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc'

def case(x,m,kind):
    A=(7*x-4)/(6*(x-1));k=(18*x-234)/(7*x-4);a=8/(x-25)
    B=x/(2*(x-1)*A)
    short=[(1/(12*A),m/A,F(0))]*8
    long=[]
    if kind=='sharp':long=[(B,k,a*B/k)]
    elif kind=='heterogeneous':long=[(B/3,k,a*B/(3*k)),(2*B/3,2*k,a*B/(3*k))]
    elif kind=='zero':long=[(F(0),k,F(0))]
    elif kind=='empty':long=[]
    sh=sum(w/W for w,W,d in short);lh=sum((w/W for w,W,d in long),F(0))
    delta=sum((d for w,W,d in long),F(0));bound=F(2,9)+x*(x-17)/(6*(x-25)*(x-13))
    margin=(11*x*x-481*x+4550)/(18*(x-25)*(x-13))
    assert A>0 and k>1 and all(W>=1 for w,W,d in short+long)
    assert sh==2/(3*m) and lh<=x/(6*(x-13))
    assert sh+lh+delta<=bound<1 and 1-bound==margin>0
    return {'x':str(x),'m':str(m),'kind':kind,'short':str(sh),'long':str(lh),
            'increment':str(delta),'complete_load':str(sh+lh+delta),'bound':str(bound),
            'margin':str(margin),'long_edge_exceeds_raw':any(w/W+d>w for w,W,d in long)}

def main():
    actual=hashlib.sha256((ROOT/'audit/narayanan01/round52/public_spec.md').read_bytes()).hexdigest()
    assert actual==EXPECTED
    # Exact coefficient calculation of (x-30)(11x-151)+20.
    assert [(-30)*(-151)+20, -151-330,11]==[4550,-481,11]
    cases=[case(F(x),m,k) for x,m,k in [(30,F(3),'sharp'),(30,F(7,2),'heterogeneous'),
              (30,F(6),'empty'),(30,F(3),'zero'),(34,F(3),'sharp'),(38,F(3),'sharp'),(1000,F(3),'sharp')]]
    assert cases[0]['complete_load']=='151/153' and cases[0]['margin']=='2/153'
    assert cases[0]['long_edge_exceeds_raw']
    # The strengthened >=30 original-gate quotient still has positive numerator.
    assert 3-F(36,29)>0 and F(306,206)>1
    print(json.dumps({'spec_sha256':actual,'new_definition_count':2,'total_definition_count':11,
        'total_theorem_count':12,'polynomial':'(x-30)(11x-151)+20',
        'two_circle_k30':str(F(306,206)),'cases':cases,
        'scope':'new contracts independently checked; no new Lean execution'},indent=2))

if __name__=='__main__':main()
