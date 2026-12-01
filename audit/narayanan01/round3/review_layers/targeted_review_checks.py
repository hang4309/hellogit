#!/usr/bin/env python3
"""Independent local checks only; not graph-order enumeration or a Hall proof."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
import json


ROOT = Path('/workspace/scratch/narayanan-round3-20261201')
OUT = ROOT / 'review_layers'
INPUTS = {
    ROOT / 'union_hall/joint_even_layer_hall.md':
        'da34230144e830efcc19a00e5b16e3b3b76ff3ee9aa74cf0f8a4df7b45f2499a',
    ROOT / 'reversible/common_base_obstruction.md':
        '05a7b0cf43248b195064eb752ecf8e60b43a5bf22f81b8c505c89119fe72c272',
}
records = []


def record(kind, **data):
    records.append({'check': kind, **data})


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def cycle(q):
    q = tuple(q)
    assert len(q) >= 3 and len(set(q)) == len(q)
    return min(q[i:] + q[:i] for i in range(len(q)))


def matching(pairs):
    return tuple(sorted(edge(*p) for p in pairs))


def cycle_edges(q):
    return {edge(q[i], q[(i + 1) % len(q)]) for i in range(len(q))}


def complement(n, missing):
    return set(combinations(range(n), 2)) - set(missing)


def degrees(n, f):
    ans = [0] * n
    for a, b in f:
        ans[a] += 1
        ans[b] += 1
    return ans


def forward(source, f):
    q, pairs = source
    assert cycle_edges(q) <= f and set(pairs) <= f
    targets, provenance, misses = set(), [], []
    for i, v in enumerate(q):
        p = q[i + 1:] + q[:i]
        x, y = p[0], p[-1]
        for ab in pairs:
            a, b = ab
            rest = tuple(e for e in pairs if e != ab)
            s = sum(edge(u, w) not in f for u in (x, y) for w in (a, b))
            misses.append(s)
            count = 0
            for closure, tail in enumerate(((b, a), (a, b))):
                c = p + tail
                if cycle_edges(c) <= f:
                    for direction, d in enumerate((c, c[::-1])):
                        t = (v, cycle(d), rest)
                        targets.add(t)
                        provenance.append((t, (v, ab, closure, direction)))
                        count += 1
            assert count >= 4 - 2 * s, (source, v, ab, count, s)
    assert len(targets) == len(provenance), 'A source emitted the same target twice'
    return targets, misses


def reverse(target, f):
    v, c, pairs = target
    sources, raw = set(), []
    for i in range(len(c)):
        a, b = c[i], c[(i + 1) % len(c)]
        p = tuple(c[(i + t) % len(c)] for t in range(2, len(c)))
        if edge(v, p[0]) in f and edge(v, p[-1]) in f:
            for q in (p + (v,), (p + (v,))[::-1]):
                s = (cycle(q), matching(pairs + (edge(a, b),)))
                sources.add(s)
                raw.append(s)
    assert len(sources) == len(raw)
    assert len(sources) <= 2 * len(c)
    for s in sources:
        assert target in forward(s, f)[0], 'Reverse reconstruction is not an actual relation edge'
    return sources


def check_source(name, n, j, missing):
    k = (n - 1) // 2
    q = tuple(range(2 * j + 1))
    pairs = matching(zip(range(2 * j + 1, n, 2), range(2 * j + 2, n, 2)))
    s = (q, pairs)
    f = complement(n, missing)
    delta = max(degrees(n, set(missing)))
    targets, misses = forward(s, f)
    cut = sum((a in q) != (b in q) for a, b in missing)
    assert sum(misses) == 2 * cut
    assert len(targets) >= 4 * len(q) * len(pairs) - 4 * cut
    assert len(targets) >= 4 * len(q) * (len(pairs) - delta)
    indegrees = Counter(len(reverse(t, f)) for t in targets)
    assert all(len(sources := reverse(t, f)) <= 4 * j + 4 and s in sources
               for t in targets)
    record(name, n=n, k=k, j=j, delta_G=delta, valid_target_count=len(targets),
           cut_edges=cut, sum_missing_cross_edges=sum(misses),
           exact_cut_lower_bound=4 * len(q) * len(pairs) - 4 * cut,
           maximum_degree_lower_bound=4 * len(q) * (len(pairs) - delta),
           minimum_per_pair_lower_bound=min(4 - 2 * t for t in misses),
           reverse_degree_histogram=dict(sorted(indegrees.items())))
    return s, f, targets


def block_family(m):
    k = 4 * m + 1
    r = 2 * k
    a = lambda i: 2 * (i % k)
    b = lambda i: 2 * (i % k) + 1
    pairs = matching((a(i), b(i)) for i in range(k))
    f = {edge(r, x) for x in range(2 * k)} | set(pairs)
    for i in range(k):
        for d in range(1, 2 * m + 1):
            center = a(i) if d <= m else b(i)
            f.add(edge(center, a(i + d)))
            f.add(edge(center, b(i + d)))
    before = set(f)
    added = {edge(b(i), a(i + 1)) for i in range(k)}
    assert len(added) == k and not (added & f)
    added_degrees = degrees(2 * k + 1, added)
    assert added_degrees[:r] == [1] * (2 * k) and added_degrees[r] == 0
    f |= added
    return k, r, pairs, before, f


def enumerate_base_incoming(r, pairs, f):
    # Independently inspect actual directed cyclic permutations, not the claimed
    # p=2*(cross-edge count) or q=2*(cross-perfect-matching count) shortcuts.
    triangles, fivecycles, fourcycles = set(), set(), set()
    for a, b in pairs:
        for q in ((r, a, b), (r, b, a)):
            if cycle_edges(q) <= f:
                triangles.add(cycle(q))
    for e1, e2 in combinations(pairs, 2):
        desired = frozenset((e1, e2))
        vertices = e1 + e2
        for p in permutations(vertices):
            q5 = (r,) + p
            released = frozenset((edge(p[0], p[1]), edge(p[2], p[3])))
            if released == desired and cycle_edges(q5) <= f:
                fivecycles.add(cycle(q5))
            q4 = cycle(p)
            options = {
                frozenset((edge(p[0], p[1]), edge(p[2], p[3]))),
                frozenset((edge(p[1], p[2]), edge(p[3], p[0]))),
            }
            if desired in options and cycle_edges(q4) <= f:
                fourcycles.add(q4)
    t = sum(edge(r, a) in f and edge(r, b) in f for a, b in pairs)
    assert len(triangles) == 2 * t
    return t, len(fivecycles), len(fourcycles)


def main():
    for path, expected in INPUTS.items():
        actual = sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (str(path), actual, expected)
        record('input_hash', path=str(path), sha256=actual, matches=True)

    s1, f, n1 = check_source('complete_F_triangle', 7, 1, set())
    s2, _, n2 = check_source('complete_F_fivecycle', 7, 2, set())
    assert not (n1 & n2)
    # A deliberately colliding two-layer mixed set: all reverse sources of one
    # fixed target in each layer, including both orientations of each source.
    x1 = reverse(min(n1), f)
    x2 = reverse(min(n2), f)
    nx1 = set().union(*(forward(s, f)[0] for s in x1))
    nx2 = set().union(*(forward(s, f)[0] for s in x2))
    assert not (nx1 & nx2)
    assert 2 * len(nx1 | nx2) >= 3 * len(x1 | x2)
    record('local_mixed_subset', source_layer_sizes=[len(x1), len(x2)],
           target_layer_sizes=[len(nx1), len(nx2)],
           target_layer_intersection=len(nx1 & nx2),
           source_total=len(x1 | x2), neighbor_total=len(nx1 | nx2),
           inflation=str(Fraction(len(nx1 | nx2), len(x1 | x2))))

    check_source('single_missing_cut_edge', 9, 2, {edge(0, 5)})
    check_source('overlapping_failures_negative_local_bound', 11, 2,
                 {edge(x, y) for x in (0, 2) for y in (5, 6)})

    delta = 5
    n = 5 + 2 * delta
    missing = {edge(c, a) for c in range(5) for a in range(5, 5 + delta)}
    f_boundary = complement(n, missing)
    boundary_source = (tuple(range(5)), matching((5 + i, 5 + delta + i)
                                                for i in range(delta)))
    boundary_neighbors, misses = forward(boundary_source, f_boundary)
    assert len(boundary_neighbors) == 0
    record('fivecycle_boundary_zero_degree', n=n, k=(n - 1) // 2,
           delta_G=max(degrees(n, missing)), outgoing_degree=len(boundary_neighbors),
           missing_count_sum=sum(misses))

    f_bridge = set(combinations(range(4), 2)) | set(combinations(range(4, 7), 2)) | {edge(3, 4)}
    bridge_matchings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    bridge_counts = [len(forward(((4, 5, 6), matching(p)), f_bridge)[0])
                     for p in bridge_matchings]
    assert bridge_counts == [0, 0, 0]
    bridge_G = complement(7, f_bridge)
    record('old_bridge_matching_sources', n=7, k=3,
           delta_G=max(degrees(7, bridge_G)), source_count=3,
           outgoing_degrees=bridge_counts)

    for m in (1, 2):
        k, r, pairs, before, f_family = block_family(m)
        deg_before = degrees(r + 1, before)
        deg_after = degrees(r + 1, f_family)
        assert deg_before[:r] == [k + 1] * (2 * k)
        assert deg_after[:r] == [k + 2] * (2 * k)
        assert deg_after[r] == 2 * k
        t0, p0, q0 = enumerate_base_incoming(r, pairs, before)
        t, p, q = enumerate_base_incoming(r, pairs, f_family)
        assert (t0, p0, q0) == (k, 2 * k * (k - 1), 0)
        assert (t, p, q) == (k, 2 * k * k, 2 * k)
        load = Fraction(2 * t, 3) + Fraction(p, 5)
        capacity = 1 + Fraction(q, 2)
        assert load - capacity == Fraction(6 * k * k - 5 * k - 15, 15)
        assert load > capacity
        record('star_block_family', m=m, k=k, n=2 * k + 1,
               nonroot_F_degree_before=k + 1, nonroot_F_degree_after=k + 2,
               root_F_degree=deg_after[r], delta_G=max(2 * k - d for d in deg_after),
               independently_enumerated_before={'t': t0, 'p': p0, 'q': q0},
               independently_enumerated_after={'t': t, 'p': p, 'q': q},
               load=str(load), reserved_capacity=str(capacity), excess=str(load - capacity),
               ratio=str(load / capacity))

    record('scope', conclusion='All specified local assertions held.',
           limitations='No whole-graph enumeration; no global Hall or original permanent inequality checked.')
    OUT.mkdir(parents=True, exist_ok=True)
    output = json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True) + '\n'
    (OUT / 'local_check_results.json').write_text(output)
    raw = '\n'.join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in records) + '\n'
    (OUT / 'raw_run.log').write_text(raw)
    print(raw, end='')


if __name__ == '__main__':
    main()
