#!/usr/bin/env python3
"""Small exact checks of the review's fixed support and scalar claims.

This is not a graph-order sweep or a substitute for the analytic review.
It independently transcribes only the stated 12-core adjacency list.
"""
import json
from fractions import Fraction as F
from pathlib import Path

edges = {tuple(sorted(e)) for e in [
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
    (4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
    (5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)]}
def adj(a,b):
    return tuple(sorted((a,b))) in edges

fixed_tests = []
for retained, path in [(((0,8),(7,9)), (0,8,7,9)),
                       (((5,6),(7,9)), (6,5,7,9))]:
    endpoint_set = {path[0], path[-1]}
    candidates = [v for v in range(12) if v not in path and
                  {a for a in path if adj(v,a)} == endpoint_set]
    assert candidates == [10]
    actual_edges = [list(e) for e in sorted(edges) if set(e) <= set(path)]
    assert {tuple(sorted(e)) for e in zip(path, path[1:])} == {tuple(e) for e in actual_edges}
    fixed_tests.append({'retained_matching': retained, 'induced_path': path,
                        'induced_edges': actual_edges, 'all_core_closing_roots': candidates})
assert all(adj(a,b) for a,b in [(0,6),(6,8),(8,0)])

lam = 128
kappa = F(6*lam-78, 5*lam)
a = F(8,lam-25)
cap = (1+a)/kappa
assert kappa == F(69,64) and a == F(8,103)
assert cap == F(2368,2369)
assert 1-cap == F(1,2369)
assert max(i*j for i in range(13) for j in range(13-i)) == 36
# Polynomial numerator for the same sufficient inequality at lambda=128+u.
# lambda^2 - 143 lambda +1950 = u^2 +113u +30.
assert 128**2-143*128+1950 == 30
assert 2*128-143 == 113

result = {'fixed_support_checks': fixed_tests,
          'remaining_matching_08_56_contains_triangle': [0,6,8],
          'lambda': lam, 'kappa': str(kappa), 'a': str(a),
          'full_receiving_column_cap': str(cap), 'uniform_remaining_margin': str(1-cap),
          'max_missing_core_cross_pairs': 36,
          'lambda_128_plus_u_margin_numerator_coefficients': [1,113,30],
          'scope': 'Exact fixed-core transcription and rational checks, not all-graph verification.'}
out=Path(__file__).resolve().parent
(out/'constant_and_support_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
