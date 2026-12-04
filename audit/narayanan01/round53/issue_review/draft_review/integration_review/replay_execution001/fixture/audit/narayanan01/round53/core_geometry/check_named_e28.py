#!/usr/bin/env python3
"""One named e=28 graph; three COMPLETE physical column ledgers.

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
    """One concrete unit allocation for EVERY included R25 group.

    Retain the named R50 allocations. Any other C7 containing 1,2,3 uses
    those three roots; every other support uses all roots uniformly.
    Both directions together have total two and each h is at most one.
    One-core C4 is included at e>=28; R52 ordinary C4 requires e>=30.
    """
    root, odds, evens, M = t
    if sorted(map(len, evens)) != [4, E]:
        return F(0)
    R4 = next(R for R in evens if len(R) == 4)
    core_count = sum(v in CORE for v in R4)
    if core_count > 1 or (core_count == 0 and E < 30):
        return F(0)
    U = r25_support(t)
    if U is None:
        return F(0)
    assert all(v in CORE for v in U)
    special = {
        (0,7,8,9,10): {9: F(1), 10: F(1)},
        (4,5,6,9,10): {9: F(1), 10: F(1)},
        (6,7,8,9,10): {6: F(1), 8: F(1)},
        (5,6,7,9,10): {7: F(3,4), 9: F(3,4), 10: F(1,2)},
    }
    if U in special:
        return special[U].get(root, F(0))
    if len(U) == 7 and {1,2,3} <= set(U):
        return F(2,3) if root in (1,2,3) else F(0)
    return F(2, len(U))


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
    loss, pools = actual_loss(s)
    if not loss:
        return loss, frozenset(), 'unchanged', pools
    C = next(C for C in s[0] if len(C) in (3, E-1))
    coreQ = [v for v in C if v in CORE]
    exits = set()
    if len(C) == E-1:
        good = [v for i, v in enumerate(C) if v in O and C[i-1] in O and C[(i+1) % len(C)] in O]
        retained4 = next(R for R in s[1] if len(R) == 4)
        core_count = sum(v in CORE for v in retained4)
        assert core_count in (0, 1)
        bound = E-22 if core_count == 1 else E-25
        assert len(good) >= bound
        for v in good:
            for p in s[2]:
                exits |= outputs(s, C, v, p)
        assert len(exits) == 4*len(s[2])*len(good)
        kind = 'long_one_core' if core_count == 1 else 'long_ordinary'
    elif len(coreQ) == 1:
        v = coreQ[0]
        ordinary_pairs = [p for p in s[2] if any(w in O for w in p)]
        assert len(ordinary_pairs) == 1
        p = ordinary_pairs[0]
        D = tuple(d for d in s[2] if d != p)
        candidates = [d for d in D if sum(adj(v, x) for x in d) == 1]
        assert len(candidates) == 2
        exits = outputs(s, C, v, min(candidates))
        assert len(exits) == 4
        kind = 'A_one_core' if sum(w in O for w in p) == 1 else 'A_ordinary'
    elif len(coreQ) == 2:
        a = next(v for v in C if v in O)
        ordinary_pairs = [p for p in s[2] if all(w in O for w in p)]
        assert len(ordinary_pairs) == 1
        p = ordinary_pairs[0]
        assert all(all(w in CORE for w in d) for d in s[2] if d != p)
        exits = outputs(s, C, a, p)
        assert len(exits) == 4
        kind = 'B_one_core'
    else:
        raise AssertionError(('unclassified changed short row', s))
    assert all(r25_support(t) is None for t in exits)
    return loss, frozenset(exits), kind, pools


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


R4 = cycle((11, O[0], O[1], O[2]))
S = cycle((1,O[3],2,O[4],3,O[5],4,O[6],5,O[7],6,O[8]) + O[9:])
assert len(S) == E
D = matching(((0,8), (7,9)))
A = phi((R4, S))
assert A == F(32,27)

QA = cycle((10, O[1], O[2]))
sA = source((QA,) + SAT, (S,), D + ((11, O[0]),))
KA, WA, chA = metrics(sA)
assert KA == WA == F(63,32)
mainA = next(ch for ch in chA if ch['cycle'] == QA)
assert (mainA['r'], mainA['J'], mainA['degree']) == (2,0,28)
lossA, exitsA, kindA, poolsA = repair(sA)
assert lossA == F(1,7) and len(exitsA) == len(poolsA) == 4 and kindA == 'A_one_core'
tA = min(exitsA)
ledgerA = full_ledger(tA)
assert ledgerA['arriving_changed_direction_count'] == 2
assert F(ledgerA['total_actual_increment']) == F(1,14)
assert F(ledgerA['H']) + F(1,14) <= 1-2/(12*A)

QB = cycle((10, 11, O[2]))
sB = source((QB,) + SAT, (S,), D + ((O[0], O[1]),))
KB, WB, chB = metrics(sB)
assert KB == F(9,8) and WB == F(81,64)
mainB = next(ch for ch in chB if ch['cycle'] == QB)
assert (mainB['r'], mainB['J'], mainB['degree']) == (5,1,18)
lossB, exitsB, kindB, poolsB = repair(sB)
assert lossB == F(2,9) and len(exitsB) == len(poolsB) == 4 and kindB == 'B_one_core'
tB = min(exitsB)
ledgerB = full_ledger(tB)
assert ledgerB['arriving_changed_direction_count'] == 2
assert F(ledgerB['short_baseline']) == F(9,28)
assert F(ledgerB['total_actual_increment']) == F(1,9)
assert F(ledgerB['repaired_total']) <= 1-F(19,1008)

j = S.index(O[10])
assert S[(j+1) % E] == O[11]
path = S[j+2:] + S[:j]
QL = cycle((10,) + path)
sL = source((QL,) + SAT, (R4,), D + ((O[10], O[11]),))
KL, WL, chL = metrics(sL)
assert KL >= 1 and WL >= KL
lossL, exitsL, kindL, poolsL = repair(sL)
assert kindL == 'long_one_core' and lossL > 0
chosen = outputs(sL, QL, O[16], pair(0,8))
assert len(chosen) == 4 and chosen <= exitsL
tL = min(chosen)
ledgerL = full_ledger(tL)
assert F(ledgerL['S0']) == F(ledgerL['SK']) == 0
rc = sum(not adj(11, w) for p in tL[3] for w in p)
assert F(ledgerL['short_baseline']) == F(1,9) + F(1,9-rc)
assert F(ledgerL['long_baseline']) <= F(E,6*(E-11))
assert F(ledgerL['total_actual_increment']) <= F(7,E-22)*F(ledgerL['long_baseline'])
assert F(ledgerL['repaired_total']) <= F(77,85)

ledgers = dict(A_short_receiver=ledgerA, B_short_receiver=ledgerB, long_receiver=ledgerL)
summary = dict(
    status='PASS_NAMED_DRAFTER_CONTROL_NOT_INDEPENDENT_REVIEW',
    graph_order=len(VERTICES), ordinary_count=len(O), profile=[4,E],
    C4=R4, long_circle=S,
    A_source=dict(source=sA, original_K=str(KA), complete_W=str(WA),
                  channels=chA, actual_combined_loss=str(lossA), actual_pool_count=len(poolsA),
                  actual_exit_count=len(exitsA)),
    B_source=dict(source=sB, original_K=str(KB), complete_W=str(WB),
                  channels=chB, actual_combined_loss=str(lossB), actual_pool_count=len(poolsB),
                  actual_exit_count=len(exitsB)),
    long_source=dict(source=sL, original_K=str(KL), complete_W=str(WL),
                     channels=chL, actual_combined_loss=str(lossL), actual_pool_count=len(poolsL),
                     actual_exit_count=len(exitsL)),
    receiver_summaries={name: {k:v for k,v in ledger.items()
                             if k not in ('all_inverse_slots', 'all_arrivals')}
                        for name, ledger in ledgers.items()},
    inputs_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in [Path(__file__), OUT/'DRAFT_ONE_CORE_C4_V1.md']},
)
(OUT/'named_e28_full_ledgers.json').write_text(json.dumps(ledgers, indent=2)+'\n')
(OUT/'named_e28_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))
