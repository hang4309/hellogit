#!/usr/bin/env python3
"""Independent, fixed-construction diagnostics for the frozen dense proof.

These are falsification checks, not a proof or an enumeration of graphs by order.
No author diagnostic code or output is imported or executed.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial
import hashlib
import json
from pathlib import Path


ROOT = Path('/workspace/scratch/narayanan-round10-20261202')
OUT = ROOT / 'reviews/dense'
EXPECTED = {
    'dense/DENSE_COMPLEMENT_COMBINATORIAL_DRAFT.md':
        '1adf607d9f5d39efc3d9fa85401cdc812eb495c7e537167b197f48f71e32f8ab',
    'lll/LLL_TECHNICAL_REVIEW.md':
        '0ade0d20ec9e9b5b59345e4ed98b2c14fa48acb5bf9fc66f9dd02022e639f17d',
    'lll/randinj_source.pdf':
        '6eeeb99cf58024be35706e63dc5afa617f9d09a283c100fa5df5e98b56331c59',
}


def edgeset(edges):
    return {tuple(sorted(e)) for e in edges}


def canonical_cycles(n, forbidden):
    result = []
    for length in range(2, n + 1):
        for vertices in combinations(range(n), length):
            first = min(vertices)
            rest = tuple(v for v in vertices if v != first)
            for tail in permutations(rest):
                cycle = (first,) + tail
                if all(tuple(sorted((cycle[i], cycle[(i + 1) % length])))
                       in forbidden for i in range(length)):
                    result.append(cycle)
    return result


def fixed_identity_case(name, n, edges):
    forbidden = edgeset(edges)

    def adjacent(a, b):
        return a != b and tuple(sorted((a, b))) not in forbidden

    @lru_cache(None)
    def h(vertices):
        return sum(all(adjacent(p[i], p[i + 1])
                       for i in range(len(p) - 1))
                   for p in permutations(vertices))

    permanent = sum(all(p[i] == i or adjacent(i, p[i]) for i in range(n))
                    for p in permutations(range(n)))
    cycles = canonical_cycles(n, forbidden)
    supports = Counter()
    full_odd_collections = 0
    rhs = 0
    without_empty_list = 0

    def visit(start, used):
        nonlocal rhs, without_empty_list, full_odd_collections
        support = len(used)
        supports[support] += 1
        remaining = tuple(v for v in range(n) if v not in used)
        contribution = (-1) ** support * h(remaining)
        rhs += contribution
        if remaining:
            without_empty_list += contribution
        if support == n and n % 2:
            full_odd_collections += 1
        for index in range(start, len(cycles)):
            cycle = cycles[index]
            if used.isdisjoint(cycle):
                visit(index + 1, used.union(cycle))

    visit(0, frozenset())
    assert permanent == rhs, (name, permanent, rhs)

    # Check grouping by support against independently computed permanents of F[S].
    cover_counts = Counter()
    for size in range(n + 1):
        for selected in combinations(range(n), size):
            count = sum(all(a != b and tuple(sorted((a, b))) in forbidden
                            for a, b in zip(selected, image))
                        for image in permutations(selected))
            cover_counts[size] += count
    assert cover_counts == supports, (name, cover_counts, supports)

    degree = max((sum(v in e for e in forbidden) for v in range(n)), default=0)
    lengths = Counter(map(len, cycles))
    for length, count in lengths.items():
        assert Fraction(count) <= Fraction(2 * len(forbidden) * degree ** (length - 2), length)
    for edge in forbidden:
        for length in range(3, n + 1):
            anchored = sum(len(c) == length and any(
                tuple(sorted((c[i], c[(i + 1) % length]))) == edge
                for i in range(length)) for c in cycles)
            assert anchored <= 2 * degree ** (length - 2)

    return {
        'name': name,
        'n': n,
        'forbidden_edges': sorted(forbidden),
        'C': permanent,
        'H': h(tuple(range(n))),
        'signed_cycle_sum': rhs,
        'cycle_counts_by_length': dict(sorted(lengths.items())),
        'collection_counts_by_support': dict(sorted(supports.items())),
        'full_support_odd_collections': full_odd_collections,
        'signed_sum_if_H_empty_were_zero': without_empty_list,
    }


def insertion_diagnostic():
    # One fixed C_10 complement, chosen at k=n/2 with both nonneighbors present.
    # It exercises the insertion mechanism; it is outside the final theorem's range.
    n = 10
    forbidden = edgeset((i, (i + 1) % n) for i in range(n))
    removed = frozenset({0, 1, 3, 5, 7})
    retained_anchor = frozenset({0, 1})
    inserted = tuple(sorted(removed - retained_anchor))
    initial_vertices = tuple(v for v in range(n) if v not in removed)

    def good(p):
        return all(tuple(sorted((p[i], p[i + 1]))) not in forbidden
                   for i in range(len(p) - 1))

    seeds = [p for p in permutations(initial_vertices) if good(p)]
    outputs = {}
    minimum_legal_slots = [n + 1] * len(inserted)
    histories = 0

    def extend(p, depth, seed, slots):
        nonlocal histories
        if depth == len(inserted):
            assert p not in outputs, ('collision', p)
            outputs[p] = (seed, slots)
            histories += 1
            reverse = p
            recovered_slots = []
            for vertex in reversed(inserted):
                index = reverse.index(vertex)
                recovered_slots.append(index)
                reverse = reverse[:index] + reverse[index + 1:]
                assert good(reverse)
            assert reverse == seed
            assert tuple(reversed(recovered_slots)) == slots
            return
        vertex = inserted[depth]
        candidates = []
        for slot in range(len(p) + 1):
            q = p[:slot] + (vertex,) + p[slot:]
            if good(q):
                candidates.append((slot, q))
        minimum_legal_slots[depth] = min(minimum_legal_slots[depth], len(candidates))
        assert len(candidates) >= len(p) + 1 - 4
        for slot, q in candidates:
            extend(q, depth + 1, seed, slots + (slot,))

    for seed in seeds:
        extend(seed, 0, seed, ())
    final_vertices = tuple(v for v in range(n) if v not in retained_anchor)
    total_final_h = sum(good(p) for p in permutations(final_vertices))
    assert histories == len(outputs) <= total_final_h
    return {
        'fixed_forbidden_graph': 'C_10',
        'removed_vertices': sorted(removed),
        'anchor': sorted(retained_anchor),
        'insertion_order': inserted,
        'seed_lists': len(seeds),
        'histories': histories,
        'distinct_final_lists': len(outputs),
        'all_H_lists_after_deleting_anchor': total_final_h,
        'minimum_legal_slots_by_stage': minimum_legal_slots,
        'required_r_plus_1_minus_2d_by_stage': [2, 3, 4],
        'collisions': 0,
        'all_reverse_deletions_recovered_seed_and_slots': True,
        'scope': 'insertion mechanism only; not a graph-order scan or theorem verification',
    }


def canonical_event_diagnostic():
    # One fixed model combines an odd cycle and an independent forbidden edge.
    n = 5
    forbidden = edgeset([(0, 1), (1, 2), (0, 2), (3, 4)])
    oriented = sorted((a, b) for e in forbidden for a, b in (e, e[::-1]))
    events = [((i, a), (i + 1, b)) for i in range(n - 1) for a, b in oriented]
    permutations_list = list(permutations(range(n)))
    universe = (1 << len(permutations_list)) - 1
    bits = []
    for event in events:
        bits.append(sum(1 << index for index, p in enumerate(permutations_list)
                        if all(p[position] == vertex for position, vertex in event)))

    def conflict(a, b):
        pairs = set(a) | set(b)
        return len({x for x, _ in pairs}) != len(pairs) or len({y for _, y in pairs}) != len(pairs)

    def domain_only_conflict(a, b):
        return any(i == j and u != v for i, u in a for j, v in b)

    for bit in bits:
        assert Fraction(bit.bit_count(), factorial(n)) == Fraction(1, n * (n - 1))
    pair_checks = 0
    for i, j in combinations(range(len(events)), 2):
        pair_checks += 1
        assert conflict(events[i], events[j]) == ((bits[i] & bits[j]) == 0)

    conditions = 0
    max_nonneighbors = 0
    for i, event in enumerate(events):
        nonneighbors = [j for j in range(len(events)) if i != j and not conflict(event, events[j])]
        max_nonneighbors = max(max_nonneighbors, len(nonneighbors))
        unions = [0] * (1 << len(nonneighbors))
        for mask in range(len(unions)):
            if mask:
                lowest = mask & -mask
                local_index = lowest.bit_length() - 1
                unions[mask] = unions[mask ^ lowest] | bits[nonneighbors[local_index]]
            avoided = universe ^ unions[mask]
            denominator = avoided.bit_count()
            if denominator:
                conditions += 1
                numerator = (bits[i] & avoided).bit_count()
                assert numerator * n * (n - 1) <= denominator

    a = events.index(((0, 0), (1, 1)))
    b = events.index(((1, 1), (2, 0)))
    assert not domain_only_conflict(events[a], events[b])
    assert conflict(events[a], events[b])
    conditional = Fraction((bits[a] & (universe ^ bits[b])).bit_count(),
                           (universe ^ bits[b]).bit_count())
    unconditional = Fraction(1, n * (n - 1))
    assert conditional > unconditional

    all_bad = 0
    for bit in bits:
        all_bad |= bit
    avoided_count = (universe ^ all_bad).bit_count()
    h_count = sum(all(tuple(sorted((p[i], p[i + 1]))) not in forbidden
                      for i in range(n - 1)) for p in permutations_list)
    assert avoided_count == h_count
    return {
        'fixed_forbidden_graph': 'triangle disjoint union one edge on five vertices',
        'events': len(events),
        'permutations': len(permutations_list),
        'pairwise_conflict_checks': pair_checks,
        'true_nonneighbor_avoidance_conditions_checked': conditions,
        'maximum_true_nonneighbors': max_nonneighbors,
        'avoidance_count_equals_H': h_count,
        'image_only_conflict_witness': {
            'A': events[a], 'B': events[b],
            'P_A': str(unconditional),
            'P_A_given_not_B': str(conditional),
            'domain_only_graph_would_violate_negative_dependency': True,
        },
        'scope': 'finite event encoding and falsification check; source theorem supplies uniform dependency result',
    }


def constants_diagnostic():
    small = Fraction(2, 9) * Fraction(15, 13)
    tail = 36 * Fraction(81, 4096)
    margin = 1 - small - tail
    assert small == Fraction(10, 39)
    assert tail == Fraction(729, 1024)
    assert margin == Fraction(1265, 39936) > 0
    n, d = 26, 1
    x = Fraction(3, n * (n - 1))
    D = 7 * n * d
    assert D * x / (1 - x) < Fraction(7, 8)
    assert 3 / (1 - x) < 4
    # With N=24d+2+s and d=1+r, the numerator of the gap to 7/8
    # reduces to 23+24r+27s+24rs+s^2, positive for r,s >= 0.
    return {
        'small_negative_multiplier': str(small),
        'tail_multiplier': str(tail),
        'positive_margin': str(margin),
        'minimum_LLL_boundary': {
            'N': n, 'd': d, 'x': str(x),
            'D_x_over_1_minus_x': str(D * x / (1 - x)),
            '3_over_1_minus_x': str(3 / (1 - x)),
        },
        'uniform_LLL_algebra': {
            'substitution': 'N=24d+2+s, d=1+r, r>=0, s>=0',
            'gap_polynomial_N_times_N_minus_1_minus_24d_minus_3':
                '23+24r+27s+24rs+s^2',
            'meaning': 'The polynomial is positive, so D*x/(1-x)<7/8 uniformly.',
        },
        'scope': 'exact arithmetic transcription check; analytic inequalities are reviewed separately',
    }


def main():
    hashes = {}
    for relative, expected in EXPECTED.items():
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        assert actual == expected, (relative, expected, actual)
        hashes[relative] = actual
    identity_cases = [
        ('empty vertex set', 0, []),
        ('one forbidden edge', 2, [(0, 1)]),
        ('forbidden triangle', 3, [(0, 1), (1, 2), (2, 0)]),
        ('triangle plus edge', 5, [(0, 1), (1, 2), (2, 0), (3, 4)]),
        ('two triangles', 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]),
        ('five cycle plus edge', 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 6)]),
        ('four clique plus edge', 6, list(combinations(range(4), 2)) + [(4, 5)]),
    ]
    output = {
        'role': 'independent mathematical reviewer',
        'input_hashes_rechecked': hashes,
        'identity_fixed_constructions': [fixed_identity_case(*case) for case in identity_cases],
        'insertion': insertion_diagnostic(),
        'canonical_events': canonical_event_diagnostic(),
        'constants': constants_diagnostic(),
        'graph_order_enumeration_performed': False,
        'author_diagnostics_imported_or_executed': False,
        'proof_status_from_diagnostics_alone': 'none; the analytic review determines the verdict',
    }
    serialized = json.dumps(output, indent=2, sort_keys=True)
    (OUT / 'reviewer_diagnostics_output.json').write_text(serialized + '\n')
    print(serialized)


if __name__ == '__main__':
    main()
