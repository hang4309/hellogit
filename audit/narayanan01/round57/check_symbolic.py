#!/usr/bin/env python3
"""Exact symbolic audit for the R57 ordinary-C4 / one-long-circle extension."""
import json
import sympy as sp

e = sp.symbols("e", real=True)
A = (7 * e - 4) / (6 * (e - 1))
kappa = (18 * e - 234) / (7 * e - 4)
raw_long_mass = 2 * e / (4 * (e - 1) * A)
long_base = e / (6 * (e - 13))
column = sp.Rational(2, 9) + e * (e - 24) / (6 * (e - 25) * (e - 13))
margin = sp.factor(1 - column)
margin_numerator = 11 * e**2 - 460 * e + 4550
margin_factor = (e - 26) * (11 * e - 174) + 26
witness_K = 14 * (e - 1) / (7 * e - 4)
e24_long_base = long_base.subs(e, 24)
e24_safe_root_column = sp.Rational(2, 9) + 2 * e24_long_base

assert sp.simplify(A - (sp.Rational(2, 3) + e / (2 * (e - 1)))) == 0
assert sp.simplify(kappa - 18 * (e - 13) / (7 * e - 4)) == 0
assert sp.factor(kappa - 1) == (11 * e - 230) / (7 * e - 4)
assert sp.simplify(raw_long_mass / kappa - long_base) == 0
assert sp.simplify(
    (sp.Rational(2, 9) + (1 + 1 / (e - 25)) * long_base) - column
) == 0
assert sp.simplify(
    margin - margin_numerator / (18 * (e - 25) * (e - 13))
) == 0
assert sp.expand(margin_numerator - margin_factor) == 0
assert sp.factor(witness_K - 1) == (7 * e - 10) / (7 * e - 4)
assert sp.factor(kappa.subs(e, 24)) == sp.Rational(99, 82)
assert sp.factor(e24_long_base) == sp.Rational(4, 11)
assert sp.factor(e24_safe_root_column) == sp.Rational(94, 99)
assert e24_safe_root_column < 1

for value in (26, 28):
    assert sp.denom(column.subs(e, value)) != 0
    assert sp.factor(column.subs(e, value)) < 1
    assert sp.factor(kappa.subs(e, value)) > 1
    assert sp.factor(witness_K.subs(e, value)) > 1

result = {
    "normalization_A": str(sp.factor(A)),
    "long_original_K_lower_bound": str(sp.factor(kappa)),
    "long_K_minus_one": str(sp.factor(kappa - 1)),
    "raw_long_mass_divided_by_kappa": str(sp.factor(raw_long_mass / kappa)),
    "long_baseline_bound": str(sp.factor(long_base)),
    "complete_column_bound": str(sp.factor(column)),
    "complete_column_margin": str(margin),
    "margin_numerator_factorization": str(sp.factor(margin_factor)),
    "witness_K": str(sp.factor(witness_K)),
    "witness_K_minus_one": str(sp.factor(witness_K - 1)),
    "witness_loss": "1/7",
    "witness_pool_old_load_lower_bound": "1/14",
    "e24_safe_root": {
        "long_K_lower_bound": str(sp.factor(kappa.subs(e, 24))),
        "long_baseline_bound": str(sp.factor(e24_long_base)),
        "complete_column_bound": str(sp.factor(e24_safe_root_column)),
        "margin": str(sp.factor(1 - e24_safe_root_column)),
    },
    "endpoints": {
        str(value): {
            "bound": str(sp.factor(column.subs(e, value))),
            "margin": str(sp.factor(margin.subs(e, value))),
            "witness_K": str(sp.factor(witness_K.subs(e, value))),
            "long_K_lower_bound": str(sp.factor(kappa.subs(e, value))),
        }
        for value in (26, 28)
    },
    "assertions": "all passed",
}
print(json.dumps(result, indent=2, sort_keys=True))
