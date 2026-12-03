#!/usr/bin/env python3
"""One named actual-F diagnostic for the ROUND39 simplicial-fault family.

This checks q=28 and two directed-tour contexts on the SAME graph.  It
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


def pool_incident(s):
    odds, evens, mat = s
    c = odds[0]
    us = tuple(a for a in c if a in U)
    if len(us) != 1 or len(c) != QSIZE - 1:
        return None
    v = us[0]
    block_indices = [i for i, b in enumerate(BLOCKS) if set(c) - {v} <= set(b)]
    if len(block_indices) != 1:
        return None
    i = block_indices[0]
    p = tuple(sorted(set(BLOCKS[i]) - set(c)))
    if len(p) != 2 or mat != matching(dv(v) + (p,)):
        return None
    if {frozenset(e) for e in evens} != {frozenset(b) for j, b in enumerate(BLOCKS) if j != i}:
        return None
    return v, i, p


def replacements(s):
    v, i, p = pool_incident(s)
    c = s[0][0]
    ordinary = set(BLOCKS[i]) - set(MARKS)
    choices = [z for j, z in enumerate(c) if z in ordinary and c[j - 1] in ordinary and c[(j + 1) % len(c)] in ordinary]
    assert choices
    z = min(choices)
    a = min(dv(v))
    out = set(outputs(s, channel=0, root=z, pair=a))
    assert len(out) == 4
    for t in out:
        remaining_degree = sum(u in ADJ[z] for pp in t[3] for u in pp)
        assert remaining_degree == 6
    return out


def hz(v):
    q = QSIZE
    center = Q(4, 16 * q - 32) + Q(2 * (q - 4), 16 * q - 56) + Q(4, 16 * q - 48)
    exceptional = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 44)
    generic = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 46)
    return center + 2 * exceptional + 4 * generic


H = Q(2, 7)
LAMBDAS = {v: (hz(v) + H - 1) / hz(v) for v in U}
assert all(0 < x <= H for x in LAMBDAS.values())
all_outside = set()
tour_records = []
signatures = Counter()
all_sources = set()

for variant in (0, 1):
    evens = list(BLOCKS)
    sats = SATS
    if variant:
        altered = list(evens[0])
        altered[3], altered[5] = altered[5], altered[3]
        evens[0] = tuple(altered)
        sats = tuple(canon(tuple(reversed(c))) for c in SATS)
    evens = tuple(canon(e) for e in evens)
    cols = []
    reps = {}
    bad_rows = []
    for v in U:
        t = target(v, tuple(canon(s) for s in sats), evens, dv(v))
        load = Q()
        count = 0
        for s, w, _, _ in inverses(t):
            kk, ww, rs, ds, roots = profile(s)
            assert kk >= 1 and ww >= kk
            assert all(d == 0 for d in ds[1:])
            assert len(s[2]) == 4
            assert w == Q(1, 14 * QSIZE)
            load += w / ww
            count += 1
            all_sources.add(s)
            key = (rs[0], ds[0], str(kk), str(ww))
            signatures[key] += 1
            reps.setdefault(key, s)
            info = pool_incident(s)
            assert info and info[0] == v
            marked = MARKS[v]
            if info[1] == v and marked in s[0][0]:
                c = s[0][0]
                j = c.index(v)
                if marked in (c[j - 1], c[(j + 1) % len(c)]):
                    root_outs = set(outputs(s, channel=0, root=v))
                    assert len(root_outs) == 4
                    assert all(z[3] == dv(v) for z in root_outs)
                    bad_rows.append(s)
        assert load == hz(v)
        assert load + H > 1
        cols.append({'root': v, 'qualified_actual_inverse_directions': count,
                     'H': str(load), 'delta': str(load + H - 1), 'lambda': str(LAMBDAS[v])})
    assert len(bad_rows) == 28
    for s in set(reps.values()) | set(bad_rows):
        legal = list(outputs(s))
        assert len(legal) == len(set(legal)) == sum(profile(s)[3])
        pool = [z for z in legal if z[0] in U and z[3] == dv(z[0]) and
                {frozenset(e) for e in z[2]} == {frozenset(b) for b in BLOCKS}]
        assert len(pool) == 4
        all_outside.update(replacements(s))
    tour_records.append({'variant': variant, 'pool_columns': cols, 'bad_actual_directions': len(bad_rows),
                         'whole_group_residual': str(sum((1 - hz(v) for v in U), Q()))})

# One actual split cycle cover, with every inverse retained before K testing.
split_e = (BLOCKS[0][:4], BLOCKS[0][4:]) + BLOCKS[1:]
assert phi(split_e) > 4
split_count = 0
split_max_k = Q()
for v in U:
    for s, w, _, _ in inverses(target(v, tuple(map(canon, SATS)), split_e, dv(v))):
        kk = profile(s)[0]
        assert kk < 1
        split_count += 1
        split_max_k = max(split_max_k, kk)

# Exhaust ALL original inverse rows at selected replacement columns, not
# merely the ancestors from the two sampled originating groups.
outside_records = []
for t in sorted(all_outside):
    load = Q()
    increment = Q()
    legal_ancestors = 0
    qualified_ancestors = 0
    increased = 0
    source_channels = Counter()
    for s, w, i, j in inverses(t):
        legal_ancestors += 1
        source_channels[i] += 1
        kk, ww, _, _, _ = profile(s)
        if kk < 1:
            continue
        qualified_ancestors += 1
        load += w / ww
        info = pool_incident(s)
        if info and t in replacements(s):
            increased += 1
            increment += LAMBDAS[info[0]] * w / ww
    assert legal_ancestors <= 2 * QSIZE
    assert len(source_channels) == 1
    assert load <= Q(1, 7)
    assert increment <= H / 7
    assert load + increment <= (1 + H) / 7
    outside_records.append({'target_sha256': sha256(repr(t).encode()).hexdigest(),
                            'legal_actual_ancestor_directions': legal_ancestors,
                            'qualified_actual_ancestor_directions': qualified_ancestors,
                            'increased_actual_directions': increased,
                            'baseline': str(load), 'increment': str(increment),
                            'final': str(load + increment)})

root = Path(__file__).resolve().parents[3]
inputs = ['HANDOFF.md'] + ['research/NARAYANAN_01_ROUND' + str(i) + '.md' for i in (38, 37, 36, 21, 25)]
result = {'status': 'all exact assertions passed', 'scope': 'q=28, one actual named F, two actual tour/direction contexts; symbolic proof is separate',
          'graph': {'q': QSIZE, 'n': NV, 'U': U, 'blocks': BLOCKS, 'satellites': SATS, 'marked_vertices': MARKS,
                    'edge_count': sum(map(len, ADJ)) // 2,
                    'edge_sha256': sha256(repr([(a, b) for a in range(NV) for b in sorted(ADJ[a]) if a < b]).encode()).hexdigest()},
          'input_sha256': {p: sha256((root / p).read_bytes()).hexdigest() for p in inputs},
          'tour_records': tour_records,
          'distinct_pool_source_directions': len(all_sources),
          'row_signatures': [{'r': k[0], 'D': k[1], 'K': k[2], 'W': k[3], 'records': n} for k, n in sorted(signatures.items())],
          'split_inverse_directions_tested': split_count, 'split_max_K': str(split_max_k),
          'outside_columns_audited': len(outside_records),
          'outside_increased_direction_counts': dict(Counter(r['increased_actual_directions'] for r in outside_records)),
          'outside_max_final': str(max(Q(r['final']) for r in outside_records)),
          'outside_records': outside_records}
dest = Path(__file__).with_name('MULTICENTER_diagnostic.json')
dest.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k not in ('graph', 'outside_records', 'input_sha256')}, indent=2))
