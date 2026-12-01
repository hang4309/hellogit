#!/usr/bin/env python3
"""Targeted, exact verification of the frozen join proposal.

This program neither imports nor modifies the author's program.  Counts are
obtained from literal permutations; cycles are independently normalized by
their least vertex.  Series use frozenset supports and rational coefficients.
The tests are selected for specific normalization and domain risks, not a
scan through graph tables.  This is finite verification, not a proof for all n.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
from itertools import combinations, permutations
import json
from math import factorial
from pathlib import Path
import platform
import subprocess
import sys


ROOT = Path("/workspace/scratch/3db789d8a59e")
FROZEN = {
    ROOT / "exploration_structural/proof.md":
        "b075d67342089e5994b1aa19cc6c472c53516a7e9be497000a664eb5aef23cf8",
    ROOT / "exploration_structural/check_join_identities.py":
        "340360a01a79e26ea8fac8950337294832f1dba5c356fece8bd6d3527e597765",
}
EMPTY = frozenset()
ONE = {EMPTY: Fraction(1)}


@dataclass(frozen=True)
class Graph:
    vertices: tuple[int, ...]
    edges: frozenset[tuple[int, int]]

    def adjacent(self, u, v):
        return tuple(sorted((u, v))) in self.edges


def graph(n, edges):
    return Graph(tuple(range(n)), frozenset(tuple(sorted(e)) for e in edges))


def shifted(g, offset):
    return Graph(tuple(v + offset for v in g.vertices),
                 frozenset((u + offset, v + offset) for u, v in g.edges))


def combine(g, h, join):
    assert not set(g.vertices) & set(h.vertices)
    edges = set(g.edges | h.edges)
    if join:
        edges |= {tuple(sorted((u, v))) for u in g.vertices for v in h.vertices}
    return Graph(tuple(sorted(g.vertices + h.vertices)), frozenset(edges))


def complement(g):
    return Graph(g.vertices, frozenset(e for e in combinations(g.vertices, 2)
                                      if e not in g.edges))


def subsets(vertices):
    for k in range(len(vertices) + 1):
        for s in combinations(vertices, k):
            yield frozenset(s)


def clean(series):
    return {s: Fraction(a) for s, a in series.items() if a}


def add(*args):
    result = defaultdict(Fraction)
    for series in args:
        for s, a in series.items():
            result[s] += a
    return clean(result)


def scale(series, scalar):
    return clean({s: scalar * a for s, a in series.items()})


def subtract(a, b):
    return add(a, scale(b, -1))


def multiply(a, b):
    result = defaultdict(Fraction)
    for s, a_s in a.items():
        for t, b_t in b.items():
            if s.isdisjoint(t):
                result[s | t] += a_s * b_t
    return clean(result)


def geometric(t, n):
    assert not t.get(EMPTY, 0)
    answer, term = dict(ONE), dict(ONE)
    for _ in range(1, n + 1):
        term = multiply(term, t)
        answer = add(answer, term)
    assert not multiply(term, t)
    return answer


def exponential(t, n):
    assert not t.get(EMPTY, 0)
    answer, term = dict(ONE), dict(ONE)
    for r in range(1, n + 1):
        term = scale(multiply(term, t), Fraction(1, r))
        answer = add(answer, term)
    assert not multiply(term, t)
    return answer


def cycle_decomposition(vertices, images):
    mapping = dict(zip(vertices, images))
    unseen = set(vertices)
    cycles = []
    while unseen:
        first = min(unseen)
        cycle, v = [], first
        while v in unseen:
            unseen.remove(v)
            cycle.append(v)
            v = mapping[v]
        assert v == first
        cycles.append(tuple(cycle))
    return cycles


def direct_counts(g, left=None):
    """Enumerate each ordered vertex list and each permutation literally."""
    h, c, bare = {}, {}, {}
    cross_covers, cover_cycle_histograms = {}, {}
    examined = 0
    for support in subsets(g.vertices):
        vertices = tuple(sorted(support))
        h_count = c_count = bare_count = crossing_count = 0
        histogram = Counter()
        for order in permutations(vertices):
            examined += 1
            if all(g.adjacent(order[i], order[i + 1])
                   for i in range(len(order) - 1)):
                h_count += 1
            if all(v == image or g.adjacent(v, image)
                   for v, image in zip(vertices, order)):
                c_count += 1
                if all(v != image for v, image in zip(vertices, order)):
                    bare_count += 1
                if left is not None:
                    cycles = cycle_decomposition(vertices, order)
                    if all(any(v in left for v in cycle)
                           and any(v not in left for v in cycle)
                           for cycle in cycles):
                        crossing_count += 1
                        histogram[len(cycles)] += 1
        h[support], c[support], bare[support] = h_count, c_count, bare_count
        if left is not None:
            cross_covers[support] = crossing_count
            cover_cycle_histograms[support] = dict(sorted(histogram.items()))
    return {
        "H": clean(h), "C": clean(c), "per_B": clean(bare),
        "cross_covers": clean(cross_covers),
        "cover_cycle_histograms": cover_cycle_histograms,
        "permutations_examined": examined,
    }


def direct_crossing_cycles(g, left):
    """Fix the least vertex as start; retain both directed orientations."""
    by_pairs = defaultdict(lambda: defaultdict(Fraction))
    reversed_identified = defaultdict(Fraction)
    for support in subsets(g.vertices):
        if len(support) < 2 or not support & left or not support - left:
            continue
        vertices = sorted(support)
        anchor = vertices[0]
        for tail in permutations(vertices[1:]):
            cycle = (anchor,) + tail
            if not all(g.adjacent(cycle[i], cycle[(i + 1) % len(cycle)])
                       for i in range(len(cycle))):
                continue
            transitions = sum((cycle[i] in left) !=
                              (cycle[(i + 1) % len(cycle)] in left)
                              for i in range(len(cycle)))
            assert transitions > 0 and transitions % 2 == 0
            by_pairs[transitions // 2][support] += 1
            reversal = (anchor,) + tuple(reversed(tail))
            if cycle <= reversal:
                reversed_identified[support] += 1
    return {k: clean(s) for k, s in by_pairs.items()}, clean(reversed_identified)


def number(value):
    value = Fraction(value)
    return value.numerator if value.denominator == 1 else str(value)


def first_difference(expected, observed):
    supports = sorted(set(expected) | set(observed), key=lambda s: (len(s), sorted(s)))
    for support in supports:
        if expected.get(support, 0) != observed.get(support, 0):
            return {
                "support": sorted(support),
                "expected": number(expected.get(support, 0)),
                "observed": number(observed.get(support, 0)),
            }
    return None


def equal(expected, observed, label):
    difference = first_difference(expected, observed)
    assert difference is None, (label, difference)


def run_join_case(name, left_graph, right_graph, cograph_inputs, purpose):
    left = left_graph
    right = shifted(right_graph, len(left.vertices))
    n = len(left.vertices) + len(right.vertices)
    joined = combine(left, right, True)
    union = combine(left, right, False)
    a, b = direct_counts(left), direct_counts(right)
    j = direct_counts(joined, frozenset(left.vertices))
    u = direct_counts(union)
    p1, p2 = subtract(a["H"], ONE), subtract(b["H"], ONE)
    d1, d2 = subtract(a["C"], a["H"]), subtract(b["C"], b["H"])
    q = multiply(p1, p2)
    inverse = geometric(q, n)
    expected_join_h = multiply(multiply(a["H"], b["H"]), inverse)
    expected_join_c = multiply(multiply(a["C"], b["C"]), inverse)
    equal(j["H"], expected_join_h, name + ": join paths")
    equal(j["C"], expected_join_c, name + ": join covers")
    equal(u["H"], add(ONE, p1, p2), name + ": union paths")
    equal(u["C"], multiply(a["C"], b["C"]), name + ": union covers")
    numerator = add(multiply(d1, b["H"]), multiply(a["H"], d2), multiply(d1, d2))
    equal(subtract(j["C"], j["H"]), multiply(numerator, inverse), name + ": join defect")
    equal(subtract(u["C"], u["H"]), add(numerator, q), name + ": union defect")

    direct_log_by_k, identified = direct_crossing_cycles(joined, frozenset(left.vertices))
    log_series, raw_powers, power = {}, {}, dict(ONE)
    for k in range(1, min(len(left.vertices), len(right.vertices)) + 1):
        power = multiply(power, q)
        expected_k = scale(power, Fraction(1, k))
        equal(direct_log_by_k.get(k, {}), expected_k, name + f": one cycle k={k}")
        log_series = add(log_series, expected_k)
        raw_powers = add(raw_powers, power)
    equal(j["cross_covers"], exponential(log_series, n), name + ": exponential sets")
    equal(j["cross_covers"], inverse, name + ": crossing cover factor")

    equality_checks = 0
    if cograph_inputs:
        for g, counts in [(joined, j), (union, u)]:
            for support in subsets(g.vertices):
                if not support:
                    continue
                complete = all(g.adjacent(v, w) for v, w in combinations(support, 2))
                gap = counts["C"].get(support, 0) - counts["H"].get(support, 0)
                assert gap >= 0 and (gap == 0) == complete, (name, support, gap)
                equality_checks += 1

    whole = frozenset(joined.vertices)
    record = {
        "name": name, "purpose": purpose, "n": n,
        "coefficient_supports_per_identity": 2 ** n,
        "identities_checked": ["join_path", "join_cover", "union_path", "union_cover",
                               "join_defect", "union_defect", "one_crossing_cycle_each_k",
                               "crossing_cover_exponential", "crossing_cover_geometric"],
        "join_full": {key: number(j[key].get(whole, 0)) for key in ("H", "C")},
        "union_full": {key: number(u[key].get(whole, 0)) for key in ("H", "C")},
        "full_cross_cycles_by_block_pairs":
            {k: number(s.get(whole, 0)) for k, s in sorted(direct_log_by_k.items())},
        "full_cross_covers_by_number_of_cycles": j["cover_cycle_histograms"][whole],
        "cograph_induced_equality_checks": equality_checks,
        "direct_permutations_examined": sum(x["permutations_examined"] for x in (a, b, j, u)),
    }
    internal = {"p1": p1, "p2": p2, "q": q, "inverse": inverse,
                "log": log_series, "raw_powers": raw_powers,
                "cross_covers": j["cross_covers"], "identified": identified,
                "H": j["H"], "graph": joined}
    return record, internal


def permutation_sign(order):
    return -1 if sum(order[i] > order[j] for i in range(len(order))
                     for j in range(i + 1, len(order))) % 2 else 1


def exact_determinant(a):
    n = len(a)
    total = 0
    for order in permutations(range(n)):
        product = permutation_sign(order)
        for i, j in enumerate(order):
            product *= a[i][j]
        total += product
    return total


def exact_inertia(matrix):
    """Congruence elimination, including exact 2x2 pivots and zero blocks."""
    a = [[Fraction(value) for value in row] for row in matrix]
    positive = negative = zero = 0
    while a:
        n = len(a)
        diagonal = next((i for i in range(n) if a[i][i]), None)
        if diagonal is not None:
            order = [diagonal] + [i for i in range(n) if i != diagonal]
            a = [[a[i][j] for j in order] for i in order]
            pivot = a[0][0]
            positive += pivot > 0
            negative += pivot < 0
            a = [[a[i][j] - a[i][0] * a[0][j] / pivot
                  for j in range(1, n)] for i in range(1, n)]
            continue
        pair = next(((i, j) for i in range(n) for j in range(i + 1, n) if a[i][j]), None)
        if pair is None:
            zero += n
            break
        i, j = pair
        order = [i, j] + [k for k in range(n) if k not in pair]
        a = [[a[u][v] for v in order] for u in order]
        pivot = a[0][1]
        positive += 1
        negative += 1
        a = [[a[u][v] - (a[u][0] * a[1][v] + a[u][1] * a[0][v]) / pivot
              for v in range(2, n)] for u in range(2, n)]
    return {"positive": positive, "negative": negative, "zero": zero}


def run_spectral_case(name, g, purpose):
    counts = direct_counts(g)
    universe = frozenset(g.vertices)
    minors, inertias, weighted_gaps = {}, {}, {}
    h_sum = c_sum = 0
    for support in subsets(g.vertices):
        vertices = sorted(support)
        m = [[int(not g.adjacent(i, j)) for j in vertices] for i in vertices]
        determinant = exact_determinant(m)
        inertia = exact_inertia(m)
        assert sum(inertia.values()) == len(support)
        assert bool(inertia["zero"]) == (determinant == 0)
        if determinant:
            assert (determinant < 0) == (inertia["negative"] % 2 == 1)
        minors[support], inertias[support] = determinant, inertia
        weight = counts["per_B"].get(universe - support, 0)
        h_sum += determinant * weight
        c_sum += weight
        weighted_gaps[support] = (1 - determinant) * weight
    observed_h, observed_c = counts["H"].get(universe, 0), counts["C"].get(universe, 0)
    assert h_sum == observed_h, (name, "Irving-Omar", h_sum, observed_h)
    assert c_sum == observed_c, (name, "fixed-point expansion", c_sum, observed_c)
    nnegative = inertias[universe]["negative"]
    assert all(value["negative"] <= nnegative for value in inertias.values())
    all_minor_bounds = all(value <= 1 for value in minors.values())
    if nnegative <= 1:
        assert all_minor_bounds and observed_c >= observed_h
    if all_minor_bounds:
        assert observed_c >= observed_h
    return {
        "name": name, "purpose": purpose, "n": len(g.vertices),
        "H_direct": number(observed_h), "H_identity": number(h_sum),
        "C_direct": number(observed_c), "C_fixed_point_sum": number(c_sum),
        "M_inertia": inertias[universe], "M_determinant": minors[universe],
        "all_principal_determinants_at_most_one": all_minor_bounds,
        "principal_determinants_greater_than_one": [
            {"support": sorted(s), "determinant": d} for s, d in minors.items() if d > 1],
        "positive_weighted_defect_sum": number(sum(v for v in weighted_gaps.values() if v > 0)),
        "negative_weighted_defect_sum": number(sum(v for v in weighted_gaps.values() if v < 0)),
        "principal_submatrices_checked": 2 ** len(g.vertices),
    }


def mutation_record(name, expected, wrong):
    difference = first_difference(expected, wrong)
    assert difference is not None, ("mutation was not detected", name)
    return {"mutation": name, "detected": True, "first_difference": difference}


def local_injection_obstruction():
    g = graph(3, combinations(range(3), 2))
    input_paths = list(permutations(g.vertices))
    output_union = set()
    per_input_allowed = []
    for path in input_paths:
        path_edges = {tuple(sorted((path[i], path[i + 1]))) for i in range(2)}
        allowed = []
        for images in permutations(g.vertices):
            if all(v == image or tuple(sorted((v, image))) in path_edges
                   for v, image in zip(g.vertices, images)):
                cycles = cycle_decomposition(g.vertices, images)
                assert all(len(cycle) <= 2 for cycle in cycles)
                allowed.append(images)
                output_union.add(images)
        per_input_allowed.append(len(allowed))
    assert len(input_paths) == 6 and len(output_union) == 4
    return {"graph": "K3", "oriented_input_paths": len(input_paths),
            "union_of_all_path_edge_supported_outputs": len(output_union),
            "allowed_output_counts_per_input": per_input_allowed,
            "output_permutations_as_images_of_0_1_2": sorted(output_union)}


def verify_hashes():
    records = []
    for path, expected in FROZEN.items():
        observed = hashlib.sha256(path.read_bytes()).hexdigest()
        assert observed == expected, (str(path), expected, observed)
        records.append({"file": str(path), "expected": expected, "observed": observed})
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "review_join")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    hashes_before = verify_hashes()
    log_lines = []

    def log(value):
        line = json.dumps(value, ensure_ascii=False, sort_keys=True)
        log_lines.append(line)
        print(line, flush=True)

    metadata = {"started_at_utc": datetime.now(timezone.utc).isoformat(),
                "python": sys.version, "platform": platform.platform(),
                "command": " ".join(sys.argv), "frozen_hashes_before": hashes_before}
    log({"metadata": metadata})
    author = subprocess.run([sys.executable, str(ROOT / "exploration_structural/check_join_identities.py")],
                            capture_output=True, text=True, check=False)
    (args.output / "author_execution.log").write_text(author.stdout + author.stderr)
    assert author.returncode == 0, author.stderr
    log({"author_public_test_exit_code": author.returncode,
         "author_stdout": author.stdout.splitlines(),
         "independence_note": "Author test is recorded separately and is not the independent evidence."})

    k1, k2 = graph(1, []), graph(2, [(0, 1)])
    i2, i4 = graph(2, []), graph(4, [])
    k3 = graph(3, combinations(range(3), 2))
    p3 = graph(3, [(0, 1), (1, 2)])
    p4 = graph(4, [(0, 1), (1, 2), (2, 3)])
    edge_isolate = graph(3, [(0, 1)])
    cases = [
        ("K1_join_K1", k1, k1, True, "Empty coefficients, singleton counts and the unique crossing 2-cycle."),
        ("K2_join_K1", k2, k1, True, "Both orientations of a crossing triangle; no division by reversal."),
        ("I2_join_I2", i2, i2, True, "1/k at k=2; two disjoint 2-cycles versus one 4-cycle; exp factorial."),
        ("I4_join_I4", i4, i4, True, "Labelled cyclic rotation and unordered cycle sets through k=4."),
        ("K3_join_P3", k3, p3, True, "Nontrivial ordered internal blocks and complete/noncomplete equality branch."),
        ("K2_plus_K1_join_I2", edge_isolate, i2, True, "Both sides have H=0 and strictly positive full defects."),
        ("P4_join_P3", p4, p3, False, "The identities do not require cograph inputs."),
    ]
    join_results, internals = [], {}
    for name, a, b, is_cograph, purpose in cases:
        result, internal = run_join_case(name, a, b, is_cograph, purpose)
        join_results.append(result)
        internals[name] = internal
        log({"join_case": result})

    balanced = []
    data = internals["I4_join_I4"]
    for k in range(1, 5):
        support = frozenset(list(range(k)) + list(range(4, 4 + k)))
        actual_cycle = data["log"].get(support, 0)
        actual_covers = data["cross_covers"].get(support, 0)
        assert actual_cycle == Fraction(factorial(k) ** 2, k)
        assert actual_covers == factorial(k) ** 2
        balanced.append({"k": k, "one_crossing_cycle": number(actual_cycle),
                         "all_crossing_cycle_covers": number(actual_covers)})
    log({"balanced_singleton_block_controls": balanced})

    square = internals["I2_join_I2"]
    triangle = internals["K2_join_K1"]
    two = internals["K1_join_K1"]
    mutations = [
        mutation_record("omit 1/k from one-cycle series", square["log"], square["raw_powers"]),
        mutation_record("divide directed cycles by 2k", square["log"], scale(square["log"], Fraction(1, 2))),
        mutation_record("use ordered cycle lists instead of exp", square["cross_covers"], geometric(square["log"], 4)),
        mutation_record("identify reversed directed cycles", triangle["log"], triangle["identified"]),
        mutation_record("remove second starting-side orientation in even-block paths", two["H"],
                        add(ONE, multiply(add(two["p1"], two["p2"], two["q"]), two["inverse"]))),
    ]
    partial_join = graph(4, [(0, 2), (0, 3), (1, 2)])
    partial_counts = direct_counts(partial_join)
    mutations.append(mutation_record("apply join path formula after deleting one cross edge",
                                     partial_counts["H"], square["H"]))
    for mutation in mutations:
        log({"normalization_or_domain_negative_control": mutation})

    disconnected_p3s = combine(p3, shifted(p3, 3), False)
    spectral_cases = [
        ("K1", k1, "Looped complement and n=1 identity boundary."),
        ("K5", graph(5, combinations(range(5), 2)), "Positive definite M=I and exact complete equality."),
        ("P4", p4, "Exactly one negative eigenvalue and a negative full determinant."),
        ("K2_plus_K1_join_I2", internals["K2_plus_K1_join_I2"]["graph"],
         "One negative eigenvalue together with an exact zero eigenvalue."),
        ("complement_of_two_P3", complement(disconnected_p3s),
         "Two negative eigenvalues can still satisfy every principal-minor bound; no converse."),
        ("C5", graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
         "Full determinant 3 and a genuinely negative weighted term, while the inequality holds."),
    ]
    spectral_results = []
    for name, g, purpose in spectral_cases:
        result = run_spectral_case(name, g, purpose)
        spectral_results.append(result)
        log({"spectral_case": result})
    assert spectral_results[-1]["M_determinant"] == 3
    assert spectral_results[-1]["M_inertia"]["negative"] == 2
    assert (spectral_results[-1]["C_direct"], spectral_results[-1]["H_direct"]) == (13, 10)
    assert spectral_results[-2]["M_inertia"]["negative"] == 2
    assert spectral_results[-2]["all_principal_determinants_at_most_one"]
    singleton_counts = direct_counts(k1)
    singleton_universe = frozenset(k1.vertices)
    wrong_h = 0
    for support in subsets(k1.vertices):
        vertices = sorted(support)
        wrong_m = [[int(i != j and not k1.adjacent(i, j)) for j in vertices]
                   for i in vertices]
        wrong_h += exact_determinant(wrong_m) * singleton_counts["per_B"].get(
            singleton_universe - support, 0)
    actual_h = singleton_counts["H"][singleton_universe]
    assert actual_h == 1 and wrong_h == 0 and actual_h != wrong_h
    wrong_complement_control = {"mutation": "replace J-B by loopless complement in Proposition 2",
                                "graph": "K1", "H_direct": number(actual_h),
                                "wrong_identity_value": number(wrong_h), "detected": True}
    log({"source_domain_negative_control": wrong_complement_control})
    obstruction = local_injection_obstruction()
    log({"local_injection_obstruction": obstruction})
    hashes_after = verify_hashes()
    result = {
        "metadata": metadata, "author_test_exit_code": author.returncode,
        "join_cases": join_results, "balanced_singleton_block_controls": balanced,
        "normalization_and_domain_negative_controls": mutations + [wrong_complement_control],
        "spectral_cases": spectral_results, "local_injection_obstruction": obstruction,
        "frozen_hashes_after": hashes_after,
        "scope": "Targeted finite checks only; no all-n verification or external peer review.",
        "finished_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    log({"completed": True, "join_cases": len(join_results), "spectral_cases": len(spectral_results),
         "negative_controls_detected": len(mutations) + 1,
         "frozen_artifacts_unchanged": hashes_after == hashes_before})
    (args.output / "verification_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    (args.output / "execution.log").write_text("\n".join(log_lines) + "\n")


if __name__ == "__main__":
    main()
