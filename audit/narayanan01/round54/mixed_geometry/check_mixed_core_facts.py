#!/usr/bin/env python3
"""Drafter fixed-twelve-core control; not independent review or an n/e sweep.

Reconstructs all induced odd core supports, their actual deletion matchings,
the original allocations, every qualifying mixed short row, and complete
short receiving columns. The analytic proof is in the separate V2 draft.
"""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
CORE=tuple(range(12)); ORD=(100,101)
EDGES=set(tuple(sorted(p)) for p in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)])
def adj(a,b):return a!=b and ((a in ORD and b in CORE+ORD) or (b in ORD and a in CORE+ORD) or tuple(sorted((a,b))) in EDGES)
def matching(ps):return tuple(sorted(tuple(sorted(p)) for p in ps))
def cycle(C):
 C=tuple(C);i=C.index(min(C));return C[i:]+C[:i]
def reverse(C):return cycle(tuple(reversed(C)))
def deletion(U,r):
 V=set(U)-{r};ends=[v for v in V if sum(adj(v,w) for w in V)==1]
 if len(ends)!=2:return None
 P=[min(ends)]
 while len(P)<len(V):
  ns=[v for v in V-set(P) if adj(P[-1],v)]
  if len(ns)!=1:return None
  P+=ns
 return matching(zip(P[::2],P[1::2]))
def support(r,D):
 U=tuple(sorted({r}|set(sum(D,()))))
 if len(U)<5 or any(sum(adj(v,w) for w in U)!=2 for v in U):return None
 return U if deletion(U,r)==D else None

OLD7={(0,1,2,3,4,5,6),(0,1,2,3,4,5,8),(0,1,2,3,4,7,8),(0,1,2,3,4,9,10)}
SPECIAL={(0,7,8,9,10):{9:F(1),10:F(1)},(4,5,6,9,10):{9:F(1),10:F(1)},(6,7,8,9,10):{6:F(1),8:F(1)},(5,6,7,9,10):{7:F(3,4),9:F(3,4),10:F(1,2)}}
def allocation(U,r):
 if U in SPECIAL:return SPECIAL[U].get(r,F(0))
 if U in OLD7:return F(2,3) if r in (1,2,3) else F(0)
 return F(2,len(U))
def h(D,r):
 U=support(r,D)
 return allocation(U,r) if U else F(0)

expected_supports=OLD7|set(SPECIAL)|{(0,1,2,3,4,5,11),(4,5,9,10,11),(5,7,9,10,11)}
found=[];external=[];allD=defaultdict(list);positive=defaultdict(list)
for n in range(5,12,2):
 for U in combinations(CORE,n):
  if any(sum(adj(v,w) for w in U)!=2 for v in U):continue
  r=U[0]
  D=deletion(U,r)
  if D is None:continue
  found.append(U)
  outside={w:sum(adj(w,v) for v in U) for w in CORE if w not in U}
  assert max(outside.values(),default=0)<=3
  external.append({'U':U,'outside_incidence':outside})
  for r in U:
   D=deletion(U,r);assert D is not None
   hv=allocation(U,r)
   item={'root':r,'U':U,'h':str(hv)}
   allD[D].append(item)
   if hv:positive[D].append(item)
assert set(found)==expected_supports and len(found)==11
assert sum(len(v) for v in allD.values())==65 and len(allD)==56
assert sum(len(v) for v in positive.values())==38 and len(positive)==37
repeated={D:rs for D,rs in positive.items() if len(rs)>1}
assert list(repeated)==[((5,11),(9,10))]
assert {(p['root'],p['h']) for p in next(iter(repeated.values()))}=={(4,'2/5'),(7,'2/5')}
assert all(sum(F(p['h']) for p in rows)<=1 for rows in allD.values())

def metrics(Q,M):
 m=len(M);r=sum(not adj(v,w) for v in Q for p in M for w in p)
 degree=J=0
 for i,v in enumerate(Q):
  left,right=Q[i-1],Q[(i+1)%3]
  for a,b in M:
   for u,w in ((a,b),(b,a)):
    aa,bb=adj(left,u),adj(right,w)
    degree+=2*(aa and bb);J+=not aa and not bb
 assert degree==4*(3*m-r)+2*J
 return {'r':r,'J':J,'degree':degree,'K_times_A':max(F(0),m-F(r,3)),'W_times_A':F(degree,12)}
def ordinary_outputs(x,y,c,D):
 Q=(x,y,100);p=(c,101);out=set()
 for a,b in (p,p[::-1]):
  if adj(y,a) and adj(b,x):
   C=cycle((x,y,a,b));out|={C,reverse(C)}
 return out

mixed={};receivers=set()
for D,roots in allD.items():
 for rec in roots:
  x=rec['root'];U=set(rec['U'])
  for y in set(CORE)-U:
   if not adj(x,y):continue
   d=sum(adj(y,v) for p in D for v in p)
   assert d<=2
   for c in set(CORE)-(U|{y}):
    xy=tuple(sorted((x,y)));M=matching(D+((c,101),))
    met=metrics(xy+(100,),M)
    if met['K_times_A']<F(4,3):continue
    uu,vv=adj(xy[0],c),adj(xy[1],c)
    assert uu+vv>=1
    pool_bound=2*(1+vv)*h(D,xy[0])+2*(1+uu)*h(D,xy[1])
    outs=ordinary_outputs(*xy,c,D)
    assert len(outs)==2*(uu+vv)
    key=(xy,D,c)
    mixed[key]={'xy':xy,'D':D,'mixed_core':c,**met,'u':int(uu),'v':int(vv),'h_x':h(D,xy[0]),'h_y':h(D,xy[1]),'weighted_pool_edge_cap':pool_bound,'ordinary_exit_count':len(outs)}
    if pool_bound:
     receivers|={(C,D) for C in outs}
