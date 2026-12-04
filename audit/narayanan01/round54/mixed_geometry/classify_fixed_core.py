#!/usr/bin/env python3
"""Drafter finite-core classification only; never enumerates n or e."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import json,hashlib
OUT=Path(__file__).resolve().parent
CORE=tuple(range(12))
EDGES=set(tuple(sorted(p)) for p in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)])
def adj(x,y):return tuple(sorted((x,y))) in EDGES

def matching(ps): return tuple(sorted(tuple(sorted(p)) for p in ps))
def support(root,D):
 U=set(sum(D,()))|{root}
 if len(U)<5 or not all(sum(adj(x,y) for y in U)==2 for x in U):return None
 V=U-{root};ends=[x for x in V if sum(adj(x,y) for y in V)==1]
 if len(ends)!=2:return None
 P=[min(ends)]
 while len(P)<len(V):
  ns=[x for x in V-set(P) if adj(P[-1],x)]
  if len(ns)!=1:return None
  P+=ns
 if matching(zip(P[::2],P[1::2]))!=D:return None
 return tuple(sorted(U))
def h(U,root):
 special={(0,7,8,9,10):{9:F(1),10:F(1)},(4,5,6,9,10):{9:F(1),10:F(1)},(6,7,8,9,10):{6:F(1),8:F(1)},(5,6,7,9,10):{7:F(3,4),9:F(3,4),10:F(1,2)}}
 if U in special:return special[U].get(root,F(0))
 if U in {(0,1,2,3,4,5,6),(0,1,2,3,4,5,8),(0,1,2,3,4,7,8),(0,1,2,3,4,9,10)}:return F(2,3) if root in (1,2,3) else F(0)
 return F(2,len(U))
def Ds():
 for l in range(5,12,2):
  for U in combinations(CORE,l):
   if not all(sum(adj(x,y) for y in U)==2 for x in U):continue
   for root in U:
    V=set(U)-{root};ends=[x for x in V if sum(adj(x,y) for y in V)==1]
    if len(ends)!=2:continue
    P=[min(ends)]
    while len(P)<len(V):
     ns=[x for x in V-set(P) if adj(P[-1],x)]
     if len(ns)!=1:break
     P+=ns
    if len(P)!=len(V):continue
    D=matching(zip(P[::2],P[1::2]))
    assert support(root,D)==U
    yield U,root,D

def metrics(x,y,M,mixed=None):
 a=sum(adj(x,v) for p in M for v in p)
 b=sum(adj(y,v) for p in M for v in p)
 T=sum(adj(x,p)*adj(y,q)+adj(x,q)*adj(y,p) for p,q in M)
 if mixed is not None:
  a+=1+adj(x,mixed);b+=1+adj(y,mixed)
  T+=adj(x,mixed)+adj(y,mixed)
 m=len(M)+(mixed is not None)
 return a,b,T,m
allcore={}; mixed={}; poolDs=list(Ds())
for U,x,D in poolDs:
 for y in set(CORE)-set(U):
  if not adj(x,y):continue
  for p in sorted(EDGES):
   if set(p)&(set(U)|{y}):continue
   M=matching(D+(p,));xy=tuple(sorted((x,y)))
   a,b,T,m=metrics(*xy,M)
   if a+b<m+4:continue
   if not any(adj(y,z) for z in p):continue
   allcore[(xy,M)]={'xy':xy,'M':M,'a':a,'b':b,'T':T,'m':m}
  for c in set(CORE)-(set(U)|{y}):
   xy=tuple(sorted((x,y)));a,b,T,m=metrics(*xy,D,c)
   if a+b<m+4:continue
   mixed[(xy,D,c)]={'xy':xy,'D':D,'mixed_core':c,'a':a,'b':b,'T':T,'m':m}
for row in allcore.values():
 row['pools']=[]
 for r in row['xy']:
  other=next(v for v in row['xy'] if v!=r)
  for p in row['M']:
   D=tuple(q for q in row['M'] if q!=p);U=support(r,D)
   if U is None:continue
   count=2*sum(adj(other,z) for z in p)
   if count:row['pools'].append({'root':r,'borrow':p,'U':U,'h':str(h(U,r)),'edges':count})
 row['pool_edges']=sum(p['edges'] for p in row['pools'])
 row['active_pool_edges']=sum(p['edges'] for p in row['pools'] if F(p['h'])>0)
for row in mixed.values():
 row['pools']=[]
 for r in row['xy']:
  other=next(v for v in row['xy'] if v!=r);U=support(r,row['D'])
  if U is None:continue
  count=2*(1+adj(other,row['mixed_core']))
  row['pools'].append({'root':r,'U':U,'h':str(h(U,r)),'edges':count})
 row['pool_edges']=sum(p['edges'] for p in row['pools'])
 row['active_pool_edges']=sum(p['edges'] for p in row['pools'] if F(p['h'])>0)
 row['delta_cap']=str(F(row['active_pool_edges'],2*(row['a']+row['b']+row['T'])))
res={'scope':'fixed twelve-core incidence only; symbolic ordinary vertex roles; not n/e enumeration','support_count':len(set(U for U,_,_ in poolDs)),'root_D_count':len(poolDs),'allcore':list(allcore.values()),'mixed':list(mixed.values())}
(OUT/'fixed_core_classification.json').write_text(json.dumps(res,indent=2)+'\n')
summary={'support_count':res['support_count'],'root_D_count':len(poolDs),'allcore_row_classes':len(allcore),'allcore_active_classes':sum(r['active_pool_edges']>0 for r in allcore.values()),'mixed_row_classes':len(mixed),'mixed_active_classes':sum(r['active_pool_edges']>0 for r in mixed.values()),'mixed_m':dict(Counter(r['m'] for r in mixed.values())),'mixed_double_root_classes':sum(len(r['pools'])==2 for r in mixed.values()),'allcore_rows':list(allcore.values()),'mixed_active_hist':dict(Counter(str((r['m'],r['a'],r['b'],r['T'],r['active_pool_edges'])) for r in mixed.values()))}
(OUT/'fixed_core_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
