#!/usr/bin/env python3
"""Independent verification of one fixed twelve-vertex core incidence lemma."""
from itertools import combinations
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[5]
EXPECTED="63238ee48cd3afa58cefbc928f58286eb3b439906d78ce2d2ff26aaca4ed2acb"
E={tuple(sorted(e)) for e in ((0,1),(1,2),(2,3),(3,4),
    (4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
    (5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10))}
V=set(range(12))


def adjacent(a,b):
    return tuple(sorted((a,b))) in E


def main():
    p=ROOT/'audit/narayanan01/round53/root_classification/DRAFT_GENERAL_SHORT_CLASSIFICATION.md'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==EXPECTED
    triangles=[q for q in combinations(range(12),3) if all(adjacent(*p) for p in combinations(q,2))]
    expected=[(0,6,8),(0,6,10),(0,10,11),(4,5,7),(4,7,9),(5,6,8),(5,7,8)]
    assert triangles==expected
    rows=[]
    for q in triangles:
        ext=V-set(q)
        degrees={u:sum(adjacent(v,u) for v in q) for u in sorted(ext)}
        nonzero={u:d for u,d in degrees.items() if d}
        total=sum(degrees.values())
        choices=[(sum(degrees[u] for u in W),W) for W in combinations(sorted(ext),4)]
        maximum=max(n for n,_ in choices)
        assert total<=7 and maximum<=6
        if total==7:
            assert len(nonzero)==5
        rows.append({'triangle':q,'external_incidence_by_vertex':degrees,'total_external_incidence':total,
                     'external_neighbor_union':sorted(nonzero),'max_incidence_on_any_four_external_core_vertices':maximum,
                     'one_maximizer':next(W for n,W in choices if n==maximum),
                     'checked_four_vertex_sets':len(choices)})
    assert [r['total_external_incidence'] for r in rows]==[7,7,6,7,5,7,7]
    print(json.dumps({'draft_sha256':EXPECTED,'fixed_vertices':list(range(12)),
        'fixed_F_edges':sorted(E),'triangle_count':len(triangles),'triangles':rows,
        'core_triangle_subsets_examined':220,'four_vertex_subsets_examined':sum(r['checked_four_vertex_sets'] for r in rows),
        'varied_graph_orders':False,'varied_long_lengths':False,
        'proof_use':'The core is fixed. For b=4 use incidence<=6; for b>=5 use total<=7. Ordinary endpoints add no missing cross pair.'},indent=2))


if __name__=='__main__':
    main()
