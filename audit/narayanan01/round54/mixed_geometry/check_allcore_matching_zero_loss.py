#!/usr/bin/env python3
"""Drafter replay of a fixed twelve-core proof; no n/e parameter sweep.

Checks the complete finite incidence table, all legal triangle outputs and
all short inverse slots. The unbounded conclusion is the symbolic margin
(19e-88)/(45(7e-4)); no numerical values of e are sampled here.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
CORE=tuple(range(12)); X=11; Z=100
E=set(tuple(sorted(p)) for p in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)])
def adj(a,b):return a!=b and ((a==Z and b in CORE) or (b==Z and a in CORE) or tuple(sorted((a,b))) in E)
def match(ps):return tuple(sorted(tuple(sorted(p)) for p in ps))
def support(root,D):
 U={root}|set(sum(D,()))
 degrees={v:sum(adj(v,w) for w in U) for v in sorted(U)}
 if any(d!=2 for d in degrees.values()):return None,degrees
 V=U-{root};ends=[v for v in V if sum(adj(v,w) for w in V)==1]
 if len(ends)!=2:return None,degrees
 path=[min(ends)]
 while len(path)<len(V):
  ns=[v for v in V-set(path) if adj(path[-1],v)]
  if len(ns)!=1:return None,degrees
  path+=ns
 if match(zip(path[::2],path[1::2]))!=D:return None,degrees
 return tuple(sorted(U)),degrees

def triangle_metrics(Q,M):
 r=sum(not adj(v,w) for v in Q for p in M for w in p)
 J=D=0;roots=[]
 for i,root in enumerate(Q):
  left,right=Q[i-1],Q[(i+1)%3]
  counts=[]
  for a,b in M:
   count=0
   for p,q in ((a,b),(b,a)):
    u,v=adj(left,p),adj(right,q)
    J+=not u and not v
    count+=2*(u and v)
   D+=count;counts.append(count)
  roots.append({'root':root,'output_counts_in_matching_order':counts})
 assert D==4*(3*len(M)-r)+2*J
 return {'Q':Q,'M':M,'r':r,'J':J,'degree':D,'K_times_A':str(max(F(0),len(M)-F(r,3))),'W_times_A':str(F(D,12)),'root_outputs':roots}

adjacency={v:[w for w in CORE if adj(v,w)] for v in CORE}
assert max(len(adjacency[x])+len(adjacency[y])-2 for x,y in E)==7
expected={
 (0,6):(((1,2),(5,8),(10,11)),),
 (0,8):(),(0,10):(),(4,5):(),
 (5,6):(((0,8),(4,7),(10,11)),),
 (5,7):(((0,11),(4,9),(6,8)),((4,9),(6,8),(10,11))),
 (5,8):(((0,6),(4,7),(10,11)),((0,11),(4,7),(6,10)))
}
gate_candidates=[];support_tests=[];survivors=[]
for xy in sorted(E):
 if len(adjacency[xy[0]])+len(adjacency[xy[1]])-2<7:continue
 cand=[]
 for M in combinations(sorted(p for p in E if not set(p)&set(xy)),3):
  V=sum(M,())
  if len(set(V))!=6:continue
  if sum(adj(v,w) for v in xy for w in V)!=7:continue
  cand.append(M)
  for root in xy:
   other=next(v for v in xy if v!=root)
   for p in M:
    D=tuple(q for q in M if q!=p)
    U,degrees=support(root,D)
    output_count=2*sum(adj(other,w) for w in p)
    test={'xy':xy,'M':M,'root':root,'borrow':p,'degrees':degrees,'support':U,'output_count':output_count}
    support_tests.append(test)
    if U is not None and output_count:
     survivors.append(test)
 assert tuple(cand)==expected[xy]
 gate_candidates.append({'xy':xy,'required_endpoints':sorted(w for w in CORE if w not in xy and any(adj(v,w) for v in xy)),'candidate_matchings':cand})
assert len(gate_candidates)==7 and len(support_tests)==36 and len(survivors)==1
p=survivors[0]
assert (p['xy'],p['M'],p['root'],p['borrow'],p['support'],p['output_count'])==((5,7),((4,9),(6,8),(10,11)),5,(6,8),(4,5,9,10,11),2)
main=triangle_metrics((5,7,Z),((4,9),(6,8),(10,11)))
assert (main['r'],main['J'],main['degree'],main['K_times_A'],main['W_times_A'])==(5,1,18,'4/3','3/2')
assert [q['output_counts_in_matching_order'] for q in main['root_outputs']]==[[4,2,0],[2,4,2],[2,2,0]]
short=[]
R=(7,Z,6,8);D=((4,9),(10,11));root=5
for j in range(4):
 block=tuple(sorted((R[j],R[(j+1)%4])))
 path=R[j+2:]+R[:j] if j<3 else R[1:-1]
 assert len(path)==2 and adj(root,path[0]) and adj(root,path[-1])
 Q=(root,)+path;M=match(D+(block,))
 row=triangle_metrics(Q,M);row['borrow']=block
 row['qualified_for_all_even_e_ge_6']=F(row['K_times_A'])>=F(4,3)
 short.append(row)
assert sum(r['qualified_for_all_even_e_ge_6'] for r in short)==1
byblock={r['borrow']:r for r in short}
expected_short={(6,8):(5,1,18,'4/3','3/2'),(7,8):(6,2,16,'1','4/3'),(7,Z):(10,7,10,'0','5/6'),(6,Z):(9,5,10,'0','5/6')}
for b,t in expected_short.items():
 r=byblock[b]
 assert (r['r'],r['J'],r['degree'],r['K_times_A'],r['W_times_A'])==t
# Symbolic rational arithmetic: 1-(1/9+2/5)=22/45,
# so subtraction of 3e/(7e-4) has numerator (22*7-45*3)e-22*4.
assert (22*7-45*3,-22*4)==(19,-88)
# For e>=6, 19e-88=19(e-6)+26>0. No length enumeration.
assert 19*6-88==26
res={'status':'PASS_DRAFTER_FIXED_CORE_REPLAY_NOT_INDEPENDENT_REVIEW','scope':'fixed12core only; symbolic ordinary vertex; no graph-order or even-length enumeration','adjacency':adjacency,'gate_candidates':gate_candidates,'all36_support_tests':support_tests,'unique_survivor':p,'complete_original_source':main,'complete8short_direction_slots_as4_reverse_pairs':short,'aggregate_pool_h':'2/5','exact_short_baseline':'1/9','long_raw_bound':'3e/(7e-4)','complete_column_margin':'(19e-88)/(45(7e-4))','rho_for_every_even_e_ge_6':'0','inputs_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),OUT/'DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md',ROOT/'research/NARAYANAN_01_ROUND21.md',ROOT/'research/NARAYANAN_01_ROUND25.md',ROOT/'research/NARAYANAN_01_ROUND36.md',ROOT/'research/NARAYANAN_01_ROUND50.md',ROOT/'research/NARAYANAN_01_ROUND51.md']}}
(OUT/'allcore_matching_zero_loss_control.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k not in ['adjacency','gate_candidates','all36_support_tests','complete8short_direction_slots_as4_reverse_pairs']},indent=2))
