#!/usr/bin/env python3
"""Independent fixed-case checks for the near-universal-vertex reduction.

Standard library only; Python 3.8+.  No repository imports, graph databases,
graph-mask enumeration, network calls, Lean, or CI.  Every graph is named and
listed below.  Permutations and vertex subsets of these fixed graphs are
enumerated to check actual objects, maps, and counts.

Usage:
    python3 check.py
    python3 check.py --draft /path/to/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md

The optional draft argument verifies the frozen input hash without using its
contents to compute any mathematical result.
"""

import argparse
import hashlib
import itertools
from pathlib import Path


EXPECTED_DRAFT_SHA256 = "16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5"


def subsets(vertices):
    vertices = tuple(sorted(vertices))
    for size in range(len(vertices) + 1):
        for chosen in itertools.combinations(vertices, size):
            yield frozenset(chosen)


class Graph:
    def __init__(self, name, n, edges):
        self.name = name
        self.vertices = frozenset(range(n))
        self.edges = frozenset(frozenset(edge) for edge in edges)
        assert all(len(edge) == 2 and edge <= self.vertices for edge in self.edges)
        self._paths = {}
        self._covers = {}

    def edge(self, a, b):
        return a != b and frozenset((a, b)) in self.edges

    def paths(self, vertices):
        vertices = frozenset(vertices)
        if vertices not in self._paths:
            self._paths[vertices] = tuple(
                p for p in itertools.permutations(sorted(vertices))
                if all(self.edge(a, b) for a, b in zip(p, p[1:]))
            )
        return self._paths[vertices]

    def covers(self, vertices):
        vertices = frozenset(vertices)
        if vertices not in self._covers:
            ordered = tuple(sorted(vertices))
            self._covers[vertices] = tuple(
                p for p in itertools.permutations(ordered)
                if all(a == b or self.edge(a, b) for a, b in zip(ordered, p))
            )
        return self._covers[vertices]

    def h(self, vertices):
        return len(self.paths(vertices))

    def c(self, vertices):
        return len(self.covers(vertices))

    def d(self, vertices):
        return self.c(vertices) - self.h(vertices)


def complete_edges(vertices):
    return list(itertools.combinations(vertices, 2))


def cycle_edges(vertices):
    vertices = tuple(vertices)
    return list(zip(vertices, vertices[1:] + vertices[:1]))


def extend(name, base_n, base_edges, missing):
    """Base vertices are 1..base_n; add distinguished vertex 0."""
    return Graph(name, base_n + 1,
                 list(base_edges) + [(0, y) for y in range(1, base_n + 1)
                                     if y not in missing])


def allowed_ends(path, missing):
    return not path or (path[0] not in missing and path[-1] not in missing)


def convolution(g, vertices, v):
    rest = frozenset(vertices) - {v}
    missing = frozenset(y for y in rest if not g.edge(v, y))
    conv_c = conv_h = conv_d = 0
    for support in subsets(rest):
        coefficient = sum(allowed_ends(p, missing) for p in g.paths(support))
        remainder = rest - support
        conv_c += coefficient * g.c(remainder)
        conv_h += coefficient * g.h(remainder)
        conv_d += coefficient * g.d(remainder)
    return missing, conv_c, conv_h, conv_d


def cut_cover(cover, vertices, v):
    vertices = frozenset(vertices)
    permutation = dict(zip(sorted(vertices), cover))
    path = []
    current = permutation[v]
    while current != v:
        assert current not in path
        path.append(current)
        current = permutation[current]
    remainder = vertices - {v} - set(path)
    return tuple(path), tuple(permutation[y] for y in sorted(remainder))


def join_cover(target, vertices, v):
    vertices = frozenset(vertices)
    path, remaining_cover = target
    remainder = vertices - {v} - set(path)
    permutation = dict(zip(sorted(remainder), remaining_cover))
    if path:
        permutation[v] = path[0]
        permutation.update(zip(path, path[1:] + (v,)))
    else:
        permutation[v] = v
    return tuple(permutation[y] for y in sorted(vertices))


