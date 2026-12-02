#!/usr/bin/env python3
"""Narrow round-10 diagnostic checks, not an all-graph C >= H test.

No repository, Lean, CI, network, or permanent computation is performed.
The all-N result rests on the accompanying analytic proof. These finite checks
target event orientation, probability, compatible overlap, inverse conflicts,
the N=26 boundary, and the 7*N*d degree overcount.
"""
from fractions import Fraction
from itertools import permutations
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent


def canonical_events(n, edges):
    edges = sorted({tuple(sorted(e)) for e in edges})
    assert all(0 <= u < v < n for u, v in edges)
    return [(i, u, v) for i in range(n - 1)
            for a, b in edges for u, v in [(a, b), (b, a)]]


def matching(event):
    i, u, v = event
    return ((i, u), (i + 1, v))


def conflicts(a, b):
    return any((i == j and u != v) or (u == v and i != j)
               for i, u in matching(a) for j, v in matching(b))


def max_degree(n, edges):
    events = canonical_events(n, edges)
    by_domain, by_image = [set() for _ in range(n)], [set() for _ in range(n)]
    for k, event in enumerate(events):
        for i, u in matching(event):
            by_domain[i].add(k)
            by_image[u].add(k)
    degrees = []
    overdegrees = []
    for k, event in enumerate(events):
        i, u, v = event
        possible = (by_domain[i] | by_domain[i + 1] |
                    by_image[u] | by_image[v]) - {k}
        degrees.append(sum(conflicts(event, events[j]) for j in possible))
        overdegrees.append(len(possible))
    vertex_degrees = [0] * n
    for u, v in edges:
        vertex_degrees[u] += 1
        vertex_degrees[v] += 1
    d = max(vertex_degrees, default=0)
    observed = max(degrees, default=0)
    enlarged = max(overdegrees, default=0)
    assert len(events) == 2 * len(edges) * (n - 1)
    assert len(events) <= n * (n - 1) * d
    assert observed <= enlarged <= 7 * n * d
    return dict(N=n, m=len(edges), d=d, M=len(events),
                actual_max_conflict_degree=observed,
                overlap_supergraph_max_degree=enlarged,
                claimed_degree_bound=7 * n * d)


def exact_event_check(n, edges):
    events = canonical_events(n, edges)
    universe = list(permutations(range(n)))
    bad_edges = {frozenset(e) for e in edges}
    event_sets = [
        {k for k, perm in enumerate(universe)
         if perm[i] == u and perm[i + 1] == v}
        for i, u, v in events
    ]
    for a, occurrences in enumerate(event_sets):
        assert len(occurrences) == math.factorial(n - 2)
        assert Fraction(len(occurrences), len(universe)) == Fraction(1, n * (n - 1))
        for b in range(a + 1, len(events)):
            # Two partial injections have a common extension iff compatible.
            assert (not event_sets[a].isdisjoint(event_sets[b])) == (
                not conflicts(events[a], events[b]))
    good_by_events = set(range(len(universe))) - set().union(*event_sets)
    good_by_paths = {
        k for k, perm in enumerate(universe)
        if all(frozenset((perm[i], perm[i + 1])) not in bad_edges
               for i in range(n - 1))
    }
    assert good_by_events == good_by_paths
    result = max_degree(n, edges)
    result.update(permutations_enumerated=len(universe),
                  H_good_orders=len(good_by_events),
                  single_event_probability=str(Fraction(1, n * (n - 1))) if events else None)
    return result


def check_negative_dependency_small(n, edges):
    # Check every subset of true nonneighbors for each event in one small model.
    # This is a diagnostic for sign/complement conventions, not a theorem proof.
    events = canonical_events(n, edges)
    universe = list(permutations(range(n)))
    full = (1 << len(universe)) - 1
    masks = []
    for i, u, v in events:
        mask = 0
        for k, perm in enumerate(universe):
            if perm[i] == u and perm[i + 1] == v:
                mask |= 1 << k
        masks.append(mask)
    checked = 0
    for a in range(len(events)):
        nonneighbors = [b for b in range(len(events))
                        if a != b and not conflicts(events[a], events[b])]
        assert len(nonneighbors) <= 12
        for subset in range(1 << len(nonneighbors)):
            avoid = full
            for t, b in enumerate(nonneighbors):
                if subset >> t & 1:
                    avoid &= full ^ masks[b]
            denominator = avoid.bit_count()
            if denominator:
                numerator = (avoid & masks[a]).bit_count()
                assert numerator * n * (n - 1) <= denominator
                checked += 1
    return dict(N=n, m=len(edges), canonical_events=len(events),
                nonzero_conditionings_checked=checked)


def boundary_check(d, n):
    assert d >= 1 and n >= 24 * d + 2
    p = Fraction(1, n * (n - 1))
    x = 3 * p
    degree = 7 * n * d
    exponent_bound = degree * x / (1 - x)
    mass_exponent_per_d = Fraction(3, 1) / (1 - x)
    assert 0 < x <= Fraction(3, 650)
    assert exponent_bound < Fraction(7, 8)
    assert mass_exponent_per_d < 4
    # Decimal values below are display only; assertions above are exact rational.
    log_lll_margin = math.log(3) + degree * math.log1p(-float(x))
    assert log_lll_margin > 0
    return dict(d=d, N=n, p=str(p), x=str(x),
                bound_Dx_over_one_minus_x=str(exponent_bound),
                bound_Dx_over_one_minus_x_decimal=float(exponent_bound),
                LLL_log_margin_decimal=log_lll_margin,
                product_exponent_coefficient_bound=str(mass_exponent_per_d),
                product_exponent_coefficient_bound_decimal=float(mass_exponent_per_d))


def main():
    same_mapping_compatible = ((0, 0, 1), (1, 1, 2))
    inverse_conflict_despite_shared_mapping = ((0, 0, 1), (1, 1, 0))
    assert not conflicts(*same_mapping_compatible)
    assert conflicts(*inverse_conflict_despite_shared_mapping)
    samples = [
        ("one_forbidden_edge", 3, [(0, 1)]),
        ("two_edge_forbidden_path", 4, [(0, 1), (1, 2)]),
        ("forbidden_matching", 4, [(0, 1), (2, 3)]),
        ("forbidden_cycle", 5, [(i, (i + 1) % 5) for i in range(5)]),
        ("forbidden_star", 6, [(0, i) for i in range(1, 6)]),
        ("no_forbidden_edges", 5, []),
    ]
    exact = []
    for name, n, edges in samples:
        exact.append(dict(name=name, **exact_event_check(n, edges)))
    degree_boundary = [
        dict(name="N26_perfect_matching", **max_degree(26, [(i, i + 1) for i in range(0, 26, 2)])),
        dict(name="N50_cycle", **max_degree(50, [(i, (i + 1) % 50) for i in range(50)])),
    ]
    parameter_samples = [
        boundary_check(d, 24 * d + 2)
        for d in (1, 2, 3, 10, 100, 1000, 10**6)
    ] + [boundary_check(1, 27), boundary_check(3, 100)]
    output = {
        "scope": "Local LLL event checks only; not full Narayanan theorem verification.",
        "compatible_overlap_example": same_mapping_compatible,
        "inverse_conflict_example": inverse_conflict_despite_shared_mapping,
        "exact_event_diagnostics": exact,
        "negative_dependency_diagnostic": check_negative_dependency_small(4, [(0, 1), (1, 2)]),
        "boundary_graph_degrees": degree_boundary,
        "exact_rational_parameter_diagnostics": parameter_samples,
    }
    target = BASE / "check_lll_events_output.json"
    target.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

