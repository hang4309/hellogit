#!/usr/bin/env python3
"""One fixed K5 incidence model; capacity-pattern diagnostic, not graph-order search."""
from fractions import Fraction as F
from itertools import permutations, combinations
import json

S = tuple(range(5))
def cycle(c):
    c = tuple(c)
    return min(c[i:] + c[:i] for i in range(len(c)))
def edge(a,b): return tuple(sorted((a,b)))
def cycles(points):
    points=tuple(sorted(points))
    return [cycle((points[0],)+p) for p in permutations(points[1:])]
def edge_set(c): return {edge(c[i],c[(i+1)%len(c)]) for i in range(len(c))}

P={('P',q):set() for q in cycles(S)}
B={('B',q,tuple(x for x in S if x not in tri)):set()
   for tri in combinations(S,3) for q in cycles(tri)}
for src,targets in P.items():
    q=src[1]
    for j,v in enumerate(q):
        rest=q[j+1:]+q[:j]
        targets.add(('D',v,tuple(sorted((edge(*rest[:2]),edge(*rest[2:]))))))
        targets.add(('V',v,cycle(rest)))
for src,targets in B.items():
    q,ab=src[1:]
    for v in q:
        xy=tuple(x for x in q if x!=v)
        targets.add(('D',v,tuple(sorted((edge(*xy),edge(*ab))))))
        for c in cycles(tuple(x for x in S if x!=v)):
            if edge(*xy) in edge_set(c) and edge(*ab) in edge_set(c):
                targets.add(('V',v,c))
T=sorted(set().union(*P.values(),*B.values()))
dP={t:sum(t in ts for ts in P.values()) for t in T}
dB={t:sum(t in ts for ts in B.values()) for t in T}
assert len(P)==24 and len(B)==20 and len(T)==45
assert all(len(ts)==10 for ts in P.values())
assert all(len(ts)==15 for ts in B.values())
assert all(dP[t]==(8 if t[0]=='D' else 4) for t in T)
assert all(dB[t]==(4 if t[0]=='D' else 8) for t in T)

def fixed_lambda(load):
    sigma={t:1-load.get(t,F(0)) for t in T}
    psi={p:sum((sigma[t]/dP[t] for t in ts),F(0)) for p,ts in P.items()}
    assert min(psi.values())>=1
    tau={t:sigma[t]-sum((sigma[t]/dP[t]/psi[p]
         for p,ts in P.items() if t in ts),F(0)) for t in T}
    lam={b:sum((tau[t]/dB[t] for t in ts),F(0)) for b,ts in B.items()}
    return min(psi.values()),min(lam.values()),min(lam,key=lam.get),lam

def matching_avoiding(avoid):
    match={}
    def augment(s,seen):
        for t in sorted((P|B)[s]):
            if t==avoid or t in seen: continue
            seen.add(t)
            if t not in match or augment(match[t],seen):
                match[t]=s
                return True
        return False
    for s in sorted(P|B):
        assert augment(s,set())
    assert len(match)==44 and avoid not in match
    return match

for t in T: matching_avoiding(t)
zero=fixed_lambda({})
results=[]
patterns=[('one_D_unit',{next(t for t in T if t[0]=='D'):F(1)}),
          ('one_V_unit',{next(t for t in T if t[0]=='V'):F(1)})]
chosen_b=min(B)
patterns.append(('one_B_three_D_thirds',
                 {t:F(1,3) for t in B[chosen_b] if t[0]=='D'}))
for name,load in patterns:
    psi,lam,wit,all_lam=fixed_lambda(load)
    results.append({'pattern':name,'total_old_load':str(sum(load.values())),
                    'minimum_P_row':str(psi),'minimum_fixed_B_row':str(lam),
                    'witness_source':repr(wit),
                    'number_B_rows_below_one':sum(x<1 for x in all_lam.values()),
                    'old_loads':[(repr(t),str(x)) for t,x in sorted(load.items())]})
print(json.dumps({'scope':'One fixed K5 incidence graph, three exact artificial capacity patterns; no claim of realizing old Gamma-qualified ancestors.',
  'sources_P':len(P),'sources_B':len(B),'targets':len(T),
  'zero_old_load_minimum_B_row':str(zero[1]),
  'deleted_target_matching_checks':len(T),'patterns':results},indent=2))
