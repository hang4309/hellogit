"""One fixed-core structural diagnostic and the named q=8 actual row.

Independent reviewer code. No q/order sweep, author code, or saved ledger is
used. The structural proof is in the review; these checks are diagnostics.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

ROOT_DRAFT = Path(__file__).with_name('r45_three_root_draft.md')
GEOMETRY_DRAFT = Path(__file__).with_name('r45_geometry_draft.md')
BRANCHES = ((5, 6), (7, 8), (9, 10), (5, 8))
SUPPORT_CYCLES = tuple((0, 1, 2, 3, 4, a, b) for a, b in BRANCHES)


def edge(a, b):
    return tuple(sorted((a, b)))


def graph(q, satellites=False):
    edges = {edge(i, i + 1) for i in range(4)}
    for a, b in BRANCHES:
        edges.update((edge(4, a), edge(a, b), edge(b, 0)))
    ordinary = set(range(11, 11 + q))
    edges.update(edge(a, b) for a in ordinary for b in range(11 + q) if a != b)
    sats = []
    if satellites:
        for i in range(4):
            cyc = tuple(range(11 + q + 5 * i, 16 + q + 5 * i))
            edges.update(edge(cyc[j], cyc[(j + 1) % 5]) for j in range(5))
            edges.add(edge(0, cyc[0]))
            sats.append(cyc)
    return edges, ordinary, tuple(sats)


def deletion_matching(cycle, root):
    k = cycle.index(root)
    tail = cycle[k + 1:] + cycle[:k]
    return frozenset(edge(tail[i], tail[i + 1]) for i in range(0, len(tail), 2))


def endpoints(matching):
    return {v for p in matching for v in p}


def canon(cycle):
    k = cycle.index(min(cycle))
    return cycle[k:] + cycle[:k]


def actual_i_outputs(cycle, matching, edges):
    out = set()
    for root in cycle:
        k = cycle.index(root)
        tail = cycle[k + 1:] + cycle[:k]
        for pair in matching:
            for a, b in (pair, pair[::-1]):
                forward = (a, b) + tail
                for r in (forward, forward[::-1]):
                    if all(edge(r[i], r[(i + 1) % len(r)]) in edges for i in range(len(r))):
                        out.add((root, frozenset(matching - {pair}), canon(r), pair))
    return out


core_edges, _, _ = graph(0)
induced = []
for size in (5, 7, 9, 11):
    for subset in combinations(range(11), size):
        adj = {v: {u for u in subset if edge(u, v) in core_edges} for v in subset}
        if not all(len(x) == 2 for x in adj.values()):
            continue
        seen, pending = set(), [subset[0]]
        while pending:
            v = pending.pop()
            if v not in seen:
                seen.add(v)
                pending.extend(adj[v] - seen)
        if len(seen) == size:
            induced.append(subset)
assert set(induced) == {tuple(sorted(c)) for c in SUPPORT_CYCLES}

# Necessary matching structures only, on one fixed core plus four ordinary
# placeholders. This does not assert that every such matching extends to an
# actual qualified full source row.
small_edges, ordinary, _ = graph(4)
all_matchings = set()
for c in SUPPORT_CYCLES:
    for v in (1, 2, 3):
        d = deletion_matching(c, v)
        free = set(range(15)) - endpoints(d) - {v}
        for p in combinations(sorted(free), 2):
            if p in small_edges:
                all_matchings.add(d | {p})

signature_hist = Counter()
repair_hist = Counter()
target_classes = defaultdict(set)
for m in all_matchings:
    sig = [(c, v) for c in SUPPORT_CYCLES for v in (1, 2, 3)
           if v not in endpoints(m) and deletion_matching(c, v) <= m]
    roots = {v for c, v in sig}
    assert len(roots) == 1 and 1 <= len(sig) <= 2
    v = next(iter(roots))
    signature_hist[(v, len(sig))] += 1
    if v == 1:
        assert len(sig) == 1
        borrowed = [edge(4, sig[0][0][5])]
    elif v == 3:
        assert len(sig) == 1
        borrowed = [edge(0, sig[0][0][6])]
    elif len(sig) == 1:
        d = deletion_matching(sig[0][0], v)
        p, = m - d
        assert set(p) & ordinary
        borrowed = [edge(*sig[0][0][5:])]
    else:
        borrowed = [edge(0, 1), edge(3, 4)]
    assert 4 * len(borrowed) == 4 * len(sig)
    for p in borrowed:
        n = m - {p}
        assert p in m
        assert not any(v in c and deletion_matching(c, v) == n for c in SUPPORT_CYCLES)
        zeros = sum(edge(v, x) not in small_edges for x in p)
        kind = 'single_common_block' if v == 2 and len(sig) == 2 else 'all_double_zero'
        assert zeros >= (1 if kind == 'single_common_block' else 2)
        target_classes[(v, n)].add(kind)
        repair_hist[(v, kind)] += 1
assert all(len(kinds) == 1 for kinds in target_classes.values())

# Named actual user row, using all source cycle channels and literal I edges.
large_edges, _, satellites = graph(8, satellites=True)
q = (6, 11, 8, 12, 13)
m = frozenset((edge(0, 1), edge(2, 3), edge(4, 5), edge(14, 15)))
retained = ((7, 16, 9, 10, 17, 18),)
cover = q + tuple(v for p in m for v in p) + sum(retained, ()) + sum(satellites, ())
assert len(cover) == 39 and set(cover) == set(range(39))
for c in (q,) + retained + satellites:
    assert all(edge(c[i], c[(i + 1) % len(c)]) in large_edges for i in range(len(c)))
assert all(p in large_edges for p in m)
phi = sum((F(len(c), 2 * (len(c) - 1)) for c in retained), F(0))
W = K = F(0)
per_channel = []
core_outputs = None
for c in (q,) + satellites:
    outputs = actual_i_outputs(c, m, large_edges)
    missing = sum(edge(x, y) not in large_edges for x in c for y in endpoints(m))
    A = phi + F(len(c) + 1, 2 * len(c))
    W += F(len(outputs), 4 * len(c)) / A
    K += max(F(0), len(m) - F(missing, len(c))) / A
    per_channel.append({'cycle': c, 'r': missing, 'degree': len(outputs)})
    if c == q:
        core_outputs = outputs
assert K == 2 and W == F(13, 6)
assert [sum(r == v for r, n, cyc, p in core_outputs) for v in q] == [16, 4, 16, 8, 8]
pool = [o for o in core_outputs if any(o[0] in c and deletion_matching(c, o[0]) == o[1] for c in SUPPORT_CYCLES)]
pool_roots = Counter(o[0] for o in pool)
assert pool_roots == {6: 4, 8: 4}
assert not any(o[0] in (1, 2, 3) for o in pool)
outside = [o for o in core_outputs if o[0] in (6, 8) and o[3] == edge(2, 3)]
assert len(outside) == 8 and not any(o in pool for o in outside)
normalized = F(1, 4 * len(q)) / (phi + F(6, 10)) / W
assert normalized == F(1, 52) and len(core_outputs) * normalized == 1

result = {
    'scope': 'One fixed 11-vertex core; one fixed matching-placeholder core; one named actual q=8 row. No q/order sweep.',
    'root_draft_sha256_at_run': sha256(ROOT_DRAFT.read_bytes()).hexdigest() if ROOT_DRAFT.is_file() else None,
    'geometry_draft_sha256_at_run': sha256(GEOMETRY_DRAFT.read_bytes()).hexdigest() if GEOMETRY_DRAFT.is_file() else None,
    'induced_odd_core_supports': induced,
    'formal_active_matching_count': len(all_matchings),
    'active_signature_histogram': {str(k): v for k, v in sorted(signature_hist.items())},
    'selected_formal_repair_histogram': {str(k): v for k, v in sorted(repair_hist.items())},
    'named_row': {'channels': per_channel, 'Phi': str(phi), 'K': str(K), 'complete_W': str(W),
                  'pool_counts_by_root': dict(pool_roots), 'active_pool_count': 0,
                  'ordinary_neighbor_outside_exits': len(outside),
                  'normalized_edge_weight': str(normalized), 'normalized_row_sum': '1'},
    'assertions': 'passed',
}
print(json.dumps(result, indent=2))
