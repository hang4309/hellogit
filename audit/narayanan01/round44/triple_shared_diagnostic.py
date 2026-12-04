#!/usr/bin/env python3
"""One named N=56 triple-support column; exact arithmetic, no graph sweep.

Author transcription of the literal R21 I operation and original K gate.
Every inverse channel, both old directions, all odd row channels and complete
W are included. This is a control for, not a proof of, the all-N theorem.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

N = 56
q = 7*N-4
theta = tuple(range(11))
ordinary = tuple(range(11, 11+q))
satellites = tuple(tuple(range(11+q+5*k, 11+q+5*k+5)) for k in range(4))
n = 11+q+20
adj = [set() for _ in range(n)]

def edge(a,b):
    assert a != b
    adj[a].add(b); adj[b].add(a)

for a,b in zip(range(4),range(1,5)):
    edge(a,b)
branches = ((5,6),(7,8),(9,10))
for b,c in branches:
    edge(4,b); edge(b,c); edge(c,0)
for pos,a in enumerate(ordinary):
    for b in ordinary[pos+1:]: edge(a,b)
    for b in theta: edge(a,b)
for C in satellites:
    for a,b in zip(C,C[1:]+C[:1]): edge(a,b)
    edge(0,C[0])

def canon(C):
    C=tuple(C)
    k=C.index(min(C))
    return C[k:]+C[:k]

def undirected(C):
    return min(canon(C),canon(tuple(reversed(C))))

def match(M):
    return tuple(sorted(tuple(sorted(p)) for p in M))

def evens(E):
    return tuple(sorted(canon(C) for C in E))

def valid_cycle(C):
    return len(set(C)) == len(C) and all(b in adj[a] for a,b in zip(C,C[1:]+C[:1]))

def phi(E):
    return sum((F(len(C),2*(len(C)-1)) for C in E),F(0))

def raw_degree(C,M):
    ans=0
    for j in range(len(C)):
        left,right=C[j-1],C[(j+1)%len(C)]
        for a,b in M:
            ans += 2*int(a in adj[left] and b in adj[right])
            ans += 2*int(b in adj[left] and a in adj[right])
    return ans

@lru_cache(None)
def row_stats(Q,M,E):
    """Q orientation is canonicalized without reversal by caller; W is full."""
    assert len(Q)%2==1 and len(Q)>=3 and valid_cycle(Q)
    assert all(b in adj[a] for a,b in M)
    assert all(valid_cycle(C) and len(C)%2==0 and len(C)>=4 for C in E)
    covered=list(Q)+[v for p in M for v in p]+[v for C in E for v in C]+[v for C in satellites for v in C]
    assert len(covered)==n and len(set(covered))==n
    p=phi(E)
    K=W=F(0)
    detail=[]
    endpoints=tuple(v for pair in M for v in pair)
    for C in (Q,)+satellites:
        L=len(C)
        A=p+F(L+1,2*L)
        r=sum(b not in adj[a] for a in C for b in endpoints)
        D=raw_degree(C,M)
        Ki=F(max(0,L*len(M)-r),L)/A
        Wi=F(D,4*L)/A
        K+=Ki; W+=Wi
        detail.append((L,r,D,Ki,Wi))
    assert all(t[2]==0 and t[3]==0 for t in detail[1:])
    assert W>=K
    return K,W,tuple(detail)

def stats(Q,M,E):
    return row_stats(undirected(Q),match(M),evens(E))

def target_key(z,M,E):
    return z,match(M),evens(E)

def fraction_string(x):
    return f"{x.numerator}/{x.denominator}"

def row_id(Q,M,E,direction):
    Q=canon(Q if direction==0 else tuple(reversed(Q)))
    return sha256(repr((Q,match(M),evens(E),satellites)).encode()).hexdigest()

all_rows = {}

@lru_cache(None)
def column(z,M,E):
    P=phi(E)
    H=S0=SK=SW=F(0)
    channels=[]
    for ci,R in enumerate(E):
        m=len(R); w=F(1,4*(m-1))/P
        eligible=qualified=0
        h=F(0)
        rs=[]; Ks=[]; Ws=[]; entries=[]
        Eold=E[:ci]+E[ci+1:]
        for j in range(m):
            block=(R[j],R[(j+1)%m])
            left,right=R[(j-1)%m],R[(j+2)%m]
            if left not in adj[z] or right not in adj[z]:
                continue
            eligible+=2
            rest=tuple(R[(j+2+k)%m] for k in range(m-2))
            Q=(z,)+rest
            Mold=match(M+(tuple(sorted(block)),))
            K,W,detail=stats(Q,Mold,Eold)
            rid0=row_id(Q,Mold,Eold,0)
            rid1=row_id(Q,Mold,Eold,1)
            assert rid0 != rid1
            all_rows[rid0]={"Q":canon(Q),"M":Mold,"E":Eold,"K":fraction_string(K),"W":fraction_string(W),"odd_channels":[[L,r,D,fraction_string(k),fraction_string(wt)] for L,r,D,k,wt in detail]}
            all_rows[rid1]={"reverse_of":rid0}
            entries.append({"block_start":j,"block":block,"row_ids":[rid0,rid1],"K":fraction_string(K),"W":fraction_string(W),"qualified":K>=1})
            rs.append(detail[0][1]); Ks.append(K); Ws.append(W)
            if K>=1:
                qualified+=2
                h+=2*w/W
                SW+=2*w*(1-1/W)
        H+=h
        S0+=(2*m-eligible)*w
        SK+=(eligible-qualified)*w
        channels.append({"cycle":R,"length":m,"structural_directions":eligible,"qualified_directions":qualified,"raw_weight":fraction_string(w),"load":fraction_string(h),"r_values":sorted(set(rs)),"K_min":fraction_string(min(Ks)),"K_max":fraction_string(max(Ks)),"W_min":fraction_string(min(Ws)),"W_max":fraction_string(max(Ws)),"inverse_entries":entries})
    assert H+S0+SK+SW==1
    assert H<=1
    return {"H":H,"S0":S0,"SK":SK,"SW":SW,"channels":channels}

def operate(Q,M,E,z,p):
    """All actual directed I targets at the requested root and pair."""
    Q=canon(Q)
    k=Q.index(z)
    path=Q[k+1:]+Q[:k]
    Mnew=match(tuple(x for x in M if x!=tuple(sorted(p))))
    assert len(Mnew)==len(M)-1
    targets=set()
    for a,b in (p,tuple(reversed(p))):
        if a in adj[path[-1]] and b in adj[path[0]]:
            R=path+(a,b)
            assert valid_cycle(R)
            for direct in (R,tuple(reversed(R))):
                targets.add(target_key(z,Mnew,E+(canon(direct),)))
    return targets

p=(11,12)
R=(5,6)+tuple(range(13,30))+(7,8)+tuple(range(30,47))+(9,10)+tuple(range(47,63))
assert len(R)==N
others=tuple(tuple(range(63+i*N,63+(i+1)*N)) for i in range(6))
assert others[-1][-1]==ordinary[-1]
Mtarget=match(((0,1),(3,4),p))
T=target_key(2,Mtarget,(R,)+others)
baseline=column(*T)
assert baseline["SK"]==0
assert baseline["S0"]==F(12,7*N)
assert sorted(c["qualified_directions"] for c in baseline["channels"])==[2*(N-12)]+[2*N]*6

Delta=F(0)
marked=[]
pools={}
target_R=canon(R)
for branch in branches:
    j=next(j for j in range(N) if tuple(target_R[(j+k)%N] for k in range(2))==branch)
    rest=tuple(target_R[(j+2+k)%N] for k in range(N-2))
    Q=(2,)+rest
    M=match(Mtarget+(branch,))
    E=evens(others)
    K,W,detail=stats(Q,M,E)
    assert detail[0][1]==24
    assert detail[0][2]==16*N-112
    assert K==W==F(8*N-56,7*N)==1
    assert W==1
    pool=operate(Q,M,E,2,p)
    exits=operate(Q,M,E,2,branch)
    assert len(pool)==len(exits)==4 and T in exits
    assert pool.isdisjoint(exits)
    lambdas=[]
    for Pcol in sorted(pool):
        data=column(*Pcol)
        H=data["H"]
        assert H>=F(3*N,4*(N-2))>F(3,4)
        delta=max(F(0),H+F(2,7)-1)
        lam=delta/H if H else F(0)
        assert F(1,21)<lam<=F(2,7)
        lambdas.append(lam)
        pools[Pcol]={"H":fraction_string(H),"lambda":fraction_string(lam),"column":data}
    beta=F(1,4*(N-1))/phi(T[2])
    loss=sum(lambdas,F(0))*beta/W
    increment=loss/4
    # Both actual old directions are separate rows with the same pool/exits.
    Delta+=2*increment
    marked.append({"branch":branch,"old_rows":[row_id(Q,M,E,0),row_id(Q,M,E,1)],"K":fraction_string(K),"W":fraction_string(W),"r":detail[0][1],"D":detail[0][2],"pool_degree":len(pool),"exit_degree":len(exits),"loss_per_actual_direction":fraction_string(loss),"increment_per_actual_direction":fraction_string(increment)})

assert len(pools)==12
assert Delta>F(6,21*(16*N-112))>0
assert Delta<=F(6,49*N)<baseline["S0"]
assert baseline["H"]+Delta<1
assert all(len(c["cycle"])==N and c["qualified_directions"]>0 for c in baseline["channels"])

def jsonable(x):
    if isinstance(x,F): return fraction_string(x)
    if isinstance(x,dict): return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [jsonable(v) for v in x]
    return x

report={"kind":"single named author control, not an enumeration proof","N":N,"q":q,"n":n,"target":T,"baseline":baseline,"Delta":Delta,"final_load":baseline["H"]+Delta,"marked":marked,"pools":[{"target":key,**value} for key,value in sorted(pools.items())],"all_actual_rows":all_rows}
output=Path(__file__).with_name("triple_shared_N56.json")
output.write_text(json.dumps(jsonable(report),ensure_ascii=False,indent=2)+"\n")
summary={"N":N,"q":q,"n":n,"H":fraction_string(baseline["H"]),"S0":fraction_string(baseline["S0"]),"SK":fraction_string(baseline["SK"]),"SW":fraction_string(baseline["SW"]),"Delta":fraction_string(Delta),"final_load":fraction_string(baseline["H"]+Delta),"marked_actual_directions":6,"actual_pool_columns":len(pools),"qualified_directions_per_channel":[c["qualified_directions"] for c in baseline["channels"]],"pool_H_values":sorted(set(v["H"] for v in pools.values())),"pool_lambda_values":sorted(set(v["lambda"] for v in pools.values())),"full_W_row_records":len(all_rows),"output_sha256":sha256(output.read_bytes()).hexdigest()}
print(json.dumps(summary,ensure_ascii=False,indent=2))
