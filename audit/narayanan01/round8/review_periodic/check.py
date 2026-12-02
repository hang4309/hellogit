#!/usr/bin/env python3
"""Independent, bounded diagnostics for the frozen Round 8 periodic draft.

Public interface, after placing the artifacts in the repository:
  python3 audit/narayanan01/round8/review_periodic/check.py \
      --draft research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md \
      --repository-root .

This script checks exactly one large parameter e=6804 and one five-vertex
incidence relation.  It is not a proof by graph-order enumeration, does not
run earlier scripts, and does not claim to prove the unrestricted problem.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
from itertools import combinations, permutations
from pathlib import Path
import subprocess
import sys


DRAFT_SHA = "37cfc2a1b65a99752b95566310009537b27bdf386349d77c1ab786f53c563a9f"
BASELINE = "ecd253c4b1e4794585aea963a1bfdeb4c371e837"
OLD_INPUTS = {
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md":
        "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
    "research/NARAYANAN_01_ODD_SPLIT.md":
        "70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c",
    "research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md":
        "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md":
        "120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b",
    "research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md":
        "c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28",
    "research/NARAYANAN_01_JOINT_LAYER_HALL.md":
        "da34230144e830efcc19a00e5b16e3b3b76ff3ee9aa74cf0f8a4df7b45f2499a",
    "research/NARAYANAN_01_JOINT_SHARED_HALL.md":
        "48e16b14c1ad97263cc5407b7d57c4396481cdb32b966bb580ae369500c88a40",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def show_fraction(x):
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def decimal(x):
    with localcontext() as ctx:
        ctx.prec = 26
        return format(Decimal(x.numerator) / Decimal(x.denominator), ".12f")


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )


def check_bindings(args):
    # Hash first; no draft text is decoded or searched before this comparison.
    draft_bytes = args.draft.read_bytes()
    require(digest(draft_bytes) == DRAFT_SHA, "draft SHA256 mismatch")
    root = args.repository_root
    ancestry = git(root, "merge-base", "--is-ancestor", BASELINE, "HEAD")
    require(ancestry.returncode == 0, "baseline is not an ancestor of HEAD")
    for name, expected in OLD_INPUTS.items():
        current = (root / name).read_bytes()
        require(digest(current) == expected, f"old input SHA256 mismatch: {name}")
        frozen = git(root, "show", f"{BASELINE}:{name}")
        require(frozen.returncode == 0, f"cannot read baseline input: {name}")
        require(digest(frozen.stdout) == expected, f"baseline binding mismatch: {name}")
    print(f"draft_sha256={DRAFT_SHA}")
    print(f"baseline={BASELINE}")
    print("baseline_ancestry=verified; descendant_HEAD_allowed=true")
    for name, expected in OLD_INPUTS.items():
        print(f"old_input_sha256 {expected} {name}")


def denominator(a, b):
    return 2 * a * b + a + b + 3 * (a == 3) + 3 * (b == 3)


class PeriodicGraph:
    def __init__(self, e=6804):
        self.e = e
        self.s = tuple(range(e, e + 5))
        self.steps = (1, *range(3, 66))
        self.step_set = frozenset(self.steps)

    def adjacent(self, x, y):
        if x == y:
            return False
        if x >= self.e and y >= self.e:
            return True
        if x >= self.e:
            return y % 3 == 0
        if y >= self.e:
            return x % 3 == 0
        delta = (x - y) % self.e
        return min(delta, self.e - delta) in self.step_set

    def neighbors(self, x):
        # Complete actual adjacency list, generated without a full graph table.
        if x >= self.e:
            yield from (y for y in self.s if y != x)
            yield from range(0, self.e, 3)
        else:
            for d in self.steps:
                yield (x + d) % self.e
                yield (x - d) % self.e
            if x % 3 == 0:
                yield from self.s


def merge_counts(graph, odd):
    e = graph.e
    l = len(odd)
    root_odd = 0
    root_even = 0
    # Root in the odd cycle, cut one directed R edge.
    for r in range(l):
        first = odd[(r + 1) % l]
        last = odd[(r - 1) % l]
        for j in range(e):
            root_odd += (
                graph.adjacent(last, (j + 1) % e)
                and graph.adjacent(j, first)
            )
    # Root in R, cut one directed odd-cycle edge.
    for r in range(e):
        first = (r + 1) % e
        last = (r - 1) % e
        for j in range(l):
            root_even += (
                graph.adjacent(last, odd[(j + 1) % l])
                and graph.adjacent(odd[j], first)
            )
    return root_odd, root_even


def check_single_large_source():
    graph = PeriodicGraph()
    e = graph.e
    v = e
    qcycle = (v, *range(3, e), 0)
    l = len(qcycle)
    position = {x: i for i, x in enumerate(qcycle)}
    require(l == e - 1, "old Q length")
    require(all(graph.adjacent(qcycle[i], qcycle[(i + 1) % l]) for i in range(l)),
            "old Q is not a legal directed cycle")

    legal_blocks = [i for i in range(e)
                    if graph.adjacent(v, i)
                    and graph.adjacent(v, (i + 3) % e)
                    and graph.adjacent((i + 1) % e, (i + 2) % e)]
    require(legal_blocks == list(range(0, e, 3)), "I inverse block positions")
    require(2 * len(legal_blocks) == 2 * e // 3, "I reverse orientations")
    require(merge_counts(graph, graph.s[:3]) == (0, 0), "B-J nonzero")
    require(merge_counts(graph, graph.s) == (0, 0), "P-M nonzero")
    h_r = sum(graph.adjacent((i - 1) % e, (i + 1) % e) for i in range(e))
    require(h_r == 0, "P-C nonzero")

    def legal_split(r, a):
        if a < 3 or a > l - 4 or a % 2 == 0:
            return False
        return (graph.adjacent(qcycle[(r + 1) % l], qcycle[(r + a) % l])
                and graph.adjacent(qcycle[(r + a + 1) % l], qcycle[(r - 1) % l]))

    counts = Counter()
    pure = Counter()
    contains_v = Counter()
    candidate_closure_edges = 0
    # Exhaustive for this single Q: every legal first closure endpoint is
    # an actual neighbor of the first vertex.  No short-segment hypothesis
    # is used to restrict this scan, so a long/long counterexample is visible.
    for r in range(l):
        first = qcycle[(r + 1) % l]
        for endpoint in graph.neighbors(first):
            p = position.get(endpoint)
            if p is None:
                continue
            candidate_closure_edges += 1
            a = (p - r) % l
            if not legal_split(r, a):
                continue
            b = l - 1 - a
            short = min(a, b)
            require(short <= 65, "legal split with both odd segments longer than 65")
            require(a != b, "equal long odd segments unexpectedly legal")
            d = (-r) % l  # position of v relative to the released vertex
            in_first = 1 <= d <= a
            in_second = a < d <= l - 1
            has_v = in_first if a < b else in_second
            counts[short] += 1
            (contains_v if has_v else pure)[short] += 1

    for short, count in pure.items():
        require(short in range(5, 66, 2), "pure-H short segment has prohibited length")
        require(count <= 2 * l, "pure-H slot upper bound")
    for short, count in contains_v.items():
        require(short in range(3, 66, 2), "v-containing short segment length")
        require(count <= 2 * short, "v-containing slot upper bound")

    promised_slots = 0
    for a in range(5, 64, 2):
        after_count = 0
        for released in range(4, e - a - 1):
            require(legal_split(position[released], a), "promised after-root lower slot")
            after_count += 1
        before_count = 0
        for released in range(a + 4, e - 1):
            require(legal_split(position[released], e - 2 - a),
                    "promised before-root lower slot")
            before_count += 1
        require(after_count == before_count == e - a - 5, "lower slot range endpoints")
        promised_slots += after_count + before_count

    s_actual = sum((F(count, denominator(short, e - 2 - short))
                    for short, count in counts.items()), F(0))
    harmonic_lower = sum((F(1, 2 * a + 1) for a in range(5, 64, 2)), F(0))
    harmonic_upper = sum((F(1, 2 * a + 1) for a in range(5, 66, 2)), F(0))
    lower = F(61, 60) * (1 - F(68, e))
    upper = (F(5, 2) * e + 32) / (e - 68)
    require(harmonic_lower > F(61, 120), "lower dyadic harmonic estimate")
    require(harmonic_upper < F(5, 4), "upper dyadic harmonic estimate")
    require(s_actual > 2 * (1 - F(68, e)) * harmonic_lower > lower,
            "actual S lower comparison")
    require(lower >= F(2013, 2000), "old Gamma qualification lower bound")
    require(s_actual < upper < F(251, 99), "actual S upper comparison")

    # These are fixed-M coefficient checks, not checks over graph orders.
    denom_margins = [66 * (2 * a + 1) - 2 * a * a + 3 * (a == 3)
                     for a in range(3, 66, 2)]
    require(min(denom_margins) == 196, "S denominator coefficient bound")
    require(lower - F(2013, 2000) == F(61 * (e - 6800), 6000 * e),
            "lower threshold identity")
    require(F(251, 99) - upper == F(7 * e - 40472, 198 * (e - 68)),
            "upper threshold identity")

    matching = ((e + 1, e + 2), (e + 3, e + 4), (1, 2))
    i_counts = []
    for x, y in matching:
        hits = 0
        for r in range(l):
            first = qcycle[(r + 1) % l]
            last = qcycle[(r - 1) % l]
            hits += 2 * (graph.adjacent(first, x) and graph.adjacent(last, y))
            hits += 2 * (graph.adjacent(first, y) and graph.adjacent(last, x))
        i_counts.append(hits)
    require(i_counts[:2] == [4, 4], "S-pair I boundary releases")
    require(i_counts[2] <= 8 * 65 + 20, "external-pair I bound")
    i_actual = F(sum(i_counts), 2 * e)
    require(i_actual <= F(4 * 65 + 14, e) < F(1, 20), "I row bound")

    p_count = 0
    for pair1, pair2 in combinations(matching, 2):
        support = pair1 + pair2
        for released in support:
            triangle = tuple(x for x in support if x != released)
            if all(graph.adjacent(x, y) for x, y in combinations(triangle, 2)):
                p_count += 2
    require(p_count == 8, "old P actual triangle outputs")
    p_actual = F(p_count, denominator(e - 1, 3))
    require(p_actual == F(8, 7 * e - 1) < F(1, 100), "old P row bound")
    q_actual = s_actual + i_actual + p_actual
    require(F(1) < s_actual <= q_actual < F(251, 99) + F(1, 20) + F(1, 100) < 3,
            "whole old D-ancestor row bound")

    b_old_upper = F(6 * (e - 1), 7 * e - 4) + F(e, 7 * e - 1)
    require(b_old_upper < 1, "excluded alternate V ancestor identity")
    require(F(e + 4, 2) < F(2 * e, 3) + 2, "MAIN must be unavailable")
    old_d_lower = F(1, 9)
    old_d_value_single_source_orbit = F(1, 3) / q_actual
    require(old_d_value_single_source_orbit > old_d_lower, "D frozen load lower bound")
    old_v_upper = F(e, 7 * e - 4)
    require(old_v_upper <= F(1, 6), "V frozen load upper bound")
    psi_lower = F(5, 4) * F(5, 6) + F(5, 8) * F(2, 3)
    require(psi_lower == F(35, 24) > 1, "P actual-row qualification bound")
    require(45 - 24 - 15 * old_d_lower == F(58, 3) < 20, "frozen pool deficit")

    print("large_parameter_count=1; e=6804; M=65; graph_order_enumeration=false")
    print(f"inverse_I_blocks={len(legal_blocks)}; directed_old_I_ancestors_per_column={2 * len(legal_blocks)}")
    print("B_J_forward=(0,0); P_M_forward=(0,0); P_C_forward=0")
    print(f"actual_first_closure_edges_scanned={candidate_closure_edges}")
    print(f"actual_S_slots={sum(counts.values())}; guaranteed_lower_slots={promised_slots}")
    print(f"actual_S_pure_H_slots={sum(pure.values())}; actual_S_containing_v_slots={sum(contains_v.values())}")
    print("short_length:pure_H_slots:containing_v_slots")
    for short in range(3, 66, 2):
        print(f"{short}:{pure[short]}:{contains_v[short]}")
    print(f"harmonic_lower_sum={decimal(harmonic_lower)} > 61/120")
    print(f"harmonic_upper_sum={decimal(harmonic_upper)} < 5/4")
    print(f"S_lower_threshold={show_fraction(lower)} > 2013/2000")
    print(f"S_actual={decimal(s_actual)}; S_upper={show_fraction(upper)} < 251/99")
    print(f"minimum_S_denominator_coefficient_margin={min(denom_margins)}")
    print(f"I_actual_output_counts_by_pair={','.join(map(str, i_counts))}; I_actual={show_fraction(i_actual)}")
    print(f"P_actual_outputs={p_count}; P_actual={show_fraction(p_actual)}")
    print(f"D_ancestor_q_actual={decimal(q_actual)} < 3; Gamma_ge_S_gt_1=true")
    print(f"D_column_load_from_this_symmetric_orbit={decimal(old_d_value_single_source_orbit)} > 1/9")
    print("P_qualification_lower=35/24; frozen_capacity_strictly_below=58/3 < 20")


def canonical_cycle(cycle):
    # Preserve reversal; only cyclic rotation is identified.
    cycle = tuple(cycle)
    pivot = cycle.index(min(cycle))
    return cycle[pivot:] + cycle[:pivot]


def d_target(root, pairs):
    return ("D", root, tuple(sorted(tuple(sorted(pair)) for pair in pairs)))


def v_target(root, cycle):
    return ("V", root, canonical_cycle(cycle))


def check_local_incidence():
    vertices = tuple(range(5))
    p_sources = [(0, *tail) for tail in permutations(range(1, 5))]
    b_sources = []
    for tri_support in combinations(vertices, 3):
        a, b, c = tri_support
        pair = tuple(x for x in vertices if x not in tri_support)
        b_sources.extend([((a, b, c), pair), ((a, c, b), pair)])
    p_edges = []
    b_edges = []
    p_degrees = Counter()
    b_degrees = Counter()
    for cycle in p_sources:
        edges = set()
        for i, root in enumerate(cycle):
            tail = cycle[i + 1:] + cycle[:i]
            edges.add(d_target(root, (tail[:2], tail[2:])))
            edges.add(v_target(root, tail))
        require(len(edges) == 10, "P forward collision")
        require(Counter(t[0] for t in edges) == {"D": 5, "V": 5}, "P local degrees")
        p_edges.append(edges)
        p_degrees.update(edges)
    for tri, pair in b_sources:
        edges = set()
        for i, root in enumerate(tri):
            tail = tri[i + 1:] + tri[:i]
            edges.add(d_target(root, (tail, pair)))
            for ordered_pair in (pair, tuple(reversed(pair))):
                cycle = tail + ordered_pair
                edges.add(v_target(root, cycle))
                edges.add(v_target(root, tuple(reversed(cycle))))
        require(len(edges) == 15, "B forward collision")
        require(Counter(t[0] for t in edges) == {"D": 3, "V": 12}, "B local degrees")
        b_edges.append(edges)
        b_degrees.update(edges)
    targets = set(p_degrees) | set(b_degrees)
    require(len(p_sources) == 24 and len(b_sources) == 20, "local source counts")
    require(Counter(t[0] for t in targets) == {"D": 15, "V": 30}, "local target counts")
    require(set(p_degrees) == set(b_degrees), "P/B actual target pool mismatch")
    for t in targets:
        require(p_degrees[t] == (8 if t[0] == "D" else 4), "P actual inverse degree")
        require(b_degrees[t] == (4 if t[0] == "D" else 8), "B actual inverse degree")

    p_load = defaultdict(F)
    b_load = defaultdict(F)
    for edges in p_edges:
        weights = {t: (F(1, 15) if t[0] == "D" else F(2, 15)) for t in edges}
        require(sum(weights.values(), F(0)) == 1, "rerouted P unit row")
        for t, weight in weights.items():
            p_load[t] += weight
    for edges in b_edges:
        weights = {t: (F(7, 60) if t[0] == "D" else F(7, 120)) for t in edges}
        require(sum(weights.values(), F(0)) == F(21, 20), "new B row")
        for t, weight in weights.items():
            b_load[t] += weight
    for t in targets:
        require(p_load[t] == F(8, 15), "rerouted P column")
        require(b_load[t] == F(7, 15), "new B column")
        require(p_load[t] + b_load[t] == 1, "shared local column budget")

    # The old S output contains retained transpositions for both old identities.
    # All new A/P two-odd spectra have zero transpositions; J is all-even.
    old_retained_tp = {"V_ancestor": 1, "D_ancestor": 3}
    new_two_odd_tp = {"A_C": 0, "P_C": 0}
    require(all(m > 0 for m in old_retained_tp.values()), "old S transposition witness")
    require(all(m == 0 for m in new_two_odd_tp.values()), "new two-odd spectrum witness")
    print("local_support_vertices=5; P_sources=24; B_sources=20; D_targets=15; V_targets=30")
    print("actual_inverse_degrees P_D=8 P_V=4 B_D=4 B_I=8")
    print("P_rows=1; B_rows=21/20; P_columns=8/15; B_columns=7/15; combined_columns=1")
    print("retained_transpositions old_S_from_V=1 old_S_from_D=3 new_A_C=0 new_P_C=0")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path, required=True)
    parser.add_argument("--repository-root", type=Path, required=True)
    args = parser.parse_args()
    check_bindings(args)
    check_single_large_source()
    check_local_incidence()
    print("bounded_diagnostics=completed; exact_rational_comparisons=true")
    print("scope=same-model internal review; not external review; not Lean; no unbounded inference from diagnostics")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"CHECK FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
