#!/usr/bin/env python3
"""Exact R58/R59 audit on the fixed twelve-vertex R50+x core.
No graph-order sweep. Checks the complete finite core support/matching
classification and the literal e=20 source witnesses and column bounds.
"""
import itertools
import collections
import json
import sympy as sp

CORE = range(12)
F_EDGES = {
    (0,1),(1,2),(2,3),(3,4),
    (4,5),(5,6),(0,6),
    (4,7),(7,8),(0,8),
    (4,9),(9,10),(0,10),
    (5,8),(7,9),(6,10),(5,7),(6,8),
    (0,11),(5,11),(10,11),
}
F_EDGES = {tuple(sorted(e)) for e in F_EDGES}

def core_F(a,b):
    return a != b and tuple(sorted((a,b))) in F_EDGES

def F(a,b):
    if a == b:
        return False
    if isinstance(a,int) and isinstance(b,int):
        return core_F(a,b)
    return True

SUPPORTS = {
    "T":  ((0,8,7,9,10),(9,10)),
    "U":  ((4,5,6,10,9),(9,10)),
    "V":  ((5,6,10,9,7),(7,9,10)),
    "W":  ((6,8,7,9,10),(6,8)),
    "X1": ((4,5,11,10,9),(4,5,9,10,11)),
    "X2": ((5,7,9,10,11),(5,7,9,10,11)),
}

def is_induced_c5(cycle):
    return (
        all(core_F(cycle[i],cycle[(i+1)%5]) for i in range(5))
        and all(
            not core_F(cycle[i],cycle[j])
            for i in range(5) for j in range(i+1,5)
            if (j-i) not in (1,4)
        )
    )

assert all(is_induced_c5(U) for U,_ in SUPPORTS.values())
all_induced_c5 = {
    tuple(sorted(S)) for S in itertools.combinations(CORE,5)
    if all(sum(core_F(v,w) for w in S if w!=v)==2 for v in S)
}
assert all_induced_c5 == {tuple(sorted(U)) for U,_ in SUPPORTS.values()}

def perfect_matchings(vertices):
    vertices=tuple(vertices)
    if not vertices:
        yield ()
        return
    a=vertices[0]
    for i in range(1,len(vertices)):
        b=vertices[i]
        if core_F(a,b):
            rest=vertices[1:i]+vertices[i+1:]
            for tail in perfect_matchings(rest):
                yield ((a,b),)+tail

matchings=set()
for six in itertools.combinations(CORE,6):
    for M in perfect_matchings(six):
        matchings.add(tuple(sorted(tuple(sorted(p)) for p in M)))
assert len(matchings)==455

def candidates(M):
    endpoints={z for p in M for z in p}
    out=[]
    for name,(U,roots) in SUPPORTS.items():
        for root in roots:
            if root in endpoints:
                continue
            D=set(U)-{root}
            contained=[p for p in M if set(p)<=D]
            if len(contained)!=2 or set(contained[0])|set(contained[1])!=D:
                continue
            borrowed=next(p for p in M if p not in contained)
            # R36 allows d=2,3,4. In the d=2 case the borrowed
            # pair has zero root-neighbors, so no incidence filter is valid.
            out.append({
                "support":name,"root":root,
                "D":[list(p) for p in sorted(tuple(sorted(x)) for x in contained)],
                "borrow":list(borrowed)
            })
    return out

hist=collections.Counter(len(candidates(M)) for M in matchings)
assert hist==collections.Counter({0:339,1:106,2:10})
d_hist=collections.Counter(
    len({tuple(tuple(p) for p in c["D"]) for c in candidates(M)})
    for M in matchings
)
assert d_hist==collections.Counter({0:339,1:112,2:4})
dual=[]
for M in sorted(matchings):
    cs=candidates(M)
    distinct_D={tuple(tuple(p) for p in c["D"]) for c in cs}
    if len(distinct_D)==2:
        dual.append({"M":[list(p) for p in M],"candidates":cs})
expected=[
    ((0,8),(5,6),(7,9)),
    ((0,8),(5,11),(7,9)),
    ((4,5),(7,8),(9,10)),
    ((5,11),(7,8),(9,10)),
]
assert [tuple(tuple(p) for p in d["M"]) for d in dual]==expected

# The fixed F-core graph is connected; any nontrivial Q-core/M-core
# partition therefore has a real crossing F-edge.
seen={0}
todo=[0]
while todo:
    u=todo.pop()
    for v in CORE:
        if core_F(u,v) and v not in seen:
            seen.add(v)
            todo.append(v)
assert len(seen)==12