def swap_forward(pair, missing):
    p, q = pair
    return (q, p) if p and p[0] in missing else (p, q)


def swap_inverse(pair, missing):
    u, v = pair
    return (v, u) if v and v[0] in missing else (u, v)


def check_case(g, v=0):
    vertices = g.vertices
    rest = vertices - {v}
    missing, conv_c, conv_h, conv_d = convolution(g, vertices, v)

    # Build the cycle-cut codomain directly from its stated combinatorial
    # factors, independently of cutting actual permutations.
    cycle_targets = set()
    target_pairs = set()
    endpoint_pairs = set()
    for support in subsets(rest):
        for p in g.paths(support):
            if allowed_ends(p, missing):
                for remaining_cover in g.covers(rest - support):
                    cycle_targets.add((p, remaining_cover))
                for q in g.paths(rest - support):
                    target_pairs.add((p, q))
            if not p or p[-1] not in missing:
                for q in g.paths(rest - support):
                    if not q or q[0] not in missing:
                        endpoint_pairs.add((p, q))

    covers = set(g.covers(vertices))
    cycle_images = [cut_cover(cover, vertices, v) for cover in covers]
    assert len(set(cycle_images)) == len(covers), (g.name, "cycle collision")
    assert set(cycle_images) == cycle_targets, (g.name, "cycle target mismatch")
    for cover in covers:
        assert join_cover(cut_cover(cover, vertices, v), vertices, v) == cover
    for target in cycle_targets:
        rebuilt = join_cover(target, vertices, v)
        assert rebuilt in covers
        assert cut_cover(rebuilt, vertices, v) == target

    # Build A from full Hamilton orders, not from the endpoint-pair formula.
    actual_pairs = set()
    for path in g.paths(vertices):
        at = path.index(v)
        actual_pairs.add((path[:at], path[at + 1:]))
    assert actual_pairs == endpoint_pairs, (g.name, "Hamilton split mismatch")
    assert len(actual_pairs) == g.h(vertices)

    bad_a = {(p, q) for p, q in actual_pairs
             if p and q and p[0] in missing and q[-1] in missing}
    bad_e = {(u, w) for u, w in target_pairs
             if w and w[0] in missing and w[-1] in missing}
    good_a = actual_pairs - bad_a
    good_t = target_pairs - bad_e
    pair_images = [swap_forward(pair, missing) for pair in good_a]
    assert len(set(pair_images)) == len(good_a), (g.name, "swap collision")
    assert set(pair_images) == good_t, (g.name, "swap target mismatch")
    for pair in good_a:
        image = swap_forward(pair, missing)
        assert image in good_t
        assert swap_inverse(image, missing) == pair
    for pair in good_t:
        preimage = swap_inverse(pair, missing)
        assert preimage in good_a
        assert swap_forward(preimage, missing) == pair
    for p, q in bad_a:
        assert len(p) >= 2 and len(q) >= 2
        assert len(vertices) >= 5

    assert conv_c == len(cycle_targets) == g.c(vertices)
    assert conv_h == len(target_pairs)
    correction = len(bad_e) - len(bad_a)
    assert g.h(vertices) == conv_h - correction
    assert g.d(vertices) == conv_d + correction

    boundaries = None
    if len(missing) == 1:
        x = next(iter(missing))
        singleton_exception = {(u, w) for u, w in target_pairs if w == (x,)}
        assert bad_a == set()
        assert bad_e == singleton_exception
        assert len(bad_e) == g.h(rest - {x})
        assert g.d(vertices) == conv_d + g.h(rest - {x})
        assert all(p != (x,) and q != (x,) for p, q in actual_pairs)
        boundaries = {
            "A_P_empty": sum(not p for p, q in actual_pairs),
            "A_Q_empty": sum(not q for p, q in actual_pairs),
            "A_swap_branch": sum(bool(p) and p[0] == x for p, q in actual_pairs),
            "T_good_U_empty": sum(not u for u, w in good_t),
            "T_good_V_empty": sum(not w for u, w in good_t),
            "T_missing_V_singleton_x": len(singleton_exception),
            "T_x_internal_in_U": sum(x in u and u[0] != x and u[-1] != x
                                      for u, w in target_pairs),
        }
    if not missing:
        assert not bad_a and not bad_e
        assert actual_pairs == target_pairs
        assert g.d(vertices) == conv_d
    if g.name == "general_P5_middle":
        assert (g.c(vertices), g.h(vertices), g.d(vertices)) == (8, 2, 6)
        assert (conv_d, len(bad_e), len(bad_a), correction) == (8, 0, 2, -2)
        assert bad_a == {((1, 3), (4, 2)), ((2, 4), (3, 1))}
        nonzero_terms = []
        for support in subsets(rest):
            coefficient = sum(allowed_ends(p, missing) for p in g.paths(support))
            if coefficient:
                nonzero_terms.append((tuple(sorted(support)), coefficient,
                                      g.d(rest - support)))
        assert nonzero_terms == [((), 1, 4), ((3,), 1, 2), ((4,), 1, 2)]
        print("P5 nonzero (S, c_X(S), D(B-S)) terms:", nonzero_terms)

    print("CASE {}: n={} X={} C={} H={} D={} convD={} E={} A_X={} correction={}"
          .format(g.name, len(vertices), tuple(sorted(missing)),
                  g.c(vertices), g.h(vertices), g.d(vertices), conv_d,
                  len(bad_e), len(bad_a), correction))
    print("  cycle-cut: {} covers, {} targets, 0 collisions, both inverses checked; "
          "pair-swap: {} sources, {} targets, 0 collisions, both inverses checked"
          .format(len(covers), len(cycle_targets), len(good_a), len(good_t)))
    if boundaries is not None:
        print("  near-universal boundary counts:", boundaries)
    return len(covers), len(good_a), boundaries