assert len(mixed)==63
ledgers=[]
for R,D in sorted(receivers):
 m=len(D)+1;C=Delta=F(0);slots=[]
 for j in range(4):
  block=tuple(sorted((R[j],R[(j+1)%4])))
  path=R[j+2:]+R[:j] if j<3 else R[1:-1]
  Q=cycle((100,)+path);M=matching(D+(block,))
  assert all(adj(a,b) for a,b in zip(Q,Q[1:]+Q[:1]))
  met=metrics(Q,M);qualified=met['K_times_A']>=F(4,3)
  pairbaseline=F(2,met['degree']) if qualified else F(0)
  increment=F(0);hx=hy=F(0)
  if qualified and sum(v in CORE for v in Q)==2:
   xy=tuple(sorted(v for v in Q if v in CORE));c=next(v for v in block if v in CORE)
   u,v=adj(xy[0],c),adj(xy[1],c)
   hx,hy=h(D,xy[0]),h(D,xy[1])
   loss_count=2*(1+v)*hx+2*(1+u)*hy
   if loss_count:
    assert u+v>=1
    increment=pairbaseline*loss_count/(2*(u+v))
  C+=pairbaseline;Delta+=increment
  slots.append({'borrow':block,'Q':Q,'M':M,**met,'qualified':qualified,'pair_baseline':pairbaseline,'combined_pair_increment_cap':increment,'h_first_core':hx,'h_second_core':hy})
 assert C+Delta<=F(2,3)
 # Independently compare all four literal inverse rows with the closed formula.
 oi=R.index(101);a,b,c=R[(oi+1)%4],R[(oi+2)%4],R[(oi+3)%4]
 eta=int(adj(a,c));ds={v:sum(adj(v,w) for p in D for w in p) for v in (a,b,c)}
 hs={v:h(D,v) for v in (a,b,c)}
 assert sum(hs.values())<=1
 for v in (a,b,c):
  if hs[v]:assert ds[v]==2
 if hs[a]:assert ds[b]<=2
 if hs[b]:assert ds[a]<=2 and ds[c]<=2
 if hs[c]:assert ds[b]<=2
 def T(u,v):return sum(adj(u,p)*adj(v,q)+adj(u,q)*adj(v,p) for p,q in D)
 Fclosed=sum(F(1,2*(m+ds[v]+1+eta)) for v in (a,c))
 for u,v in ((a,b),(b,c)):
  if ds[u]+ds[v]+eta>=m+1:
   p=ds[u]+ds[v]+T(u,v)+4+2*eta
   outer=u if u==a else v
   Fclosed+=(1+hs[b]+F(2,1+eta)*hs[outer])/p
 assert Fclosed==C+Delta
 ledgers.append({'R4':R,'D':D,'core_path':(a,b,c),'eta':eta,'degrees':ds,'h':hs,'short_baseline':C,'mixed_increment_cap':Delta,'complete_short_cap':C+Delta,'all4_inverse_pairs':slots})
assert max(v['complete_short_cap'] for v in ledgers)==F(47,72)
witness_key=((5,8),((6,10),(7,9)),4)
w=mixed[witness_key]
assert (w['r'],w['J'],w['degree'],w['h_x'],w['h_y'],w['ordinary_exit_count'])==(5,0,16,F(0),F(1),2)
witness=[l for l in ledgers if l['D']==((6,10),(7,9)) and set(l['R4'])=={4,5,8,101}]
assert len(witness)==2 and all((l['short_baseline'],l['mixed_increment_cap'])==(F(29,72),F(1,4)) for l in witness)
# Symbolic numerator: 2(e-16)(3e-23)-3e(e-11)=3e^2-109e+736.
# Its exact expansion (e-28)(3e-25)+36 has the same coefficients.
assert (3,-25-84,28*25+36)==(3,-109,736)

def encode(x):
 if isinstance(x,F):return str(x)
 raise TypeError(type(x))
res={'status':'PASS_DRAFTER_FIXED_CORE_CONTROL_NOT_INDEPENDENT_REVIEW','scope':'fixed12core only; symbolic ordinary roles; no n/e sweep','supports':found,'external_incidence_table':external,'all_deletion_matchings':[{'D':D,'closing_roots':rows} for D,rows in sorted(allD.items())],'positive_duplicate_D':[{'D':D,'roots':rows} for D,rows in repeated.items()],'mixed_rows':list(mixed.values()),'complete_receiving_short_ledgers':ledgers,'literal_positive_witness_core_data':w,'witness_receivers':witness,'analytic_short_bound':'2/3','analytic_full_margin':'(3e^2-109e+736)/(6(e-16)(3e-23))','analytic_positive_numerator':'(e-28)(3e-25)+36','inputs_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),OUT/'DRAFT_MIXED_SHORT_COLUMN_V2.md',ROOT/'research/NARAYANAN_01_ROUND50.md',ROOT/'research/NARAYANAN_01_ROUND51.md']}}
(OUT/'mixed_core_facts_control.json').write_text(json.dumps(res,indent=2,default=encode)+'\n')
summary={'status':res['status'],'support_count':len(found),'deletion_matching_count':len(allD),'positive_root_entries':sum(len(v) for v in positive.values()),'positive_shared_D_count':len(repeated),'qualified_mixed_core_signatures':len(mixed),'positive_h_core_signatures':sum(bool(v['weighted_pool_edge_cap']) for v in mixed.values()),'complete_receiving_short_columns':len(ledgers),'largest_fixed_core_short_cap':str(max(l['complete_short_cap'] for l in ledgers)),'analytic_uniform_short_bound':'2/3','full_bound_at_e28':'121/122','inputs_sha256':res['inputs_sha256']}
(OUT/'mixed_core_facts_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
