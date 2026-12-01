#!/usr/bin/env python3
"""Independent review code; deliberately does not import the author's program.

Configurations are partial permutations recorded as successor tuples, plus an
ordered path. Covers are enumerated by injective row assignments on each subset.
The permanent is computed independently by subset DP; small cases also use the
literal defining sum over all permutations. All simple odd cycles are enumerated,
not a cycle basis. This is diagnostic finite testing, not a theorem proof.
"""

import argparse
import hashlib
import itertools
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path


EXPECTED = {
    "complement_cycles_proof.md": "53a47da75d1e5ae57964682542df0e5c8c9d6d72e1ad00a4a95c52adca5790e7",
    "complement_cycles.py": "bbc75cb1a842f9b7927aaa1ff5ee998635d156e83e64c88c55b5f5301366470f",
}
BASE = Path("/workspace/scratch/3db789d8a59e")


def cycle_edges(vertices):
    return [(vertices[i], vertices[(i + 1) % len(vertices)]) for i in range(len(vertices))]


def adjacency(n, edges):
    answer = [set() for _ in range(n)]
    for a, b in edges:
        assert 0 <= a < n and 0 <= b < n and a != b
        answer[a].add(b)
        answer[b].add(a)
    return tuple(frozenset(a) for a in answer)


def odd_cycles(F):
    """Minimal start, and smaller second than last: one copy per undirected cycle."""
    answer = []
    n = len(F)
    for start in range(n):
        def dfs(path, used):
            u = path[-1]
            if len(path) >= 3 and len(path) % 2 and start in F[u] and path[1] < u:
                answer.append(tuple(path))
            for v in sorted(F[u]):
                if v > start and not (used >> v) & 1:
                    dfs(path + [v], used | (1 << v))
        dfs([start], 1 << start)
    return tuple(sorted(answer))


def cycles_of_successor(successor):
    remaining = {v for v, w in enumerate(successor) if w >= 0}
    cycles = []
    while remaining:
        start = min(remaining)
        path = [start]
        v = successor[start]
        while v != start:
            assert v in remaining and v not in path
            path.append(v)
            v = successor[v]
        remaining.difference_update(path)
        cycles.append(tuple(path))
    return tuple(cycles)


def partial_covers(F, mask):
    n = len(F)
    rows = [v for v in range(n) if (mask >> v) & 1]
    choices = {u: sorted(v for v in F[u] if (mask >> v) & 1) for u in rows}
    rows.sort(key=lambda u: (len(choices[u]), u))
    current = [-1] * n

    def rec(i, occupied):
        if i == len(rows):
            yield tuple(current)
            return
        u = rows[i]
        for v in choices[u]:
            if not (occupied >> v) & 1:
                current[u] = v
                yield from rec(i + 1, occupied | (1 << v))
                current[u] = -1

    yield from rec(0, 0)


def path_enumerator(F):
    @lru_cache(None)
    def paths(mask):
        if mask == 0:
            return ((),)
        answer = []
        for first in range(len(F)):
            if (mask >> first) & 1:
                for tail in paths(mask ^ (1 << first)):
                    if not tail or tail[0] not in F[first]:
                        answer.append((first,) + tail)
        return tuple(answer)
    return paths


def permanent_subset_dp(F):
    n = len(F)
    count = [0] * (1 << n)
    count[0] = 1
    for used in range(1 << n):
        row = used.bit_count()
        if row == n:
            continue
        for column in range(n):
            if not (used >> column) & 1 and column not in F[row]:
                count[used | (1 << column)] += count[used]
    return count[-1]


def literal_counts(F):
    p = h = 0
    for ordering in itertools.permutations(range(len(F))):
        p += all(v not in F[u] for u, v in enumerate(ordering))
        h += all(v not in F[u] for u, v in zip(ordering, ordering[1:]))
    return p, h


def eligible(Q, P, F):
    return sorted(v for v in Q if not P or v not in F[P[0]])


def forward(config, F, catalogue):
    successor, P = config
    odd = [c for c in cycles_of_successor(successor) if len(c) % 2]
    assert odd
    Qdir = min(odd, key=lambda q: (q[0], q))
    # Every directed cycle above starts at its smallest vertex.
    epsilon = int(Qdir[1] > Qdir[-1])
    E = eligible(Qdir, P, F)
    assert len(E) >= 2, ("insufficient eligible vertices", Qdir, P, E)
    chosen = E[epsilon]
    # Follow the actual directed cycle after deleting chosen, avoiding sorting.
    even_path = []
    cursor = successor[chosen]
    while cursor != chosen:
        even_path.append(cursor)
        cursor = successor[cursor]
    assert len(even_path) % 2 == 0
    result = list(successor)
    result[chosen] = -1
    for a, b in zip(even_path[::2], even_path[1::2]):
        result[a], result[b] = b, a
    return tuple(result), (chosen,) + P


