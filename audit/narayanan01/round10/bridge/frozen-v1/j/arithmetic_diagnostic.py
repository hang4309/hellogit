from fractions import Fraction
import json

# Algebra only: no graph construction or graph-order enumeration.
L = 35
h = Fraction((L - 9) * (L - 3), 16 * (L + 5))
xi_lower = Fraction((L - 1) * (L * L - 28 * L - 53), 6 * (L + 3) * (L - 9))
gap = Fraction(L**3 - 35 * L**2 + 11 * L + 215, 6 * (L + 3) * (L - 9))
assert xi_lower - 1 == gap
assert h > 1 and gap > 0

# Coefficients in ascending powers of x of P(35+x), P(L)=L^3-35L^2+11L+215.
shifted = [35**3 - 35 * 35**2 + 11 * 35 + 215,
           3 * 35**2 - 70 * 35 + 11,
           3 * 35 - 35,
           1]
assert shifted == [600, 1236, 70, 1]
assert all(c > 0 for c in shifted)
print(json.dumps({"scope": "rational algebra only; no graph enumeration", "L_anchor": L,
                  "theta_lower": str(h), "xi_lower": str(xi_lower),
                  "xi_gap": str(gap), "positive_shift_coefficients": shifted},
                 ensure_ascii=False, indent=2))
