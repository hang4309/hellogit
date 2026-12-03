"""Reproduce the existing Issue #26 example; no graph-order enumeration."""
from fractions import Fraction
from itertools import combinations
import json

from check_k4_local import cycle, edge, forward, qualification


def main():
    odd = (tuple(range(5)),) + tuple(tuple(range(11 + 5*i, 16 + 5*i)) for i in range(4))
    matching = ((5, 6), (7, 8), (9, 10))
    points = {x for p in matching for x in p}
    F = set(matching)
    F.add((8, 9))
    for Q in odd:
        F.update(edge(Q[j], Q[(j+1) % len(Q)]) for j in range(len(Q)))
        F.update(edge(x, y) for x in Q for y in points)
    F.remove((0, 8))
    F.remove((0, 9))
    outputs, degrees = forward(odd, (), matching, F)
    K, r = qualification(odd, (), matching, F)
    w = Fraction(1, 12)
    W = len(outputs) * w
    collisions = []
    for t in outputs:
        v, retained, evens, pairs = t
        U = {v} | {x for p in pairs for x in p}
        # On this example, checking induced degree 2 plus connectedness
        # recovers the C5; explicitly verify its ordered alternating pairs.
        adj = {x: {y for y in U if y != x and edge(x, y) in F} for x in U}
        if not all(len(adj[x]) == 2 for x in U):
            continue
        path = [v]
        nxt = min(adj[v])
        while nxt != v:
            assert nxt not in path
            path.append(nxt)
            nxt = next(y for y in adj[nxt] if y != path[-2])
        if set(path) != U:
            continue
        expected_pairs = tuple(sorted(edge(path[j], path[j+1]) for j in range(1, len(path), 2)))
        if pairs != expected_pairs:
            continue
        assert tuple(sorted(U)) < min(tuple(sorted(Q)) for Q in retained)
        assert v == 0 and U == {0, 7, 8, 9, 10}
        assert tuple(sorted(pairs)) == ((7, 8), (9, 10))
        assert len(evens) == 1 and len(evens[0]) == 6
        collisions.append(t)
    assert degrees == [52, 60, 60, 60, 60]
    assert r == [2, 0, 0, 0, 0]
    assert W == K == Fraction(73, 3)
    assert len(collisions) == 4
    B_s = len(collisions) * w
    result = {
        "scope": "Existing Issue #26 old ROUND21 I row, not a ROUND25 source",
        "n": 31, "old_odd_lengths": [5]*5, "old_domino_count": 3,
        "channel_G_cross_edges": r, "channel_actual_degrees": degrees,
        "old_K": str(K), "old_W": str(W), "W_minus_K": str(W-K),
        "true_collision_edges": len(collisions), "collision_mass": str(B_s),
        "zero_domino_inverse_odd_lengths": [5]*5,
        "zero_domino_inverse_even_lengths": [6],
        "zero_domino_inverse_domino_count": 0,
        "round27_loss": str(Fraction(2, 5)*B_s),
        "old_surplus": str(W-1),
        "conclusion": "Refutes W-K>=B_s, but does not fail the ROUND27 row test."
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
