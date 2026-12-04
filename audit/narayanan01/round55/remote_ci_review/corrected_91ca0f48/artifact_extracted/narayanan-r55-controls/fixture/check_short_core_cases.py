#!/usr/bin/env python3
"""Fixed-core attacks on R55 short classification; no graph-order sweep."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
from check_double_ordinary import CORE, CE, SUPPORTS, core_edge, deletion, matching, serial

configs=set()
for U,t in SUPPORTS.items():
    for v in U:
        D=deletion(t,v)
        for p in CE:
            if not p & U:
                configs.add((v,matching(D+(tuple(p),))))

def collision(v,M,p):
    D=tuple(q for q in M if q!=p)
    U=frozenset((v,)+tuple(a for q in D for a in q))
    return U in SUPPORTS and deletion(SUPPORTS[U],v)==D

case_counts=Counter();chosen=Counter();max_c=Counter()
for v,M in configs:
    cset={p for p in M if collision(v,M,p)}
    assert cset
    m=len(M);d=sum(core_edge(v,a) for p in M for a in p)
    types={p:sum(core_edge(v,a) for a in p) for p in M}
    nt=Counter(types.values())
    assert d in (2,3,4)
    if d==2:
        assert nt[1]==2 and nt[2]==0 and len(cset)<=2
        q=min(p for p in M if types[p]==1)
    elif d==3:
        assert nt[1]==3 and nt[2]==0
        if m==3:
            assert len(cset)<=2
            q=min(p for p in M if p not in cset)
        else:
            assert len(cset)<=3
            q=min(p for p in M if types[p]==0)
    else:
        assert nt[2]==1 and nt[1]==2 and len(cset)<=1
        q=min(p for p in M if types[p]==1)
    assert q not in cset
    # Two ordinary Q vertices make all four actual chosen outputs legal.
    # The inverse legality of each adjacent block depends only on the
    # singleton's adjacency word on the resulting physical C4.
    word=(int(core_edge(v,q[0])),int(core_edge(v,q[1])),1,1)
    bad=sum(not(word[(i-1)%4] and word[(i+2)%4]) for i in range(4))
    missing=2*bad
    assert missing=={0:6,1:4}[types[q]]
    if m+d>=6:
        f=F(1,4*(m+d));w4=F(9,200) # Phi(28)=50/27
        assert 2*len(cset)*f<=missing*w4
        assert F(m+d,1)/(3*F(50,27))>1
    else:
        assert (m,d)==(3,2)
    key=(m,d,len(cset),types[q],m+d>=6)
    case_counts[key]+=1;chosen[types[q]]+=1;max_c[(m,d)]=max(max_c[(m,d)],len(cset))

# Enumerate local pool-inverse choices on this same core, using two
# universal ordinary placeholders. Complete coverings are unnecessary for
# these incidence upper bounds; retaining extra configurations is stronger.
O={12,13,14}
def edge(a,b):
    return a!=b and (a in O or b in O or core_edge(a,b))

two_checks=all_checks=0
two_max=F();all_max=F()
for U,t in SUPPORTS.items():
    for v in U:
        D=deletion(t,v);m=len(D)+1
        for outside_core_count in (1,2):
            for ext in combinations(CORE-U,outside_core_count):
                Q=(v,)+ext+((12,) if outside_core_count==1 else ())
                if not all(edge(Q[i],Q[(i+1)%3]) for i in range(3)):
                    continue
                available=(CORE|O)-U-set(Q)
                for p in combinations(sorted(available),2):
                    if not edge(*p):continue
                    # Keep only actual C4 attachment possibilities.
                    a,b=Q[1:]
                    if not ((edge(a,p[0]) and edge(b,p[1])) or
                            (edge(a,p[1]) and edge(b,p[0]))):
                        continue
                    M=matching(D+(p,))
                    r=sum(not edge(q,a) for q in Q for pp in M for a in pp)
                    numerator=max(F(),F(m)-F(r,3))
                    if outside_core_count==1:
                        a_deg=sum(edge(v,a) for pp in M for a in pp)
                        b_deg=sum(edge(ext[0],a) for pp in M for a in pp)
                        assert a_deg<=4 and b_deg<=4
                        assert numerator==max(F(),F(a_deg+b_deg-m,3))
                        assert numerator<=F(5,3)<F(11,6)
                        two_checks+=1;two_max=max(two_max,numerator)
                    else:
                        assert numerator<=1<F(11,6)
                        all_checks+=1;all_max=max(all_max,numerator)

result=dict(all_core_matching_configurations=len(configs),
            case_counts={str(k):v for k,v in sorted(case_counts.items())},
            maximal_collision_count={str(k):v for k,v in sorted(max_c.items())},
            two_core_local_legal_configurations=two_checks,
            maximum_two_core_K_numerator=two_max,
            all_core_Q_local_legal_configurations=all_checks,
            maximum_all_core_K_numerator=all_max,
            status='All fixed-core classification, original exclusion and missing-slot checks passed.')
out=Path(__file__).resolve().parent/'short_core_cases_results.json'
out.write_text(json.dumps(serial(result),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(serial(result),ensure_ascii=False,indent=2))
