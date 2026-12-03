#!/usr/bin/env python3
"""Focused exact-rational diagnostic of named 75-vertex ROUND37 targets.
No graph-order search and no assertion that finite checks prove the family.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

T = 1
B, M = 5*T+1, 4*T-1
N, m = 2*M+1, M+1
U = tuple(range(N))
blocks = tuple(tuple(range(N+8*i,N+8*(i+1))) for i in range(B))
base = N+8*B
sats = tuple(tuple(range(base+5*i,base+5*(i+1))) for i in range(4))
n = base+20
adj = [set() for _ in range(n)]
def edge(a,b):
    assert a != b
    adj[a].add(b); adj[b].add(a)
def cyc_edges(C):
    for a,b in zip(C,C[1:]+C[:1]): edge(a,b)
cyc_edges(U)
for V in blocks:
    for a in V:
        for b in V:
            if a < b: edge(a,b)
        for u in U: edge(a,u)
for S in sats:
    cyc_edges(S); edge(0,S[0])

def canon(C):
    C=tuple(C); i=C.index(min(C)); return C[i:]+C[:i]
def rev(C): return canon(tuple(reversed(C)))
def cycles(Cs): return tuple(sorted(canon(C) for C in Cs))
def pairs(Ms): return tuple(sorted(tuple(sorted(p)) for p in Ms))
def matching(v):
    i=U.index(v); P=U[i+1:]+U[:i]
    return pairs(P[j:j+2] for j in range(0,len(P),2))
def phi(E): return sum((Q(len(R),2*(len(R)-1)) for R in E),Q(0))
def source(O,E,M): return (cycles(O),cycles(E),pairs(M))
def target(v,O,E,M): return (v,cycles(O),cycles(E),pairs(M))
def source_key(s): return json.dumps(s,separators=(',',':'))

def k_value(s):
    O,E,M=s; endpoints=tuple(a for p in M for a in p); mm=len(M)
    total=Q(0); details=[]
    for C in O:
        L=len(C); rr=sum(b not in adj[a] for a in C for b in endpoints)
        A=phi(E)+Q(L+1,2*L)
        K=max(Q(0),Q(mm)-Q(rr,L))/A
        details.append({'cycle':list(C),'length':L,'G_cross_edges':rr,'K':str(K)})
        total+=K
    return total,details

def outputs(s):
    O,E,M=s; out={}; per_channel={}
    for ci,C in enumerate(O):
        L=len(C); w=1/(4*L*(phi(E)+Q(L+1,2*L))); count=0
        for j,v in enumerate(C):
            P=C[j+1:]+C[:j]
            for pi,p in enumerate(M):
                a,b=p
                for ab in ((a,b),(b,a)):
                    if ab[0] not in adj[P[-1]] or ab[1] not in adj[P[0]]: continue
                    R=canon(P+ab)
                    for RR in (R,rev(R)):
                        t=target(v,O[:ci]+O[ci+1:],E+(RR,),M[:pi]+M[pi+1:])
                        assert t not in out, 'Duplicate actual I edge'
                        out[t]=w; count+=1
        per_channel[str(C)]=count
    return out,per_channel

def induced_cycle(C):
    C=tuple(C); S=set(C)
    return all(adj[a]&S=={C[(i-1)%len(C)],C[(i+1)%len(C)]} for i,a in enumerate(C))
def pool_flag(t):
    v,O,E,M=t
    if len(M)<2 or len(O)<4 or len(O)%2: return False
    if not all(len(C)>=5 and len(C)%2 and induced_cycle(C) for C in O): return False
    Z=set(a for p in M for a in p); S=Z|{v}
    if not all(len(adj[a]&S)==2 for a in S): return False
    if len(adj[v]&Z)!=2: return False
    ends=[a for a in Z if len(adj[a]&Z)==1]
    if len(ends)!=2 or set(ends)!=adj[v]&Z: return False
    P=[min(ends)]; previous=None
    while len(P)<len(Z):
        options=(adj[P[-1]]&Z)-{previous}
        if len(options)!=1: return False
        nxt=next(iter(options)); previous=P[-1]
        if nxt in P: return False
        P.append(nxt)
    if pairs(P[j:j+2] for j in range(0,len(P),2)) != M: return False
    return tuple(sorted(S))==min([tuple(sorted(S))]+[tuple(sorted(C)) for C in O])

def inverses(t):
    v,O,E,M=t; rows={}
    for ri,R in enumerate(E):
        e=len(R)
        for j in range(e):
            p=(R[j],R[(j+1)%e]); P=tuple(R[(j+k)%e] for k in range(2,e))
            if P[0] not in adj[v] or P[-1] not in adj[v]: continue
            C=canon((v,)+P)
            for CC in (C,rev(C)):
                s=source(O+(CC,),E[:ri]+E[ri+1:],M+(p,))
                assert s not in rows, 'Duplicate inverse source'
                rows[s]={'new_even_length':e,'new_even':R,'borrowed_pair':tuple(sorted(p)),
                         'edge_weight':Q(1,4*(e-1)*phi(E))}
    return rows

def summarize(name,t,check_full_rows=False):
    inv=inverses(t); hist=Counter(); raw=Q(0); norm=Q(0); quals=[]; selected=None
    for s,meta in inv.items():
        K,detail=k_value(s)
        hist[str(K)]+=1
        if K>=1:
            oo,per=outputs(s); W=sum(oo.values(),Q(0))
            assert t in oo and oo[t]==meta['edge_weight']
            assert W>=K
            raw+=oo[t]; norm+=oo[t]/W; quals.append(s)
            if check_full_rows:
                assert K==1 and W==1 and len(oo)==16*B
                collision_count=sum(pool_flag(x) for x in oo)
                assert collision_count==4
                assert sorted(per.values())==[0,0,0,0,16*B]
                selected={'K':str(K),'W':str(W),'actual_outputs':len(oo),
                          'pool_outputs':collision_count,'channel_counts':sorted(per.values())}
    return {'name':name,'root':t[0],'actual_even_lengths':[len(R) for R in t[2]],
            'Phi':str(phi(t[2])),'structural_inverse_identities':len(inv),
            'K_histogram':dict(sorted(hist.items())),'qualified_rows':len(quals),
            'qualified_raw_load':str(raw),'qualified_normalized_load':str(norm),
            'all_qualified_complete_row_checks':selected},quals

E=cycles(blocks); O=cycles(sats)
records=[]
for name,v,EE in [
    ('Hamilton_increasing_root_0',0,E),
    ('Hamilton_nontrivial_tour_root_0',0,cycles((tuple(blocks[0][j] for j in [0,2,1,4,3,6,5,7]),)+blocks[1:])),
    ('Hamilton_increasing_root_2_bridge_in_matching',2,E)]:
    t=target(v,O,EE,matching(v)); assert pool_flag(t)
    result,_=summarize(name,t,True)
    assert result['K_histogram']=={'1':16*B}
    assert result['qualified_normalized_load']=='1'
    result['new_direct_uniform_load']=str(Q(2,N))
    result['direct_total']=str(1+Q(2,N))
    result['whole_group_direct_residual']='0'
    records.append(result)

EE=cycles((blocks[0][:4],blocks[0][4:])+blocks[1:])
tsplit=target(0,O,EE,matching(0)); assert pool_flag(tsplit)
result,_=summarize('One_K8_split_into_two_C4',tsplit)
assert result['K_histogram']=={'7/11':16,'9/11':80}
assert result['qualified_rows']==0
records.append(result)

v=0; p=blocks[0][:2]; C=canon((v,)+blocks[0][2:]);
splus=source(O+(C,),blocks[1:],matching(v)+(p,))
sminus=source(O+(rev(C),),blocks[1:],matching(v)+(p,))
q=next(p for p in matching(v) if not (set(p)&adj[v]))
assert q==(3,4)
oldouts,_=outputs(splus); oldminus,_=outputs(sminus)
assert oldouts==oldminus
mixed=canon(blocks[0][2:]+q)
changed=[]
for R in (mixed,rev(mixed)):
    tmix=target(v,O,blocks[1:]+(R,),tuple(p0 for p0 in matching(v) if p0!=q)+(p,))
    assert tmix in oldouts and not pool_flag(tmix)
    result,qual=summarize('Mixed_'+('forward' if R==mixed else 'reverse'),tmix)
    assert set(qual)=={splus,sminus}
    assert result['K_histogram']=={'1':2,'5/6':6,'7/12':80}
    w=Q(1,16*B); increment=4*w; final=Q(result['qualified_normalized_load'])+increment
    assert final==6*w==Q(1,16)
    result.update({'row_adjacency_word':[int(a in adj[v]) for a in R],
                   'remaining_matching_root_F_degree':len(adj[v]&set(a for p0 in tmix[3] for a in p0)),
                   'increment_from_two_actual_rows':str(increment),
                   'final_exact_load':str(final),
                   'partial_final_exact_load':str(Q(result['qualified_normalized_load'])+Q(2,N)*increment),
                   'formal_baseline_bound':str(1-8*w),
                   'formal_final_bound':str(1-4*w)})
    records.append(result); changed.append(tmix)

w=Q(1,16*B)
old=oldouts.copy()
for tt in old:
    if pool_flag(tt): old[tt]=Q(0)
for tt in changed: old[tt]+=2*w
assert sum(old.values(),Q(0))==1
partial=oldouts.copy()
for tt in partial:
    if pool_flag(tt): partial[tt]*=1-Q(2,N)
for tt in changed: partial[tt]+=Q(2,N)*2*w
assert sum(partial.values(),Q(0))==1
report={
    'scope':'Focused named-target diagnostics on one actual F; not an infinite proof or graph-order sweep.',
    'parameters':{'t':T,'B':B,'old_matching_size':m,'U_length':N,'vertices':n,'F_edges':sum(map(len,adj))//2},
    'edge_list':[(a,b) for a in range(n) for b in sorted(adj[a]) if a<b],
    'graph_edge_list_sha256':sha256(json.dumps([(a,b) for a in range(n) for b in sorted(adj[a]) if a<b],separators=(',',':')).encode()).hexdigest(),
    'named_target_records':records,
    'affected_row':{'actual_cycle':C,'borrowed_block_pair':p,'chosen_interior_pair':q,
                    'K_and_G_counts':k_value(splus)[1],
                    'original_mass':str(sum(oldouts.values(),Q(0))),
                    'deleted_pool_edges':sum(pool_flag(t) for t in oldouts),
                    'deleted_mass':str(4*w),'two_increments_each':str(2*w),'final_mass':str(sum(old.values(),Q(0))),
                    'partial_final_mass':str(sum(partial.values(),Q(0))),
                    'partial_deleted_mass':str(Q(2,N)*4*w),
                    'partial_each_of_two_increments':str(Q(2,N)*2*w),
                    'orientation_output_sets_equal':oldouts==oldminus},
    'Lean_Lake_CI':'not run'
}
print(json.dumps(report,indent=2))
