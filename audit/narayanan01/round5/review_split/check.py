#!/usr/bin/env python3
"""Independent fixed-template checks for the Round 5 odd-splitting note.

This file does not import, execute, or copy author code.  It does not enumerate
finite graphs or use a finite parameter scan to prove an unbounded statement.
The fixed objects below exercise the minimum triangle case, unequal and equal
odd lengths, reversed directions, deleted-edge overlaps, and central caps.
Universal conclusions require the separate mathematical review in review.md.
"""

import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path


DRAFT_SHA = "70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c"
BASELINE_SHA = "8ce1b62665642bc131c0044257aae50c7158f4fa88cfeaebbca95c2866c45fa4"


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def directed_edges(cycle):
    cycle = tuple(cycle)
    return frozenset(zip(cycle, cycle[1:] + cycle[:1]))


def undirected_edges(cycle):
    return frozenset(edge(u, v) for u, v in directed_edges(cycle))


def canon(cycle):
    cycle = tuple(cycle)
    assert len(cycle) == len(set(cycle))
    # Rotation only: reversal is deliberately not quotiented out.
    return min(cycle[i:] + cycle[:i] for i in range(len(cycle)))


def family(cycles):
    return tuple(sorted(canon(cycle) for cycle in cycles))


def source_key(odd, even):
    return (canon(odd), family(even))


def target_key(root, odd_pair, even):
    return (root, family(odd_pair), family(even))


def denominator(a, b):
    return 2 * a * b + a + b + 3 * (a == 3) + 3 * (b == 3)


def allowed_lengths(length):
    return tuple(range(3, length - 3, 2))


def complete_on(vertices):
    return frozenset(edge(u, v) for u, v in combinations(vertices, 2))


def graph_with_skeleton(vertices, even):
    result = set(complete_on(vertices))
    for cycle in even:
        result.update(undirected_edges(cycle))
    return frozenset(result)


def forward(odd, F, even=()):
    odd = tuple(odd)
    length = len(odd)
    assert length >= 7 and length % 2
    assert undirected_edges(odd) <= F
    original_arcs = directed_edges(odd)
    results = []
    for index, root in enumerate(odd):
        path = odd[index + 1:] + odd[:index]
        for a in allowed_lengths(length):
            A, B = path[:a], path[a:]
            assert min(len(A), len(B)) >= 3
            assert len(A) % 2 == len(B) % 2 == 1
            required = (edge(A[-1], A[0]), edge(B[-1], B[0]))
            if not all(chord in F for chord in required):
                continue
            for block in (A, B):
                preserved = frozenset(zip(block, block[1:]))
                assert preserved <= original_arcs
                assert preserved <= directed_edges(canon(block))
                assert undirected_edges(block) <= F
            target = target_key(root, (A, B), even)
            assert target[2] == family(even)
            results.append((root, a, target))
    assert len(results) == len({record[2] for record in results}), "duplicate forward target"
    return results


def open_at_arc(cycle, cut_index):
    cycle = tuple(cycle)
    # Cut cycle[cut_index] -> cycle[cut_index + 1], retaining all other arcs.
    return cycle[cut_index + 1:] + cycle[:cut_index + 1]


def inverse_split(target, F):
    root, (A, B), even = target
    sources = {}
    for order, (first, second) in enumerate(((A, B), (B, A))):
        for cut_first in range(len(first)):
            P = open_at_arc(first, cut_first)
            for cut_second in range(len(second)):
                R = open_at_arc(second, cut_second)
                bridges = (edge(root, P[0]), edge(P[-1], R[0]), edge(R[-1], root))
                if not all(bridge in F for bridge in bridges):
                    continue
                odd = (root,) + P + R
                assert undirected_edges(odd) <= F
                assert set(odd) == {root} | set(A) | set(B)
                key = source_key(odd, even)
                assert key not in sources, "two inverse slots have the same directed source"
                sources[key] = (order, cut_first, cut_second, bridges)
    return sources


def inverse_other_slots(target, F):
    """Check the reserve's inverse objects, not a joint forward theorem."""
    root, (A, B), even = target
    insertion, two_transpositions = set(), set()
    for retained, opened in ((A, B), (B, A)):
        for index in range(len(opened)):
            expanded = opened[:index + 1] + (root,) + opened[index + 1:]
            if undirected_edges(expanded) <= F:
                key = source_key(retained, even + (expanded,))
                assert key not in insertion
                insertion.add(key)
        if len(opened) == 3:
            x, y, z = opened
            for mate, rest in ((x, (y, z)), (y, (x, z)), (z, (x, y))):
                pairs = ((root, mate), rest)
                if all(undirected_edges(pair) <= F for pair in pairs):
                    key = source_key(retained, even + pairs)
                    assert key not in two_transpositions
                    two_transpositions.add(key)
    assert not insertion.intersection(two_transpositions)
    return insertion, two_transpositions


