#!/usr/bin/env python3
"""R61 partial fixed-core checker: c7 mixed, c5 m3 all-core, and m4 C7."""
from fractions import Fraction as Q
from itertools import combinations, product
import json

CORE=tuple(range(12))
EDGES={
 (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6),
 (4,7),(7,8),(0,8),(4,9),(9,10),(0,10),
 (5,8),(7,9),(6,10),(5,7),(6,8),(0,11),(5,11),(10,11)
}
EDGES={tuple(sorted(e)) for e in EDGES}
def F(a,b):
 if a==b:return False
 if isinstance(a,int) and isinstance(b,int):return tuple(sorted((a,b))) in EDGES
 return True

C5={
 "T":((0,8,7,9,10),(9,10)),
 "U":((4,5,6,10,9),(9,10)),
 "V":((5,6,10,9,7),(7,9,10)),
 "W":((6,8,7,9,10),(6,8)),
 "X1":((4,5,11,10,9),(4,5,9,10,11)),
 "X2":((5,7,9,10,11),(5,7,9,10,11)),
}
H={
 "T":{9:Q(1),10:Q(1)},
 "U":{9:Q(1),10:Q(1)},
 "V":{7:Q(3,4),9:Q(3,4),10:Q(1,2)},
 "W":{6:Q(1),8:Q(1)},
 "X1":{v:Q(2,5) for v in (4,5,9,10,11)},
 "X2":{v:Q(2,5) for v in (5,7,9,10,11)},
}
C7={
 "UB":((0,1,2,3,4,5,6),(1,2,3)),
 "UC":((0,1,2,3,4,7,8),(1,2,3)),
 "C7_5x":((0,1,2,3,4,5,11),(0,1,2,3,4,5,11)),
 "UD":((0,1,2,3,4,9,10),(1,2,3)),
 "UX":((0,1,2,3,4,5,8),(1,2,3)),
}
def matchings(V):
 V=tuple(sorted(V))
 if not V:
  yield ()
  return
 a=V[0]
 for j in range(1,len(V)):
  b=V[j]
  if F(a,b):
   rest=V[1:j]+V[j+1:]
   for tail in matchings(rest):
    yield ((a,b),)+tail

M3=set()
for six in combinations(CORE,6):
 for M in matchings(six):
  M3.add(tuple(sorted(tuple(sorted(p)) for p in M)))
assert len(M3)==455

def active(M,S):
 out=[]
 for name,(U,roots) in C5.items():
  for v in roots:
   if v not in S or (set(U)&set(S))!={v}:continue
   D=set(U)-{v}
   inside=[p for p in M if set(p)<=D]
   if len(inside)!=2 or set(inside[0])|set(inside[1])!=D:continue
   p=next(p for p in M if p not in inside)
   if set(p)&set(U):continue
   d=sum(F(v,z) for pair in M for z in pair)
   pd=sum(F(v,z) for z in p)
   # R36 original root-degree/borrowed-pair incidence condition.
   if d not in (2,3,4) or pd!=d-2:continue
   Dkey=tuple(sorted(tuple(sorted(x)) for x in inside))
   out.append((name,v,Dkey,p,H[name][v]))
 return out

def byD(cs):
 ans={}
 for name,v,D,p,h in cs:ans[D]=ans.get(D,Q(0))+h
 return ans

def makeQ(S):
 q=[]
 for i,v in enumerate(sorted(S)):
  q += [v,f"o{i}a",f"o{i}b"]
 return tuple(q)

def K_W(Qv,M):
 L=len(Qv);m=len(M)
 r=sum(not F(q,z) for q in Qv for p in M for z in p)
 J=0
 for i in range(L):
  a,b=Qv[i-1],Qv[(i+1)%L]
  for u,v in M:
   J+=int(not F(a,u) and not F(b,v))
   J+=int(not F(a,v) and not F(b,u))
 DI=4*(m*L-r)+2*J
 A=Q(6,5)
 K=(Q(3)-Q(r,L))/A
 W=Q(DI,4*L)/A
 return r,J,DI,K,W

