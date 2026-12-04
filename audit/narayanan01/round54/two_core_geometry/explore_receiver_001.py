#!/usr/bin/env python3
"""Finite fixed-twelve-core signature exploration, not an e sweep or proof.

For ordinary-root receivers R=(a,b,c,z ordinary), D all core, record the
complete original short baseline and the all-ordinary-exits upper increment
for (2,0,2) sources. Every old row is admitted by its original K integer gate.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

OUT=Path(__file__).resolve().parent
CORE=tuple(range(12))
EDGES={tuple(sorted(z)) for z in (
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),
    (4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),
    (11,0),(11,5),(11,10))}
def edge(a,b):return a!=b and tuple(sorted((a,b))) in EDGES
def match(M):return tuple(sorted(tuple(sorted(p)) for p in M))
def degree(v,M):return sum(edge(v,x) for p in M for x in p)
def cross(a,b,M):return sum(edge(a,x)*edge(b,y)+edge(a,y)*edge(b,x) for x,y in M)

@lru_cache(None)
def induced_support(v,D):
    U={v}|{x for p in D for x in p}
    if len(U)<5 or any(sum(edge(a,b) for b in U)!=2 for a in U):return None
    seen={v}
    while True:
        nxt=seen|{b for a in seen for b in U if edge(a,b)}
        if nxt==seen:break
        seen=nxt
    if seen!=U:return None
    rest=U-{v}
    ends=[a for a in rest if sum(edge(a,b) for b in rest)==1]
    if len(ends)!=2:return None
    path=[min(ends)]
    while len(path)<len(rest):
        nxt=[b for b in rest-set(path) if edge(path[-1],b)]
        if len(nxt)!=1:return None
        path.append(nxt[0])
    if match(zip(path[::2],path[1::2]))!=D:return None
    return tuple(sorted(U))

def allocation(U,v):
    special={
      (0,7,8,9,10):{9:F(1),10:F(1)},
      (4,5,6,9,10):{9:F(1),10:F(1)},
      (6,7,8,9,10):{6:F(1),8:F(1)},
      (5,6,7,9,10):{7:F(3,4),9:F(3,4),10:F(1,2)},
    }
    if U in special:return special[U].get(v,F(0))
    if len(U)==7 and {1,2,3}<=set(U):return F(2,3) if v in (1,2,3) else F(0)
    return F(2,len(U))

@lru_cache(None)
def collisions(v,M):
    result=[]
    for p in M:
        D=tuple(q for q in M if q!=p)
        U=induced_support(v,D)
        if U:
            result.append((p,U,allocation(U,v)))
    return tuple(result)

@lru_cache(None)
def matchings(vertices,k):
    if k==0:return ((),)
    if len(vertices)<2*k:return ()
    a=vertices[0]
    out=list(matchings(vertices[1:],k))
    for i,b in enumerate(vertices[1:],1):
        if edge(a,b):
            rest=vertices[1:i]+vertices[i+1:]
            for M in matchings(rest,k-1):out.append(match(((a,b),)+M))
    return tuple(out)

def receiver(a,b,c,D):
    m=len(D)+1
    delta=int(edge(a,c))
    da,db,dc=(degree(v,D) for v in (a,b,c))
    tab,tbc=cross(a,b,D),cross(b,c,D)
    t_a,t_c=da+delta+1,dc+delta+1
    Ma=match(D+((b,c),));Mc=match(D+((a,b),))
    ca,cc=collisions(a,Ma),collisions(c,Mc)
    Aa=sum((h for p,U,h in ca),F(0));Ac=sum((h for p,U,h in cc),F(0))
    base_a,base_c=F(1,2*(m+t_a)),F(1,2*(m+t_c))
    inc_a=base_a*Aa/t_a;inc_c=base_c*Ac/t_c
    b_ab=F(1,da+db+tab+2*delta+4) if da+db+delta>=m+1 else F(0)
    b_bc=F(1,db+dc+tbc+2*delta+4) if db+dc+delta>=m+1 else F(0)
    C=base_a+base_c+b_ab+b_bc
    inc=inc_a+inc_c
    return dict(path=(a,b,c),D=D,m=m,delta=delta,d=(da,db,dc),T=(tab,tbc),
                onecore_degrees=(t_a,t_c),collisions=(ca,cc),
                collision_allocations=(Aa,Ac),baseline_terms=(base_a,base_c,b_ab,b_bc),
                C=C,increment_terms=(inc_a,inc_c),increment=inc,total=C+inc)

def enc(o):
    if isinstance(o,F):return str(o)
    raise TypeError(type(o).__name__)

def main():
    rows=[]
    for b in CORE:
        neighbors=[a for a in CORE if edge(a,b)]
        for a,c in combinations(neighbors,2):
            remaining=tuple(v for v in CORE if v not in (a,b,c))
            for m in (3,4,5):
                for D in matchings(remaining,m-1):
                    r=receiver(a,b,c,D)
                    if r['increment']>0:rows.append(r)
    rows.sort(key=lambda r:r['total'],reverse=True)
    report=dict(kind='fixed-core exploration, all-ordinary-root policy for (2,0,2) only',
                cases=len(rows),max_total=rows[0]['total'] if rows else None,
                threshold=F(9,16),rows=rows)
    (OUT/'explore_receiver_001.json').write_text(json.dumps(report,default=enc,indent=2)+'\n')
    print(json.dumps(dict(cases=len(rows),max_total=rows[0]['total'],threshold=F(9,16),
                         top=rows[:12]),default=enc,indent=2))

if __name__=='__main__':main()