def format_fraction(value):
    return f"{value} (~{float(value):.12f})"


def check_hashes(draft_path, baseline_path):
    for supplied, expected in ((draft_path, DRAFT_SHA), (baseline_path, BASELINE_SHA)):
        if supplied is None:
            continue
        path = Path(supplied)
        observed = sha256(path.read_bytes()).hexdigest()
        assert observed == expected, f"handoff changed: {path}"
        print(f"HASH {path.name}: {observed}")


def check_direction_and_inverse():
    even = ((1000, 1002, 1001, 1003), (2000, 2001))
    fixed_cycles = (
        (0, 1, 2, 3, 4, 5, 6),
        (0, 2, 4, 6, 8, 10, 1, 3, 5, 7, 9),
        (0, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1),
    )
    for odd in fixed_cycles:
        F = graph_with_skeleton(odd, even)
        records = forward(odd, F, even)
        assert len(records) == len(odd) * len(allowed_lengths(len(odd)))
        assert canon(odd) != canon(tuple(reversed(odd)))
        for _, _, target in records:
            incoming = inverse_split(target, F)
            assert source_key(odd, even) in incoming
        print(f"FORWARD L={len(odd)}: {len(records)} distinct actual targets; every source recovered once; directed arcs retained")

    # Deliberately selected target shapes, not a parameter sweep.
    for a, b in ((3, 3), (3, 5), (5, 5), (5, 7), (3, 9)):
        root = 0
        A = tuple(range(1, a + 1))
        B = tuple(range(a + 1, a + b + 1))
        F = graph_with_skeleton(range(a + b + 1), even)
        target = target_key(root, (A, B), even)
        assert target == target_key(root, (B, A), even)
        assert target != target_key(root, (tuple(reversed(A)), B), even)
        incoming = inverse_split(target, F)
        assert len(incoming) == 2 * a * b
        for odd, skeleton in incoming:
            matching = [record for record in forward(odd, F, skeleton) if record[2] == target]
            assert len(matching) == 1
        insertion, triangles = inverse_other_slots(target, F)
        assert len(insertion) == a + b
        assert len(triangles) == 3 * (a == 3) + 3 * (b == 3)
        all_keys = set(incoming) | insertion | triangles
        assert len(all_keys) == len(incoming) + len(insertion) + len(triangles)
        assert len(all_keys) == denominator(a, b)
        assert sum((Fraction(1, denominator(a, b)) for _ in all_keys), Fraction()) == 1
        print(f"INVERSE a={a}, b={b}: split={len(incoming)}, insertion={len(insertion)}, triangle-pairing={len(triangles)}, union={len(all_keys)}=D*; no source duplicates")

    # One fixed incomplete target support.  All target cycle edges remain legal.
    A, B, root = (1, 2, 3), (4, 5, 6, 7, 8), 0
    target = target_key(root, (A, B), even)
    F_full = graph_with_skeleton(range(9), even)
    missing = frozenset((edge(0, 1), edge(0, 4), edge(2, 5)))
    full_slots = inverse_split(target, F_full)
    blocked_by = {
        missing_edge: {key for key, slot in full_slots.items() if missing_edge in slot[3]}
        for missing_edge in missing
    }
    assert len(blocked_by[edge(0, 1)]) == 2 * len(B)
    assert len(blocked_by[edge(0, 4)]) == 2 * len(A)
    assert len(blocked_by[edge(2, 5)]) == 2
    blocked_union = set().union(*blocked_by.values())
    actual = inverse_split(target, F_full - missing)
    assert set(actual) == set(full_slots) - blocked_union
    for odd, skeleton in actual:
        assert sum(record[2] == target for record in forward(odd, F_full - missing, skeleton)) == 1
    print(f"INVERSE DELETIONS a=3,b=5: per-edge blocked={sorted(len(s) for s in blocked_by.values())}, union={len(blocked_union)}, survivors={len(actual)} of {len(full_slots)}")


def chord_class(odd, missing_edge):
    positions = {vertex: i for i, vertex in enumerate(odd)}
    u, v = missing_edge
    distance = (positions[v] - positions[u]) % len(odd)
    if distance % 2:
        distance = len(odd) - distance
    assert distance % 2 == 0
    length = distance + 1
    return length if length in allowed_lengths(len(odd)) else None


