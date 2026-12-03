#!/usr/bin/env python3
"""Target-local inverse-slot audit, not a graph-order enumeration.

The proof is algebraic for every even q >= 4. These short bit words only
check cyclic coincidences and that each absent inverse slot is charged
at most once. Unit w=1 is used; exact Fraction arithmetic is retained.
"""

from fractions import Fraction
from itertools import product
import json


def inspect(bits):
    q = len(bits)
    available = [bits[(j - 1) % q] * bits[(j + 2) % q] for j in range(q)]
    claims = {j: [] for j in range(q) if available[j]}
    owners = {k: [] for k in range(q) if not available[k]}
    for j in claims:
        if not bits[j]:
            claims[j].append((j + 1) % q)
        if not bits[(j + 1) % q]:
            claims[j].append((j - 1) % q)
        assert len(set(claims[j])) == len(claims[j])
        for k in claims[j]:
            assert not available[k], (bits, j, k)
            owners[k].append(j)
    assert all(len(js) <= 2 for js in owners.values())
    slot_charge = {k: Fraction(0) for k in owners}
    per_orientation_caps = {}
    for j, ks in claims.items():
        cap = sum((Fraction(1, len(owners[k])) for k in ks), Fraction(0))
        per_orientation_caps[j] = cap
        for k in ks:
            slot_charge[k] += 2 * Fraction(1, len(owners[k]))
        if not bits[j] and not bits[(j + 1) % q]:
            assert len(ks) == 2
            assert all(len(owners[k]) == 1 for k in ks)
            assert cap == 2
    assert all(charge <= 2 for charge in slot_charge.values())
    baseline = 2 * sum(available)
    increments = 2 * sum(per_orientation_caps.values())
    assert baseline + increments <= 2 * q
    return available, owners, per_orientation_caps, baseline + increments


def main():
    report = {
        "scope": "local root-neighborhood bit words on actual even cycle; no enumeration of graph orders",
        "normalization": "w_R=1; missing slot has capacity 2",
        "lengths": [],
    }
    for q in (4, 6, 8, 10):
        words = 0
        max_claimants = 0
        max_load = Fraction(0)
        double_gap_words = 0
        for bits in product((0, 1), repeat=q):
            available, owners, caps, load = inspect(bits)
            words += 1
            max_claimants = max(max_claimants, max(map(len, owners.values()), default=0))
            max_load = max(max_load, load)
            double_gap_words += any(c == 2 for c in caps.values())
        report["lengths"].append({
            "q": q,
            "bit_words": words,
            "maximum_claimants_to_one_absent_slot": max_claimants,
            "maximum_baseline_plus_increment": str(max_load),
            "envelope_2q": 2 * q,
            "words_with_a_double_gap_claimant": double_gap_words,
        })
    bits = (1, 1, 0, 1, 1, 0)
    available, owners, caps, _ = inspect(bits)
    report["sharing_is_necessary_example"] = {
        "q": 6,
        "root_adjacency_bits": list(bits),
        "absent_slot": 0,
        "claimant_slots": owners[0],
        "naive_unsplit_charge_for_two_old_orientations_per_claimant": 4,
        "allowed_slot_capacity": 2,
        "correct_increment_per_old_orientation_from_this_slot": "1/2",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
