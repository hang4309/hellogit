#!/usr/bin/env python3
"""Exact rational audit of the four R51 circle-count bounds.

This script checks four symbolic coefficient identities, their exact rational
specializations, and the arithmetic of the specified zero-load criterion
example.  It performs no graph, cycle-cover, or graph-order enumeration and
does not read or modify the research manuscript.
"""

from fractions import Fraction
from math import isqrt


def polynomial(m: int, lam: int) -> int:
    b = 14 - 2 * m
    g = lam - 43 + 6 * m
    return (2 * m * lam - 2 * m - 72) * g - (2 * m - 1) * lam * (g + b)


def quantities(m: int, lam: int):
    b = 14 - 2 * m
    g = lam - 43 + 6 * m
    alpha = Fraction(b, g)
    kappa = Fraction(2 * (m * (lam - 1) - 36), (2 * m - 1) * lam)
    margin = 1 - (1 + alpha) / kappa
    return b, g, alpha, kappa, margin


print("R51 CIRCLE-COUNT REVIEW: exact integer/rational checks")
print("No graph-order enumeration; no floating-point arithmetic.")
print("N_m(lambda) = lambda^2 - C_m*lambda + B_m")
print("C_m=101+26m-4m^2; B_m=(2m+72)(43-6m)")

for m in (3, 4, 5, 6):
    b = 14 - 2 * m
    d = 43 - 6 * m
    c = 101 + 26 * m - 4 * m * m
    constant = (2 * m + 72) * d
    discriminant = c * c - 4 * constant

    # Independent coefficient expansion of the factored capacity difference.
    expanded = (
        2 * m - (2 * m - 1),
        -2 * m * d - 2 * m - 72 - (2 * m - 1) * (b - d),
        (2 * m + 72) * d,
    )
    assert expanded == (1, -c, constant)
    assert polynomial(m, d) == -(2 * m - 1) * d * b < 0
    assert d >= 1 + Fraction(36, m)

    # Smallest integer strictly above the larger quadratic root.
    integer_threshold = (c + isqrt(discriminant)) // 2 + 1
    even_threshold = 2 * ((integer_threshold + 1) // 2)
    assert integer_threshold > d
    assert polynomial(m, integer_threshold - 1) <= 0
    assert polynomial(m, integer_threshold) > 0
    threshold_linear = 2 * integer_threshold - c
    assert threshold_linear > 0
    assert polynomial(m, even_threshold) > 0
    assert polynomial(m, even_threshold - 2) <= 0
    factor_partner = c - even_threshold
    factor_remainder = polynomial(m, even_threshold)
    assert even_threshold + factor_partner == c
    assert even_threshold * factor_partner + factor_remainder == constant
    assert even_threshold > factor_partner and factor_remainder > 0

    q130 = quantities(m, 130)
    _, g130, alpha130, kappa130, margin130 = q130
    shifted_linear = 260 - c
    shifted_constant = polynomial(m, 130)
    denominator130 = (2 * m * 130 - 2 * m - 72) * (130 - d)
    assert g130 > 0 and kappa130 > 1 and alpha130 > 0
    assert shifted_linear > 0 and shifted_constant > 0
    assert margin130 == Fraction(shifted_constant, denominator130) > 0

    print()
    print(f"m={m}: b={b}, g=lambda-{d}")
    print(f"  N=lambda^2-{c}*lambda+{constant}")
    print(f"  discriminant={discriminant}")
    print(f"  exact real threshold: lambda > ({c}+sqrt({discriminant}))/2")
    print(f"  least integer threshold={integer_threshold}; least even threshold={even_threshold}")
    print(f"  N({integer_threshold-1})={polynomial(m, integer_threshold-1)}; "
          f"N({integer_threshold})={polynomial(m, integer_threshold)}")
    print(f"  lambda={integer_threshold}+v: N=v^2+{threshold_linear}*v+"
          f"{polynomial(m, integer_threshold)} (all coefficients positive)")
    print(f"  positive factorization: N=(lambda-{even_threshold})"
          f"*(lambda-{factor_partner})+{factor_remainder}, lambda>={even_threshold}")
    _, _, threshold_alpha, threshold_kappa, threshold_margin = quantities(m, even_threshold)
    print(f"  lambda={even_threshold}: alpha={threshold_alpha}, kappa={threshold_kappa}, "
          f"margin={threshold_margin}")
    print(f"  lambda=130+u: N=u^2+{shifted_linear}*u+{shifted_constant} "
          "(all coefficients positive)")
    print(f"  lambda=130: alpha={alpha130}, kappa={kappa130}, "
          f"load_bound={(1+alpha130)/kappa130}, margin={margin130}")
    print(f"  lambda=128: margin={quantities(m, 128)[4]}")

assert quantities(3, 128)[4] == Fraction(1, 2369)
assert quantities(4, 128)[4] == Fraction(-9, 6431)
assert quantities(4, 129)[4] == Fraction(-1, 3740)
assert quantities(4, 130)[4] == Fraction(1, 1184)
assert [quantities(m, 130)[4] for m in (3, 4, 5, 6)] == [
    Fraction(26, 7371), Fraction(1, 1184), Fraction(4, 609), Fraction(1399, 90774)
]

print()
print("Strict zero-load profile criterion: Phi(E)>m-(2m-4)/(B-1)")
for m in (3, 4, 5, 6):
    c = 2 * m - 4
    minimum_numerator = m - Fraction(c, 3)
    assert minimum_numerator == Fraction(m + 4, 3) > 0
    c4_threshold = (m + 4) // 2 + 1
    phi = Fraction(2 * c4_threshold, 3)
    ratio = minimum_numerator / phi
    assert ratio == Fraction(m + 4, 2 * c4_threshold) < 1
    assert Fraction(m + 4, 2 * (c4_threshold - 1)) >= 1
    print(f"  m={m}: numerator at B=4 is {minimum_numerator}; "
          f"all-C4 count t>={c4_threshold} gives original K<1; "
          f"at t={c4_threshold}, K<={ratio}")

phi_example = Fraction(8, 3)
k_example = (3 - Fraction(2, 3)) / phi_example
degree_example = (4 + 2 + 2) + (4 + 2 + 2) + (4 + 4 + 4)
beta_example = Fraction(1, 4 * 3) / phi_example
assert k_example == Fraction(7, 8)
assert degree_example == 28 and beta_example == Fraction(1, 32)
assert degree_example * beta_example == k_example
print("  q=9, m=3, t=4 explicit cover: Phi=8/3, K<=7/8.")
print("  Its specified legal inverse has r_Q=2, degree=28, beta=1/32, K=W=7/8.")

print()
print("PASS: all four symbolic identities, threshold boundaries, positive-coefficient")
print("      proofs for every real lambda>=130, per-m even-threshold factorizations,")
print("      exact endpoint margins, and zero-load-criterion example arithmetic verified.")
print("Analytic premises (actual inverse gate, pool geometry, and physical-column")
print("invariants) are reviewed separately in CIRCLE_COUNT_REVIEW.md.")