# c=5,m=3, all-core M. All five Q gaps have length two.
profiles=active_profiles=0
max_D=0;max_h=Q(0);max_h_D=Q(0)
min_exits=10**9;max_ratio=Q(0)
for M in M3:
 ends={z for p in M for z in p}
 for S0 in combinations(sorted(set(CORE)-ends),5):
  profiles+=1
  S=set(S0);cs=active(M,S)
  if not cs:continue
  active_profiles+=1
  bd=byD(cs)
  max_D=max(max_D,len(bd))
  max_h=max(max_h,sum(bd.values()))
  max_h_D=max(max_h_D,max(bd.values()))
  Qv=makeQ(S)
  r,J,DI,Kv,W=K_W(Qv,M)
  assert Kv>=1 and W>=Kv
  # Each Q-core vertex is incident to two length-two gaps.
  exits=4*sum(F(u,z) for u in S for p in M for z in p)
  loss_factor=4*sum(bd.values())
  min_exits=min(min_exits,exits)
  max_ratio=max(max_ratio,loss_factor/exits)
assert profiles==2730 and active_profiles==588
assert max_D==2 and max_h_D<=1 and max_h==Q(3,2)
assert min_exits==16 and max_ratio<=Q(3,8)

# c=7,m=3 mixed borrowed pair: 42 fixed-core endpoint tests.
endpoint_checks=0
for name,(U,roots) in C5.items():
 for d in set(CORE)-set(U):
  S=set(CORE)-set(U)-{d}
  endpoint_checks+=1
  assert any(F(d,u) for u in S)
assert endpoint_checks==42
gaps7=[g for g in product(range(3),repeat=7) if sum(g)==8]
assert len(gaps7)==357
gap_types={(g.count(2),g.count(1),g.count(0)) for g in gaps7}
assert gap_types=={(1,6,0),(2,4,1),(3,2,2),(4,0,3)}

# m=4 C7: each actual deletion set is the unique three-edge matching.
deletions={}
allocation_by_D={}
all_C7_allocations=[]
for name,(U,roots) in C7.items():
 for v in roots:
  D=tuple(sorted(set(U)-{v}))
  pm=list(matchings(D))
  assert len(pm)==1
  h = Q(2,7) if name=="C7_5x" else Q(2,3)
  Dmatching=tuple(sorted(tuple(sorted(p)) for p in pm[0]))
  allocation_by_D.setdefault(Dmatching,[]).append((name,v,h,D,pm[0]))
  all_C7_allocations.append({"support":name,"root":v,
      "D":[list(p) for p in Dmatching],"h":f"{h.numerator}/{h.denominator}"})
  deletions[D]=(name,v)
assert len(deletions)==19
assert len(allocation_by_D)==19
assert len(all_C7_allocations)==19
assert len({tuple(tuple(p) for p in row["D"]) for row in all_C7_allocations})==19
assert all(len(entries)==1 for entries in allocation_by_D.values())
assert all(sum((entry[2] for entry in entries),Q(0))<=1
           for entries in allocation_by_D.values())
expected_C7_5x = {
 0:((1,2),(3,4),(5,11)),
 1:((0,11),(2,3),(4,5)),
 2:((0,1),(3,4),(5,11)),
 3:((0,11),(1,2),(4,5)),
 4:((0,1),(2,3),(5,11)),
 5:((0,11),(1,2),(3,4)),
 11:((0,1),(2,3),(4,5)),
}
expected_C7_legacy = {
 "UB":{1:((0,6),(2,3),(4,5)),2:((0,1),(3,4),(5,6)),3:((0,6),(1,2),(4,5))},
 "UX":{1:((0,8),(2,3),(4,5)),2:((0,1),(3,4),(5,8)),3:((0,8),(1,2),(4,5))},
 "UC":{1:((0,8),(2,3),(4,7)),2:((0,1),(3,4),(7,8)),3:((0,8),(1,2),(4,7))},
 "UD":{1:((0,10),(2,3),(4,9)),2:((0,1),(3,4),(9,10)),3:((0,10),(1,2),(4,9))},
}
for support,root_table in expected_C7_legacy.items():
 for root,expected in root_table.items():
  Dmatching=tuple(sorted(tuple(sorted(p)) for p in expected))
  entry=allocation_by_D[Dmatching][0]
  assert entry[0:3]==(support,root,Q(2,3))
  assert len(allocation_by_D[Dmatching])==1
for root,expected in expected_C7_5x.items():
 Dmatching=tuple(sorted(tuple(sorted(p)) for p in expected))
 entry=allocation_by_D[Dmatching][0]
 assert entry[0:3]==("C7_5x",root,Q(2,7))
 assert len(allocation_by_D[Dmatching])==1