def deletion_case(label, odd, missing):
    odd = tuple(odd)
    length = len(odd)
    missing = frozenset(edge(u, v) for u, v in missing)
    assert missing <= complete_on(odd)
    assert not (missing & undirected_edges(odd))
    F = complete_on(odd) - missing
    actual = forward(odd, F)
    counts = Counter(a for _, a, _ in actual)
    q = Counter(chord_class(odd, chord) for chord in missing)
    q.pop(None, None)
    assert all(value <= length for value in q.values())
    assert sum(q.values()) <= len(missing)
    degrees = Counter(vertex for chord in missing for vertex in chord)
    delta = max(degrees.values(), default=0)
    assert 2 * len(missing) <= length * delta
    incidences = Counter()
    clipped, unclipped, complete, pair_loss_cap = Fraction(), Fraction(), Fraction(), Fraction()
    overlaps = []
    for a in allowed_lengths(length):
        b = length - 1 - a
        first_bad, second_bad = set(), set()
        first_class, second_class = set(), set()
        for index, root in enumerate(odd):
            first = edge(odd[(index + 1) % length], odd[(index + a) % length])
            second = edge(odd[(index + a + 1) % length], odd[(index - 1) % length])
            first_class.add(first)
            second_class.add(second)
            if first in missing:
                first_bad.add(root)
                incidences[first] += 1
            if second in missing:
                second_bad.add(root)
                incidences[second] += 1
        assert len(first_class) == len(second_class) == length
        assert all(chord_class(odd, chord) == a for chord in first_class)
        assert all(chord_class(odd, chord) == b for chord in second_class)
        assert len(first_bad) == q[a]
        assert len(second_bad) == q[b]
        lost = len(first_bad | second_bad)
        assert counts[a] == length - lost
        assert counts[a] >= max(0, length - q[a] - q[b])
        overlaps.append((a, len(first_bad & second_bad), lost))
        D = denominator(a, b)
        clipped += Fraction(max(0, length - q[a] - q[b]), D)
        unclipped += Fraction(length - 2 * q[a], D)
        complete += Fraction(length, D)
        if a < b:
            pair_loss_cap += Fraction(2 * min(length, q[a] + q[b]), D)
        elif a == b:
            pair_loss_cap += 2 * min(Fraction(length, 2), Fraction(q[a])) / D
    for chord in missing:
        assert incidences[chord] == (2 if chord_class(odd, chord) is not None else 0)
    W = sum((Fraction(1, denominator(a, length - 1 - a)) for _, a, _ in actual), Fraction())
    assert W == sum((Fraction(counts[a], denominator(a, length - 1 - a)) for a in allowed_lengths(length)), Fraction())
    assert W >= clipped >= unclipped
    assert complete - W <= pair_loss_cap
    lemma_info = "not in weighted-deletion lemma hypotheses"
    if delta >= 1:
        h = (delta + 1) // 2
        A = 2 * h + 3
        if length >= 4 * h + 7:
            pairs = [(a, length - 1 - a) for a in allowed_lengths(length) if a <= length - 1 - a]
            assert all(denominator(*pairs[i]) <= denominator(*pairs[i + 1]) for i in range(len(pairs) - 1))
            assert all(a != b for a, b in pairs[:h])
            budget = Fraction(h * length)
            loss = Fraction()
            for a, b in pairs:
                capacity = Fraction(length) if a != b else Fraction(length, 2)
                spent = min(budget, capacity)
                loss += spent * Fraction(2, denominator(a, b))
                budget -= spent
            assert budget == 0
            retained = sum((Fraction(length, denominator(a, length - 1 - a)) for a in allowed_lengths(length) if A <= a <= length - 1 - A), Fraction())
            assert complete - loss == retained
            assert W >= retained
            lemma_info = f"h={h}, retained={retained}, relaxed loss={loss}"
    print(f"DELETION {label}: L={length}, missing={len(missing)}, delta={delta}, q={dict(sorted(q.items()))}, d={dict(sorted(counts.items()))}")
    print(f"  overlap/lost by a={overlaps}; W={format_fraction(W)}; clipped={clipped}; {lemma_info}")


def check_deleted_edges():
    odd = tuple(range(11))
    cases = (
        ("single outer chord", ((0, 2),)),
        ("unequal pair overlapping at one release", ((0, 2), (3, 9))),
        ("single central chord", ((0, 4),)),
        ("equal pair overlapping at one release", ((0, 4), (5, 9))),
        ("full central class exceeds half capacity", tuple((i, (i + 4) % 11) for i in range(11))),
        ("full outer class consumes one pair", tuple((i, (i + 2) % 11) for i in range(11))),
        ("unused even-distance class", ((0, 8),)),
    )
    for label, missing in cases:
        deletion_case(label, odd, missing)
    # A fixed larger template with two full outer pairs removed by the relaxation.
    odd19 = tuple(range(19))
    missing19 = tuple((i, (i + distance) % 19) for distance in (2, 4) for i in range(19))
    deletion_case("two outer classes, h=2", odd19, missing19)