A20=sp.Rational(68,57)
beta20=sp.Rational(3,272)
kappa20=(sp.Integer(3)-sp.Rational(36,19))/A20
assert kappa20==sp.Rational(63,68) and kappa20<1
L20=40*beta20
C20=sp.Rational(2,9)
alpha20=sp.Rational(4,7)
column20=C20+(1+alpha20)*L20
looseL20=sp.Rational(10,21)
looseColumn20=C20+(1+alpha20)*looseL20
assert L20==sp.Rational(15,34) and L20<=looseL20
assert column20==sp.Rational(1961,2142) and column20<1
assert 1-column20==sp.Rational(181,2142)
assert looseColumn20==sp.Rational(428,441)

w4=1/(12*A20)
shortEdge=sp.Rational(1,28)
shortKmin=sp.Rational(7,3)/A20
assert w4==sp.Rational(19,272)
assert shortEdge<=w4
assert shortKmin==sp.Rational(133,68) and shortKmin>1
shortSpare=2*w4
assert shortSpare==sp.Rational(19,136)

Q_A=(10,"o0","o1",1,"o2","o3","o4",2,"o5","o6",3,
     "o7","o8",4,"o9","o10",11,"o11","o12")
M_A=((0,8),(5,6),(7,9))
Q_B=(10,"o0","o1",1,"o2","o3",2,"o4","o5",3,
     "o6","o7",4,"o8","o9",6,"o10","o11","o12")
M_B=((0,8),(5,11),(7,9))
Q_C=(6,"o0","o1",4,"o2","o3",3,"o4","o5",2,
     "o6","o7",1,"o8","o9",0,"o10","o11","o12")
M_C=((5,11),(7,8),(9,10))
Q_D=(6,"o0","o1",11,"o2","o3",3,"o4","o5",2,
     "o6","o7",1,"o8","o9",0,"o10","o11","o12")
M_D=((4,5),(7,8),(9,10))

def row_values(Q,M):
    assert len(Q)==19 and len(set(Q))==19
    assert all(F(Q[i],Q[(i+1)%19]) for i in range(19))
    qcore=[v for v in Q if isinstance(v,int)]
    mcore=[v for p in M for v in p]
    assert len(qcore)==6 and len(set(mcore))==6
    assert set(qcore).isdisjoint(mcore)
    assert set(qcore)|set(mcore)==set(CORE)
    r=sum(not F(q,v) for q in Q for p in M for v in p)
    J=0
    for i in range(19):
        a,b=Q[(i-1)%19],Q[(i+1)%19]
        for u,v in M:
            J+=int(not F(a,u) and not F(b,v))
            J+=int(not F(a,v) and not F(b,u))
    D=4*(3*19-r)+2*J
    K=(sp.Integer(3)-sp.Rational(r,19))/A20
    W=sp.Rational(D,4*19)/A20
    f=beta20/W
    ix=[i for i,v in enumerate(Q) if isinstance(v,int)]
    gaps=[(ix[(k+1)%6]-i-1)%19 for k,i in enumerate(ix)]
    g=sum(
        isinstance(Q[i],str)
        and isinstance(Q[(i-1)%19],str)
        and isinstance(Q[(i+1)%19],str)
        for i in range(19)
    )
    return {"Q_core":qcore,"r":r,"J":J,"D_I":D,"K":K,"W":W,
            "beta":beta20,"f":f,"g":g,"gaps":gaps}

rows=[
    ("old T10/V10",Q_A,M_A,(27,0,120,sp.Rational(45,34),sp.Rational(1,120))),
    ("new T10/X2",Q_B,M_B,(26,0,124,sp.Rational(93,68),sp.Rational(1,124))),
    ("new W6/X1",Q_C,M_C,(27,0,120,sp.Rational(45,34),sp.Rational(1,120))),
    ("new W6/X1 with x-root",Q_D,M_D,(28,0,116,sp.Rational(87,68),sp.Rational(1,116))),
]
row_results=[]
operations=[]
for label,Q,M,expected_row in rows:
    data=row_values(Q,M)
    assert (data["r"],data["J"],data["D_I"],data["K"],data["f"])==expected_row
    assert data["K"]>=1 and data["W"]>=data["K"]
    row_results.append({"label":label,"Q":list(Q),"M":[list(p) for p in M],**data})
    for cand in candidates(M):
        if label=="old T10/V10" and cand["support"] not in ("T","V"): continue
        if label=="new T10/X2" and cand["support"] not in ("T","X2"): continue
        if label.startswith("new W6/X1") and cand["support"] not in ("W","X1"): continue
        root=cand["root"]
        i=Q.index(root)
        qn=[Q[(i-1)%19],Q[(i+1)%19]]
        assert all(isinstance(z,str) for z in qn)
        seen_borrow=[z for z in cand["borrow"] if core_F(root,z)]
        root_degree=sum(core_F(root,z) for p in M for z in p)
        assert root_degree in (2,3,4)
        assert all(F(z,cand["borrow"][0]) and F(z,cand["borrow"][1]) for z in qn)
        operations.append({
            "row":label,"support":cand["support"],"root":root,
            "D":cand["D"],"borrow":cand["borrow"],
            "Q_neighbors":qn,"root_degree_in_M":root_degree,
            "root_F_neighbors_in_borrow":seen_borrow,
            "patterns_legal":2,"directed_outputs":4
        })