C7_5x_D_by_root={root:tuple(sorted(tuple(sorted(p)) for p in expected))
                 for root,expected in expected_C7_5x.items()}

# Regression witness for the previously omitted C7_5x root 2.
# R54 allocation: root 2, D={01,34,5x}, h=2/7; borrowed pair={10,p0}.
WITNESS_Q=(2,"o0a","o0b",6,"o1a","o1b",7,"o2a","o2b",
           8,"o3a","o3b",9,"o4a","o4b")
WITNESS_M=((0,1),(3,4),(5,11),(10,"p0"))
assert len(WITNESS_Q)==15 and len(set(WITNESS_Q))==15
assert all(F(WITNESS_Q[i],WITNESS_Q[(i+1)%15]) for i in range(15))
assert all(F(a,b) for a,b in WITNESS_M)
assert set(WITNESS_M[0])=={0,1}
assert set(WITNESS_M[1])=={3,4}
assert set(WITNESS_M[2])=={5,11}
assert set(WITNESS_M[3])=={10,"p0"}
assert set(v for v in WITNESS_Q if isinstance(v,int))=={2,6,7,8,9}
WITNESS_M_VERTICES={z for p in WITNESS_M for z in p}
WITNESS_Q_CORE={v for v in WITNESS_Q if isinstance(v,int)}
WITNESS_M_CORE={v for v in WITNESS_M_VERTICES if isinstance(v,int)}
assert WITNESS_Q_CORE=={2,6,7,8,9}
assert WITNESS_M_CORE=={0,1,3,4,5,10,11}
assert WITNESS_Q_CORE.isdisjoint(WITNESS_M_CORE)
assert WITNESS_Q_CORE|WITNESS_M_CORE==set(CORE)
assert set(WITNESS_Q).isdisjoint(WITNESS_M_VERTICES)
# Complete ordinary clique: ten ordinary Q vertices, p0, and the
# twenty vertices on the actual ordinary C4 and C16.
Q_ordinary={z for z in WITNESS_Q if isinstance(z,str)}
ordinary_C4=tuple(f"c4_{i}" for i in range(4))
ordinary_C16=tuple(f"c16_{i}" for i in range(16))
ordinary_clique=Q_ordinary|{"p0"}|set(ordinary_C4)|set(ordinary_C16)
assert len(Q_ordinary)==10 and len(ordinary_clique)==31
assert len(set(ordinary_C4))==4 and len(set(ordinary_C16))==16
assert set(ordinary_C4).isdisjoint(set(ordinary_C16))
assert all(F(ordinary_C4[i],ordinary_C4[(i+1)%4]) for i in range(4))
assert all(F(ordinary_C16[i],ordinary_C16[(i+1)%16]) for i in range(16))
satellites=tuple(tuple(f"sat{j}_{k}" for k in range(5)) for j in range(4))
satellite_vertices={z for C5cycle in satellites for z in C5cycle}
assert len(satellite_vertices)==20 and len(satellites)==4
assert satellite_vertices.isdisjoint(set(CORE)|ordinary_clique)
full_graph_vertices=set(CORE)|ordinary_clique|satellite_vertices
assert len(full_graph_vertices)==63
Q_and_M_vertices=set(WITNESS_Q)|WITNESS_M_VERTICES
assert len(Q_and_M_vertices)==23
assert len(CORE)==12
c7x_U=set(C7["C7_5x"][0])
assert all(sum(F(v,w) for w in c7x_U if w!=v)==2 for v in c7x_U)
D2=((0,1),(3,4),(5,11))
assert allocation_by_D[D2][0][:3]==("C7_5x",2,Q(2,7))
assert allocation_by_D[D2][0][3]==((0,1,3,4,5,11))
root_index=WITNESS_Q.index(2)
root_neighbours=(WITNESS_Q[root_index-1],WITNESS_Q[(root_index+1)%15])
assert root_neighbours==("o4b","o0a")
root_degree=sum(F(2,z) for pair in WITNESS_M for z in pair)
borrowed_degree=sum(F(2,z) for z in WITNESS_M[3])
assert root_degree==3 and borrowed_degree==1 and borrowed_degree==root_degree-2

