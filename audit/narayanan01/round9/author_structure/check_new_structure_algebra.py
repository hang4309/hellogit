"""Round-nine new rational identities only; no old tests or graph enumeration."""

from fractions import Fraction
import sympy as sp


e = sp.symbols("e", positive=True)
f = 2 * (e - 10) / (3 * e + 54) + 2 * (e - 12) / (5 * e + 77)
claimed = (e * e - 411 * e - 6994) / ((3 * e + 54) * (5 * e + 77))
assert sp.cancel(f - 1 - claimed) == 0
assert 428**2 - 411 * 428 - 6994 == 282
assert 432**2 - 411 * 432 - 6994 == 2078
assert sp.factor(f.subs(e, 432)) == sp.Rational(1511014, 1509975)

eta_upper_18 = Fraction(32, 97) + Fraction(16, 63) + Fraction(8, 125)
assert eta_upper_18 == Fraction(494888, 763875)
assert Fraction(2, 3) - eta_upper_18 == Fraction(14362, 763875)

s_lower = Fraction(36, 77) - Fraction(316, 77 * 432)
gamma_d_lower = Fraction(2, 3) + Fraction(6, 432) + s_lower
gamma_v_lower = Fraction(6 * (432 - 3), 7 * 432 - 4) + s_lower
assert gamma_d_lower > 1
assert gamma_v_lower > 1

print("new_S_minus_one =", sp.factor(f - 1))
print("new_S_bound_at_432 =", sp.factor(f.subs(e, 432)))
print("eta_upper_at_18 =", eta_upper_18)
print("two_thirds_minus_eta_upper =", Fraction(2, 3) - eta_upper_18)
print("Gamma_D_lower_at_432 =", gamma_d_lower)
print("Gamma_V_lower_at_432 =", gamma_v_lower)
print("scope: new rational algebra only; not graph enumeration or independent review")
