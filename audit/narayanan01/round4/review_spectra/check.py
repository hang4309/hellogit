#!/usr/bin/env python3
"""Independent fixed-template checks; no graph-family enumeration.

Only the Python standard library is used.  Input notes are bound by SHA256.
The program does not read or run either author's diagnostic program.
"""

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path


EXPECTED = {
    "pentagon": "3d7fa0b20160026616405233dd7bee1827d19084d5e7a7d0697d4f18114d7c20",
    "even_skeleton": "8ce1b62665642bc131c0044257aae50c7158f4fa88cfeaebbca95c2866c45fa4",
}


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def edge(u, v):
    require(u != v, "no loops")
    return tuple(sorted((u, v)))


def canonical(cycle):
    cycle = tuple(cycle)
    require(len(cycle) >= 3, "only long cycles are canonicalized")
    require(len(set(cycle)) == len(cycle), "simple cycle")
    return min(cycle[i:] + cycle[:i] for i in range(len(cycle)))


def cycle_edges(cycle):
    return {edge(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))}


def legal(cycle, missing):
    return cycle_edges(cycle).isdisjoint(missing)


def all_directed_cycles(vertices):
    vertices = tuple(sorted(vertices))
    # Fixing the first vertex removes rotation only, not reversal.
    return [(vertices[0],) + tail for tail in permutations(vertices[1:])]


def pentagon_operations(q, pair, missing):
    """Return operation occurrences before any set deduplication."""
    q = tuple(q)
    a, b = pair
    require(len(q) == 5 and legal(q, missing), "legal auxiliary pentagon")
    require(edge(a, b) not in missing, "legal borrowed matching edge")
    outputs = []
    for i, released in enumerate(q):
        path = q[i + 1:] + q[:i]
        for block in ((a, b), (b, a)):
            c = path + block
            if legal(c, missing):
                outputs.append(("A", (released, canonical(c))))
    for inserted, released in ((a, b), (b, a)):
        for i in range(5):
            c = q[:i + 1] + (inserted,) + q[i + 1:]
            if legal(c, missing):
                outputs.append(("B", (released, canonical(c))))
    return outputs


def marked_graph():
    vertices = [(layer, i) for layer in ("a", "b") for i in range(5)]
    edges = set()
    for u, v in combinations(vertices, 2):
        distance = (u[1] - v[1]) % 5
        if (u[0] == v[0] and distance in (1, 4)) or (
            u[0] != v[0] and distance in (2, 3)
        ):
            edges.add(frozenset((u, v)))
    return vertices, edges


