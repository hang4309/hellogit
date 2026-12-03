#!/usr/bin/env python3
"""Focused exact local diagnostics; not an actual-F Hall counterexample.

The all-parameter proof is in SELECTIVE_LEDGER_REVIEW.md. This script checks
the shared cyclic resources and arithmetic boundary cases used there.
"""

from fractions import Fraction as Q
from itertools import product


def cyclic_caps(word):
    q = len(word)
    usable = [word[(j - 1) % q] * word[(j + 2) % q] for j in range(q)]
    claimants = {k: [] for k in range(q) if not usable[k]}
    claims = {}
    for j in range(q):
        if not usable[j]:
            continue
        blocks = []
        if not word[j]:
            blocks.append((j + 1) % q)
        if not word[(j + 1) % q]:
            blocks.append((j - 1) % q)
        assert len(blocks) == len(set(blocks))
        claims[j] = blocks
        for k in blocks:
            assert not usable[k]
            claimants[k].append(j)
    assert all(len(v) <= 2 for v in claimants.values())

    charges = {k: Q(0) for k in claimants}
    caps_per_direction = {}
    for j, blocks in claims.items():
        if len(blocks) == 2:
            assert all(len(claimants[k]) == 1 for k in blocks)
            cap = Q(2)
            for k in blocks:
                charges[k] += 2  # two old directions, one unit each
        elif len(blocks) == 1:
            cap = Q(1, 2)
            charges[blocks[0]] += 1  # two old directions, half each
        else:
            cap = Q(0)
        caps_per_direction[j] = cap

    assert all(charge <= 2 for charge in charges.values())
    baseline = 2 * sum(usable)
    increment = 2 * sum(caps_per_direction.values())
    assert baseline + increment <= 2 * q
    return usable, claimants, charges, Q(baseline), increment


print("Shared cyclic resource diagnostics (w_R = 1 before normalization)")
for q in (4, 6, 8, 10, 12):
    words = 0
    max_load = Q(0)
    max_claimants = 0
    for word in product((0, 1), repeat=q):
        usable, claimants, charges, baseline, increment = cyclic_caps(word)
        words += 1
        max_load = max(max_load, (baseline + increment) / (2 * q))
        max_claimants = max(max_claimants, max(map(len, claimants.values()), default=0))
    print(f"q={q}: words={words}, max_claimants={max_claimants}, "
          f"max_baseline_plus_lower_caps/formal_budget={max_load}")

word = tuple(map(int, "110110"))
usable, claimants, charges, baseline, increment = cyclic_caps(word)
print(f"C6 word 110110: usable_blocks={[j for j, a in enumerate(usable) if a]}, "
      f"invalid_block_0_claimants={claimants[0]}, "
      f"shared_charge={charges[0]}, resource=2, "
      f"naive_unshared_charge={2 * len(claimants[0])}")
assert len(claimants[0]) == 2
assert 2 * len(claimants[0]) > 2

print("\nUniform weak-pair thresholds (W_s = 1, w_i = 1)")
for m in (3, 4, 5, 9, 20):
    h = Q(2, 2 * m - 1)
    c2 = 1 if m == 3 else 2
    loss_d2 = 4 * c2 * h
    loss_d4 = 4 * h
    assert loss_d4 <= 2
    if m == 3 or m >= 5:
        assert loss_d2 <= 2
    if m >= 9:
        assert loss_d2 <= 1
    if m >= 4:
        loss_d3 = 12 * h
        assert loss_d3 <= 4
    else:
        loss_d3 = "not claimed: no type-0 pair"
    print(f"m={m}, h={h}: d2_loss_bound={loss_d2}, "
          f"one_complete_type1_pair_cap=2, d3_loss_bound={loss_d3}, "
          f"one_type0_pattern_cap=4, d4_loss_bound={loss_d4}")

assert Q(16, 7) > 2
assert Q(16, 7) / Q(8, 7) == 2
print("Exceptional d2,m4,c2: 16/7 > 2; W_s >= 8/7 restores the two-pattern bound.")

print("\nLocal-deficit controls")
for n0 in range(1, 5):
    checked = 0
    for bits in product((0, 1), repeat=4 * n0):
        missing = 4 * n0 - sum(bits)
        legal = 0
        for i in range(n0):
            xa, xb, ya, yb = bits[4 * i:4 * i + 4]
            legal += xa * yb + xb * ya
        assert legal >= max(0, 2 * n0 - missing)
        if missing <= 2 * n0 - 1:
            assert legal >= 1
        checked += 1
    print(f"type0_pairs={n0}: adjacency_patterns={checked}, "
          f"missing_threshold={2*n0-1}, at_least_one_legal_pattern_verified")


def insertion_cap(H, A):
    assert 0 <= A <= H <= 1
    return Q(1) if A == 1 else (1 - H) / (1 - A)


print("\nExact rational insertion-cap controls (arithmetic, not graph witnesses)")
for H, A, expected in (
    (Q(1), Q(1), Q(1)),
    (Q(1), Q(4, 5), Q(0)),
    (Q(19, 20), Q(4, 5), Q(1, 4)),
    (Q(0), Q(0), Q(1)),
):
    cap = insertion_cap(H, A)
    assert cap == expected
    print(f"H={H}, A={A}, exact_max_insertion={cap}")

H, A, h = Q(1), Q(4, 5), Q(2, 5)
delta = max(Q(0), H + h - 1)
assert delta > h * A
wrong_delta = max(Q(0), A + h - 1)
assert wrong_delta <= h * A
print(f"Omitting frozen mass falsely accepts: true_delta={delta}, "
      f"good_withdrawal_cap={h*A}, omitted-frozen_delta={wrong_delta}.")

print("\nJoint root-cap arithmetic control (not an actual-F witness)")
column_deficit = Q(1, 10)
edge_withdrawal_cap = Q(1, 10)
root_cap = Q(3, 20)
assert column_deficit <= min(root_cap, edge_withdrawal_cap)
assert 2 * column_deficit > min(root_cap, 2 * edge_withdrawal_cap)
print(f"Each singleton: {column_deficit} <= "
      f"{min(root_cap, edge_withdrawal_cap)}; two-column set: "
      f"{2*column_deficit} > {min(root_cap, 2*edge_withdrawal_cap)}.")
print("All listed assertions completed; the analytic report supplies the unbounded proof.")
