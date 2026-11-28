#!/usr/bin/env python3
"""Independent bounded checks; these are not a proof of the infinite claim."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
ARTIFACT = ROOT / "remote_frozen" / "Main.lean"
EXPECTED = "ca10d889038dcf706f96684791765b38e1e7ce755cf7f55d827df2ea2d8420ed"
assert sha256(ARTIFACT.read_bytes()).hexdigest() == EXPECTED
ALLOWED = {1, 2, 3, 4, 5, 8}
BY_K = {3: {1, 5}, 4: {2, 3}, 6: {4, 8}}
BOUND = 2500


def equation(a, b):
    return Fraction(a + 2, b) + Fraction(b + 2, a)


def statistic(a, b):
    return Fraction(2 * (a + b), gcd(a, b) ** 2)


# Search every ordered positive pair, without preselecting any k or orbit.
# Integer remainder detects integral k exactly. Every survivor is independently
# checked with fractions.Fraction applied directly to the source expression.
counts = Counter()
per_k = defaultdict(Counter)
first_witness = {}
solutions = []
descent_checks = 0
for a in range(1, BOUND + 1):
    for b in range(1, BOUND + 1):
        numerator = a * a + b * b + 2 * (a + b)
        denominator = a * b
        k, remainder = divmod(numerator, denominator)
        if remainder:
            continue
        assert equation(a, b) == k
        t = statistic(a, b)
        assert t.denominator == 1, (a, b, k, t)
        assert t in ALLOWED, (a, b, k, t)
        assert k in BY_K and t in BY_K[k], (a, b, k, t)
        counts[int(t)] += 1
        per_k[k][int(t)] += 1
        first_witness.setdefault(int(t), [a, b, k])
        solutions.append([a, b, k, int(t)])

        # Check the mathematical normalization against the original inputs.
        g = gcd(a, b)
        x, y = a // g, b // g
        assert g > 0 and gcd(x, y) == 1
        assert g * t == 2 * (x + y)
        assert t + (x + y) ** 2 == (k + 2) * x * y
        assert t > 0
        assert (2 * (k + 2)) % int(t) == 0

        # Check strict descent in either orientation. The search itself above
        # does not depend on the descent procedure or any seed classification.
        lo, hi = sorted((a, b))
        if lo < hi:
            c = k * lo - hi - 2
            assert 0 < c < hi, (a, b, k, c)
            assert hi * c == lo * (lo + 2)
            assert equation(lo, c) == k
            assert lo + c < lo + hi
            descent_checks += 1

assert set(counts) == ALLOWED

# Cross-check the divisibility filter against direct Fraction evaluation on
# all pairs in a smaller square, including nonintegral cases.
fraction_crosscheck_bound = 150
for a in range(1, fraction_crosscheck_bound + 1):
    for b in range(1, fraction_crosscheck_bound + 1):
        lhs = equation(a, b)
        num = a * a + b * b + 2 * (a + b)
        assert (lhs.denominator == 1) == (num % (a * b) == 0)
        assert lhs == Fraction(num, a * b)

# Independently verify the six concrete witnesses appearing in Main.lean.
claimed_witnesses = [(1, 4, 4, 3), (2, 2, 2, 4), (3, 2, 4, 4),
                     (4, 1, 1, 6), (5, 4, 6, 3), (8, 1, 3, 6)]
witness_results = []
for t, a, b, k in claimed_witnesses:
    assert a > 0 and b > 0
    assert equation(a, b) == k
    assert statistic(a, b) == t
    witness_results.append({"t": t, "a": a, "b": b, "k": k,
                            "equation": str(equation(a, b)),
                            "gcd": gcd(a, b), "statistic": str(statistic(a, b))})

# Independently enumerate the relevant residue classes, without calling Lean.
residue_results = {}
for k, modulus, expected in [(3, 2, {1}), (4, 8, {2, 3, 7}),
                             (6, 16, {4, 7, 8, 15})]:
    values = {(k * x * y - x * x - y * y) % modulus
              for x in range(modulus) for y in range(modulus)
              if not (x % 2 == 0 and y % 2 == 0)}
    assert values == expected
    divisors = {n for n in range(1, 2 * (k + 2) + 1)
                if 2 * (k + 2) % n == 0}
    survivors = {n for n in divisors if n % modulus in values}
    assert survivors == BY_K[k]
    residue_results[k] = {"modulus": modulus, "residues": sorted(values),
                          "divisor_survivors": sorted(survivors)}

# Negative controls distinguish plausible erroneous formalizations. These
# are defects in deliberate mutants, not counterexamples to the reviewed file.
floor_mutant = {"a": 1, "b": 2,
                "floor_k": (1 + 2) // 2 + (2 + 2) // 1,
                "rational_lhs": str(equation(1, 2)),
                "statistic": str(statistic(1, 2))}
assert Fraction(floor_mutant["rational_lhs"]).denominator != 1
assert statistic(1, 2) not in ALLOWED
unsquared_mutant = {"a": 4, "b": 6, "k": 3,
                    "correct_statistic": str(statistic(4, 6)),
                    "unsquared_statistic": str(Fraction(2 * (4 + 6), gcd(4, 6)))}
assert Fraction(unsquared_mutant["unsquared_statistic"]) not in ALLOWED

result = {
    "artifact_sha256": EXPECTED,
    "method": "Exhaustive ordered positive pairs; integer remainder; exact Fraction checks",
    "pair_bound_inclusive": BOUND,
    "ordered_pairs_examined": BOUND ** 2,
    "integral_equation_solutions": len(solutions),
    "solutions_by_statistic": dict(sorted(counts.items())),
    "solutions_by_k_and_statistic": {k: dict(sorted(v.items())) for k, v in sorted(per_k.items())},
    "first_independently_found_witnesses": dict(sorted(first_witness.items())),
    "strict_descent_checks": descent_checks,
    "direct_fraction_crosscheck_pairs": fraction_crosscheck_bound ** 2,
    "claimed_witness_results": witness_results,
    "residue_results": residue_results,
    "negative_controls": {"integer_division_mutant": floor_mutant,
                          "unsquared_gcd_mutant": unsquared_mutant},
    "counterexamples_in_tested_domain": 0,
    "scope": "Finite evidence only; does not certify Lean compilation or the infinite theorem.",
}
(ROOT / "exact_check_results.json").write_text(json.dumps(result, indent=2) + "\n")
(ROOT / "enumerated_solutions.json").write_text(json.dumps(solutions, indent=2) + "\n")
print(json.dumps(result, indent=2))
