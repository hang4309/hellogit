#!/usr/bin/env python3
"""Exact symbolic checks for the R56 three-C4 column bounds."""
import json
import sympy as sp

e = sp.symbols("e", real=True)
A3 = (5 * e - 4) / (2 * (e - 1))
B0 = sp.Rational(2, 3) + (1 + 1 / (e - 25)) * e / (5 * e - 4)
B1 = sp.Rational(3, 4) + (1 + 1 / (e - 22)) * e / (5 * e - 4)
B2 = sp.Rational(3, 4) + (1 + 1 / (e - 19)) * e / (5 * e - 4)

checks = {
    "A3_identity": sp.simplify(A3 - (sp.Rational(5, 2) + 1 / (2 * (e - 1)))) == 0,
    "normalization_identity": sp.simplify(24 / (12 * A3) + 2 * e / (4 * (e - 1) * A3) - 1) == 0,
    "empty_pool_gap": sp.factor(3 - 2 / (e - 1) - A3),
    "ceiling_0_difference": sp.factor(sp.Rational(16, 17) - B0),
    "ceiling_1_difference": sp.factor(sp.Rational(101, 102) - B1),
    "ceiling_2_difference": sp.factor(sp.Rational(101, 102) - B2),
    "ceiling_0_at_28": sp.factor(B0.subs(e, 28)),
    "ceiling_1_at_28": sp.factor(B1.subs(e, 28)),
    "ceiling_2_at_28": sp.factor(B2.subs(e, 28)),
    "witness_K_at_28": sp.factor((8 / (3 * A3)).subs(e, 28)),
    "empty_gap_at_28": sp.factor(((e - 6) / (2 * (e - 1))).subs(e, 28)),
}
assert checks["A3_identity"] and checks["normalization_identity"]
assert sp.simplify(checks["empty_pool_gap"] - (e - 6) / (2 * (e - 1))) == 0
assert checks["ceiling_0_at_28"] == sp.Rational(16, 17)
assert checks["ceiling_1_at_28"] == sp.Rational(1127, 1224)
assert checks["ceiling_2_at_28"] == sp.Rational(599, 612)
assert checks["witness_K_at_28"] == sp.Rational(18, 17)
assert checks["empty_gap_at_28"] == sp.Rational(11, 27)
d1_expected = (e - 28) * (41 * e - 154) / (204 * (e - 22) * (5 * e - 4))
assert sp.simplify(checks["ceiling_1_difference"] - d1_expected) == 0
assert (41 * e - 154).subs(e, 28) > 0
numerator, denominator = sp.together(checks["ceiling_2_difference"]).as_numer_denom()
assert denominator.subs(e, 28) > 0
assert numerator.subs(e, 28) > 0
assert sp.diff(numerator, e).subs(e, 28) > 0
assert sp.diff(numerator, e, 2) > 0
print(json.dumps({k: str(v) for k, v in checks.items()}, indent=2))