row_caps={
    "c_le_5":sp.Rational(1,4),
    "c_eq_8":sp.Rational(1,11),
    "c_eq_7_g_positive":sp.Rational(1,3),
    "c_eq_7_g_zero_ordinary_pair":sp.Rational(1,12),
    "c_eq_7_g_zero_mixed_pair":sp.Rational(1,5),
    "c_eq_6_m_eq_4":sp.Rational(1,4),
    "c_eq_6_m_eq_3_single_D":sp.Rational(1,3),
    "c_eq_6_m_eq_3_two_D_g_ge_2":sp.Rational(1,3),
    "c_eq_6_m_eq_3_two_D_g_eq_1":sp.Rational(4,7),
}
assert row_caps["c_eq_6_m_eq_3_two_D_g_eq_1"]==sp.Rational(8,14)
assert row_caps["c_eq_7_g_zero_mixed_pair"]==sp.Rational(4,20)
assert row_caps["c_eq_7_g_zero_ordinary_pair"]==sp.Rational(4,48)
assert row_caps["c_eq_8"]==sp.Rational(4,44)

gap7=[t for t in itertools.product(range(3),repeat=7) if sum(t)==12]
assert {tuple(sorted(t)) for t in gap7}=={
    (1,1,2,2,2,2,2),(0,2,2,2,2,2,2)
}
assert min(sum(x==2 for x in t) for t in gap7)==5
gap6=[t for t in itertools.product(range(4),repeat=6)
      if sum(t)==13 and sum(max(0,x-2) for x in t)==1]
assert gap6 and all(tuple(sorted(t))==(2,2,2,2,2,3) for t in gap6)

result={
    "assertions":"all passed",
    "e20_core_matching_classification":{
        "induced_core_C5_supports":{
            k:{"cycle":list(v[0]),"allowed_roots":list(v[1])}
            for k,v in SUPPORTS.items()
        },
        "three_core_matching_pairs":len(matchings),
        "active_support_root_candidate_histogram":{str(k):hist[k] for k in sorted(hist)},
        "distinct_active_D_histogram":{str(k):d_hist[k] for k in sorted(d_hist)},
        "maximum_active_deletion_matchings":2,
        "all_dual_cases":dual
    },
    "e20_three_actual_dual_witnesses":row_results,
    "e20_actual_pool_operations":operations,
    "e20_row_caps":{k:str(v) for k,v in row_caps.items()},
    "e20_column":{
        "A":str(A20),"beta_long":str(beta20),
        "formal_long_inverse_slots":40,
        "complete_qualified_long_baseline_upper":str(L20),
        "looser_baseline_upper":str(looseL20),
        "short_baseline_upper":str(C20),
        "restoration_factor":str(alpha20),
        "complete_column_upper":str(column20),
        "complete_column_margin":str(1-column20),
        "looser_column_upper":str(looseColumn20),
        "short_core_receiver_w4":str(w4),
        "short_edge_upper":str(shortEdge),
        "short_K_min":str(shortKmin),
        "short_core_receiver_spare":str(shortSpare)
    },
    "e22":{
        "A":"25/21","long_original_K_lower_bound":"27/25",
        "complete_long_baseline":"11/27","short_baseline_ceiling":"2/9",
        "worst_complete_column":"5/6","column_margin":"1/6"
    },
    "gap_facts":{
        "c_eq_7_g_zero_gap_multisets":[[2,2,2,2,2,1,1],[2,2,2,2,2,2,0]],
        "c_eq_7_g_zero_min_length_two_gaps":5,
        "c_eq_6_g_eq_1_gap_multiset":[2,2,2,2,2,3],
        "c_eq_6_g_eq_1_good_old_exits":12,
        "c_eq_6_g_eq_1_extra_cross_edge_port":2,
        "c_eq_6_g_eq_1_total_distinct_exits":14
    },
    "r58_e20_witness_correction":{
        "source_label":"old T10/V10",
        "r":row_results[0]["r"],"J":row_results[0]["J"],
        "D_I":row_results[0]["D_I"],"K":str(row_results[0]["K"]),
        "W":str(row_results[0]["W"]),"f":str(row_results[0]["f"]),
        "T10_pool_outputs_per_old_row":4,
        "forced_T10_loss":str(4*row_results[0]["f"]),
        "previous_r31_J4_D112_values":"incorrect for the literal Q,M in R58 §6.1; recomputation gives r=27,J=0,D_I=120."
    }
}

def clean(x):
    if isinstance(x,sp.Rational): return str(x)
    if isinstance(x,dict): return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [clean(v) for v in x]
    if isinstance(x,(int,str,float,bool)) or x is None: return x
    return str(x)

print(json.dumps(clean(result),indent=2,sort_keys=True,ensure_ascii=False))
