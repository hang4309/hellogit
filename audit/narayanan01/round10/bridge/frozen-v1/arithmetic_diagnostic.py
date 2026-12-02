"""Author-only exact arithmetic for the three analytically derived boundary cases.

No graph, cycle, source, inverse slot, or graph-order family is generated here.
This checks rational identities already written in ETA_ZERO_D_COVERAGE.author.md.
It is not an independent review, a proof of the combinatorial formulas, or Lean.
"""

from fractions import Fraction as F


def describe(name, value):
    print(f"{name} = {value}")


# The exceptional q0-root source at L=5.
assert F(7, 6) + F(16, 41) == F(383, 246)
assert 2 * (1 - F(16, 41)) / 14 == F(25, 287)

# Explicit source-qualification values, not actual-q substitutions.
gamma9_boundary = F(4, 5) + F(4, 41) + F(8, 69)
gamma9_near_boundary = F(4, 5) + F(6, 41) + F(8, 69)
gamma9_middle = F(4, 5) + F(2, 41) + F(8, 69)
assert gamma9_boundary == F(14336, 14145) > 1
assert gamma9_near_boundary == F(15026, 14145) > 1
assert gamma9_middle == F(13646, 14145) < 1
assert F(13, 10) + F(2, 41) + F(4, 23) > 1

# Current non-I-priority weights for all qualifying Q-type boundary sources.
assert 2 * (1 - F(12, 41)) / 26 == F(29, 533)
assert 2 * (1 - F(1, 15) - F(12, 55)) / 26 == F(118, 2145)
assert 2 * (1 - F(1, 6) - F(12, 55)) / 22 == F(203, 3630)
assert 2 * (1 - F(4, 41) - F(12, 69)) / 34 == F(687, 16031)
assert 2 * (1 - F(6, 41) - F(12, 69)) / 28 == F(641, 13202)

load0_5 = F(1, 28) + F(25, 287)
load1_5 = F(39, 41 * 18) + F(29, 533)
load0_7 = F(1, 40)
load1_7 = F(53, 55 * 26) + 2 * F(118, 2145) + F(203, 3630)
load0_9 = F(1, 52)
load1_9 = F(67, 69 * 34) + 2 * F(687, 16031) + 2 * F(641, 13202)

assert load0_5 == F(141, 1148)
assert load1_5 == F(343, 3198)
assert load1_7 == F(958, 4719)
assert load1_9 == F(142319, 673302)

v5 = F(5, 4) - load0_5 / 4 - load1_5
v7 = F(5, 4) - load0_7 / 4 - load1_7
v9 = F(5, 4) - load0_9 / 4 - load1_9
assert v5 == F(199153, 179088) > 1
assert v7 == F(785801, 755040) > 1
assert v9 == F(72391433, 70023408) > 1

gamma_uniform_upper = F(8, 12) + F(1, 7) + F(8, 83)
margin_uniform_lower = F(1, 4) - F(1, 256) - F(1, 42)
assert gamma_uniform_upper == F(1579, 1743) < 1
assert margin_uniform_lower == F(1195, 5376) > 0

describe("Gamma9 A=1,5", gamma9_boundary)
describe("Gamma9 A=2,4", gamma9_near_boundary)
describe("Gamma9 A=3 excluded", gamma9_middle)
describe("L=5 D0 load", load0_5)
describe("L=5 Douter load", load1_5)
describe("L=5 D row", v5)
describe("L=7 D0 load", load0_7)
describe("L=7 Douter load", load1_7)
describe("L=7 D row", v7)
describe("L=9 D0 load", load0_9)
describe("L=9 Douter load", load1_9)
describe("L=9 D row", v9)
describe("All L>=11 Gamma strict upper", gamma_uniform_upper)
describe("All L>=11 D margin strict lower", margin_uniform_lower)
print("Author exact-rational identities checked; no combinatorial enumeration performed.")
