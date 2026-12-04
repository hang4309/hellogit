#!/usr/bin/env python3
"""Exact-rational reconstruction of the named R56 three-channel pool column."""
import json
import sympy as sp

e = sp.symbols("e", real=True, nonnegative=True)
A3 = sp.Rational(2, 1) * sp.Rational(2, 3) + e / (2 * (e - 1)) + sp.Rational(2, 3)
A3_expected = 3 * sp.Rational(2, 3) + e / (2 * (e - 1))
assert sp.simplify(A3 - A3_expected) == 0
assert sp.simplify(A3 - (5 * e - 4) / (2 * (e - 1))) == 0

# One old inverse source for each actual block/orientation on each circle.
circles = {
    "R1": ("o0", "o1", "o2", "o3"),
    "R2": ("o4", "o5", "o6", "o7"),
    "R3": ("o8", "o9", "o10", "o11"),
}
rows = []
for circle, vertices in circles.items():
    for j in range(4):
        p = (vertices[j], vertices[(j + 1) % 4])
        q_rest = tuple(v for v in vertices if v not in p)
        assert len(q_rest) == 2
        rows.extend([
            {"circle": circle, "block": p, "Q_orientation": "+"},
            {"circle": circle, "block": p, "Q_orientation": "-"},
        ])
assert len(rows) == 24
assert {c: sum(1 for r in rows if r["circle"] == c) for c in circles} == {
    "R1": 8, "R2": 8, "R3": 8
}

m, d, r, J, L = 4, 4, 4, 0, 3
D_I = 4 * L * m - 4 * r + 2 * J
K = sp.simplify((m + d) / (3 * A3))
W = K
edge_weight = sp.simplify(1 / D_I)
assert D_I == 32
assert sp.simplify(edge_weight - sp.Rational(1, 32)) == 0
assert sp.simplify(K - 8 / (3 * A3)) == 0
assert sp.simplify(K.subs(e, 28) - sp.Rational(18, 17)) == 0
K_minus_one = sp.factor(K - 1)
assert sp.simplify(K_minus_one - (e - 4) / (15 * e - 12)) == 0

H_short = sp.Rational(24, 32)
h = sp.Rational(2, 3)
rho_lower = sp.Rational(5, 9)
per_circle_baseline = sp.Rational(8, 32)
per_circle_loss_lower = sp.simplify(per_circle_baseline * rho_lower)
total_loss_lower = 3 * per_circle_loss_lower
assert H_short == sp.Rational(3, 4)
assert sp.simplify(1 - (1 - h) / H_short - rho_lower) == 0
assert per_circle_loss_lower == sp.Rational(5, 36)
assert total_loss_lower == sp.Rational(5, 12)

result = {
    "actual_circles": ["R1", "R2", "R3", "L_e"],
    "short_inverse_directions": len(rows),
    "directions_per_actual_short_circle": 8,
    "old_source_profile_per_inverse": "{4,4,e}",
    "new_R25_source_profile": "{4,4,4,e}",
    "m": m, "d_M_root1": d, "r": r, "J": J,
    "D_I": D_I,
    "A3": str(sp.factor(A3)),
    "original_K_equals_W": str(sp.factor(K)),
    "edge_weight": str(edge_weight),
    "H_short_lower_bound": str(H_short),
    "new_demand_h": str(h),
    "rho_lower_bound": str(rho_lower),
    "per_circle_old_baseline": str(per_circle_baseline),
    "per_circle_positive_withdrawal_lower_bound": str(per_circle_loss_lower),
    "three_channel_total_withdrawal_lower_bound": str(total_loss_lower),
    "e28_K": str(K.subs(e, 28)),
    "claim": "three distinct actual short circles each have eight qualified inverse directions with positive withdrawal at one physical pool column"
}
print(json.dumps(result, indent=2))
