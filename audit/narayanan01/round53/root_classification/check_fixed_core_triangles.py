#!/usr/bin/env python3
"""Exact twelve-core table only; no graph-order or long-length enumeration."""
from itertools import combinations
from pathlib import Path
import hashlib
import json


def edge(a, b):
    return tuple(sorted((a, b)))


CORE_EDGES = {
    (0, 1), (1, 2), (2, 3), (3, 4),
    (4, 5), (5, 6), (0, 6),
    (4, 7), (7, 8), (0, 8),
    (4, 9), (9, 10), (0, 10),
    (5, 8), (7, 9), (6, 10), (5, 7), (6, 8),
    (0, 11), (5, 11), (10, 11),
}
EXPECTED = [(0, 6, 8), (0, 6, 10), (0, 10, 11),
            (4, 5, 7), (4, 7, 9), (5, 6, 8), (5, 7, 8)]


def main():
    neighbors = {
        v: {u for u in range(12) if u != v and edge(u, v) in CORE_EDGES}
        for v in range(12)
    }
    triangles = [q for q in combinations(range(12), 3)
                 if all(edge(a, b) in CORE_EDGES for a, b in combinations(q, 2))]
    assert triangles == EXPECTED
    rows = []
    for q in triangles:
        outside = {v: sorted(neighbors[v] - set(q)) for v in q}
        total = sum(map(len, outside.values()))
        union = set().union(*(set(a) for a in outside.values()))
        assert total <= 7
        assert total <= 6 or len(union) >= 5
        rows.append({
            'triangle': q,
            'core_degrees': [len(neighbors[v]) for v in q],
            'external_neighbors': outside,
            'total_external_incidence': total,
            'external_vertex_union': sorted(union),
            'reason_any_four_core_vertices_meet_at_most_six_incidences':
                'total external incidence <= 6' if total <= 6 else
                'seven incidences use at least five vertices; any four omit at least one',
        })
    result = {
        'scope': 'One fixed twelve-vertex R50+x core. No q, n, or e sweep.',
        'edges': sorted(CORE_EDGES),
        'neighbors': {v: sorted(ns) for v, ns in neighbors.items()},
        'triangles': rows,
        'all_core_triangle_total_external_incidence_bound': 7,
        'all_core_triangle_four_vertex_incidence_bound': 6,
        'analytical_use': (
            'For a short pool inverse with three core Q vertices and m>=3, '
            'matching core count b>=2m-2. If m=3,b=4, r>=12-6=6; '
            'if m=3,b>=5, r>=15-7=8; if m>=4, r>=6m-13. '
            'For actual two-circle A>1 every resulting original K is <1.'
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
