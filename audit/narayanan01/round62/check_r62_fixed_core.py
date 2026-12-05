#!/usr/bin/env python3
"""R62 fixed-core certificate for the ordinary actual {4,14} profile.

This is a finite certificate for the unchanged R50+x 12-core and the
R50/R51 selected support/root allocations. It is not an arbitrary-n proof
and does not regenerate the full R50/R51 global source-union flow.

The checker reconstructs the literal core F graph, selected C5/C7 supports,
actual matching rows, K gates, complete W lower bound, directed physical
ordinary-root exits, root pool modes, and exact rational loss/exit ratios.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json

CORE = tuple(range(12))
F_EDGES = {
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6),
    (4,7),(7,8),(0,8),(4,9),(9,10),(0,10),
    (5,8),(7,9),(6,10),(5,7),(6,8),
    (0,11),(5,11),(10,11),
}
F_EDGES = {tuple(sorted(e)) for e in F_EDGES}
assert len(F_EDGES) == 21

def F(a,b):
    if a == b:
        return False
    if isinstance(a,int) and isinstance(b,int):
        return tuple(sorted((a,b))) in F_EDGES
    return True

def atom_key(x):
    return (isinstance(x,str), str(x))

def pair_key(p):
    return tuple(sorted(p,key=atom_key))

def matching_key(pairs):
    return tuple(sorted((pair_key(p) for p in pairs),key=lambda p:tuple(atom_key(x) for x in p)))

def matchings(vertices):
    vertices = tuple(sorted(vertices))
    if not vertices:
        yield ()
        return
    a = vertices[0]
    for j in range(1,len(vertices)):
        b=vertices[j]
        if F(a,b):
            rest = vertices[1:j] + vertices[j+1:]
            for tail in matchings(rest):
                yield ((a,b),) + tail

M3 = set()
for six in combinations(CORE,6):
    for M in matchings(six):
        M3.add(matching_key(M))
assert len(M3) == 455

C5 = {
    "T":  ((0,8,7,9,10), (9,10)),
    "U":  ((4,5,6,10,9), (9,10)),
    "V":  ((5,6,10,9,7), (7,9,10)),
    "W":  ((6,8,7,9,10), (6,8)),
    "X1": ((4,5,11,10,9), (4,5,9,10,11)),
    "X2": ((5,7,9,10,11), (5,7,9,10,11)),
}
H5 = {
    "T":  {9:Q(1),10:Q(1)},
    "U":  {9:Q(1),10:Q(1)},
    "V":  {7:Q(3,4),9:Q(3,4),10:Q(1,2)},
    "W":  {6:Q(1),8:Q(1)},
    "X1": {v:Q(2,5) for v in (4,5,9,10,11)},
    "X2": {v:Q(2,5) for v in (5,7,9,10,11)},
}
C7 = {
    "C7_56": (0,1,2,3,4,5,6),
    "C7_58": (0,1,2,3,4,5,8),
    "C7_5x": (0,1,2,3,4,5,11),
    "C7_78": (0,1,2,3,4,7,8),
    "C7_9t": (0,1,2,3,4,9,10),
}
ROOT7 = {
    "C7_56": {1:((0,6),(2,3),(4,5)),2:((0,1),(3,4),(5,6)),3:((0,6),(1,2),(4,5))},
    "C7_58": {1:((0,8),(2,3),(4,5)),2:((0,1),(3,4),(5,8)),3:((0,8),(1,2),(4,5))},
    "C7_78": {1:((0,8),(2,3),(4,7)),2:((0,1),(3,4),(7,8)),3:((0,8),(1,2),(4,7))},
    "C7_9t": {1:((0,10),(2,3),(4,9)),2:((0,1),(3,4),(9,10)),3:((0,10),(1,2),(4,9))},
    "C7_5x": {0:((1,2),(3,4),(5,11)),1:((0,11),(2,3),(4,5)),
              2:((0,1),(3,4),(5,11)),3:((0,11),(1,2),(4,5)),
              4:((0,1),(2,3),(5,11)),5:((0,11),(1,2),(3,4)),11:((0,1),(2,3),(4,5))},
}
H7 = {name:{v:(Q(2,7) if name=="C7_5x" else Q(2,3)) for v in roots} for name,roots in ROOT7.items()}

def add(groups,S,M,candidate):
    groups[(tuple(sorted(S)),matching_key(M))].append(candidate)

def r_value(S,M):
    return sum(not F(u,z) for u in S for p in M for z in p)

def c5_candidates(M,S):
    out=[]
    for name,(U0,roots) in C5.items():
        U=set(U0)
        for v in roots:
            if v not in S or (U & S)!={v}:
                continue
            D=U-{v}
            inside=[p for p in M if set(p)<=D]
            if len(inside)!=2 or set(inside[0])|set(inside[1])!=D:
                continue
            B=next(p for p in M if p not in inside)
            if set(B)&U:
                continue
            dD=sum(F(v,z) for p in inside for z in p)
            dB=sum(F(v,z) for z in B)
            if dD!=2 or dB not in (0,1,2):
                continue
            out.append({"support":name,"root":v,"D":tuple(sorted(D)),
                        "B":pair_key(B),"h":H5[name][v]})
    return out

# m=3, c=5 all-core and c=6 all-core.
G_C5_M3_ALL=defaultdict(list)
G_C6_M3_ALL=defaultdict(list)
for M in sorted(M3):
    ends={z for p in M for z in p}
    rem=set(CORE)-ends
    for c,Sgroup in ((5,G_C5_M3_ALL),(6,G_C6_M3_ALL)):
        for S0 in combinations(sorted(rem),c):
            S=set(S0)
            if r_value(S,M)>23:
                continue
            for cand in c5_candidates(M,S):
                add(Sgroup,S,M,cand)

G_C5_M3_NEW=defaultdict(list)
G_C5_M3_INHERITED=defaultdict(list)
for key,vals in G_C5_M3_ALL.items():
    target=G_C5_M3_NEW if any(x["support"] in ("X1","X2") for x in vals) else G_C5_M3_INHERITED
    target[key].extend(vals)

# m=3, c=5/6/7 with a mixed borrowed pair {d,p0}.
G_C5_M3_MIX=defaultdict(list)
G_C6_M3_MIX=defaultdict(list)
G_C7_M3_MIX=defaultdict(list)
for c,Sgroup in ((5,G_C5_M3_MIX),(6,G_C6_M3_MIX),(7,G_C7_M3_MIX)):
    for S0 in combinations(CORE,c):
        S=set(S0); outside=set(CORE)-S
        for name,(U0,roots) in C5.items():
            U=set(U0)
            for v in roots:
                if v not in S or (U&S)!={v}:
                    continue
                D=U-{v}
                if not D<=outside:
                    continue
                for pm in matchings(D):
                    if sum(F(v,z) for p in pm for z in p)!=2:
                        continue
                    for d in sorted(outside-D):
                        B=(d,"p0")
                        if 1+int(F(v,d)) not in (1,2):
                            continue
                        M=matching_key(list(pm)+[B])
                        if r_value(S,M)>23:
                            continue
                        cand={"support":name,"root":v,"D":tuple(sorted(D)),
                              "B":pair_key(B),"h":H5[name][v]}
                        add(Sgroup,S,M,cand)

# m=3, c=4: all-core, mixed, and ordinary-ordinary borrowed pairs.
G_C4_M3=defaultdict(list)
for S0 in combinations(CORE,4):
    S=set(S0); outside=CORE-S
    for name,(U0,roots) in C5.items():
        U=set(U0)
        for v in roots:
            if v not in S or (U&S)!={v}:
                continue
            D=U-{v}
            if not D<=outside:
                continue
            for pm in matchings(D):
                if sum(F(v,z) for p in pm for z in p)!=2:
                    continue
                for B0 in combinations(sorted(outside-D),2):
                    B=pair_key(B0)
                    if not F(*B):
                        continue
                    M=matching_key(list(pm)+[B])
                    if r_value(S,M)<=23:
                        add(G_C4_M3,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                            "B":B,"h":H5[name][v]})
                for d in sorted(outside-D):
                    B=(d,"p0");M=matching_key(list(pm)+[B])
                    if r_value(S,M)<=23:
                        add(G_C4_M3,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                            "B":pair_key(B),"h":H5[name][v]})
                B=("p0","p1");M=matching_key(list(pm)+[B])
                if r_value(S,M)<=23:
                    add(G_C4_M3,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                        "B":pair_key(B),"h":H5[name][v]})

# m=3, c=8: four core D endpoints exhaust the core outside Q;
# the borrowed pair is ordinary-ordinary.
G_C8_M3=defaultdict(list)
for S0 in combinations(CORE,8):
    S=set(S0);D=set(CORE)-S
    for name,(U0,roots) in C5.items():
        U=set(U0)
        for v in roots:
            if v not in S or (U&S)!={v} or U-{v}!=D:
                continue
            for pm in matchings(D):
                if sum(F(v,z) for p in pm for z in p)!=2:
                    continue
                M=matching_key(list(pm)+[("p0","p1")])
                if r_value(S,M)<=23:
                    add(G_C8_M3,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                        "B":("p0","p1"),"h":H5[name][v]})

# m=4, selected C7 supports. These exact R54 root-to-D matchings
# are the prescribed selector/allocation table, including all seven C7_5x roots.
G_C4_M4=defaultdict(list)
G_C5_M4=defaultdict(list)
G_C6_M4=defaultdict(list)
for c,Sgroup in ((4,G_C4_M4),(5,G_C5_M4),(6,G_C6_M4)):
    for S0 in combinations(CORE,c):
        S=set(S0);outside=CORE-S
        for name,U0 in C7.items():
            U=set(U0)
            for v,pairs0 in ROOT7[name].items():
                if v not in S or (U&S)!={v}:
                    continue
                D=U-{v}
                if not D<=outside:
                    continue
                Dpairs=[pair_key(p) for p in pairs0]
                if c==4:
                    if len(outside-D)!=2:
                        continue
                    Bpool=[]
                    outside_U=set(CORE)-U
                    for B0 in combinations(sorted(outside_U),2):
                        B=pair_key(B0)
                        if not F(*B):
                            continue
                        if set(S)!={v}|(outside_U-set(B)):
                            continue
                        Bpool.append(B)
                    for B in Bpool:
                        M=matching_key(Dpairs+[B])
                        if r_value(S,M)<=36:
                            add(Sgroup,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                                "B":B,"h":H7[name][v]})
                elif c==5:
                    if len(outside-D)!=1:
                        continue
                    d=next(iter(outside-D))
                    for B in ((d,"p0"),("p0","p1")):
                        M=matching_key(Dpairs+[B])
                        if r_value(S,M)<=36:
                            add(Sgroup,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                                "B":pair_key(B),"h":H7[name][v]})
                else:
                    if D!=outside:
                        continue
                    B=("p0","p1");M=matching_key(Dpairs+[B])
                    if r_value(S,M)<=36:
                        add(Sgroup,S,M,{"support":name,"root":v,"D":tuple(sorted(D)),
                            "B":pair_key(B),"h":H7[name][v]})

def gap_vectors(c,total):
    return [g for g in product(range(3),repeat=c) if sum(g)==total]

def cyclic_orders(S):
    s=tuple(sorted(S))
    return [(s[0],)+p for p in permutations(s[1:])]

def exit_count(order,gaps,M):
    c=len(order);count=0
    for i,g in enumerate(gaps):
        u,v=order[i],order[(i+1)%c]
        if g==0:
            if not F(u,v):
                return None
        elif g==1:
            # I-splicing a-z-b to a-u-v-b does not require F(a,b).
            for a,b in M:
                count += 2*int(F(u,a) and F(v,b))
                count += 2*int(F(u,b) and F(v,a))
        elif g==2:
            for corev in (u,v):
                for p in M:
                    for z in p:
                        count += 2*int(F(corev,z))
    return count

def pool_modes(order,gaps,cand):
    c=len(order);root=cand["root"];B=cand["B"]
    idx=order.index(root)
    pg=gaps[(idx-1)%c];ng=gaps[idx]
    prev=order[(idx-1)%c];nxt=order[(idx+1)%c]
    if pg>0 and ng>0:
        return 2
    if len(B)==2 and all(isinstance(z,int) for z in B):
        a,b=B
        if pg>0:
            return int(F(nxt,a))+int(F(nxt,b))
        if ng>0:
            return int(F(prev,a))+int(F(prev,b))
        return int(F(prev,a) and F(nxt,b))+int(F(prev,b) and F(nxt,a))
    if len(B)==2 and any(isinstance(z,str) for z in B) and any(isinstance(z,int) for z in B):
        d=next(z for z in B if isinstance(z,int))
        if pg==0 and ng==0 and not F(prev,nxt):
            return 0
        if pg>0:
            return 1+int(F(nxt,d))
        if ng>0:
            return 1+int(F(prev,d))
        return int(F(prev,d))+int(F(nxt,d))
    # ordinary-ordinary borrowed pair: if both Q-neighbors are core,
    # their actual core-core F edge is also required for the C4.
    return 2

def make_Q_cycle(order,gaps):
    q=[]
    for i,v in enumerate(order):
        q.append(v)
        for j in range(gaps[i]):
            q.append(("o",i,j))
    return tuple(q)

def row_metrics(order,gaps,M):
    q=make_Q_cycle(order,gaps)
    L=len(q);m=len(M)
    r=sum(not F(v,z) for v in q for p in M for z in p)
    J=0
    for i in range(L):
        a,b=q[i-1],q[(i+1)%L]
        for u,v in M:
            J+=int(not F(a,u) and not F(b,v))
            J+=int(not F(a,v) and not F(b,u))
    DI=4*(m*L-r)+2*J
    A=Q(47,39)
    K=(Q(m)-Q(r,L))/A
    W=Q(DI,4*L)/A
    return q,r,J,DI,K,W

def physical_exit_keys(order,gaps,M):
    # Each key is (ordinary singleton root, actual borrowed pair,
    # literal attachment pattern, directed orientation).
    keys=[]
    c=len(order)
    for i,g in enumerate(gaps):
        u,v=order[i],order[(i+1)%c]
        if g==0:
            if not F(u,v):
                return None
        elif g==1:
            # Length-one gap: require endpoint-to-pair edges, not F(u,v).
            root=("o",i,0)
            for pair in M:
                a,b=pair
                for d,e in ((a,b),(b,a)):
                    if F(u,d) and F(v,e):
                        for direction in (0,1):
                            keys.append((root,pair,(u,d,v,e),direction))
        elif g==2:
            for side,corev in ((0,u),(1,v)):
                root=("o",i,side)
                other=("o",i,1-side)
                for pair in M:
                    for d in pair:
                        if F(corev,d):
                            e=pair[1] if pair[0]==d else pair[0]
                            for direction in (0,1):
                                keys.append((root,pair,(corev,d,other,e),direction))
    if len(keys)!=len(set(keys)):
        raise AssertionError("duplicate physical directed ordinary exit key")
    return keys

def witness_pool_patterns(order,gaps,cand):
    q=make_Q_cycle(order,gaps)
    idx=q.index(cand["root"])
    prev=q[(idx-1)%len(q)]
    nxt=q[(idx+1)%len(q)]
    a,b=cand["B"]
    out=[]
    for left,right in ((a,b),(b,a)):
        if F(prev,left) and F(nxt,right):
            out.extend([[list((prev,left,nxt,right)),d] for d in (0,1)])
    return out

def witness_core_F_edges(cands,M,exit_keys):
    edges=set()
    for a,b in M:
        if isinstance(a,int) and isinstance(b,int) and F(a,b):
            edges.add(tuple(sorted((a,b))))
    for cand in cands:
        U= C5[cand["support"]][0] if cand["support"] in C5 else C7[cand["support"]]
        for i,u in enumerate(U):
            v=U[(i+1)%len(U)]
            if F(u,v):
                edges.add(tuple(sorted((u,v))))
    for key in exit_keys:
        pattern=key[2]
        for i in range(0,len(pattern)-1,2):
            u,v=pattern[i],pattern[i+1]
            if isinstance(u,int) and isinstance(v,int) and F(u,v):
                edges.add(tuple(sorted((u,v))))
    return [list(e) for e in sorted(edges)]

def evaluate(groups,c,total):
    gaps_all=gap_vectors(c,total)
    a_values=sorted({sum(x==2 for x in g) for g in gaps_all})
    min_exit={a:10**9 for a in a_values}
    min_witness={}
    max_ratio=Q(0);max_witness=None
    max_hsum=Q(0);active_roots=0
    min_K=None;min_W=None
    valid_arrangements=Counter()
    for (S,M),cands in groups.items():
        hsum=sum(x["h"] for x in cands)
        max_hsum=max(max_hsum,hsum)
        active_roots+=len(cands)
        orders=cyclic_orders(S)
        for order in orders:
            pos={v:i for i,v in enumerate(order)}
            for gaps in gaps_all:
                keys=physical_exit_keys(order,gaps,M)
                if keys is None:
                    continue
                modes=[pool_modes(order,gaps,x) for x in cands]
                for x,mode in zip(cands,modes):
                    if len(witness_pool_patterns(order,gaps,x)) != 2*mode:
                        raise AssertionError("pool mode count differs from explicitly legal attachment patterns")
                loss=sum(Q(2)*x["h"]*mode for x,mode in zip(cands,modes))
                if len(keys)==0:
                    if loss>0:
                        raise AssertionError("positive selected-pool loss has zero legal physical exits")
                    continue
                exits=len(keys)
                if exits!=exit_count(order,gaps,M):
                    raise AssertionError("count-only exits differ from physical key set")
                qcycle,r,J,DI,K,W=row_metrics(order,gaps,M)
                if K<1 or W<1:
                    raise AssertionError("accepted R62 row fails original K or complete W")
                min_K=K if min_K is None else min(min_K,K)
                min_W=W if min_W is None else min(min_W,W)
                ratio=loss/exits
                a=sum(x==2 for x in gaps)
                valid_arrangements[a]+=1
                if exits<min_exit[a]:
                    min_exit[a]=exits
                    min_witness[a]={"S":list(S),"M":[list(p) for p in M],
                        "supports":[[x["support"],x["root"],str(x["h"])] for x in cands],
                        "Q_core_order":list(order),"gap_vector":list(gaps),
                        "exits":exits,"loss_cap_over_f":str(loss),
                        "ratio":str(ratio),"pool_modes":modes}
                if ratio>max_ratio:
                    max_ratio=ratio
                    max_witness={"S":list(S),"M":[list(p) for p in M],
                        "supports":[{"support":x["support"],"root":x["root"],
                            "D":[list(p) for p in matching_key([p for p in M if set(p)<=set(x["D"])])],
                            "borrowed_pair":list(x["B"]),"h":str(x["h"]),
                            "D_root_degree":sum(F(x["root"],z) for z in x["D"]),
                            "borrowed_pair_root_degree":sum(F(x["root"],z) for z in x["B"]),
                            "total_root_matching_degree":sum(F(x["root"],z) for z in x["D"])+sum(F(x["root"],z) for z in x["B"]),
                            "pool_modes":mode,"potential_directed_pool_outputs":2*mode}
                            for x,mode in zip(cands,modes)],
                        "Q_core_order":list(order),"gap_vector":list(gaps),
                        "Q_cycle":list(qcycle),"r":r,"J":J,"D_I":DI,
                        "K":str(K),"W":str(W),
                        "exits":exits,"physical_exit_keys":keys,
                        "core_F_edges_used":witness_core_F_edges(cands,M,keys),
                        "pool_pattern_details":[
                            {"support":x["support"],"root":x["root"],
                             "borrowed_pair":list(x["B"]),"h":str(x["h"]),
                             "pool_modes":mode,"potential_directed_pool_outputs":2*mode,
                             "patterns":witness_pool_patterns(order,gaps,x)}
                            for x,mode in zip(cands,modes)],
                        "loss_cap_over_f":str(loss),
                        "actual_loss_or_rho_claim":"none; this is only a conservative loss upper bound",
                        "ratio":str(ratio),"pool_modes":modes,
                        "f_beta_over_W":str(Q(3,188)/W),
                        "loss_cap_absolute":str(loss*Q(3,188)/W),
                        "per_exit_cap_absolute":str(loss*Q(3,188)/W/exits),
                        "support_name_aliases":{"X1":"R54 U_x"},
                        "selector_scope":"uses the inherited R54 positive root/allocation table; not an independent reconstruction of the global source selector",
                        "actual_loss_or_rho_claim":"none; loss_cap is an upper bound only"}
    return {"rows":len(groups),"active_root_entries":active_roots,
        "max_h_sum_per_row":str(max_hsum),
        "min_exits_by_long2_gaps":{str(k):v for k,v in min_exit.items()},
        "max_loss_exit_ratio":str(max_ratio),
        "minimum_original_K":str(min_K),"minimum_complete_W":str(min_W),
        "valid_arrangements_by_long2_gaps":{str(k):v for k,v in valid_arrangements.items()},
        "min_witnesses":{str(k):v for k,v in min_witness.items()},
        "max_ratio_witness":max_witness}

# Enumerate and certify the m=3 row domains.
R_C5_M3_ALL=evaluate(G_C5_M3_NEW,5,8)
R_C5_M3_INHERITED=evaluate(G_C5_M3_INHERITED,5,8)
R_C5_M3_MIX=evaluate(G_C5_M3_MIX,5,8)
R_C6_M3_ALL=evaluate(G_C6_M3_ALL,6,7)
R_C6_M3_MIX=evaluate(G_C6_M3_MIX,6,7)
R_C7_M3_MIX=evaluate(G_C7_M3_MIX,7,6)
R_C8_M3=evaluate(G_C8_M3,8,5)

assert (len(G_C5_M3_ALL),sum(map(len,G_C5_M3_ALL.values())))==(522,558)
assert (R_C5_M3_ALL["rows"],R_C5_M3_ALL["active_root_entries"])==(289,321)
assert (len(G_C5_M3_INHERITED),sum(map(len,G_C5_M3_INHERITED.values())))==(233,237)
assert R_C5_M3_ALL["min_exits_by_long2_gaps"]=={"3":6,"4":16}
assert R_C5_M3_ALL["max_loss_exit_ratio"]=="7/10"
assert R_C5_M3_ALL["minimum_original_K"]=="48/47"
assert R_C5_M3_ALL["minimum_complete_W"]=="48/47"
assert R_C5_M3_ALL["max_ratio_witness"]["S"]==[1,2,3,4,10]
assert R_C5_M3_ALL["max_ratio_witness"]["Q_core_order"]==[1,2,3,4,10]
assert R_C5_M3_ALL["max_ratio_witness"]["gap_vector"]==[2,2,2,1,1]
assert R_C5_M3_ALL["max_ratio_witness"]["r"]==23
assert R_C5_M3_ALL["max_ratio_witness"]["J"]==4
assert R_C5_M3_ALL["max_ratio_witness"]["D_I"]==72
assert R_C5_M3_ALL["max_ratio_witness"]["K"]=="48/47"
assert R_C5_M3_ALL["max_ratio_witness"]["W"]=="54/47"
assert R_C5_M3_ALL["max_ratio_witness"]["exits"]==8
assert R_C5_M3_ALL["max_ratio_witness"]["loss_cap_over_f"]=="28/5"
assert R_C5_M3_INHERITED["rows"]==233
assert R_C5_M3_INHERITED["max_loss_exit_ratio"]=="3/4"
assert sum(1 for vals in G_C5_M3_INHERITED.values() if len(vals)>1)==4
assert all({(x["support"],x["root"]) for x in vals}=={("T",10),("V",10)}
           for vals in G_C5_M3_INHERITED.values() if len(vals)>1)
assert R_C5_M3_MIX["rows"]==1935
assert R_C5_M3_MIX["min_exits_by_long2_gaps"]=={"3":16,"4":22}
assert R_C5_M3_MIX["max_loss_exit_ratio"]=="2/9"
assert R_C6_M3_ALL["rows"]==10
assert R_C6_M3_ALL["min_exits_by_long2_gaps"]=={"1":8,"2":12,"3":20}
assert R_C6_M3_ALL["max_loss_exit_ratio"]=="1/2"
assert R_C6_M3_MIX["rows"]==739
assert R_C6_M3_MIX["active_root_entries"]==768
assert R_C6_M3_MIX["min_exits_by_long2_gaps"]=={"1":4,"2":10,"3":16}
assert R_C6_M3_MIX["max_loss_exit_ratio"]=="2/3"
assert R_C7_M3_MIX["rows"]==40
assert R_C7_M3_MIX["min_exits_by_long2_gaps"]=={"0":6,"1":10,"2":14,"3":22}
assert R_C7_M3_MIX["max_loss_exit_ratio"]=="2/3"
assert R_C8_M3["rows"]==16
assert R_C8_M3["max_h_sum_per_row"]=="1"
# The ordinary-ordinary borrowed pair yields four distinct outputs per
# each of the five ordinary Q vertices, independently of gap placement.
C8_M3_EXIT_FLOOR=20
C8_M3_LOSS_CAP=Q(4)
assert C8_M3_LOSS_CAP/C8_M3_EXIT_FLOOR==Q(1,5)

# c=4, m=3/4: exact fixed-core selector/allocation row counts and h sums.
def max_hsum(groups):
    return max(sum(x["h"] for x in vals) for vals in groups.values())
C4_M3_HMAX=max_hsum(G_C4_M3)
C4_M4_HMAX=max_hsum(G_C4_M4)
assert len(G_C4_M3)==4442 and C4_M3_HMAX==Q(3,2)
assert len(G_C4_M4)==86 and C4_M4_HMAX==Q(4,3)
# Q has 9 ordinary vertices and 4 core gaps: at least one gap has >=3
# ordinary vertices. Its middle ordinary singleton root gives 4m exits.
C4_M3_EXIT_FLOOR=12
C4_M4_EXIT_FLOOR=16
C4_M3_RATIO=Q(4)*C4_M3_HMAX/C4_M3_EXIT_FLOOR
C4_M4_RATIO=Q(4)*C4_M4_HMAX/C4_M4_EXIT_FLOOR
assert C4_M3_RATIO==Q(1,2) and C4_M4_RATIO==Q(1,3)

# m=4, c=5/6: exact R54 C7 supports, prescribed root matchings and
# ordinary/mixed borrowed pairs.
R_C5_M4=evaluate(G_C5_M4,5,8)
R_C6_M4=evaluate(G_C6_M4,6,7)
assert R_C5_M4["rows"]==190
assert R_C5_M4["min_exits_by_long2_gaps"]=={"3":32,"4":40}
assert R_C5_M4["max_loss_exit_ratio"]=="1/12"
assert R_C6_M4["rows"]==19
assert R_C6_M4["min_exits_by_long2_gaps"]=={"1":32,"2":34,"3":40}
assert R_C6_M4["max_loss_exit_ratio"]=="1/12"

# c<=3: q=13-c ordinary Q vertices across c gaps, so the number g of
# ordinary singleton roots with two ordinary neighbors is at least 13-3c.
# R55 §5.2 gives the inherited complete-row loss cap 4m f and each good
# root gives 4m distinct outputs; ratio <=1/g <=1/4.
C_LE3={"c": [0,1,2,3],"minimum_good_roots":{str(c):13-3*c for c in range(4)},
       "maximum_loss_exit_ratio":"1/4","source":"R55 §5.2 inherited good-root bound"}

# No m=3 selected C5 support for c>=9: fewer than four core vertices
# remain outside Q to form D. No m=4 selected C7 support for c>=7:
# fewer than six core vertices remain outside Q to form D.
assert all(12-c<4 for c in range(9,13))
assert all(12-c<6 for c in range(7,13))

# The fixed 12-core has no induced cycles of odd length >=9, so the
# selected-support selector has no m>=5 support.
def induced_cycle_count(k):
    count=0
    for U0 in combinations(CORE,k):
        U=set(U0)
        if not all(sum(F(v,w) for w in U if w!=v)==2 for v in U):
            continue
        seen={next(iter(U))};stack=list(seen)
        while stack:
            x=stack.pop()
            for y in U:
                if y not in seen and F(x,y):
                    seen.add(y);stack.append(y)
        if seen==U:
            count+=1
    return count
INDUCED_ODD_CYCLES={str(k):induced_cycle_count(k) for k in (9,11)}
assert INDUCED_ODD_CYCLES=={"9":0,"11":0}

# Exact R62 scalar ledger.
A=Q(47,39)
beta=Q(3,188)
long_slots=28
L=long_slots*beta
C=Q(2,9)
alpha=Q(7,10)
column=C+(1+alpha)*L
margin=1-column
alpha_threshold=Q(20,27)
assert A==Q(47,39) and beta==Q(3,188)
assert L==Q(21,47)
assert column==Q(4153,4230)
assert margin==Q(77,4230)
assert alpha<alpha_threshold
assert Q(2,9)+(1+Q(2,3))*L==Q(409,423)

# Explicit four-exit c=6,m=3 mixed regression supplied for R62.
WITNESS_ORDER=(0,6,11,1,2,8)
WITNESS_GAPS=(1,1,1,2,1,1)
WITNESS_M=matching_key(((9,10),(5,7),(4,"p0")))
WITNESS_Q=[]
for i,v in enumerate(WITNESS_ORDER):
    WITNESS_Q.append(v)
    for j in range(WITNESS_GAPS[i]):
        WITNESS_Q.append(("o",i,j))
def row_r_J_DI(Qcycle,M):
    Lq=len(Qcycle);m=len(M)
    r=sum(not F(q,z) for q in Qcycle for p in M for z in p)
    J=0;legal=0
    for i in range(Lq):
        a,b=Qcycle[i-1],Qcycle[(i+1)%Lq]
        for u,v in M:
            J+=int(not F(a,u) and not F(b,v))
            J+=int(not F(a,v) and not F(b,u))
            legal+=int(F(a,u) and F(b,v))
            legal+=int(F(a,v) and F(b,u))
    DI=4*(m*Lq-r)+2*J
    K=(Q(m)-Q(r,Lq))/A
    W=Q(DI,4*Lq)/A
    return r,J,DI,K,W
WITNESS_RJDI=row_r_J_DI(tuple(WITNESS_Q),WITNESS_M)
assert WITNESS_RJDI[0]==23
assert WITNESS_RJDI[3]==Q(48,47)
assert WITNESS_RJDI[4]==Q(57,47)
# X2 root x=11 has borrowed pair {4,p0}, h=2/5 and two ordinary
# Q-neighbors, hence 2 legal patterns and four directed pool targets.
assert WITNESS_GAPS[1:3]==(1,1)
WITNESS_POOL_MODES=2
WITNESS_LOSS_CAP=2*Q(2,5)*WITNESS_POOL_MODES
assert WITNESS_LOSS_CAP==Q(8,5)
WITNESS_EXIT_COUNT=exit_count(WITNESS_ORDER,WITNESS_GAPS,WITNESS_M)
assert WITNESS_EXIT_COUNT==4

out={
 "scope":"R62 exact R50+x 12-core finite row-domain certificate; not an arbitrary-n proof and not a regenerated global source-union flow",
 "fixed_core":{"vertices":12,"F_edges":len(F_EDGES),"three_edge_matchings":len(M3)},
 "scalar":{"A":"47/39","beta":"3/188","long_slots":28,"L":"21/47","C":"2/9",
           "verified_alpha":"7/10","threshold":"20/27","column":"4153/4230",
           "margin":"77/4230","optimistic_alpha_2_3_column":"409/423"},
 "m3_domains":{
  "c5_all_core_new_R54":R_C5_M3_ALL,
  "c5_all_core_inherited_R50":{
    "rows":R_C5_M3_INHERITED["rows"],
    "active_root_entries":R_C5_M3_INHERITED["active_root_entries"],
    "raw_ordinary_exit_ratio_if_misapplied":R_C5_M3_INHERITED["max_loss_exit_ratio"],
    "only_multi_root_signature":[["T",10],["V",10]],
    "multi_root_rows":4,
    "handling":"R50 T10/V10 shared common-exit and full-column theorem; excluded from the new ordinary-root alpha" },
  "c5_mixed":R_C5_M3_MIX,
  "c6_all_core":R_C6_M3_ALL,
  "c6_mixed":R_C6_M3_MIX,
  "c7_mixed":R_C7_M3_MIX,
  "c8_ordinary_borrowed_pair":{"rows":len(G_C8_M3),"loss_cap_over_f":"4/1",
    "ordinary_Q_vertices":5,"exits_per_ordinary_root":4,"exit_floor":20,
    "ratio":"1/5","max_h_sum_per_row":str(max_hsum(G_C8_M3))},
 },
 "c4_domains":{
  "c4_m3":{"rows":len(G_C4_M3),"active_root_entries":sum(map(len,G_C4_M3.values())),
    "max_h_sum_per_row":str(C4_M3_HMAX),"good_root_exit_floor":C4_M3_EXIT_FLOOR,
    "loss_cap_over_f":str(4*C4_M3_HMAX),"ratio_bound":str(C4_M3_RATIO)},
  "c4_m4_all_core":{"rows":len(G_C4_M4),"active_root_entries":sum(map(len,G_C4_M4.values())),
    "max_h_sum_per_row":str(C4_M4_HMAX),"gap_profile_if_g_eq_1":[3,2,2,2],
    "good_root_exit_floor":C4_M4_EXIT_FLOOR,
    "loss_cap_over_f":str(4*C4_M4_HMAX),"ratio_bound":str(C4_M4_RATIO)},
  "c_le_3":C_LE3,
 },
 "m4_domains":{"c5":R_C5_M4,"c6":R_C6_M4,
   "c_ge_7_no_pool":"fewer than six core deletion endpoints remain"},
 "no_pool_exclusions":{"m3_c_ge_9":"fewer than four core D vertices remain",
   "m4_c_ge_7":"fewer than six core D vertices remain",
   "m_ge_5_induced_odd_cycles":INDUCED_ODD_CYCLES},
 "four_exit_regression":{"Q_core_order":list(WITNESS_ORDER),"gap_vector":list(WITNESS_GAPS),
   "matching":[list(p) for p in WITNESS_M],"support":"X2","root":11,
   "borrowed_pair":[4,"p0"],"h":"2/5","pool_modes":WITNESS_POOL_MODES,
   "pool_outputs":4,"loss_cap_over_f":str(WITNESS_LOSS_CAP),
   "r":WITNESS_RJDI[0],"J":WITNESS_RJDI[1],"D_I":WITNESS_RJDI[2],
   "K":str(WITNESS_RJDI[3]),"W":str(WITNESS_RJDI[4]),
   "ordinary_physical_exits":WITNESS_EXIT_COUNT},
 "global_fixed_core_bound":{"maximum_loss_exit_ratio":"7/10",
   "attaining_domain":"c=5,m=3,all-core",
   "sufficient_for_scalar_threshold":"20/27",
   "arbitrary_n_conjecture":"OPEN"},
}
print(json.dumps(out,indent=2,sort_keys=True))
