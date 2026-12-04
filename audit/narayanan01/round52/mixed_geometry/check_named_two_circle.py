#!/usr/bin/env python3
"""One named e=38 two-circle graph, two actual receivers, exact full ledgers.

Drafter control, not independent review. This checks no graph-order sweep.
Literal R21 channels, original K, complete W, directed physical identities,
and each actual column's S0/SK/SW are retained. No prior control is imported.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
E = 38
QORD = E - 3
CORE = tuple(range(12))
O = tuple(range(100, 100 + QORD))
SAT = tuple(tuple(range(1000 + 5*j, 1005 + 5*j)) for j in range(4))
VERTICES = set(CORE + O + sum(SAT, ()))


def pair(a, b):
    return tuple(sorted((a, b)))


EDGES = set(map(lambda z: pair(*z), (
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),
    (4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)
)))
for C in SAT:
    EDGES.update(pair(a,b) for a,b in zip(C, C[1:]+C[:1]))
    EDGES.add(pair(0,C[0]))


def adj(a, b):
    if a == b:
        return False
    if a in O and b in CORE + O or b in O and a in CORE + O:
        return True
    return pair(a,b) in EDGES


def cycle(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:]+c[:j]


def rev(c):
    return cycle(tuple(reversed(c)))


def family(cs):
    return tuple(sorted(cycle(c) for c in cs))


def matching(es):
    return tuple(sorted(pair(*p) for p in es))


def source(odds, evens, M):
    return family(odds), family(evens), matching(M)


def target(root, odds, evens, M):
    return root, family(odds), family(evens), matching(M)


def check_cover(odds, evens, M, root=None):
    vv = [v for C in odds+evens for v in C] + [v for p in M for v in p]
    if root is not None:
        vv.append(root)
    assert len(vv) == len(set(vv)) and set(vv) == VERTICES
    for C in odds:
        assert len(C)>=3 and len(C)%2==1
    for C in evens:
        assert len(C)>=4 and len(C)%2==0
    assert all(adj(a,b) for C in odds+evens for a,b in zip(C,C[1:]+C[:1]))
    assert all(adj(*p) for p in M)


def phi(cs):
    return sum((F(len(c),2*(len(c)-1)) for c in cs), F(0))


@lru_cache(None)
def metrics(s):
    odds, evens, M = s
    check_cover(*s)
    K = W = F(0)
    channels = []
    for C in odds:
        ell = len(C)
        r = sum(not adj(a,b) for a in C for p in M for b in p)
        A = phi(evens) + F(ell+1,2*ell)
        beta = 1/(4*ell*A)
        legal = double_absent = 0
        for i, v in enumerate(C):
            left, right = C[i-1], C[(i+1)%ell]
            for a,b in M:
                for x,y in ((a,b),(b,a)):
                    yes1,yes2 = adj(left,x),adj(right,y)
                    legal += bool(yes1 and yes2)
                    double_absent += bool(not yes1 and not yes2)
        D = 2*legal
        assert D == 4*(len(M)*ell-r)+2*double_absent
        k = max(F(0), len(M)-F(r,ell))/A
        w = D*beta
        assert w>=k
        K += k
        W += w
        channels.append(dict(cycle=C,length=ell,r=r,double_absent=double_absent,
                             degree=D,beta=str(beta),K=str(k),W=str(w)))
    return K,W,tuple(channels)


def outputs(s, C, root, p):
    odds,evens,M = s
    i = C.index(root)
    path = C[i+1:]+C[:i]
    found = set()
    for a,b in (p,p[::-1]):
        if adj(path[-1],a) and adj(b,path[0]):
            R = cycle(path+(a,b))
            for rr in (R,rev(R)):
                t=target(root,tuple(c for c in odds if c!=C),evens+(rr,),
                         tuple(q for q in M if q!=p))
                check_cover(t[1],t[2],t[3],t[0])
                assert t not in found
                found.add(t)
    return found


def r25_support(t):
    root,odds,evens,M = t
    U = {root}|{v for p in M for v in p}
    if len(U)<5 or any(sum(adj(v,w) for w in U if w!=v)!=2 for v in U):
        return None
    # A connected 2-regular induced graph is one actual cycle.
    seen={root}
    while True:
        more={w for v in seen for w in U if adj(v,w)}
        if more<=seen:
            break
        seen|=more
    if seen!=U:
        return None
    rest=U-{root}
    ends=[v for v in rest if sum(adj(v,w) for w in rest if w!=v)==1]
    if len(ends)!=2:
        return None
    path=[min(ends)]
    while len(path)<len(rest):
        nxt=[w for w in rest-set(path) if adj(path[-1],w)]
        if len(nxt)!=1:
            return None
        path.append(nxt[0])
    if matching(zip(path[::2],path[1::2]))!=M:
        return None
    U=tuple(sorted(U))
    if U!=min([U]+[tuple(sorted(C)) for C in odds]):
        return None
    return U


def inv_ledger(t, short_selected=None, long_policy=False):
    root,odds,evens,M=t
    check_cover(odds,evens,M,root)
    A=phi(evens)
    H=S0=SK=SW=F(0)
    seen=set()
    slots=[]
    exact_increment=F(0)
    long_cap=F(0)
    for R in evens:
        beta=1/(4*(len(R)-1)*A)
        for j in range(len(R)):
            block=pair(R[j],R[(j+1)%len(R)])
            path=R[j+2:]+R[:j] if j<len(R)-1 else R[1:-1]
            assert len(path)==len(R)-2
            if not (adj(root,path[0]) and adj(root,path[-1])):
                S0+=2*beta
                slots.append(dict(circle=R,block=block,usable=False,
                                  missing_directions=2,beta=str(beta)))
                continue
            C=cycle((root,)+path)
            for oldC in (C,rev(C)):
                s=source(odds+(oldC,),tuple(c for c in evens if c!=R),M+(block,))
                assert s not in seen
                seen.add(s)
                K,W,channels=metrics(s)
                qualified=K>=1
                flow=beta/W if qualified else F(0)
                H+=flow
                if qualified:
                    SW+=beta-flow
                else:
                    SK+=beta
                delta=F(0)
                if qualified and short_selected is not None and s in short_selected:
                    # Each of this actual row's four T10 pools has h=1,
                    # H>0, and hence rho=1; four canonical exits restore it.
                    delta=flow
                    exact_increment+=delta
                cap=F(0)
                if qualified and long_policy and len(R)==E:
                    # Conservatively give every qualified long inverse
                    # the universal upper cap, including unchanged rows.
                    cap=F(8,E-25)*flow
                    long_cap+=cap
                slots.append(dict(circle=R,block=block,usable=True,source=s,
                                  beta=str(beta),K=str(K),W=str(W),qualified=qualified,
                                  normalized_flow=str(flow),channels=channels,
                                  exact_increment=str(delta),long_cap=str(cap)))
    assert H+S0+SK+SW==1
    if short_selected is not None:
        assert len(short_selected & seen)==2
        assert H+exact_increment<=1
    if long_policy:
        assert H+long_cap<=1
    return dict(target=t,Phi=str(A),H=str(H),S0=str(S0),SK=str(SK),SW=str(SW),
                exact_increment=str(exact_increment),long_increment_cap=str(long_cap),
                short_repaired_total=str(H+exact_increment),
                long_cap_repaired_total=str(H+long_cap),
                formal_direction_count=sum(2*len(R) for R in evens),
                legal_direction_count=len(seen),
                qualified_direction_count=sum(s.get('qualified',False) for s in slots),
                slots=slots)


R4=cycle(O[:4])
S=cycle((1,O[4],2,O[5],3,O[6],4,O[7],5,O[8],6,O[9],11)+O[10:])
assert len(S)==E
shortQ=cycle((10,O[2],O[3]))
shortM=matching(((0,8),(7,9),O[:2]))
s=source((shortQ,)+SAT,(S,),shortM)
srev=source((rev(shortQ),)+SAT,(S,),shortM)
K,W,channels=metrics(s)
assert K==W==F(259,131)
main=next(c for c in channels if c['cycle']==shortQ)
assert main['degree']==28 and main['r']==2 and main['double_absent']==0
assert all(c['degree']==0 and F(c['K'])==0 for c in channels if c!=main)

all_out=set()
for C in s[0]:
    for v in C:
        for p in s[2]:
            all_out|=outputs(s,C,v,p)
pool_out={t for t in all_out if r25_support(t) is not None}
expected_pools=outputs(s,shortQ,10,pair(*O[:2]))
assert len(all_out)==28 and pool_out==expected_pools and len(pool_out)==4
assert all(r25_support(t)==(0,7,8,9,10) for t in pool_out)
short_exits=outputs(s,shortQ,10,pair(0,8))
assert len(short_exits)==4 and all(r25_support(t) is None for t in short_exits)
assert short_exits==outputs(srev,rev(shortQ),10,pair(0,8))
short_target=min(short_exits)
short_ledger=inv_ledger(short_target,{s,srev})
assert F(short_ledger['exact_increment'])==F(1,14)
assert F(short_ledger['H'])+F(1,14)<=1-F(2,12*phi((R4,S)))

# A named legal long-row inverse of an actual T10 pool. Its old matching
# includes the ordinary pair o12,o13; its retained C4 is precisely R4.
j=S.index(O[12])
assert S[(j+1)%E]==O[13]
path=S[j+2:]+S[:j]
longQ=cycle((10,)+path)
longM=matching(((0,8),(7,9),(O[12],O[13])))
longsource=source((longQ,)+SAT,(R4,),longM)
lK,lW,lchannels=metrics(longsource)
assert lK>=1 and lW>=lK
good={v for i,v in enumerate(longQ)
      if v in O and longQ[i-1] in O and longQ[(i+1)%len(longQ)] in O}
assert len(good)>=E-25 and O[16] in good
long_exits=outputs(longsource,longQ,O[16],pair(0,8))
assert len(long_exits)==4 and all(r25_support(t) is None for t in long_exits)
long_target=min(long_exits)
long_ledger=inv_ledger(long_target,long_policy=True)

summary=dict(
    status='PASS_NAMED_DRAFTER_CONTROL_NOT_INDEPENDENT_REVIEW',
    graph_order=len(VERTICES),ordinary_count=QORD,profile=[4,E],
    short_source=dict(source=s,K=str(K),W=str(W),degree=28,edge='1/28',
                      exact_row_loss='1/7',pool_count=4,exit_count=4),
    long_source=dict(source=longsource,K=str(lK),W=str(lW),good_root_count=len(good),
                     channels=lchannels),
    short_receiver={k:v for k,v in short_ledger.items() if k!='slots'},
    long_receiver={k:v for k,v in long_ledger.items() if k!='slots'},
    inputs_sha256={__file__:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
)
(OUT/'named_two_circle_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
(OUT/'named_two_circle_full_ledgers.json').write_text(json.dumps(
    {'short_receiver':short_ledger,'long_receiver':long_ledger},indent=2)+'\n')
print(json.dumps(summary,indent=2))