def check_core_case(name, n, complement_edges):
    f = Graph(name + "_complement", n, complement_edges)
    g = Graph(name, n, [edge for edge in complete_edges(range(n))
                       if frozenset(edge) not in f.edges])
    remaining = g.vertices
    removed = []
    tested = 0
    while True:
        options = [(v, sum(f.edge(v, w) for w in remaining)) for v in sorted(remaining)]
        options = [(v, degree) for v, degree in options if degree <= 1]
        if not options:
            break
        v, degree = options[0]
        removed.append((v, degree))
        # Verify all restricted recurrences needed for this hereditary step.
        for tail in subsets(remaining - {v}):
            induced = tail | {v}
            missing, conv_c, conv_h, conv_d = convolution(g, induced, v)
            assert len(missing) <= 1
            correction = 0 if not missing else g.h(tail - missing)
            assert g.c(induced) == conv_c
            assert g.h(induced) == conv_h - correction
            assert g.d(induced) == conv_d + correction
            tested += 1
        remaining -= {v}
    assert not remaining or all(sum(f.edge(v, w) for w in remaining) >= 2
                                for v in remaining)
    all_subsets = list(subsets(g.vertices))
    core_subsets = list(subsets(remaining))
    p_g = all(g.d(support) >= 0 for support in all_subsets)
    p_core = all(g.d(support) >= 0 for support in core_subsets)
    assert p_g == p_core
    print("CORE {}: complement peel (vertex,current degree)={} core={} "
          "restricted identities={} P(G)={} P(core)={} induced subsets={}/{}"
          .format(name, removed, tuple(sorted(remaining)), tested, p_g, p_core,
                  len(all_subsets), len(core_subsets)))
    return tested


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path,
                        help="optionally verify the frozen draft SHA256")
    args = parser.parse_args()
    if args.draft is not None:
        observed = hashlib.sha256(args.draft.read_bytes()).hexdigest()
        assert observed == EXPECTED_DRAFT_SHA256, ("draft hash mismatch", observed)
        print("DRAFT SHA256:", observed, "MATCH")
    else:
        print("DRAFT SHA256: skipped (optional --draft was not supplied)")
    print("SCOPE: fixed named graphs only; exhaustive objects within each graph;")
    print("       no enumeration over all graphs; no old proof, Lean, or CI rerun.")

    cases = [
        extend("near_two_isolates", 1, [], {1}),
        extend("near_P3_endpoint", 2, [(1, 2)], {1}),
        extend("near_K4_minus_edge", 3, complete_edges(range(1, 4)), {1}),
        extend("near_K2_3", 4, [(1, 2), (1, 3), (1, 4)], {1}),
        extend("near_disconnected_B", 5, [(1, 2), (2, 3), (4, 5)], {1}),
        extend("near_C5_base", 5, cycle_edges(range(1, 6)), {1}),
        extend("near_asymmetric_B", 6,
               [(1, 2), (2, 3), (3, 1), (3, 4), (4, 5), (5, 6), (2, 5)], {1}),
        extend("universal_K1", 0, [], set()),
        extend("universal_K2", 1, [], set()),
        extend("universal_two_disjoint_edges", 4, [(1, 2), (3, 4)], set()),
        extend("universal_C5_base", 5, cycle_edges(range(1, 6)), set()),
        extend("general_n4_two_missing", 3, complete_edges(range(1, 4)), {1, 2}),
        Graph("general_P5_middle", 5, [(1, 3), (3, 0), (0, 4), (4, 2)]),
        Graph("general_C5", 5, cycle_edges(range(5))),
        extend("general_dense_two_missing", 5, complete_edges(range(1, 6)), {1, 2}),
        extend("general_C5_three_missing", 5,
               [(1, 3), (3, 4), (4, 2), (2, 5), (5, 1)], {1, 2, 5}),
        extend("general_isolated_v_K3", 3, complete_edges(range(1, 4)), {1, 2, 3}),
    ]
    covers_checked = pair_sources_checked = 0
    total_boundaries = {}
    for g in cases:
        covers, pairs, boundaries = check_case(g)
        covers_checked += covers
        pair_sources_checked += pairs
        if boundaries is not None:
            for key, count in boundaries.items():
                total_boundaries[key] = total_boundaries.get(key, 0) + count
    assert all(total_boundaries.values()), total_boundaries
    print("NEAR-UNIVERSAL aggregate boundary coverage:", total_boundaries)

    core_cases = [
        ("complement_path7", 7, list(zip(range(6), range(1, 7)))),
        ("complement_star7", 7, [(0, y) for y in range(1, 7)]),
        ("complement_triangle_tail_isolate", 7,
         [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5)]),
        ("complement_C4_tail_isolate", 7,
         [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5)]),
    ]
    core_identities = sum(check_core_case(*case) for case in core_cases)
    print("MINIMAL-ORDER ARGUMENT: A_X nonempty requires two disjoint path")
    print("segments of lengths at least 2, hence n >= 5; the explicit P5")
    print("witness attains n=5 with E=0, A_X=2, correction=-2.")
    print("SUMMARY: {} fixed map/count graphs; {} cycle-cover objects; {} pair-map "
          "sources; {} fixed core graphs; {} restricted hereditary identities."
          .format(len(cases), covers_checked, pair_sources_checked,
                  len(core_cases), core_identities))
    print("RESULT: all listed object/inverse/collision/count assertions passed.")
    print("LIMIT: finite checks supplement the mathematical review; they do not")
    print("prove the all-graph inequality, shared-capacity claims, or formalization.")


if __name__ == "__main__":
    main()
