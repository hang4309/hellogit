#!/usr/bin/env python3
"""Fresh R52 proof checks: exact algebra and one complete actual receiving ledger."""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json

ROOT=Path(__file__).resolve().parents[4]
EXPECTED='c79cb2e6e9b9e72b37ff7e812dab53c24fcdc3c4ed8ec681261d971a28ae0294'

def edge(a,b): return tuple(sorted((a,b)))

def canon(c):
    c=tuple(c); j=c.index(min(c)); return c[j:]+c[:j]

def cedges(c): return {edge(c[i],c[(i+1)%len(c)]) for i in range(len(c))}

def poly_product(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def scalar_checks():
    lhs=poly_product([-117,9],[-25,1]);rhs=poly_product([-2,8],[-17,1])
    difference=[a-b for a,b in zip(lhs,rhs)]
    factor=poly_product([-190,1],[-14,1]);factor[0]+=231
    assert difference==factor==[2891,-204,1]
    x=190;k=F(9*x-117,8*x-2);a=F(8,x-25)
    mu=1-(1+a)/k
    assert k==F(531,506) and a==F(8,165) and mu==F(77,87615)
    assert F(3,4)*mu==F(77,116820)
    # k'(x)=918/(8x-2)^2 >0; a'(x)=-8/(x-25)^2 <0.
    determinant=9*(-2)-8*(-117)
    assert determinant==918
    # The empty-profile gap 3-2/(x-1) - (2/3+2x/(x-1))
    # equals 1/3-4/(x-1), positive for x>=190.
    assert F(1,3)-F(4,x-1)>0
    return {'numerator_coefficients_constant_first':difference,
            'positive_factorization':'(lambda-190)(lambda-14)+231',
            'k190':str(k),'a190':str(a),'mu190':str(mu),
            'whole_column_margin190':str(F(3,4)*mu),
            'k_derivative_positive_numerator':determinant,
            'empty_profile_gap_at190':str(F(1,3)-F(4,189))}

class Graph:
    def __init__(self,N):
        self.N=N;self.q=4*N-3;self.sat_start=12+self.q
        E={(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6),
           (4,7),(7,8),(0,8),(4,9),(9,10),(0,10),
           (5,8),(7,9),(6,10),(5,7),(6,8),(0,11),(5,11),(10,11)}
        self.core={edge(*e) for e in E}
        self.sats=[tuple(range(self.sat_start+5*j,self.sat_start+5*j+5)) for j in range(4)]
        self.sat_edges=set().union(*(cedges(c)|{edge(0,c[0])} for c in self.sats))
    def adj(self,u,v):
        if u==v:return False
        if u>=self.sat_start or v>=self.sat_start:return edge(u,v) in self.sat_edges
        if u>=12 or v>=12:return True
        return edge(u,v) in self.core
    def ordinary(self,v):return 12<=v<self.sat_start
    def valid_cycle(self,c):return all(self.adj(c[i],c[(i+1)%len(c)]) for i in range(len(c)))
    def induced5(self,U):
        if len(U)!=5 or any(v>=12 for v in U):return False
        if any(sum(self.adj(u,v) for v in U if v!=u)!=2 for u in U):return False
        seen={min(U)}
        while True:
            nxt=seen|{v for u in seen for v in U if self.adj(u,v)}
            if nxt==seen:return len(seen)==5
            seen=nxt

def operation_degree(graph,Q,M):
    d=0
    for j,v in enumerate(Q):
        x,y=Q[(j-1)%len(Q)],Q[(j+1)%len(Q)]
        for a,b in M:
            d+=2*(graph.adj(x,a) and graph.adj(y,b))
            d+=2*(graph.adj(x,b) and graph.adj(y,a))
    return d

def pool_count(graph,Q,M):
    count=0;roots=[]
    for j,v in enumerate(Q):
        if v>=12:continue
        x,y=Q[(j-1)%len(Q)],Q[(j+1)%len(Q)]
        for borrowed in M:
            remaining=tuple(p for p in M if p!=borrowed)
            U={v}|{u for p in remaining for u in p}
            if not graph.induced5(U):continue
            legal=2*(graph.adj(x,borrowed[0]) and graph.adj(y,borrowed[1]))
            legal+=2*(graph.adj(x,borrowed[1]) and graph.adj(y,borrowed[0]))
            count+=legal
            if legal:roots.append({'root':v,'support':sorted(U),'borrowed':borrowed,'outputs':legal})
    return count,roots

def witness_and_complete_receiver():
    N=190;graph=Graph(N)
    ordinary=list(range(12,graph.sat_start));T=(0,8,7,9,10)
    C4=tuple(ordinary[:4]);off=4
    pure=[]
    for _ in range(3):pure.append(tuple(ordinary[off:off+N]));off+=N
    leftover=ordinary[off:]
    mixed=[]
    for c,o in zip((1,2,3,4,5,6,11),leftover[:7]):mixed.extend((c,o))
    mixed=tuple(mixed+leftover[7:])
    cycles=[C4,*pure,mixed]
    assert list(map(len,cycles))==[4,N,N,N,N]
    assert graph.induced5(set(T)) and all(graph.valid_cycle(c) for c in [T,*cycles,*graph.sats])
    allparts=[*T,*[v for c in cycles for v in c],*[v for c in graph.sats for v in c]]
    assert len(set(allparts))==len(allparts)==4*N+29
    # One pool inverse through a pure C_N; use one ordinary good root to repair it.
    borrowed=pure[0][:2]
    Q=(10,)+pure[0][2:]
    M=((0,8),(7,9),borrowed)
    A=sum((F(len(c),2*(len(c)-1)) for c in cycles),F(0))
    beta=F(1,4*(N-1))/A
    d=operation_degree(graph,Q,M)
    r=sum(not graph.adj(u,v) for u in Q for p in M for v in p)
    W=d*beta;K=(3-F(r,len(Q)))/A
    assert r==2 and d==12*N-20 and W==K==F(9*N-15,8*N-2)>1
    assert beta==F(3,32*N-8)
    recvroot=Q[2]
    pos=Q.index(recvroot);path=Q[pos+1:]+Q[:pos]
    recv_new=path+(8,0)
    recv_cycles=[C4,pure[1],pure[2],mixed,recv_new]
    recvM=((7,9),borrowed)
    assert all(graph.valid_cycle(c) for c in recv_cycles)
    assert graph.ordinary(recvroot)
    expected_slot_count=sum(2*len(c) for c in recv_cycles)
    slots=[];keys=set();affected=[]
    H=S0=SK=SW=delta=raw=long_raw=F(0)
    short_qualified=0;short_H=F(0)
    for ci,R in enumerate(recv_cycles):
        w=F(1,4*(len(R)-1))/A
        for j in range(len(R)):
            block=edge(R[j],R[(j+1)%len(R)])
            Rpath=tuple(R[(j+k)%len(R)] for k in range(2,len(R)))
            inverseQ=(recvroot,)+Rpath
            inverseM=tuple(sorted((*recvM,block)))
            assert graph.valid_cycle(inverseQ)
            degree=operation_degree(graph,inverseQ,inverseM)
            rQ=sum(not graph.adj(u,v) for u in inverseQ for p in inverseM for v in p)
            k=max(F(0),3-F(rQ,len(inverseQ)))/A
            # Verify ALL satellite degrees and gate terms, not a truncated main row.
            for sat in graph.sats:
                ds=operation_degree(graph,sat,inverseM)
                rs=sum(not graph.adj(u,v) for u in sat for p in inverseM for v in p)
                assert ds==0 and max(F(0),3-F(rs,5))==0
            fullW=degree*w
            admitted=k>=1
            pcount,pdesc=pool_count(graph,inverseQ,inverseM)
            g=sum(graph.ordinary(v) and graph.ordinary(inverseQ[(z-1)%len(inverseQ)])
                  and graph.ordinary(inverseQ[(z+1)%len(inverseQ)]) for z,v in enumerate(inverseQ))
            for direction in (inverseQ,inverseQ[::-1]):
                key=(canon(direction),inverseM,tuple(sorted(canon(c) for i,c in enumerate(recv_cycles) if i!=ci)))
                assert key not in keys;keys.add(key)
                raw+=w
                if len(R)>4:long_raw+=w
                if not admitted:
                    SK+=w
                    assert not pcount or len(R)>4
                    continue
                assert fullW>=k>=1
                f=w/fullW
                H+=f;SW+=w-f
                inc=F(0)
                if pcount:
                    assert len(R)>4 and g>0
                    # In this receiver every active pool is T10 with demand one.
                    assert all(x['root']==10 and x['support']==sorted(T) for x in pdesc)
                    # Every pool has this qualified positive inverse, so rho=1 exactly.
                    inc=pcount*f/F(12*g)
                    affected.append({'length':len(R),'r':rQ,'degree':degree,'W':str(fullW),
                                     'K':str(k),'pool_edges':pcount,'good_roots':g,'increment':str(inc),
                                     'pool_descriptions':pdesc})
                delta+=inc
                if len(R)==4:
                    assert pcount==0 and inc==0
                    short_qualified+=1;short_H+=f
                else:
                    kmin=F(531,506);a=F(8,165);mu=F(77,87615)
                    assert k>=kmin and inc<=a*f
                    assert f+inc<=(1-mu)*w
                slots.append({'length':len(R),'r':rQ,'D':degree,'K':str(k),'W':str(fullW),
                              'f':str(f),'increment':str(inc)})
    assert len(keys)==expected_slot_count==1528
    assert raw==1 and S0+SK+SW==1-H
    assert short_qualified==8 and short_H==F(2,9)
    assert len(affected)==2 and all(x['pool_edges']==4 and x['good_roots']==186 for x in affected)
    assert delta==F(1,630540)
    assert H+delta<=1-F(77,116820)
    assert long_raw>F(3,4)
    # The C4 raw mass remains in the complete ledger and has actual qualified old traffic.
    return {'N':N,'q':graph.q,'n':4*N+29,'source_T':T,'residual_lengths':list(map(len,cycles)),
            'pure_pool_inverse':{'r':r,'D':d,'beta':str(beta),'K':str(K),'W':str(W),
                                 'normalized_edge':str(beta/W)},
            'genuine_pool_occupation_lower_bound':str(F(6*N,d)),
            'receiver_root':recvroot,'receiver_matching':recvM,'complete_actual_slot_count':len(keys),
            'qualified_slot_count':len(slots),'raw_slot_sum':str(raw),
            'S0':str(S0),'SK':str(SK),'SW':str(SW),'H':str(H),'Delta':str(delta),
            'final_load':str(H+delta),'final_slack':str(1-H-delta),
            'short_qualified_directions':short_qualified,'short_actual_baseline':str(short_H),
            'short_increment':'0','long_raw_mass':str(long_raw),'affected_directions':affected,
            'min_long_K':str(min(F(x['K']) for x in slots if x['length']>4)),
            'distinct_old_identities':len(keys)}

def main():
    src=ROOT/'research/NARAYANAN_01_ROUND52.md'
    actual=hashlib.sha256(src.read_bytes()).hexdigest();assert actual==EXPECTED
    result={'draft_path':str(src.relative_to(ROOT)),'draft_sha256':actual,
            'scope':'analytical proof audit plus one named actual N=190 receiver, no graph-order sweep',
            'scalar':scalar_checks(),'complete_receiver':witness_and_complete_receiver()}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
