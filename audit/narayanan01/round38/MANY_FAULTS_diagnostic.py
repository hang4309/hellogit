#!/usr/bin/env python3
"""Focused, exact actual-F check for the four-fault K8 family.

One graph only (t=1, n=67); all 70 local four-mark cyclic words are
checked, not a sweep over graph orders. No prior round's checker is imported.
Actual directed cycles use rotated tuples and retain reversal separately.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path


T = 1
M = 4 * T
B = 5 * T
N = 2 * M - 1
S = 5 * M + 4
W0 = Q(1, 16 * B)
HNEW = Q(2, N)
U = tuple(range(N))
BLOCKS = tuple(tuple(range(N + 8 * i, N + 8 * (i + 1))) for i in range(B))
Z = frozenset(x for block in BLOCKS for x in block[:4])
SATS = tuple(tuple(range(N + 8 * B + 5 * i, N + 8 * B + 5 * (i + 1))) for i in range(4))
NV = N + 8 * B + 20
ADJ = [set() for _ in range(NV)]


def edge(a, b):
    ADJ[a].add(b)
    ADJ[b].add(a)


def join_cycle(c):
    for a, b in zip(c, c[1:] + c[:1]):
        edge(a, b)


join_cycle(U)
for block in BLOCKS:
    for a, b in combinations(block, 2):
        edge(a, b)
    for u in U:
        for x in block:
            if u != 0 or x not in Z:
                edge(u, x)
for sat in SATS:
    join_cycle(sat)
    edge(0, sat[0])


def cyc(c):
    c = tuple(c)
    k = c.index(min(c))
    return c[k:] + c[:k]


def cycles(cs):
    return tuple(sorted(cyc(c) for c in cs))


def pairs(ps):
    return tuple(sorted(tuple(sorted(p)) for p in ps))


ODD = cycles(SATS)


def dv(v):
    p = U[v + 1:] + U[:v]
    return pairs(p[i:i + 2] for i in range(0, len(p), 2))


def phi(es):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in es), Q(0))


def row(odd, even, matching):
    return cycles(odd), cycles(even), pairs(matching)


def target(v, odd, even, matching):
    return v, cycles(odd), cycles(even), pairs(matching)


def original_k(s):
    odd, even, matching = s
    endpoints = tuple(x for p in matching for x in p)
    total = Q(0)
    for c in odd:
        r = sum(y not in ADJ[x] for x in c for y in endpoints)
        a = phi(even) + Q(len(c) + 1, 2 * len(c))
        total += max(Q(len(matching)) - Q(r, len(c)), Q(0)) / a
    return total


@lru_cache(maxsize=None)
def i_outputs(s):
    odd, even, matching = s
    out = {}
    for c in odd:
        kept = tuple(q for q in odd if q != c)
        a = phi(even) + Q(len(c) + 1, 2 * len(c))
        w = Q(1, 4 * len(c)) / a
        for j, v in enumerate(c):
            path = c[j + 1:] + c[:j]
            for p in matching:
                for ends in (p, p[::-1]):
                    if ends[0] not in ADJ[path[-1]] or path[0] not in ADJ[ends[1]]:
                        continue
                    new = path + ends
                    for direction in (new, new[::-1]):
                        t = target(v, kept, even + (direction,), tuple(q for q in matching if q != p))
                        if t in out:
                            assert out[t] == w
                        out[t] = w
    return out


def mass(s):
    return sum(i_outputs(s).values(), Q(0))


@lru_cache(maxsize=None)
def inverses(t):
    v, odd, even, matching = t
    result = []
    for r in even:
        rest_even = tuple(q for q in even if q != r)
        for j in range(len(r)):
            p = (r[j], r[(j + 1) % len(r)])
            path = tuple(r[(j + k) % len(r)] for k in range(2, len(r)))
            if path[0] not in ADJ[v] or path[-1] not in ADJ[v]:
                continue
            old = (v,) + path
            for direction in (old, old[::-1]):
                s = row(odd + (direction,), rest_even, matching + (p,))
                result.append(s)
    assert len(result) == len(set(result))
    return tuple(result)


def pool(t):
    v, odd, even, matching = t
    return v in U and odd == ODD and matching == dv(v) and all(not (set(c) & set(U)) for c in even)


def pure_hamilton(c):
    return len(c) == 8 and any(set(c) == set(block) for block in BLOCKS)


def affected(s):
    odd, even, matching = s
    core = tuple(c for c in odd if c not in ODD)
    if len(core) != 1 or len(core[0]) != 7 or not all(pure_hamilton(c) for c in even):
        return None
    c = core[0]
    us = set(c) & set(U)
    if len(us) != 1:
        return None
    v = next(iter(us))
    block_ids = [i for i, block in enumerate(BLOCKS) if set(c) - {v} <= set(block)]
    if len(block_ids) != 1:
        return None
    block = BLOCKS[block_ids[0]]
    p = tuple(sorted(set(block) - set(c)))
    if len(p) != 2 or matching != pairs(dv(v) + (p,)):
        return None
    return v, c, p, block_ids[0]


def replacement_targets(s):
    info = affected(s)
    assert info is not None
    v, c, p, block_id = info
    d = sum(x in ADJ[v] for q in s[2] for x in q)
    if v != 0:
        options = [q for q in dv(v) if 0 not in q and sum(x in ADJ[v] for x in q) == 1]
    elif d == 3:
        options = [q for q in dv(v) if sum(x in ADJ[v] for x in q) == 0]
    else:
        assert d in (2, 4)
        options = [q for q in dv(v) if sum(x in ADJ[v] for x in q) == 1]
    assert options
    q = min(options)
    matching_after = pairs(r for r in s[2] if r != q)
    out = tuple(t for t in i_outputs(s) if t[0] == v and t[3] == matching_after)
    assert len(out) == 4 and len(set(out)) == 4
    assert all(not pool(t) for t in out)
    return out


@lru_cache(maxsize=None)
def baseline(t):
    out = Q(0)
    for s in inverses(t):
        if original_k(s) >= 1:
            beta = i_outputs(s)
            assert t in beta
            ws = sum(beta.values(), Q(0))
            assert ws >= 1
            out += beta[t] / ws
    assert out <= 1
    return out


@lru_cache(maxsize=None)
def row_loss(s):
    beta = i_outputs(s)
    collisions = tuple(t for t in beta if pool(t))
    assert len(collisions) == 4
    ws = sum(beta.values(), Q(0))
    loss = Q(0)
    for t in collisions:
        ht = baseline(t)
        delta = max(ht + HNEW - 1, Q(0))
        lam = delta / ht if ht else Q(0)
        assert 0 <= lam <= HNEW
        loss += lam * beta[t] / ws
    assert loss <= 4 * HNEW * W0
    return loss


def make_tour(block, marked_positions):
    zs = iter(block[:4])
    aa = iter(block[4:])
    return tuple(next(zs) if i in marked_positions else next(aa) for i in range(8))


ALT = tuple(make_tour(block, {0, 2, 4, 6}) for block in BLOCKS)
EALT = cycles(ALT)
local_hist = Counter()
representatives = {}
local_rows_checked = 0

# Four actual U-root cases, all 70 local words on one actual K8.
for marked_positions in combinations(range(8), 4):
    r = cyc(make_tour(BLOCKS[0], set(marked_positions)))
    es = cycles((r,) + ALT[1:])
    for v in (0, 1, 2, 3):
        tp = target(v, ODD, es, dv(v))
        for s in inverses(tp):
            info = affected(s)
            assert info is not None
            vv, c, p, bi = info
            if bi != 0:
                continue
            k = original_k(s)
            beta = i_outputs(s)
            degree = len(beta)
            ws = sum(beta.values(), Q(0))
            jz = sum(x in Z for x in p)
            if v == 0:
                e = jz
                eta = 0
                kappa = 0
                expected_d = 4 * (S - e)
            else:
                e = 4 - jz
                q0 = next(q for q in dv(v) if 0 in q)
                mate = next(x for x in q0 if x != 0)
                eta = int(mate not in ADJ[v])
                pos = c.index(v)
                kappa = sum(c[(pos + off) % 7] in Z for off in (2, -2))
                expected_d = 4 * (S - e) + 2 * eta * kappa
            assert k == Q(S - e, S - 4) >= 1
            assert degree == expected_d
            assert ws == degree * W0
            assert len([t for t in beta if pool(t)]) == 4
            # The four inactive satellite channels are still part of original_k / i_outputs.
            weak = False
            if v != 0:
                pos = c.index(v)
                weak = any(c[(pos + off) % 7] in Z for off in (1, -1))
            signature = (v if v in (0, 2) else 'generic', e, eta, kappa, weak, degree, str(k), str(ws))
            local_hist[signature] += 1
            representatives.setdefault(signature, s)
            local_rows_checked += 1

# Every actual column of one two-source alternating-tour group.
group_rows = []
direct_residual = Q(0)
for v in U:
    tp = target(v, ODD, EALT, dv(v))
    inv = inverses(tp)
    ht = baseline(tp)
    good = 0
    for s in inv:
        assert original_k(s) >= 1
        info = affected(s)
        assert info is not None
        _, c, _, _ = info
        pos = c.index(v)
        all_endpoints = tuple(x for p in s[2] for x in p)
        good += int(all(x in ADJ[c[(pos + off) % 7]] for off in (-1, 1) for x in all_endpoints))
    if v == 0:
        assert not inv and ht == 0
    else:
        assert len(inv) == 16 * B and good == 0
        expected = Q(16 * B, 4 * S - (12 if v in (2, N - 2) else 10))
        assert ht == expected
    direct_residual += 1 - ht
    group_rows.append({'root': v, 'formal_inverses': len(inv), 'baseline': str(ht), 'good_inverses': good})
expected_residual = 1 + Q(3 * (N - 3), 2 * S - 5) + Q(2, S - 3)
assert direct_residual == expected_residual < 2

# One actual split-block pool in each root class; all formal original K values fail.
split_hist = Counter()
split = cycles((BLOCKS[0][:4], BLOCKS[0][4:]) + ALT[1:])
for v in (0, 1, 2, 3):
    for s in inverses(target(v, ODD, split, dv(v))):
        k = original_k(s)
        assert k < 1
        split_hist[str(k)] += 1

# Complete baseline audit on four replacement columns for every local signature.
outside = set()
for s in representatives.values():
    assert original_k(s) >= 1
    replacement = replacement_targets(s)
    outside.update(replacement)
    loss = row_loss(s)
    assert loss / 4 <= HNEW * W0
    assert loss / 4 < W0 / 2

outside_results = []
for tp in sorted(outside):
    ht = baseline(tp)
    active = []
    for s in inverses(tp):
        if original_k(s) < 1 or affected(s) is None:
            continue
        if tp in replacement_targets(s):
            active.append(s)
    assert len(active) == 2
    increment = sum((row_loss(s) / 4 for s in active), Q(0))
    # Unique adjacent U pair recovers the two old directions; all other actual inverse traffic stays.
    assert increment <= 2 * HNEW * W0
    assert ht <= 1 - 4 * W0
    assert ht + increment <= 1
    v, _, es, _ = tp
    mixed = [r for r in es if set(r) & set(U)]
    assert len(mixed) == 1
    r = mixed[0]
    usable = sum(r[(j - 1) % 8] in ADJ[v] and r[(j + 2) % 8] in ADJ[v] for j in range(8))
    assert usable <= 6
    outside_results.append({'root': v, 'baseline': str(ht), 'increment': str(increment), 'final': str(ht + increment),
                            'formal_inverses': len(inverses(tp)), 'increased_directions': len(active), 'mixed_usable_blocks': usable})

def hist_json(hist):
    return [{'type': list(k) if isinstance(k, tuple) else k, 'count': v} for k, v in sorted(hist.items(), key=lambda kv: str(kv[0]))]


result = {
    'scope': 'One actual F at t=1; all 70 local four-mark K8 words, four U-root cases; not graph-order enumeration.',
    'parameters': {'t': T, 'm': M, 'B': B, 'N': N, 'S': S, 'n': NV, 'w': str(W0), 'h': str(HNEW)},
    'F_edges': [[a, b] for a in range(NV) for b in sorted(ADJ[a]) if a < b],
    'local_rows_checked': local_rows_checked,
    'local_K_D_W_types': hist_json(local_hist),
    'alternating_group': group_rows,
    'alternating_group_direct_residual': str(direct_residual),
    'alternating_group_deficit': str(2 - direct_residual),
    'split_pool_original_K_histogram': dict(sorted(split_hist.items())),
    'representative_old_rows': len(representatives),
    'complete_replacement_columns_checked': len(outside_results),
    'replacement_column_histogram': hist_json(Counter(tuple(sorted(x.items())) for x in outside_results)),
    'maximum_replacement_final_load': str(max(Q(x['final']) for x in outside_results)),
    'all_actual_old_direction_multiplicities': sorted(set(x['increased_directions'] for x in outside_results)),
    'normalized_current_baseline': 'All original K>=1 inverses, every active channel included before normalization.',
}
outpath = Path(__file__).with_suffix('.json')
outpath.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({k: v for k, v in result.items() if k not in ('F_edges', 'local_K_D_W_types', 'replacement_column_histogram')}, indent=2))