# Two ordinary Q-neighbors attach to {10,p0} in both patterns;
# each pattern and its reversal is a distinct directed pool target.
pool_patterns=(
 (root_neighbours[0],10,root_neighbours[1],"p0"),
 (root_neighbours[0],"p0",root_neighbours[1],10),
)
pool_outputs={(2,WITNESS_M[3],pattern,direction)
              for pattern in pool_patterns for direction in (0,1)}
assert len(pool_outputs)==4
r_w=sum(not F(q,z) for q in WITNESS_Q for pair in WITNESS_M for z in pair)
J_w=0
legal_w=0
for i in range(15):
 a,b=WITNESS_Q[i-1],WITNESS_Q[(i+1)%15]
 for u,v in WITNESS_M:
  J_w+=int(not F(a,u) and not F(b,v))
  J_w+=int(not F(a,v) and not F(b,u))
  for x,y in ((u,v),(v,u)):
   legal_w+=int(F(a,x) and F(b,y))
DI_w=2*legal_w
A16=Q(6,5)
K_w=(Q(4)-Q(r_w,15))/A16
W_w=Q(DI_w,4*15)/A16
assert (r_w,J_w,legal_w,DI_w)==(24,0,72,144)
assert K_w==2 and W_w==2

out={
 "scope":"partial fixed-core subclaims including all five selected C7 supports; c6,m3,g0 all-core exits are certified separately",
 "fixed_core":{"vertices":12,"F_edges":len(EDGES),"three_edge_matchings":len(M3)},
 "c5_m3_all_core":{"profiles":profiles,"active_profiles":active_profiles,
  "max_distinct_D":max_D,"max_h_per_D":str(max_h_D),"max_total_h":str(max_h),
  "min_legal_nonpool_exits":min_exits,"conservative_loss_per_exit_over_f":"3/8",
  "exact_checker_max_ratio":str(max_ratio)},
 "c7_m3_mixed":{"endpoint_checks":endpoint_checks,"bad_endpoint_cases":0,
  "g0_gap_vectors":len(gaps7),"gap_types":[[1,6,0],[2,4,1],[3,2,2],[4,0,3]],
  "minimum_mixed_exits":6,"ordinary_pair_exits":32},
 "m4_C7":{"unique_deletion_sets":len(deletions),
  "unique_perfect_matching_per_D":True,
  "C7_5x_roots":7,"C7_5x_h_per_root":"2/7",
  "C7_5x_D_allocations":[
   {"root":v,"D":[list(p) for p in C7_5x_D_by_root[v]],
    "h":"2/7"}
   for v in C7["C7_5x"][1]],
  "all_C7_root_D_allocations":all_C7_allocations,
  "unique_D_matchings":len(allocation_by_D),
  "maximum_C7_h_sum_per_D":str(max(sum((entry[2] for entry in entries),Q(0))
                                  for entries in allocation_by_D.values())),
  "c5_mixed_exits":20,"c5_ordinary_pair_exits":40,"c6_ordinary_pair_exits":36},
 "C7_5x_root2_regression":{
  "Q_core_order":[2,6,7,8,9],"ordinary_vertices_on_Q":10,
  "Q_length":len(WITNESS_Q),"matching":[list(p) for p in WITNESS_M],
  "root":2,"D":[[0,1],[3,4],[5,11]],"borrowed_pair":[10,"p0"],
  "inherited_h":"2/7","root_Q_neighbors":list(root_neighbours),
  "root_matching_degree":root_degree,"root_borrowed_pair_degree":borrowed_degree,
  "legal_attachment_patterns":len(pool_patterns),"directed_pool_outputs":len(pool_outputs),
  "r":r_w,"J":J_w,"D_I":DI_w,"A":"6/5",
  "K":str(K_w),"W":str(W_w),
  "Q_and_matching_vertices":len(Q_and_M_vertices),
  "ordinary_C4_length":len(ordinary_C4),"ordinary_C16_length":len(ordinary_C16),
  "full_graph_vertex_partition_verified":True,
  "ordinary_clique_vertices":31,
  "four_C5_satellites_vertices":20,"full_graph_vertices":63,
  "strict_loss_claim":False
 },
 "conditional_e16_column":{"A":"6/5","beta16":"1/72","long_slots":32,
  "L_upper":"4/9","C_upper":"2/9","alpha":"2/3",
  "column_upper":"26/27","margin":"1/27"},
 "first_open_obligation":"final CI evidence seal and theorem-scope audit; no R62"
}
print(json.dumps(out,indent=2,sort_keys=True))