def check_exact_arithmetic():
    first_nine = sum((Fraction(2, d) for d in (7, 11, 15, 19, 23, 27, 31, 35, 39)), Fraction())
    assert first_nine == Fraction(380816990, 366134769)
    endpoint_loss = Fraction(6 * 23, (7 * 23 - 25) * (7 * 23 - 22))
    assert endpoint_loss == Fraction(69, 9452)
    lower = first_nine - endpoint_loss
    assert lower == Fraction(3574218890419, 3460705836588)
    assert lower > 1
    print(f"ARITH first nine terms={first_nine}; endpoint loss at 23={endpoint_loss}; final lower={format_fraction(lower)}")
    for length in (9, 11, 23, 51):
        W0 = sum((Fraction(length, 2 * a * (length - 1 - a) + length - 1) for a in allowed_lengths(length)), Fraction())
        W = sum((Fraction(length, denominator(a, length - 1 - a)) for a in allowed_lengths(length)), Fraction())
        correction = Fraction(6 * length, (7 * length - 25) * (7 * length - 22))
        assert W0 - W == correction
        if length == 23:
            assert W > lower
            print(f"ARITH actual complete W(23)={format_fraction(W)}")
        with localcontext() as ctx:
            ctx.prec = 100
            L = Decimal(length)
            rho = (L * L - 1).sqrt()
            eps = (rho - L + 1) / 2
            partial = L / rho * sum((1 / (Decimal(a) + eps) for a in allowed_lengths(length)), Decimal())
            exact = Decimal(W0.numerator) / Decimal(W0.denominator)
            assert abs(partial - exact) < Decimal("1e-90")
            assert 0 < eps < Decimal("0.5")
    print("ARITH endpoint correction and partial fractions checked on fixed L=9,11,23,51 templates")
    # Coefficients of (7L-25)(7L-22), and of P(L)-L P'(L).
    polynomial = (550, -329, 49)
    assert polynomial == ((-25) * (-22), 7 * (-25 - 22), 7 * 7)
    derivative_numerator = tuple((1 - power) * coefficient for power, coefficient in enumerate(polynomial))
    assert derivative_numerator == (550, 0, -49)
    assert 550 - 49 * 9 * 9 < 0
    assert (11 * 11 - 61) - (7 * 11 - 22) == 4 * 11 - 39 == 5
    # A strict lower bound on log(16) from the first two positive atanh terms.
    log2_lower = 2 * (Fraction(1, 3) + Fraction(1, 81))
    assert log2_lower > Fraction(2, 3)
    threshold_margin = Fraction(3, 8) * 4 * log2_lower
    assert threshold_margin == Fraction(28, 27) > 1
    print(f"ARITH derivative numerator coefficients={derivative_numerator}; strict threshold comparison exceeds {threshold_margin}")
    print("ARITH universal arguments remain symbolic: outer denominator increase, budget exchange, integral comparison, and monotonic endpoint correction")


def check_chordless_obstruction():
    # Fixed representatives only; the general obstruction is proved in review.md.
    for length in (7, 11, 23):
        odd = tuple(range(length))
        even = ((100, 101, 102, 103), (200, 201, 202, 203, 204, 205))
        F = set(undirected_edges(odd))
        for cycle in even:
            F.update(undirected_edges(cycle))
            for index in range(len(cycle)):
                neighbor_chord = edge(cycle[index - 1], cycle[(index + 1) % len(cycle)])
                assert neighbor_chord not in F
        assert not forward(odd, frozenset(F), even)
        for a in allowed_lengths(length):
            assert 2 <= a - 1 <= length - 5
            assert a - 1 not in (1, length - 1)
        assert all(len(cycle) >= 4 and len(cycle) % 2 == 0 for cycle in even)
        print(f"OBSTRUCTION L={length}: split degree=0; existing even contractions all require absent chords; no transpositions")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", help="Optional path to the reviewed split draft; verify its handoff SHA-256.")
    parser.add_argument("--baseline", help="Optional path to the old spectrum note; verify its handoff SHA-256.")
    arguments = parser.parse_args()
    print("Independent reviewer checks: fixed templates and exact arithmetic; no graph enumeration, author code, Lean, or CI.")
    check_hashes(arguments.draft, arguments.baseline)
    check_direction_and_inverse()
    check_deleted_edges()
    check_exact_arithmetic()
    check_chordless_obstruction()
    print("RESULT: all independently written checks completed without assertion failures.")
    print("LIMIT: these execution checks are witnesses for vulnerable bookkeeping, not a finite verification of an unbounded theorem.")


if __name__ == "__main__":
    main()