def check_pentagon_templates():
    vertices, h_edges = marked_graph()
    mapping = {(layer, i): (2 * i + (5 if layer == "b" else 0)) % 10
               for layer, i in vertices}
    mapped = {frozenset(mapping[v] for v in e) for e in h_edges}
    square_edges = {frozenset((u, v)) for u, v in combinations(range(10), 2)
                    if min((u - v) % 10, (v - u) % 10) in (1, 2)}
    require(mapped == square_edges, "H is exactly C10 squared")
    degrees = [sum(v in e for e in h_edges) for v in vertices]
    require(len(h_edges) == 20 and degrees == [4] * 10, "H edge and degree counts")
    print("C10^2: explicit bijection verified; vertices=10, edges=20, degree=4")

    # Eleven fixed witnesses, not an exhaustive search over all 1,024 subsets.
    witnesses = [set(), {0}, {0, 3}, {0, 3, 6}, {0, 3, 6, 9}, {0, 1, 4, 5, 8}]
    witnesses += [set(range(10)) - witnesses[t] for t in (4, 3, 2, 1, 0)]
    values = [sum(e <= s for e in square_edges) for s in witnesses]
    require([len(s) for s in witnesses] == list(range(11)), "witness cardinalities")
    require(values == [0, 0, 0, 0, 1, 3, 5, 8, 12, 16, 20], "fixed witness values")
    require(all(e >= 2 * s - 7 for s, e in enumerate(values)), "witness linear bounds")
    print("C10^2: fixed witness edge counts by size=" + str(values))

    u = set(range(5))
    q = (0, 1, 2, 3, 4)
    auxiliary = all_directed_cycles(u)
    require(len(auxiliary) == 24, "24 distinct directed auxiliary cycles")
    templates = [
        ("empty", set(), set()),
        ("four_min", {0, 3}, {2, 4}),
        ("five_min", {0, 2, 4}, {0, 3}),
        ("five_weight_tight", {0, 1, 2}, {0, 1}),
        ("six_complement", {1, 2, 4}, {0, 1, 3}),
        ("one_sided", set(), u),
        ("full", u, u),
    ]
    for name, a_set, b_set in templates:
        missing = {edge(5, x) for x in u - a_set} | {edge(6, x) for x in u - b_set}
        marked = {("a", x) for x in a_set} | {("b", x) for x in b_set}
        h_count = sum(e <= marked for e in h_edges)
        occurrences = pentagon_operations(q, (5, 6), missing)
        neighbors = {target for _, target in occurrences}
        require(len(occurrences) == len(neighbors) == h_count, name + ": original dedup")
        counts = Counter(kind for kind, _ in occurrences)
        sym_occurrences = [target for qp in auxiliary
                           for _, target in pentagon_operations(qp, (5, 6), missing)]
        sym_neighbors = set(sym_occurrences)
        s, t = len(a_set) + len(b_set), len(a_set & b_set)
        exact = 6 * (s * (s - 1) - 2 * t)
        require(len(sym_occurrences) == len(sym_neighbors) == exact, name + ": auxiliary dedup")
        require(h_count >= 2 * s - 7, name + ": fixed-cycle lower bound")
        require(exact >= 48 * s - 144, name + ": symmetrized lower bound")
        print(f"PENTAGON {name}: s={s}, t={t}, A={counts['A']}, B={counts['B']}, "
              f"H={h_count}, sym_occurrences={len(sym_occurrences)}, "
              f"distinct={len(sym_neighbors)}, D={exact}, weight={Fraction(exact, 24)}")

    forward = {target for _, target in pentagon_operations(q, (5, 6), set())}
    reverse = {target for _, target in pentagon_operations(canonical(q[::-1]), (5, 6), set())}
    require(canonical(q) != canonical(q[::-1]), "reversal retained")
    require(len(forward) == len(reverse) == 20 and forward.isdisjoint(reverse), "orientation separation")
    print("DIRECTION: original/reversed pentagon give 20/20 targets, overlap=0; rotations only identified")


def check_mixed_inverse_slots(missing, expected_stats, expected_count, expected_load):
    c, v = (0, 1, 2, 3, 4, 5), 6
    target = (v, canonical(c))
    require(legal(c, missing), "legal fixed six-cycle target")
    slots = []
    for i in range(6):
        pair = edge(c[i], c[(i + 1) % 6])
        path = tuple(c[(i + 2 + j) % 6] for j in range(4))
        slots.append(("A", i, pair, canonical(path + (v,))))
    for i, a in enumerate(c):
        qp = canonical(tuple(x for x in c if x != a))
        slots.append(("B", i, edge(a, v), qp))

    stats = {"A": Counter(), "B": Counter()}
    edge_to_slot = {}
    load = Fraction(0)
    for kind, slot_id, pair, qp in slots:
        if pair in missing or not legal(qp, missing):
            stats[kind]["invalid"] += 1
            continue
        u = set(qp)
        q_count = sum(x in u and y in u for x, y in missing)
        category = "q0" if q_count == 0 else "q_positive"
        stats[kind][category] += 1
        actual_sources = all_directed_cycles(u) if q_count == 0 else [qp]
        auxiliary = actual_sources if q_count == 0 else [qp]
        occurrences = [t for aux in auxiliary for _, t in pentagon_operations(aux, pair, missing)]
        require(occurrences.count(target) == 1, "one auxiliary operation realizes a fixed slot")
        slot_load = Fraction(0)
        for source_q in actual_sources:
            require(legal(source_q, missing), "actual source is legal")
            source = (source_q, pair)
            require(source not in edge_to_slot, "actual source-target edge has one slot")
            edge_to_slot[source] = (kind, slot_id)
            weight = Fraction(1, 24) if q_count == 0 else Fraction(1)
            slot_load += weight
        require(slot_load == 1, "valid inverse slot has total load one")
        load += slot_load
    observed = {kind: tuple(stats[kind][key] for key in ("q0", "q_positive", "invalid"))
                for kind in ("A", "B")}
    require(observed == expected_stats, "mixed slot categories")
    require(len(edge_to_slot) == expected_count and load == expected_load, "mixed exact load")
    print(f"MIXED missing={sorted(missing)}: slots(q0,q+,invalid)={observed}, "
          f"actual_edges={len(edge_to_slot)}, total_weight={load}, cap=12")


