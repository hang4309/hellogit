#!/usr/bin/env python3
"""Correct original-support allocation; joint (2,0,2)/(2,1,1) cap.

Exploration001 is retained unchanged: it inherited an incorrect blanket
C7 allocation. Here exactly the original four C7 supports get 2/3 at123;
every additional support uses the original R51 uniform allocation.
The mixed-row policy tested here is supplied by the mixed-core drafter.
No claim of independent verification or unbounded proof is made by a run.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import json
import explore_receiver_001 as base

OUT=Path(__file__).resolve().parent
ORIGINAL_C7={
    (0,1,2,3,4,5,6),(0,1,2,3,4,5,8),
    (0,1,2,3,4,7,8),(0,1,2,3,4,9,10),
}
def allocation(U,v):
    special={
      (0,7,8,9,10):{9:F(1),10:F(1)},
      (4,5,6,9,10):{9:F(1),10:F(1)},
      (6,7,8,9,10):{6:F(1),8:F(1)},
      (5,6,7,9,10):{7:F(3,4),9:F(3,4),10:F(1,2)},
    }
    if U in special:return special[U].get(v,F(0))
    if U in ORIGINAL_C7:return F(2,3) if v in (1,2,3) else F(0)
    return F(2,len(U))
base.allocation=allocation

def receiver(a,b,c,D):
    r=base.receiver(a,b,c,D)
    ha,hb,hc=(allocation(U,v) if (U:=base.induced_support(v,D)) else F(0)
              for v in (a,b,c))
    delta=r['delta']
    cap_ab=F(2,delta+1)*ha+hb
    cap_bc=F(2,delta+1)*hc+hb
    inc_ab=r['baseline_terms'][2]*cap_ab
    inc_bc=r['baseline_terms'][3]*cap_bc
    r.update(induced_root_allocations=(ha,hb,hc),
             mixed_increment_factors=(cap_ab,cap_bc),
             mixed_increment_terms=(inc_ab,inc_bc),
             joint_increment=r['increment']+inc_ab+inc_bc,
             joint_total=r['total']+inc_ab+inc_bc)
    return r

def main():
    rows=[]
    for b in base.CORE:
        neighbors=[a for a in base.CORE if base.edge(a,b)]
        for a,c in combinations(neighbors,2):
            remaining=tuple(v for v in base.CORE if v not in (a,b,c))
            for m in (3,4,5):
                for D in base.matchings(remaining,m-1):
                    r=receiver(a,b,c,D)
                    if r['joint_increment']>0:rows.append(r)
    rows.sort(key=lambda r:r['joint_total'],reverse=True)
    report=dict(kind='fixed-core exploratory joint policy with exact allocation',
                cases=len(rows),max_joint_total=rows[0]['joint_total'],
                threshold=F(9,16),rows=rows)
    (OUT/'explore_receiver_002.json').write_text(json.dumps(report,default=base.enc,indent=2)+'\n')
    print(json.dumps(dict(cases=len(rows),max_joint_total=rows[0]['joint_total'],
                         threshold=F(9,16),top=rows[:20]),default=base.enc,indent=2))
if __name__=='__main__':main()
