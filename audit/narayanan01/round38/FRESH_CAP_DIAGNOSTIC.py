#!/usr/bin/env python3
"""Independent R38 audit: no imports from, or execution of, author diagnostics.

All cap units are scaled by w=1. Cyclic cap quantities use twice-units:
a claimant direction receives 2/c from a resource of total four twice-units.
The flow check separately enumerates all integral allocations in tiny networks.
"""

import argparse
import itertools
import json
from fractions import Fraction


def cyclic_check(max_q):
    result = []
    total_words = 0
    for q in range(4, max_q + 1, 2):
        count = 0
        max_claimants = 0
        min_single_twice = None
        double_count = 0
        single_count = 0
        two_claimant_resources = 0
        max_load_twice = 0
        first_two = None
        first_double = None
        for bits in itertools.product((0, 1), repeat=q):
            count += 1
            usable = [bits[(j - 1) % q] == bits[(j + 2) % q] == 1
                      for j in range(q)]
            claims = [[] for _ in range(q)]
            claimants = [[] for _ in range(q)]
            for j in range(q):
                if not usable[j]:
                    continue
                if bits[j] == 0:
                    claims[j].append((j + 1) % q)
                if bits[(j + 1) % q] == 0:
                    claims[j].append((j - 1) % q)
                assert len(claims[j]) == len(set(claims[j])), (q, bits, j)
                for k in claims[j]:
                    assert not usable[k], (q, bits, j, k)
                    claimants[k].append(j)
            for k, claimant_blocks in enumerate(claimants):
                c = len(claimant_blocks)
                max_claimants = max(max_claimants, c)
                assert c <= 2, (q, bits, k, claimant_blocks)
                if c:
                    assert set(claimant_blocks) <= {(k - 1) % q, (k + 1) % q}
                    # Two actual old directions per claimant is the worst case.
                    spent_twice = sum(2 * (2 // c) for _ in claimant_blocks)
                    assert spent_twice <= 4, (q, bits, k, spent_twice)
                if c == 2:
                    two_claimant_resources += 1
                    if first_two is None:
                        first_two = {"word": "".join(map(str, bits)),
                                     "invalid_block": k,
                                     "claimant_blocks": claimant_blocks}
            increment_twice = 0
            for j in range(q):
                if not usable[j]:
                    continue
                missing = 2 - bits[j] - bits[(j + 1) % q]
                cap_twice = sum(2 // len(claimants[k]) for k in claims[j])
                if missing == 1:
                    single_count += 1
                    min_single_twice = (cap_twice if min_single_twice is None
                                        else min(min_single_twice, cap_twice))
                    assert cap_twice >= 1, (q, bits, j, cap_twice)
                elif missing == 2:
                    double_count += 1
                    assert len(claims[j]) == 2, (q, bits, j)
                    assert all(claimants[k] == [j] for k in claims[j]), (q, bits, j)
                    assert cap_twice == 4, (q, bits, j, cap_twice)
                    if first_double is None:
                        first_double = {"word": "".join(map(str, bits)),
                                        "usable_block": j,
                                        "invalid_resources": claims[j]}
                else:
                    assert cap_twice == 0
                increment_twice += 2 * cap_twice
            # Include BOTH unchanged old directions at every usable block.
            load_twice = 4 * sum(usable) + increment_twice
            assert load_twice <= 4 * q, (q, bits, load_twice)
            max_load_twice = max(max_load_twice, load_twice)
        total_words += count
        result.append({"q": q, "words": count,
                       "max_claimants_per_resource": max_claimants,
                       "minimum_single_cap_per_direction_over_w":
                           str(Fraction(min_single_twice, 2)),
                       "single_missing_usable_blocks": single_count,
                       "double_missing_usable_blocks": double_count,
                       "two_claimant_resource_occurrences": two_claimant_resources,
                       "maximum_baseline_plus_allotments_over_w":
                           str(Fraction(max_load_twice, 2)),
                       "full_formal_budget_over_w": 2 * q,
                       "first_two_claimant_case": first_two,
                       "first_double_missing_case": first_double})
    return {"total_words": total_words, "by_q": result}


def local_check():
    """Brute-force BOTH edge withdrawals, independently of the displayed formula."""
    denominator = 6
    cases = 0
    feasible_count = 0
    boundary_count = 0
    for Hn in range(denominator + 1):
        for a in range(Hn + 1):
            for b in range(Hn - a + 1):
                H, A = Fraction(Hn, denominator), Fraction(a + b, denominator)
                B = H - A
                cins = ((1 - H) / (1 - A) if A < 1 else Fraction(1))
                assert 0 <= cins <= 1
                for hn in range(denominator + 1):
                    cases += 1
                    h = Fraction(hn, denominator)
                    # Withdrawals are in units 1 / denominator**2.
                    final_before = denominator * (Hn + hn)
                    budget = denominator ** 2
                    possible_totals = {
                        x + y for x in range(hn * a + 1)
                        for y in range(hn * b + 1)
                        if final_before - x - y <= budget
                    }
                    delta = max(Fraction(0), H + h - 1)
                    formula = delta <= h * A
                    assert bool(possible_totals) == formula, (H, A, h)
                    assert formula == ((1 - h) * (1 - H) >= h * B), (H, A, h)
                    assert formula == (h <= cins), (H, A, h, cins)
                    if possible_totals:
                        feasible_count += 1
                        assert Fraction(min(possible_totals), budget) == delta
                    if delta == h * A:
                        boundary_count += 1
    assert ((1 - Fraction(1)) / (1 - Fraction(0))) == 0
    return {"cases": cases, "feasible_cases": feasible_count,
            "exact_boundary_cases": boundary_count,
            "A_equals_H_equals_1_maximum_insertion": "1",
            "withdrawal_grid_denominator": denominator ** 2}


def flow_check():
    """Exhaust all 3-column/2-root networks with capacities and demands 0..2.

    Feasibility is computed by direct enumeration of every permitted root
    allocation, not by max-flow, min-cut, or the theorem being tested.
    """
    columns, roots = 3, 2
    subsets = [tuple(t for t in range(columns) if mask & (1 << t))
               for mask in range(1 << columns)]
    all_demands = list(itertools.product(range(3), repeat=columns))
    cases = 0
    feasible_cases = 0
    singleton_only_false_positives = 0
    s15_networks = 0
    s15_checks = 0
    first_joint_obstruction = None
    for flat in itertools.product(range(3), repeat=columns * roots):
        edges = [flat[r * columns:(r + 1) * columns] for r in range(roots)]
        for caps in itertools.product(range(3), repeat=roots):
            options = [
                [x for x in itertools.product(*(range(e + 1) for e in edges[r]))
                 if sum(x) <= caps[r]]
                for r in range(roots)
            ]
            reachable = {
                tuple(left[t] + right[t] for t in range(columns))
                for left in options[0] for right in options[1]
            }
            right_sides = [sum(min(caps[r], sum(edges[r][t] for t in Z))
                               for r in range(roots)) for Z in subsets]
            s15 = all(caps[r] >= sum(edges[r]) for r in range(roots))
            if s15:
                s15_networks += 1
            for demand in all_demands:
                cases += 1
                feasible = demand in reachable
                inequalities = [sum(demand[t] for t in Z) <= rhs
                                for Z, rhs in zip(subsets, right_sides)]
                cut_test = all(inequalities)
                assert feasible == cut_test, (edges, caps, demand, inequalities)
                feasible_cases += feasible
                singleton_test = all(inequalities[1 << t] for t in range(columns))
                if singleton_test and not feasible:
                    singleton_only_false_positives += 1
                    if first_joint_obstruction is None:
                        failing_mask = next(k for k, value in enumerate(inequalities) if not value)
                        first_joint_obstruction = {
                            "root_by_column_edge_caps": edges,
                            "root_caps": caps, "column_demands": demand,
                            "failing_columns": subsets[failing_mask],
                            "failing_lhs": sum(demand[t] for t in subsets[failing_mask]),
                            "failing_rhs": right_sides[failing_mask]}
                if s15:
                    s15_checks += 1
                    local_caps = all(demand[t] <= sum(edges[r][t] for r in range(roots))
                                     for t in range(columns))
                    assert cut_test == singleton_test == local_caps
    return {"network_demand_cases": cases, "feasible_cases": feasible_cases,
            "singleton_only_false_positives_without_S15": singleton_only_false_positives,
            "networks_satisfying_S15": s15_networks,
            "S15_reduction_cases": s15_checks,
            "first_joint_obstruction": first_joint_obstruction}


def explicit_negative_controls():
    # Wrong rule: award w per old direction to EACH claimant of ONE resource.
    word = (1, 1, 0, 1, 1, 0)
    q = len(word)
    k = 0
    claimant_blocks = []
    for j in range(q):
        if word[(j - 1) % q] * word[(j + 2) % q] != 1:
            continue
        if (word[j] == 0 and (j + 1) % q == k) or (
                word[(j + 1) % q] == 0 and (j - 1) % q == k):
            claimant_blocks.append(j)
    assert claimant_blocks == [1, 5]
    wrong_charge = 2 * len(claimant_blocks)
    assert wrong_charge == 4 > 2
    # S7 proportional allocation need not respect smaller root caps if S15 is absent.
    # c0 has one unit available at either root; c1 has one only at r0.
    proportional_root_loads = (Fraction(3, 2), Fraction(1, 2))
    root_caps = (1, 1)
    assert proportional_root_loads[0] > root_caps[0]
    return {
        "unshared_resource_mutant": {"word": "110110", "resource": 0,
                                      "claimants": claimant_blocks,
                                      "wrong_charge_over_w": wrong_charge,
                                      "actual_resource_over_w": 2},
        "proportional_S7_without_S15_mutant": {
            "root_by_column_edge_caps": [[1, 1], [1, 0]],
            "column_deficits": [1, 1], "root_caps": list(root_caps),
            "proportional_root_loads": [str(x) for x in proportional_root_loads],
            "feasible_alternative_root_by_column_flow": [[0, 1], [1, 0]]}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-q", type=int, default=18)
    args = parser.parse_args()
    assert args.max_q >= 4 and args.max_q % 2 == 0
    result = {"scope": "Independent local cyclic budget and cap-flow checks only",
              "cyclic": cyclic_check(args.max_q),
              "local_withdrawal": local_check(),
              "root_flow": flow_check(),
              "negative_controls": explicit_negative_controls(),
              "assertion_errors": 0}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