def skeleton_neighbors(source):
    q, old_cycles, matching = source
    occurrences = []
    for i, released in enumerate(q):
        path = q[i + 1:] + q[:i]
        for pair in matching:
            remainder = tuple(p for p in matching if p != pair)
            for block in (pair, pair[::-1]):
                new_cycle = path + block
                for oriented in (new_cycle, new_cycle[::-1]):
                    cycles = tuple(sorted(old_cycles + (canonical(oriented),)))
                    occurrences.append((released, cycles, remainder))
    neighbors = set(occurrences)
    require(len(neighbors) == len(occurrences), "skeleton forward outputs are distinct")
    require(len(neighbors) == 4 * len(q) * len(matching), "complete-template forward degree")
    return neighbors


def phi(cycles):
    return sum((Fraction(len(c), 2 * (len(c) - 1)) for c in cycles), Fraction(0))


def check_skeleton_target(name, target, expected_by_length, expected_load):
    v, cycles, matching = target
    m = len(matching) + 1
    phi_target = phi(cycles)
    sources = set()
    inverse_counts = Counter()
    out_degrees = {}
    load = Fraction(0)
    qualifications = set()
    for c_index, c in enumerate(cycles):
        old = tuple(x for i, x in enumerate(cycles) if i != c_index)
        for i in range(len(c)):
            pair = edge(c[i], c[(i + 1) % len(c)])
            path = tuple(c[(i + 2 + j) % len(c)] for j in range(len(c) - 2))
            odd = canonical(path + (v,))
            for q in (odd, canonical(odd[::-1])):
                source = (q, old, tuple(sorted(matching + (pair,))))
                require(source not in sources, "different concrete rings/edges give distinct sources")
                sources.add(source)
                neighbors = skeleton_neighbors(source)
                require(target in neighbors, "inverse source actually reaches target")
                inverse_counts[len(q)] += 1
                out_degrees[len(q)] = len(neighbors)
                source_rhs = phi(old) + Fraction((len(q) + 1) // 2, len(q))
                require(source_rhs == phi_target, "source qualification equals common target condition")
                qualifications.add(source_rhs)
                load += Fraction(1, 4 * len(q) * m)
    require(dict(inverse_counts) == expected_by_length, "inverse spectrum multiplicities")
    require(load == expected_load == phi_target / m, "all-source total load")
    require(qualifications == {phi_target}, "one target qualification threshold")
    require(m >= phi_target, "fixed target belongs to qualified sector")
    print(f"SKELETON {name}: inverse_by_odd_length={dict(inverse_counts)}, "
          f"forward_degrees={out_degrees}, distinct_sources={len(sources)}, "
          f"common_threshold={phi_target}, m={m}, total_load={load}")
    if name == "4+6":
        for trial_m in (1, 2):
            eligible = [trial_m >= value for value in qualifications]
            require(len(set(eligible)) == 1, "all spectra have the same qualification decision")
            print(f"QUALIFICATION 4+6: m-Delta={trial_m}, every_source_spectrum_eligible={eligible[0]}")


def assembly_count(lengths):
    multiplicities = Counter(lengths)
    denominator = 1
    for length, count in multiplicities.items():
        denominator *= length ** count * factorial(count)
    result = Fraction(factorial(sum(lengths)), denominator)
    require(result.denominator == 1, "integer labeled-cycle assembly count")
    return result.numerator


def check_exact_formulas():
    # Coefficients of (m, Delta, q), with no parameter sweep.
    base = (10, -5, 2)
    q_positive = tuple(2 * x + y for x, y in zip(base, (-7, 0, 0)))
    q_zero = tuple(2 * x + y for x, y in zip((10, -5, 0), (-6, 0, 0)))
    require(q_positive == (13, -10, 4) and q_zero == (14, -10, 0), "general m coefficient identities")
    print("GENERAL m: exact coefficient identities 13m-10Delta+4q and 14m-10Delta verified")

    t46 = assembly_count((1, 4, 6, 2))
    s36 = assembly_count((3, 6, 2, 2))
    s54 = assembly_count((5, 4, 2, 2))
    require(Fraction(s36 + s54, t46) == Fraction(19, 30), "complete 4+6 spectrum ratio")
    print(f"SPECTRUM 4+6,t2=1: target={t46}, source_3+6={s36}, source_5+4={s54}, ratio=19/30")
    s34, t44 = assembly_count((3, 4, 2)), assembly_count((1, 4, 4))
    require((s34, t44) == (15120, 11340) and Fraction(s34, t44) == Fraction(4, 3), "nine-point obstruction")
    print(f"SPECTRUM n=9: S34={s34}, T44={t44}, ratio={Fraction(s34, t44)}")

    def a(k):
        return Fraction(comb(2 * k, k), 4 ** k)

    previous = Fraction(0)
    observed = []
    for k in (1, 2, 3):
        convolution = sum((a(k - j) / (2 * j + 1) for j in range(1, k + 1)), Fraction(0)) / a(k)
        recurrence = (4 * k * k * previous + 2 * k) / (4 * k * k - 1)
        require(convolution == recurrence, "EGF convolution and recurrence agree")
        require(recurrence - previous > Fraction(1, 2 * k), "strict harmonic increment at fixed values")
        observed.append(recurrence)
        previous = recurrence
    require(observed == [Fraction(2, 3), Fraction(44, 45), Fraction(206, 175)], "fixed ratios")
    print("EGF fixed arithmetic: R1=2/3, R2=44/45, R3=206/175; convolution=recurrence")
    odd_sum = sum((Fraction(1, 2 * j + 1) for j in range(1, 8)), Fraction(0))
    require(odd_sum == Fraction(46027, 45045) and odd_sum > 1, "seven-term odd reciprocal sum")
    print(f"EGF reciprocal lower-bound arithmetic: sum(j=1..7)1/(2j+1)={odd_sum}")

    source_counts = [assembly_count(x) for x in ((3, 2, 2), (3, 4), (5, 2), (7,))]
    target_counts = [assembly_count(x) for x in ((1, 2, 2, 2), (1, 4, 2), (1, 6))]
    extra = assembly_count((1, 3, 3))
    require(source_counts == [210, 420, 504, 720], "seven-point source table")
    require(target_counts == [105, 630, 840] and extra == 280, "seven-point target table")
    require(sum(source_counts) == 1854 and sum(target_counts) == 1575, "seven-point totals")
    require(sum(target_counts) + extra == 1855, "additional positive type count")
    print(f"COUNTS n=7: sources={source_counts}, total=1854; targets={target_counts}, "
          "total=1575; extra_1+3+3=280; enlarged_total=1855")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pentagon-note", type=Path, required=True)
    parser.add_argument("--even-note", type=Path, required=True)
    args = parser.parse_args()
    for name, path in (("pentagon", args.pentagon_note), ("even_skeleton", args.even_note)):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        require(digest == EXPECTED[name], name + " input SHA256 mismatch")
        print(f"INPUT {name}: SHA256={digest} VERIFIED")
    print("SCOPE: fixed local templates and exact arithmetic only; no author scripts; no graph-family search")
    check_pentagon_templates()
    check_mixed_inverse_slots(set(), {"A": (6, 0, 0), "B": (6, 0, 0)}, 288, Fraction(12))
    check_mixed_inverse_slots({(0, 2)}, {"A": (4, 2, 0), "B": (2, 3, 1)}, 149, Fraction(11))
    target46 = (0, ((1, 2, 3, 4), (5, 6, 7, 8, 9, 10)), ((11, 12),))
    target44 = (0, ((1, 2, 3, 4), (5, 6, 7, 8)), ((9, 10),))
    check_skeleton_target("4+6", target46, {3: 8, 5: 12}, Fraction(19, 30))
    check_skeleton_target("4+4", target44, {3: 16}, Fraction(2, 3))
    check_exact_formulas()
    print("RESULT: all listed independent checks completed successfully; this is not a proof of the full conjecture")


if __name__ == "__main__":
    main()
