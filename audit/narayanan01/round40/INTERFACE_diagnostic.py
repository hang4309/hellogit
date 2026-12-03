#!/usr/bin/env python3
"""ROUND40 paired-interface author diagnostic. Helpers adapted from the ROUND39 author.

This checks one q=28 graph with named pure and mixed covers.  It
does not enumerate graph orders.  All source qualifications use the
original positive-part K; every W sums every actual I root/pair/pattern.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

QSIZE = 28
NBLOCKS = 7
U = tuple(range(7))
BLOCKS = tuple(tuple(range(7 + i * QSIZE, 7 + (i + 1) * QSIZE)) for i in range(NBLOCKS))
MARKS = tuple(block[0] for block in BLOCKS)
SATS = tuple(tuple(range(7 + NBLOCKS * QSIZE + 5 * i, 7 + NBLOCKS * QSIZE + 5 * (i + 1))) for i in range(4))
NV = 7 + NBLOCKS * QSIZE + 20
ADJ = [set() for _ in range(NV)]


def join(a, b):
    ADJ[a].add(b)
    ADJ[b].add(a)


def cycle_edges(c):
    for a, b in zip(c, c[1:] + c[:1]):
        join(a, b)


cycle_edges(U)
for bi, block in enumerate(BLOCKS):
    for i, a in enumerate(block):
        for b in block[i + 1:]:
            join(a, b)
    for a in block:
        for u in U:
            if a != MARKS[bi] or u == bi:
                join(a, u)
for sat in SATS:
    cycle_edges(sat)
    join(0, sat[0])


def canon(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def both(c):
    return (canon(c), canon(tuple(reversed(c))))


def matching(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def dv(v):
    path = tuple((v + j) % 7 for j in range(1, 7))
    return matching(zip(path[::2], path[1::2]))


def source(c, evens, mat, sats=SATS):
    return (tuple(sorted((canon(c),) + tuple(canon(s) for s in sats))),
            tuple(sorted(canon(e) for e in evens)), matching(mat))


def target(v, odds, evens, mat):
    return (v, tuple(sorted(odds)), tuple(sorted(evens)), matching(mat))


def phi(evens):
    return sum((Q(len(e), 2 * (len(e) - 1)) for e in evens), Q())


@lru_cache(maxsize=None)
def profile(s):
    odds, evens, mat = s
    pe = phi(evens)
    vertices = tuple(a for p in mat for a in p)
    ks = []
    ws = []
    degrees = []
    rs = []
    roots = []
    for c in odds:
        ll = len(c)
        rr = sum(b not in ADJ[a] for a in c for b in vertices)
        aa = pe + Q(ll + 1, 2 * ll)
        ks.append(max(Q(), Q(len(mat)) - Q(rr, ll)) / aa)
        dd = 0
        root_degrees = []
        for j, root in enumerate(c):
            x, y = c[j - 1], c[(j + 1) % ll]
            count = 0
            for a, b in mat:
                count += 2 * ((a in ADJ[x] and b in ADJ[y]) + (b in ADJ[x] and a in ADJ[y]))
            dd += count
            root_degrees.append((root, count))
        rs.append(rr)
        degrees.append(dd)
        roots.append(tuple(root_degrees))
        ws.append(Q(dd, 4 * ll) / aa)
    return (sum(ks, Q()), sum(ws, Q()), tuple(rs), tuple(degrees), tuple(roots))


def inverses(t):
    v, odds, evens, mat = t
    for i, r in enumerate(evens):
        q = len(r)
        old_e = evens[:i] + evens[i + 1:]
        edge_weight = Q(1, 4 * (q - 1)) / phi(evens)
        for j in range(q):
            p = (r[j], r[(j + 1) % q])
            path = tuple(r[(j + k) % q] for k in range(2, q))
            if path[0] not in ADJ[v] or path[-1] not in ADJ[v]:
                continue
            for c in both((v,) + path):
                yield source(c, old_e, mat + (p,), odds), edge_weight, i, j


def outputs(s, channel=None, root=None, pair=None):
    odds, evens, mat = s
    for i, c in enumerate(odds):
        if channel is not None and i != channel:
            continue
        for j, v in enumerate(c):
            if root is not None and v != root:
                continue
            path = tuple(c[(j + k) % len(c)] for k in range(1, len(c)))
            for p in mat:
                if pair is not None and p != pair:
                    continue
                for a, b in (p, p[::-1]):
                    if a not in ADJ[path[-1]] or b not in ADJ[path[0]]:
                        continue
                    for r in both(path + (a, b)):
                        yield target(v, odds[:i] + odds[i + 1:], evens + (r,), tuple(x for x in mat if x != p))


def hz(v):
    q = QSIZE
    center = Q(4, 16 * q - 32) + Q(2 * (q - 4), 16 * q - 56) + Q(4, 16 * q - 48)
    exceptional = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 44)
    generic = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 46)
    return center + 2 * exceptional + 4 * generic


# ROUND40 new graph edges: four ordinary separator vertices.
INTERFACES = (BLOCKS[0][1:3], BLOCKS[1][1:3])
for a in INTERFACES[0]:
    for b in BLOCKS[1]:
        join(a, b)
for b in INTERFACES[1]:
    for a in BLOCKS[0]:
        join(a, b)

HNEW = Q(2, 7)


def encode(obj):
    if isinstance(obj, Q): return str(obj)
    if isinstance(obj, (tuple, list)): return [encode(x) for x in obj]
    if isinstance(obj, dict): return {str(k): encode(v) for k, v in obj.items()}
    return obj


def full_inventory(t):
    rows = []
    load = Q()
    grouped = {i: {'cycle': c, 'length': len(c), 'formal_slots': 2 * len(c),
                  'usable_directions': 0, 'qualified_directions': 0,
                  'baseline': Q(), 'B_R': Q(len(c), 2 * (len(c)-1)) / phi(t[2])}
               for i, c in enumerate(t[2])}
    seen = set()
    for s, w, i, j in inverses(t):
        assert s not in seen
        seen.add(s)
        kk, ww, rs, ds, roots = profile(s)
        assert ww >= kk
        grouped[i]['usable_directions'] += 1
        f = Q()
        if kk >= 1:
            f = w / ww
            grouped[i]['qualified_directions'] += 1
            grouped[i]['baseline'] += f
            load += f
        rows.append({'source': s, 'cycle_index': i, 'block_index': j,
                     'K': kk, 'W': ww, 'r': rs, 'D': ds, 'edge_weight': w, 'flow': f})
    assert load <= 1
    return {'target': t, 'H': load, 'per_cycle': list(grouped.values()), 'rows': rows}


def general_incident(s):
    c = s[0][0]
    us = [v for v in c if v in U]
    if len(us) != 1: return None
    v = us[0]
    p = [pair for pair in s[2] if all(x not in U for x in pair)]
    if len(p) != 1 or s[2] != matching(dv(v) + (p[0],)): return None
    if set(s[0][1:]) != set(canon(x) for x in SATS): return None
    return v, p[0]


def replacement_general(s):
    info = general_incident(s)
    assert info is not None
    v, p = info
    c = s[0][0]
    ordinary = set(range(7, 7 + 7 * QSIZE)) - set(MARKS)
    choices = [z for j, z in enumerate(c) if z in ordinary and c[j-1] in ordinary
               and c[(j+1) % len(c)] in ordinary]
    assert choices, (s, profile(s))
    z = min(choices)
    borrowed = min(dv(v))
    outs = set(outputs(s, channel=0, root=z, pair=borrowed))
    assert len(outs) == 4
    assert all(t[0] not in U for t in outs)
    return outs


for y in MARKS:
    assert all(b in ADJ[a] for a in ADJ[y] for b in ADJ[y] if a != b)

A, B = BLOCKS[:2]
IA, IB = INTERFACES
btour = (IB[0], B[3], B[4], IB[1], B[0]) + tuple(B[5:])
pure = (canon(A), canon(btour)) + tuple(canon(b) for b in BLOCKS[2:])
tpure = target(0, tuple(canon(s) for s in SATS), pure, dv(0))
pure_inv = full_inventory(tpure)
assert pure_inv['H'] == hz(0)
whole_residual = 7 * (1-pure_inv['H'])
assert whole_residual < 2

p = tuple(IA)
witness_source = None
for rec in pure_inv['rows']:
    s = rec['source']
    if rec['K'] >= 1 and p in s[2] and set(s[0][0]) == set((0,) + tuple(a for a in A if a not in p)):
        witness_source = s
        break
assert witness_source is not None
outside = sorted(replacement_general(witness_source))[0]
outside_inv = full_inventory(outside)
assert sum(x['qualified_directions'] > 0 for x in outside_inv['per_cycle']) == 2
modified = []
added = Q()
for rec in outside_inv['rows']:
    s = rec['source']
    if rec['K'] < 1 or general_incident(s) is None: continue
    if outside not in replacement_general(s): continue
    v, p = general_incident(s)
    pout = set(outputs(s, channel=0, root=v, pair=p))
    assert len(pout) == 4
    losses = Q()
    for t in pout:
        inv = full_inventory(t)
        assert inv['H'] == pure_inv['H']
        losses += (inv['H'] + HNEW - 1) / inv['H'] * rec['edge_weight'] / rec['W']
    delta = losses / 4
    assert delta <= HNEW * rec['edge_weight']
    added += delta
    modified.append({'source': s, 'total_loss': losses, 'increment_here': delta})
assert len(modified) == 2
assert outside_inv['H'] + added <= Q(72, 161)

noexit = []
for rec in pure_inv['rows']:
    s = rec['source']; c = s[0][0]
    if 0 not in c or MARKS[0] not in c: continue
    j = c.index(0)
    if MARKS[0] not in (c[j-1], c[(j+1) % len(c)]): continue
    info = general_incident(s)
    if info is None or not set(c)-{0} <= set(A): continue
    rootouts = set(outputs(s, channel=0, root=0))
    assert len(rootouts) == 4
    assert rec['K'] == rec['W'] == 1
    noexit.append({'source': s, 'K': rec['K'], 'W': rec['W'], 'same_root_outputs': len(rootouts)})
assert len(noexit) == 4

# Named actual mixed covers, not a graph-order or cover-size sweep.
big = ((IA[0],) + tuple(x for x in A if x not in IA) + (IA[1], IB[0])
       + tuple(x for x in B if x not in IB) + (IB[1],))
assert len(big) == 2 * QSIZE
assert all(big[(j+1) % len(big)] in ADJ[x] for j, x in enumerate(big))
mixed6 = (canon(big),) + tuple(canon(b) for b in BLOCKS[2:])
small = (IA[0], A[3], IB[0], B[3])
leftA = tuple(x for x in A if x not in small and x != IA[1])
leftB = tuple(x for x in B if x not in small and x != IB[1])
rest = (IA[1],) + leftA + (IB[1],) + leftB
mixed7 = (canon(small), canon(rest)) + tuple(canon(b) for b in BLOCKS[2:])
for cover in (mixed6, mixed7):
    assert set(x for c in cover for x in c) == set(range(7, 7 + 7 * QSIZE))
    assert sum(len(c) for c in cover) == 7 * QSIZE
    for c in cover:
        assert len(c) % 2 == 0 and len(c) >= 4
        assert all(c[(j+1) % len(c)] in ADJ[x] for j, x in enumerate(c))
mixed_records = []
for name, cover in [('mixed6', mixed6), ('mixed7', mixed7)]:
    inv = full_inventory(target(0, tuple(canon(s) for s in SATS), cover, dv(0)))
    qualified = [r for r in inv['rows'] if r['K'] >= 1]
    for rec in qualified:
        s = rec['source']; c = s[0][0]; L = len(c)
        marks = sum(x in MARKS for x in c)
        assert rec['r'][0] >= 4 + 5 * marks
        assert L > rec['r'][0]
        assert len(replacement_general(s)) == 4
    mixed_records.append({'name': name, 'inventory': inv, 'qualified_count': len(qualified)})

result = {'scope': 'one actual q28 graph: pure pool, full two-channel replacement, two named mixed even covers; no graph-order sweep',
          'q': QSIZE, 'n': NV, 'interfaces': INTERFACES, 'interface_added_edge_count': 4 * QSIZE - 4,
          'pure_pool_inventory': pure_inv, 'whole_group_direct_residual': whole_residual,
          'no_same_root_exit': noexit, 'selected_source': witness_source,
          'replacement_inventory': outside_inv, 'modified_actual_sources': modified,
          'increment_sum': added, 'final_column_load': outside_inv['H'] + added,
          'symbolic_safe_bound': Q(72, 161), 'mixed_covers': mixed_records}
path = Path(__file__).with_name('INTERFACE_results.json')
path.write_text(json.dumps(encode(result), ensure_ascii=False, separators=(',', ':')) + '\n')
print(json.dumps(encode({'q': QSIZE, 'n': NV, 'pure_H': pure_inv['H'], 'direct_residual': whole_residual,
 'outside_H': outside_inv['H'], 'outside_increment': added, 'outside_final': outside_inv['H'] + added,
 'positive_channels': [{k: v for k, v in x.items() if k != 'cycle'} for x in outside_inv['per_cycle'] if x['qualified_directions']],
 'noexit_rows': len(noexit), 'modified_rows': len(modified),
 'mixed_covers': [{'name': x['name'], 'H': x['inventory']['H'], 'qualified_count': x['qualified_count']} for x in mixed_records],
 'results_sha256': sha256(path.read_bytes()).hexdigest()}), indent=2))