def inverse(output, F, catalogue):
    successor, Pprime = output
    assert Pprime
    v, P = Pprime[0], Pprime[1:]
    candidates = [Q for Q in catalogue if v in Q]
    assert len(candidates) == 1
    Qzero = candidates[0]
    E = eligible(Qzero, P, F)
    assert v in E[:2]
    epsilon = E.index(v)
    directed = Qzero if epsilon == 0 else (Qzero[0],) + tuple(reversed(Qzero[1:]))
    result = list(successor)
    for u in Qzero:
        if u != v:
            assert result[u] in Qzero and result[result[u]] == u
    for a, b in zip(directed, directed[1:] + directed[:1]):
        result[a] = b
    return tuple(result), P


def validate(config, F):
    successor, P = config
    n = len(F)
    covered = {u for u, v in enumerate(successor) if v >= 0}
    assert covered == {v for v in successor if v >= 0}
    assert len({v for v in successor if v >= 0}) == len(covered)
    assert all(v in F[u] for u, v in enumerate(successor) if v >= 0)
    assert len(P) == len(set(P)) and set(P).isdisjoint(covered)
    assert covered | set(P) == set(range(n))
    assert all(v not in F[u] for u, v in zip(P, P[1:]))
    return len(covered)


def bipartite(F):
    color = {}
    for s in range(len(F)):
        if s in color:
            continue
        color[s] = 0
        todo = [s]
        while todo:
            u = todo.pop()
            for v in F[u]:
                if v in color and color[v] == color[u]:
                    return False
                if v not in color:
                    color[v] = color[u] ^ 1
                    todo.append(v)
    return True


def check_case(name, n, edges, in_class=True):
    F = adjacency(n, edges)
    catalogue = odd_cycles(F)
    condition = all(set(q).isdisjoint(r) for q, r in itertools.combinations(catalogue, 2))
    assert condition == in_class
    allmask = (1 << n) - 1
    paths = path_enumerator(F)
    H = len(paths(allmask))
    per = permanent_subset_dp(F)
    if n <= 7:
        assert literal_counts(F) == (per, H)
    counts = Counter()
    images = {}
    shapes = Counter()
    for mask in range(1 << n):
        for successor in partial_covers(F, mask):
            for P in paths(allmask ^ mask):
                config = successor, P
                size = validate(config, F)
                assert size == mask.bit_count()
                if mask == 0:
                    counts['empty_cover'] += 1
                elif size % 2 == 0:
                    counts['positive_nonempty'] += 1
                else:
                    counts['negative'] += 1
                    odd_count = sum(len(c) % 2 for c in cycles_of_successor(successor))
                    shapes[f'negative_with_{odd_count}_odd_cycles'] += 1
                    if not P:
                        shapes['negative_empty_path'] += 1
                    if condition:
                        output = forward(config, F, catalogue)
                        output_size = validate(output, F)
                        assert output_size > 0 and output_size % 2 == 0
                        assert output_size == size - 1
                        assert output not in images or images[output] == config
                        images[output] = config
                        assert inverse(output, F, catalogue) == config
    assert counts['empty_cover'] == H
    assert H + counts['positive_nonempty'] - counts['negative'] == per
    if condition:
        assert len(images) == counts['negative']
        assert per >= H
    is_bipartite = bipartite(F)
    if is_bipartite:
        assert counts['negative'] == 0
        assert (per == H) == (len(edges) == 0)
        if edges:
            unmatched = set(range(n))
            matching = []
            for a, b in sorted({tuple(sorted(e)) for e in edges}):
                if a in unmatched and b in unmatched:
                    matching.append((a, b))
                    unmatched.difference_update((a, b))
            assert matching
            assert all(b not in F[a] for a, b in itertools.combinations(unmatched, 2))
    return {'name': name, 'n': n, 'odd_cycles': [list(q) for q in catalogue],
            'in_class': condition, 'bipartite': is_bipartite, 'per': per, 'H': H,
            'positive_nonempty': counts['positive_nonempty'], 'negative': counts['negative'],
            'distinct_images_checked': len(images), 'negative_shapes': dict(shapes)}


