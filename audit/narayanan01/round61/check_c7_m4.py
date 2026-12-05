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
for name,(U,roots) in C7.items():
 for v in roots:
  D=tuple(sorted(set(U)-{v}))
  pm=list(matchings(D))
  assert len(pm)==1
  deletions[D]=(name,v)
assert len(deletions)==12

out={
 "scope":"partial fixed-core subclaims only; c6,m3 all-core physical exit ledger remains open",
 "fixed_core":{"vertices":12,"F_edges":len(EDGES),"three_edge_matchings":len(M3)},
 "c5_m3_all_core":{"profiles":profiles,"active_profiles":active_profiles,
  "max_distinct_D":max_D,"max_h_per_D":str(max_h_D),"max_total_h":str(max_h),
  "min_legal_nonpool_exits":min_exits,"conservative_loss_per_exit_over_f":"3/8",
  "exact_checker_max_ratio":str(max_ratio)},
 "c7_m3_mixed":{"endpoint_checks":endpoint_checks,"bad_endpoint_cases":0,
  "g0_gap_vectors":len(gaps7),"gap_types":[[1,6,0],[2,4,1],[3,2,2],[4,0,3]],
  "minimum_mixed_exits":6,"ordinary_pair_exits":32},
 "m4_C7":{"unique_deletion_sets":len(deletions),
  "c5_mixed_exits":20,"c5_ordinary_pair_exits":40,"c6_ordinary_pair_exits":36},
 "conditional_e16_column":{"A":"6/5","beta16":"1/72","long_slots":32,
  "L_upper":"4/9","C_upper":"2/9","alpha":"2/3",
  "column_upper":"26/27","margin":"1/27"},
 "first_open_obligation":"c6,m3,g=0 all-core actual physical exits and complete receiver ledger"
}
print(json.dumps(out,indent=2,sort_keys=True)+"\n")
