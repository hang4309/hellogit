#!/usr/bin/env python3
"""Independent round-10 checks, with no author code imported.

Scope: one K5 local incidence relation, exact rational allocations, and an
abstract current-table arithmetic control. No ambient-graph enumeration and no
claim that the artificial occupations are Gamma-qualified graph realizations.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path


ROOT = Path('/workspace/scratch/narayanan-round10-20261202')
V = tuple(range(5))


def directed_cycle(vertices):
    """Canonical under rotation only; never identify reversal."""
    vertices = tuple(vertices)
    k = vertices.index(min(vertices))
    return vertices[k:] + vertices[:k]


def cycles(vertices):
    vertices = tuple(sorted(vertices))
    return tuple((vertices[0],) + rest for rest in permutations(vertices[1:]))


def pair(a, b):
    return tuple(sorted((a, b)))


def matching_pairs(vertices):
    a, b, c, d = sorted(vertices)
    return tuple(sorted((tuple(sorted((pair(a, b), pair(c, d)))),
                         tuple(sorted((pair(a, c), pair(b, d)))),
                         tuple(sorted((pair(a, d), pair(b, c)))))))


def cycle_edges(cycle):
    return {pair(cycle[i], cycle[(i + 1) % len(cycle)])
            for i in range(len(cycle))}


targets = []
for root in V:
    remaining = tuple(x for x in V if x != root)
    targets.extend(('D', root, matching) for matching in matching_pairs(remaining))
    targets.extend(('V', root, cycle) for cycle in cycles(remaining))
targets = tuple(sorted(targets))

sources = []
adj = {}
for cycle in cycles(V):
    source = ('P', cycle)
    sources.append(source)
    local = set()
    for i, root in enumerate(cycle):
        tail = cycle[i + 1:] + cycle[:i]
        local.add(('D', root, tuple(sorted((pair(*tail[:2]), pair(*tail[2:]))))))
        local.add(('V', root, directed_cycle(tail)))
    adj[source] = tuple(sorted(local))

for triangle_vertices in combinations(V, 3):
    old_pair = tuple(x for x in V if x not in triangle_vertices)
    for triangle in cycles(triangle_vertices):
        source = ('B', triangle, old_pair)
        sources.append(source)
        local = set()
        for root in triangle:
            remaining_triangle = tuple(x for x in triangle if x != root)
            two_edges = {pair(*remaining_triangle), pair(*old_pair)}
            local.add(('D', root, tuple(sorted(two_edges))))
            # Independent forward construction: among actual directed C4s,
            # keep those containing the two surviving matching edges.
            for out_cycle in cycles(tuple(x for x in V if x != root)):
                if two_edges <= cycle_edges(out_cycle):
                    local.add(('V', root, out_cycle))
        adj[source] = tuple(sorted(local))
sources = tuple(sorted(sources))
assert all(set(adj[s]) <= set(targets) for s in sources)

pred = {t: tuple(s for s in sources if t in adj[s]) for t in targets}
degree = {(kind, t): sum(s[0] == kind for s in pred[t])
          for kind in ('P', 'B') for t in targets}


def leave_one_matching(omitted):
    target_owner = {}

    def augment(source, visited):
        for target in adj[source]:
            if target == omitted or target in visited:
                continue
            visited.add(target)
            previous = target_owner.get(target)
            if previous is None or augment(previous, visited):
                target_owner[target] = source
                return True
        return False

    for source in sources:
        assert augment(source, set()), (source, omitted)
    result = {source: target for target, source in target_owner.items()}
    assert set(result) == set(sources)
    assert omitted not in target_owner
    assert len(target_owner) == 44
    assert all(result[s] in adj[s] for s in sources)
    return result


def mixture(occupation, matchings):
    h = {t: occupation.get(t, Q(0)) for t in targets}
    total = sum(h.values())
    assert Q(0) <= total <= Q(1)
    probabilities = {t: h[t] + (1-total)/len(targets) for t in targets}
    assert sum(probabilities.values()) == 1
    table = defaultdict(Q)
    for omitted, matching in matchings.items():
        for source, target in matching.items():
            table[source, target] += probabilities[omitted]
    rows = {s: sum(table[s, t] for t in targets) for s in sources}
    columns = {t: sum(table[s, t] for s in sources) for t in targets}
    assert set(rows.values()) == {Q(1)}
    assert all(columns[t] == 1-probabilities[t] for t in targets)
    assert all(columns[t] + h[t] <= 1 for t in targets)
    return rows, columns, probabilities


def exact_maxflow(occupation):
    """Capacitated matching, exact arithmetic, independently checks a failed cut."""
    cap = defaultdict(Q)
    graph = defaultdict(set)

    def edge(u, v, capacity):
        cap[u, v] += capacity
        graph[u].add(v)
        graph[v].add(u)

    start, finish = ('start',), ('finish',)
    for i, source in enumerate(sources):
        s = ('source', i)
        edge(start, s, Q(1))
        for target in adj[source]:
            edge(s, ('target', targets.index(target)), Q(1))
    for j, target in enumerate(targets):
        edge(('target', j), finish, 1-occupation.get(target, Q(0)))
    total = Q(0)
    while True:
        parent = {start: None}
        queue = deque([start])
        while queue and finish not in parent:
            current = queue.popleft()
            for nxt in sorted(graph[current]):
                if nxt not in parent and cap[current, nxt] > 0:
                    parent[nxt] = current
                    queue.append(nxt)
        if finish not in parent:
            return total
        path = []
        cursor = finish
        while parent[cursor] is not None:
            path.append((parent[cursor], cursor))
            cursor = parent[cursor]
        amount = min(cap[e] for e in path)
        for u, v in path:
            cap[u, v] -= amount
            cap[v, u] += amount
        total += amount


def fixed_p_rule(occupation):
    p_table = defaultdict(Q)
    p_rows_before_normalizing = {}
    for source in sources:
        if source[0] != 'P':
            continue
        raw = {t: (1-occupation.get(t, Q(0)))/degree['P', t]
               for t in adj[source]}
        norm = sum(raw.values())
        p_rows_before_normalizing[source] = norm
        assert norm >= 1
        for target, value in raw.items():
            p_table[source, target] = value/norm
    residual = {t: 1-occupation.get(t, Q(0))
                   -sum(p_table[s, t] for s in sources if s[0] == 'P')
                for t in targets}
    assert min(residual.values()) >= 0
    b_rows = {s: sum(residual[t]/degree['B', t] for t in adj[s])
              for s in sources if s[0] == 'B'}
    return p_rows_before_normalizing, b_rows


def check_partial_release():
    """Abstract table control only, expressly not an ambient graph example.

    Includes two old rows sharing one alternative, two modern whole rows
    having nonlocal mass, and a retained outside row. Modern occupation on
    alternative columns is included in c_Z before the modern deletion.
    """
    f = {
        'o1': {'l11': Q(1, 2), 'l21': Q(1, 4), 'a1': Q(1, 4)},
        'o2': {'l12': Q(1, 3), 'l22': Q(1, 3), 'a1': Q(1, 3)},
        'm1': {'l11': Q(1, 4), 'a2': Q(3, 4)},
        'm2': {'l22': Q(1, 4), 'a3': Q(3, 4)},
        'w': {'l11': Q(1, 4), 'a1': Q(1, 4),
              'a2': Q(1, 4), 'a3': Q(1, 4)},
    }
    old = ('o1', 'o2')
    modern = ('m1', 'm2')
    pools = ({'l11', 'l12'}, {'l21', 'l22'})
    alternatives = {'o1': {'a1', 'a2'}, 'o2': {'a1', 'a3'}}
    all_targets = set().union(*(set(row) for row in f.values()))

    def col(table, target):
        return sum(row.get(target, Q(0)) for row in table.values())

    assert all(sum(row.values()) == 1 for row in f.values())
    assert all(col(f, t) <= 1 for t in all_targets)
    alt_targets = set().union(*alternatives.values())
    capacity = {t: 1-sum(f[u].get(t, Q(0)) for u in f if u not in old)
                for t in alt_targets}
    inv = {t: sum(t in alternatives[o] for o in old) for t in alt_targets}
    raw = {o: {t: capacity[t]/inv[t] for t in alternatives[o]} for o in old}
    totals = {o: sum(raw[o].values()) for o in old}
    irow = {o: sum(f[o].get(t, Q(0)) for pool in pools for t in pool)
            for o in old}
    brow = {o: 1-irow[o] for o in old}
    assert all(totals[o] >= brow[o] for o in old)
    delta = {o: max(Q(0), 1-totals[o]) for o in old}
    release = {o: irow[o]-delta[o] for o in old}
    p = {(o, j): sum(f[o].get(t, Q(0)) for t in pool)/irow[o]
         for o in old for j, pool in enumerate(pools)}
    assert all(sum(p[o, j] for j in range(len(pools))) <= 1 for o in old)

    after_old = {s: dict(row) for s, row in f.items()}
    for o in old:
        after_old[o] = {t: value/max(Q(1), totals[o]) for t, value in raw[o].items()}
        for pool in pools:
            for t in pool:
                if t in f[o]:
                    after_old[o][t] = f[o][t]*delta[o]/irow[o]
    assert all(sum(row.values()) == 1 for row in after_old.values())
    assert all(col(after_old, t) <= 1 for t in all_targets)
    after_modern = {s: row for s, row in after_old.items() if s not in modern}
    old_h = [sum(f[s].get(t, Q(0)) for s in f if s not in modern for t in pool)
             for pool in pools]
    new_h = [sum(col(after_modern, t) for t in pool) for pool in pools]
    predicted = [old_h[j]-sum(release[o]*p[o, j] for o in old)
                 for j in range(len(pools))]
    assert new_h == predicted
    assert old_h == [Q(13, 12), Q(7, 12)]
    assert new_h == [Q(47, 48), Q(25, 48)]
    assert all(x <= 1 for x in new_h)
    assert capacity == {'a1': Q(3, 4), 'a2': Q(0), 'a3': Q(0)}
    assert col(after_old, 'a2') - col(after_modern, 'a2') == Q(3, 4)
    assert col(after_old, 'a3') - col(after_modern, 'a3') == Q(3, 4)
    print('partial model: c_Z=' + repr({t: str(capacity[t]) for t in sorted(capacity)}))
    print('partial model: R=' + repr({o: str(totals[o]) for o in old})
          + ', current non-I b=' + repr({o: str(brow[o]) for o in old}))
    print('partial model: released I=' + repr({o: str(release[o]) for o in old}))
    print('partial model: H=' + repr(list(map(str, old_h)))
          + ', H_after=' + repr(list(map(str, new_h))))
    print('partial model: modern nonlocal mass freed: a2=3/4, a3=3/4')
    print('partial model: all retained rows=1; shared alternative a1 load=1')
    # Boundary cases of the one-row formula, no graph interpretation.
    cases = ((Q(0), Q(1)), (Q(1), Q(0)), (Q(3, 5), Q(7, 5)))
    for i, r in cases:
        assert r >= 1-i
        d = max(Q(0), 1-r)
        assert min(Q(1), r)+d == 1
        assert Q(0) <= d <= i
    assert max(Q(0), 1-Q(1, 2)) > Q(1, 4)
    print('partial boundaries: i=0, R=0, R>1 checked; violating R>=b can increase I')


def main():
    for relative in ('cut_extension/frozen-v1/MIXED_FIBER_TOTAL_BUDGET.author.md',
                     'cut_extension/MIXED_FIBER_TOTAL_BUDGET.author.md'):
        print('input sha256 ' + sha256((ROOT/relative).read_bytes()).hexdigest() + ' ' + relative)
    print('scope: one fixed K5 incidence graph; no ambient graph enumeration; no old diagnostic rerun')
    print('source counts ' + repr(dict(Counter(s[0] for s in sources))))
    print('target counts ' + repr(dict(Counter(t[0] for t in targets))))
    assert Counter(s[0] for s in sources) == {'P': 24, 'B': 20}
    assert Counter(t[0] for t in targets) == {'D': 15, 'V': 30}
    for source_kind, target_kind, expected in (('P', 'D', 8), ('P', 'V', 4),
                                               ('B', 'D', 4), ('B', 'V', 8)):
        observed = sorted({degree[source_kind, t] for t in targets if t[0] == target_kind})
        assert observed == [expected]
        print('inverse degrees ' + source_kind + '->' + target_kind + ': ' + repr(observed))
    g0 = defaultdict(Q)
    for source in sources:
        raw = {t: Q(1, degree[source[0], t]) for t in adj[source]}
        norm = sum(raw.values())
        assert norm == (Q(15, 8) if source[0] == 'P' else Q(9, 4))
        for t, value in raw.items():
            g0[source, t] = value/norm
    g0rows = {s: sum(g0[s, t] for t in targets) for s in sources}
    g0cols = {t: sum(g0[s, t] for s in sources) for t in targets}
    assert set(g0rows.values()) == {Q(1)}
    assert set(g0cols.values()) == {Q(44, 45)}
    print('g0: all 44 source rows=1; all 45 actual column loads=44/45')
    matchings = {t: leave_one_matching(t) for t in targets}
    print('leave-one-target matchings: 45/45 cover all 44 sources and use 44 distinct actual targets')
    d0 = next(t for t in targets if t[0] == 'D')
    v0 = next(t for t in targets if t[0] == 'V')
    vlast = next(t for t in reversed(targets) if t[0] == 'V')
    cases = [('zero', {}), ('D_one_third', {d0: Q(1, 3)}),
             ('D_one', {d0: Q(1)}), ('V_one', {v0: Q(1)}),
             ('mixed_nonuniform_one', {d0: Q(1, 2), v0: Q(1, 3), vlast: Q(1, 6)})]
    for name, occupation in cases:
        _, cols, probs = mixture(occupation, matchings)
        final_loads = [cols[t]+occupation.get(t, Q(0)) for t in targets]
        print('mixture ' + name + ': H=' + str(sum(occupation.values()))
              + '; final column range=' + str(min(final_loads)) + '..' + str(max(final_loads)))
    failed_occupation = {d0: Q(2, 3), v0: Q(2, 3)}
    maxflow = exact_maxflow(failed_occupation)
    assert maxflow == Q(131, 3) < 44
    print('H=4/3 control: exact maxflow=' + str(maxflow) + '; full-set shortfall=' + str(44-maxflow))
    impacted_p = {s for s in pred[d0] if s[0] == 'P'}
    assert len(impacted_p) == 8
    witness_b = next(s for s in pred[d0] if s[0] == 'B')
    overlaps = Counter((t[0], len(impacted_p.intersection(pred[t])), degree['P', t])
                       for t in adj[witness_b] if t != d0)
    assert overlaps == {('D', 4, 8): 2, ('V', 2, 4): 12}
    print('single-D witness other-target overlap counts ' + repr(dict(sorted(overlaps.items()))))
    for lam in (Q(0), Q(1, 3), Q(1)):
        raw_p, b_rows = fixed_p_rule({d0: lam})
        formula = (945-208*lam+15*lam*lam)/(60*(15-lam))
        assert b_rows[witness_b] == formula
        assert {raw_p[s] for s in impacted_p} == {(15-lam)/8}
        assert {raw_p[s] for s in raw_p if s not in impacted_p} == {Q(15, 8)}
        print('fixed-P lambda=' + str(lam) + ': witness Lambda=' + str(b_rows[witness_b])
              + '; all-B Lambda histogram=' + repr({str(k): v for k, v in sorted(Counter(b_rows.values()).items())}))
    check_partial_release()
    print('RESULT: all independent assertions satisfied within stated diagnostic scope')


if __name__ == '__main__':
    main()
