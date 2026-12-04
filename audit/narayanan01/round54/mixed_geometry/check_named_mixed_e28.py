#!/usr/bin/env python3
"""One named e=28 graph; complete R54 mixed receiving column.

Drafter control, not independent review and not a graph-order sweep.
Every original R21 inverse uses its own original K and complete W.
Every arriving changed direction uses its actual combined pool loss.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
E = 28
CORE = tuple(range(12))
O = tuple(range(100, 100 + E - 3))
SAT = tuple(tuple(range(1000 + 5*j, 1005 + 5*j)) for j in range(4))
VERTICES = set(CORE + O + sum(SAT, ()))


def pair(a, b):
    return tuple(sorted((a, b)))


EDGES = set(map(lambda z: pair(*z), (
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),
    (4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),
    (11,0),(11,5),(11,10)
)))
for C in SAT:
    EDGES.update(pair(a, b) for a, b in zip(C, C[1:] + C[:1]))
    EDGES.add(pair(0, C[0]))


def adj(a, b):
    if a == b:
        return False
    if (a in O and b in CORE + O) or (b in O and a in CORE + O):
        return True
    return pair(a, b) in EDGES


def cycle(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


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
    vv = [v for C in odds + evens for v in C] + [v for p in M for v in p]
    if root is not None:
        vv.append(root)
    assert len(vv) == len(set(vv)) and set(vv) == VERTICES
    assert all(len(C) >= 3 and len(C) % 2 for C in odds)
    assert all(len(C) >= 4 and not len(C) % 2 for C in evens)
    assert all(adj(a, b) for C in odds + evens for a, b in zip(C, C[1:] + C[:1]))
    assert all(adj(*p) for p in M)


def phi(cs):
    return sum((F(len(C), 2*(len(C)-1)) for C in cs), F(0))


@lru_cache(None)
def metrics(s):
    odds, evens, M = s
    check_cover(*s)
    K = W = F(0)
    channels = []
    for C in odds:
        L = len(C)
        r = sum(not adj(a, b) for a in C for p in M for b in p)
        A = phi(evens) + F(L+1, 2*L)
        beta = 1/(4*L*A)
        legal = J = 0
        for i, v in enumerate(C):
            left, right = C[i-1], C[(i+1) % L]
            for a, b in M:
                for x, y in ((a, b), (b, a)):
                    yes1, yes2 = adj(left, x), adj(right, y)
                    legal += bool(yes1 and yes2)
                    J += bool(not yes1 and not yes2)
        D = 2*legal
        assert D == 4*(len(M)*L-r) + 2*J
        k = max(F(0), len(M)-F(r, L))/A
        w = D*beta
        assert w >= k
        K += k
        W += w
        channels.append(dict(cycle=C, length=L, r=r, J=J, degree=D,
                             beta=str(beta), K=str(k), W=str(w)))
    return K, W, tuple(channels)


def outputs(s, C, root, p):
    odds, evens, M = s
    i = C.index(root)
    path = C[i+1:] + C[:i]
    found = set()
    for a, b in (p, p[::-1]):
        if adj(path[-1], a) and adj(b, path[0]):
            R = cycle(path + (a, b))
            for rr in (R, rev(R)):
                t = target(root, tuple(c for c in odds if c != C),
                           evens + (rr,), tuple(q for q in M if q != p))
                check_cover(t[1], t[2], t[3], t[0])
                assert t not in found
                found.add(t)
    return found


@lru_cache(None)
def r25_support(t):
    root, odds, evens, M = t
    U = {root} | {v for p in M for v in p}
    if len(U) < 5 or any(sum(adj(v, w) for w in U if w != v) != 2 for v in U):
        return None
    seen = {root}
    while True:
        more = {w for v in seen for w in U if adj(v, w)}
        if more <= seen:
            break
        seen |= more
    if seen != U:
        return None
    rest = U - {root}
    ends = [v for v in rest if sum(adj(v, w) for w in rest if w != v) == 1]
    if len(ends) != 2:
        return None
    path = [min(ends)]
    while len(path) < len(rest):
        nxt = [w for w in rest-set(path) if adj(path[-1], w)]
        if len(nxt) != 1:
            return None
        path.append(nxt[0])
    if matching(zip(path[::2], path[1::2])) != M:
        return None
    U = tuple(sorted(U))
    if U != min([U] + [tuple(sorted(C)) for C in odds]):
        return None
    return U


def pool_h(t):
    """Exact original R50 allocations; added induced supports uniform."""
    root, odds, evens, M = t
    if sorted(map(len, evens)) != [4,E]:
        return F(0)
    R4 = next(R for R in evens if len(R) == 4)
    k = sum(v in CORE for v in R4)
    if k > 3 or (k == 0 and E < 30):
        return F(0)
    U = r25_support(t)
    if U is None:
        return F(0)
    assert all(v in CORE for v in U)
    special = {
        (0,7,8,9,10): {9:F(1),10:F(1)},
        (4,5,6,9,10): {9:F(1),10:F(1)},
        (6,7,8,9,10): {6:F(1),8:F(1)},
        (5,6,7,9,10): {7:F(3,4),9:F(3,4),10:F(1,2)},
    }
    if U in special:
        return special[U].get(root,F(0))
    old7 = {(0,1,2,3,4,5,6),(0,1,2,3,4,5,8),
            (0,1,2,3,4,7,8),(0,1,2,3,4,9,10)}
    if U in old7:
        return F(2,3) if root in (1,2,3) else F(0)
    return F(2,len(U))


def inverse_rows(t):
    root, odds, evens, M = t
    A = phi(evens)
    seen = set()
    for R in evens:
        beta = 1/(4*(len(R)-1)*A)
        for j in range(len(R)):
            block = pair(R[j], R[(j+1) % len(R)])
            path = R[j+2:] + R[:j] if j < len(R)-1 else R[1:-1]
            assert len(path) == len(R)-2
            if not (adj(root, path[0]) and adj(root, path[-1])):
                yield R, block, beta, None
                continue
            C = cycle((root,) + path)
            for oldC in (C, rev(C)):
                s = source(odds + (oldC,), tuple(c for c in evens if c != R), M + (block,))
                assert s not in seen
                seen.add(s)
                yield R, block, beta, s


@lru_cache(None)
def old_H(t):
    H = F(0)
    for R, block, beta, s in inverse_rows(t):
        if s is not None:
            K, W, _ = metrics(s)
            if K >= 1:
                H += beta/W
    assert H <= 1
    return H


@lru_cache(None)
def actual_loss(s):
    K, W, channels = metrics(s)
    if K < 1:
        return F(0), ()
    pools = {}
    for C in s[0]:
        if len(C) not in (3, E-1):
            continue
        beta = 1/(4*len(C)*(phi(s[1]) + F(len(C)+1, 2*len(C))))
        for v in C:
            if v not in CORE:
                continue
            for p in s[2]:
                for t in outputs(s, C, v, p):
                    h = pool_h(t)
                    if h:
                        H = old_H(t)
                        assert H > 0
                        rho = max(F(0), H+h-1)/H
                        entry = (t, h, H, rho, beta/W)
                        if t in pools:
                            assert pools[t] == entry
                        pools[t] = entry
    loss = sum((r*f for t, h, H, r, f in pools.values()), F(0))
    return loss, tuple(sorted(pools.values()))


@lru_cache(None)
def repair(s):
    loss,pools=actual_loss(s)
    if not loss:
        return loss,frozenset(),'unchanged',pools
    C=next(C for C in s[0] if len(C) in (3,E-1))
    coreQ=[v for v in C if v in CORE]
    exits=set()
    if len(C)==E-1:
        good=[v for i,v in enumerate(C)
              if v in O and C[i-1] in O and C[(i+1)%len(C)] in O]
        retained4=next(R for R in s[1] if len(R)==4)
        k=sum(v in CORE for v in retained4)
        assert k in (0,1,2,3)
        assert len(good)>=E-25+3*k
        for v in good:
            for p in s[2]:
                exits |= outputs(s,C,v,p)
        assert len(exits)==4*len(s[2])*len(good)
        kind=f'long_core_count_{k}'
    elif len(coreQ)==1:
        v=coreQ[0]
        ordinary_pairs=[p for p in s[2] if any(w in O for w in p)]
        if ordinary_pairs:
            assert len(ordinary_pairs)==1
            p=ordinary_pairs[0]
            D=tuple(q for q in s[2] if q!=p)
            candidates=[q for q in D if sum(adj(v,w) for w in q)==1]
            assert len(candidates)==2
            q=min(candidates)
            kind='R53_A' if sum(w in O for w in p)==1 else 'R52_ordinary'
        else:
            m=len(s[2]);d=sum(adj(v,w) for p in s[2] for w in p)
            assert d in (2,3,4)
            if d in (2,4):
                candidates=[q for q in s[2] if sum(adj(v,w) for w in q)==1]
            elif m>=4:
                candidates=[q for q in s[2] if sum(adj(v,w) for w in q)==0]
            else:
                assert m==3
                candidates=[q for q in s[2]
                            if sum(adj(v,w) for w in q)==1
                            and r25_support(next(iter(outputs(s,C,v,q)))) is None]
            assert candidates
            q=min(candidates);kind='R54_202_core_root'
        exits=outputs(s,C,v,q)
        assert len(exits)==4
    elif len(coreQ)==2:
        v=next(v for v in C if v in O)
        ordinary_pairs=[p for p in s[2] if any(w in O for w in p)]
        # The only qualified all-core matching pool signature has rho=0;
        # it cannot reach this positive-loss branch.
        assert len(ordinary_pairs)==1, ('unexpected positive 312 loss',s,pools)
        p=ordinary_pairs[0]
        assert all(all(w in CORE for w in q) for q in s[2] if q!=p)
        exits=outputs(s,C,v,p)
        if all(w in O for w in p):
            assert len(exits)==4;kind='R53_B'
        else:
            assert len(exits) in (2,4);kind='R54_211_mixed'
    else:
        raise AssertionError(('unclassified qualified short positive loss',s))
    assert exits and all(r25_support(t) is None for t in exits)
    return loss,frozenset(exits),kind,pools


def pool_json(pools):
    return [dict(target=t, h=str(h), H=str(H), rho=str(r), old_edge=str(f),
                 removed=str(r*f)) for t, h, H, r, f in pools]


def full_ledger(t):
    check_cover(t[1], t[2], t[3], t[0])
    assert pool_h(t) == 0
    H = S0 = SK = SW = Delta = Cshort = Llong = F(0)
    rows = []
    arrivals = []
    for R, block, beta, s in inverse_rows(t):
        if s is None:
            S0 += 2*beta
            rows.append(dict(circle=R, block=block, structurally_valid=False,
                             missing_directions=2, beta=str(beta)))
            continue
        K, W, channels = metrics(s)
        admitted = K >= 1
        f = beta/W if admitted else F(0)
        H += f
        if admitted:
            SW += beta-f
        else:
            SK += beta
        if len(R) == 4:
            Cshort += f
        else:
            Llong += f
        loss, exits, kind, pools = repair(s) if admitted else (F(0), frozenset(), 'rejected', ())
        delta = loss/len(exits) if t in exits else F(0)
        Delta += delta
        if delta:
            arrivals.append(dict(source=s, type=kind, old_edge=str(f),
                                 combined_loss=str(loss), exit_count=len(exits),
                                 increment=str(delta), all_actual_pools=pool_json(pools)))
        rows.append(dict(circle=R, block=block, structurally_valid=True,
                         source=s, original_K=str(K), complete_W=str(W),
                         original_qualified=admitted, beta=str(beta), normalized_flow=str(f),
                         all_channels=channels, row_combined_loss=str(loss),
                         repair_type=kind, actual_increment=str(delta)))
    assert H == old_H(t)
    assert H+S0+SK+SW == 1
    assert H+Delta <= 1
    return dict(target=t, A=str(phi(t[2])), H=str(H), S0=str(S0), SK=str(SK), SW=str(SW),
                short_baseline=str(Cshort), long_baseline=str(Llong),
                total_actual_increment=str(Delta), repaired_total=str(H+Delta),
                remaining_margin=str(1-H-Delta),
                formal_direction_count=sum(2*len(R) for R in t[2]),
                legal_direction_count=sum(r['structurally_valid'] for r in rows),
                qualified_direction_count=sum(r.get('original_qualified', False) for r in rows),
                arriving_changed_direction_count=len(arrivals), all_arrivals=arrivals,
                all_inverse_slots=rows)


# One named complete graph; no graph-order or length sweep.
R4=cycle((5,O[0],4,O[1]))
S=cycle((0,1,2,3)+O[2:]+(11,))
assert len(S)==E
D=matching(((6,10),(7,9)))
Q=cycle((5,8,O[0]))
s=source((Q,)+SAT,(S,),D+((4,O[1]),))
K,W,channels=metrics(s)
assert K==W==F(9,8)
main=next(c for c in channels if c['cycle']==Q)
assert (main['r'],main['J'],main['degree'])==(5,0,16)
loss,exits,kind,pools=repair(s)
assert kind=='R54_211_mixed' and loss==F(1,4) and len(exits)==2 and len(pools)==4
geometric=[]
for root in (5,8):
    for t in outputs(s,Q,root,pair(4,O[1])):
        U=r25_support(t)
        if U is not None:
            geometric.append({'target':t,'U':U,'h':str(pool_h(t))})
assert len(geometric)==6
assert sum(F(p['h'])==0 for p in geometric)==2
assert sum(F(p['h'])==1 for p in geometric)==4
t=min(exits)
ledger=full_ledger(t)
assert F(ledger['short_baseline'])==F(29,72)
assert F(ledger['S0'])==F(ledger['SK'])==0
short_arrivals=[a for a in ledger['all_arrivals'] if a['type']=='R54_211_mixed']
long_arrivals=[a for a in ledger['all_arrivals'] if a['type'].startswith('long_')]
assert len(short_arrivals)==2
assert sum(F(a['increment']) for a in short_arrivals)==F(1,4)
assert len(long_arrivals)==0
assert len(ledger['all_arrivals'])==2
assert F(ledger['repaired_total'])<=F(121,122)
summary={'status':'PASS_NAMED_DRAFTER_CONTROL_NOT_INDEPENDENT_REVIEW',
 'graph_order':len(VERTICES),'ordinary_count':len(O),'profile':[4,E],
 'original_R25_support':(6,8,7,9,10),'original_R25_C4':R4,'actual_long_circle':S,
 'old_source':s,'original_K':str(K),'complete_W':str(W),
 'complete_channels':channels,'all_geometric_pool_outputs':geometric,
 'positive_h_pool_count':len(pools),'actual_combined_loss':str(loss),
 'policy_exit_count':len(exits),'actual_per_exit_increment':str(loss/len(exits)),
 'receiving_column':{k:v for k,v in ledger.items() if k not in ('all_inverse_slots','all_arrivals')},
 'actual_mixed_arrivals':len(short_arrivals),'actual_long_arrivals':len(long_arrivals),
 'inputs_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
  for p in [Path(__file__),OUT/'DRAFT_MIXED_SHORT_COLUMN_V2.md',
            ROOT/'audit/narayanan01/round53/core_geometry/check_named_e28.py']}}
(OUT/'named_mixed_e28_full_ledger.json').write_text(json.dumps(ledger,indent=2)+'\n')
(OUT/'named_mixed_e28_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