def scope_attacks():
    results = []
    F = adjacency(4, list(itertools.combinations(range(4), 2)))
    assert eligible((0, 1, 2), (3,), F) == []
    results.append({'name': 'K4_endpoint_failure', 'Q': [0, 1, 2], 'P': [3], 'eligible': []})
    F = adjacency(4, [(a,b) for a,b in itertools.combinations(range(4), 2) if (a,b)!=(2,3)])
    assert eligible((0, 1, 2), (3,), F) == [2]
    results.append({'name': 'diamond_one_endpoint_failure', 'Q': [0, 1, 2], 'P': [3], 'eligible': [2]})
    F = adjacency(5, cycle_edges([0,1,2]) + cycle_edges([0,3,4]))
    catalogue = odd_cycles(F)
    a = ((1,2,0,4,3), ())  # (0 1 2)(3 4), empty path
    b = ((3,2,1,4,0), ())  # (0 3 4)(1 2), empty path
    validate(a,F); validate(b,F)
    first, second = forward(a,F,catalogue), forward(b,F,catalogue)
    assert first == second == ((-1,2,1,4,3),(0,))
    results.append({'name': 'bow_tie_collision_outside_domain', 'first': a, 'second': b, 'common_output': first})
    # No-go: enumerate all outputs permitted using only input-path edges on K3.
    allowed_union = set()
    for P in itertools.permutations(range(3)):
        path_edges = {frozenset(e) for e in zip(P,P[1:])}
        for sigma in itertools.permutations(range(3)):
            if all(u == v or frozenset((u,v)) in path_edges for u,v in enumerate(sigma)):
                allowed_union.add(sigma)
                assert all(sigma[sigma[u]] == u for u in range(3))
    assert len(allowed_union) == 4
    results.append({'name':'K3_path_edge_only_union', 'input_lists':6, 'possible_outputs':sorted(allowed_union)})
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default=str(Path(__file__).with_name('results.json')))
    args = parser.parse_args()
    hashes = {name: hashlib.sha256((BASE/'exploration_injection'/name).read_bytes()).hexdigest() for name in EXPECTED}
    assert hashes == EXPECTED
    cases = [
        ('n0',0,[]), ('n1',1,[]), ('n2_complete_G',2,[]), ('n2_one_F_edge',2,[(0,1)]),
        ('complete_G_n4',4,[]), ('triangle',3,cycle_edges([0,1,2])),
        ('C5_scrambled',5,cycle_edges([0,4,1,3,2])),
        ('C7_scrambled',7,cycle_edges([0,5,2,6,1,4,3])),
        ('triangle_with_leaf',4,cycle_edges([0,1,2])+[(0,3)]),
        ('C5_with_leaf',6,cycle_edges([0,4,1,3,2])+[(0,5)]),
        ('triangle_C4_common_vertex',6,cycle_edges([0,1,2])+cycle_edges([0,3,4,5])),
        ('triangle_plus_disjoint_C4',7,cycle_edges([0,1,2])+cycle_edges([3,4,5,6])),
        ('two_triangles_bridge',6,cycle_edges([0,1,2])+cycle_edges([3,4,5])+[(2,3)]),
        ('C3_plus_C5',8,cycle_edges([0,1,2])+cycle_edges([3,4,5,6,7])),
        ('three_triangles',9,cycle_edges([0,3,6])+cycle_edges([1,4,7])+cycle_edges([2,5,8])),
        ('three_triangles_bridges',9,cycle_edges([0,3,6])+cycle_edges([1,4,7])+cycle_edges([2,5,8])+[(6,1),(7,2)]),
        ('K2_3',5,[(a,b) for a in range(2) for b in range(2,5)]),
        ('C6',6,cycle_edges([0,1,2,3,4,5])),
        ('K4_outside_class',4,list(itertools.combinations(range(4),2)),False),
        ('bow_tie_outside_class',5,cycle_edges([0,1,2])+cycle_edges([0,3,4]),False),
    ]
    observations = []
    for case in cases:
        record = check_case(*case)
        observations.append(record)
        print(json.dumps(record,ensure_ascii=False),flush=True)
    attacks = scope_attacks()
    for attack in attacks:
        print(json.dumps(attack,ensure_ascii=False),flush=True)
    payload = {'frozen_hashes': hashes, 'cases': observations, 'scope_attacks': attacks,
               'finite_test_only': True, 'same_model_fresh_context_review': True,
               'author_program_imported_or_executed_by_this_file': False}
    Path(args.output).write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'cases':len(observations),
                      'negative_configurations_mapped':sum(x['distinct_images_checked'] for x in observations),
                      'result':'all independently implemented assertions passed'},ensure_ascii=False))


if __name__ == '__main__':
    main()
