#!/usr/bin/env python3
"""Named R50 local identity audit only: 36 prescribed type pairs.

No graph-size sweep, flow optimization, or auxiliary-theorem extrapolation.
The output checks the finite matching algebra used in the separate proof.
"""
from itertools import combinations
from pathlib import Path
import hashlib
import json


def e(a, b):
    return tuple(sorted((a, b)))


core_edges = {e(a, b) for a, b in [
    (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
    (4, 5), (5, 6), (6, 0), (4, 7), (7, 8), (8, 0),
    (4, 9), (9, 10), (10, 0), (5, 8), (7, 9),
    (6, 10), (5, 7), (6, 8),
]}
types = {
    'U9': (9, e(4, 5), e(6, 10)),
    'U10': (10, e(5, 6), e(4, 9)),
    'V7': (7, e(5, 6), e(9, 10)),
    'V9': (9, e(5, 7), e(6, 10)),
    'T9': (9, e(7, 8), e(0, 10)),
    'T10': (10, e(0, 8), e(7, 9)),
    'W6': (6, e(7, 8), e(9, 10)),
    'W8': (8, e(6, 10), e(7, 9)),
    'V10': (10, e(5, 6), e(7, 9)),
}

records = []
survivors = []
for left, right in combinations(types, 2):
    lr, lb, lc = types[left]
    rr, rb, rc = types[right]
    dl, dr = {lb, lc}, {rb, rc}
    union = dl | dr
    root_conflicts = []
    if lr in {v for edge in dr for v in edge}:
        root_conflicts.append({'root_of': left, 'in_matching_of': right, 'vertex': lr})
    if rr in {v for edge in dl for v in edge}:
        root_conflicts.append({'root_of': right, 'in_matching_of': left, 'vertex': rr})
    crossing = [[list(a), list(b)] for a, b in combinations(sorted(union), 2)
                if set(a) & set(b)]
    admissible_matching = not root_conflicts and not crossing and len(union) <= 3
    if admissible_matching:
        survivors.append([left, right])
    records.append({'types': [left, right], 'D_left': sorted(dl), 'D_right': sorted(dr),
                    'union': sorted(union), 'root_conflicts': root_conflicts,
                    'intersecting_distinct_edges': crossing,
                    'survives_necessary_matching_root_tests': admissible_matching})

assert len(records) == 36
assert survivors == [['T10', 'V10']]
coupled_matching = {e(0, 8), e(5, 6), e(7, 9)}
core_neighbors_10 = {v for v in range(11) if e(10, v) in core_edges}
assert core_neighbors_10 == {0, 6, 9}
assert core_neighbors_10 <= {v for edge in coupled_matching for v in edge}
v10_D = {e(5, 6), e(7, 9)}
weak_v10 = core_neighbors_10 - {v for edge in v10_D for v in edge}
assert weak_v10 == {0}
assert {v for v in (5, 6) if e(0, v) in core_edges} == {6}

# An ordinary vertex is F-adjacent to every core vertex and other ordinary
# vertices. These two fixed symbols demonstrate literal edge distinctness.
ordinary_x, ordinary_y = 11, 12
def adjacent(a, b):
    return a != b and ((a >= 11 or b >= 11) or e(a, b) in core_edges)

actual_degrees = {}
for name, pair in [('T10_pool_borrow', e(5, 6)),
                   ('V10_pool_borrow', e(0, 8)),
                   ('shared_exit_borrow', e(7, 9))]:
    a, b = pair
    patterns = [((ordinary_x, a), (ordinary_y, b)),
                ((ordinary_x, b), (ordinary_y, a))]
    degree = 2 * sum(all(adjacent(u, v) for u, v in p) for p in patterns)
    assert degree == 4
    actual_degrees[name] = {'pair': pair, 'legal_patterns': patterns,
                            'two_orientations_per_pattern': True, 'degree': degree}

root10_pools = {'U10': {e(4, 9), e(5, 6)}, 'T10': {e(0, 8), e(7, 9)},
                'V10': {e(5, 6), e(7, 9)}, 'W10': {e(6, 8), e(7, 9)}}
coupled_target_matching = {e(0, 8), e(5, 6)}
assert all(coupled_target_matching != D for D in root10_pools.values())
support = {10, 0, 8, 5, 6}
induced_edges = sorted(edge for edge in core_edges if set(edge) <= support)
assert len(induced_edges) == 7
assert e(0, 6) in induced_edges
assert e(6, 8) in induced_edges

result = {
    'scope': '36 fixed pairs and prescribed local edge/identity checks only',
    'pair_records': records,
    'unique_matching_compatible_pair': survivors[0],
    'forced_coupled_matching': sorted(coupled_matching),
    'root10_core_neighbors': sorted(core_neighbors_10),
    'V10_possible_weak_neighbors': sorted(weak_v10),
    'coupled_actual_local_degrees': actual_degrees,
    'coupled_target_matching': sorted(coupled_target_matching),
    'coupled_target_reconstructed_support_edges': induced_edges,
    'coupled_target_is_a_root10_pool': False,
}
base = Path(__file__).resolve().parent
(base / 'geometry_checks.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'pairs_checked': len(records), 'matching_compatible_pairs': survivors,
                  'coupled_degrees': {k: v['degree'] for k,v in actual_degrees.items()},
                  'coupled_output_support_edge_count': len(induced_edges)}, indent=2))
