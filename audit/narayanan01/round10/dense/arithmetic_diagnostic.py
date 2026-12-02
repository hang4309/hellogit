#!/usr/bin/env python3
"""Exact author-side constant transcription check; no graph enumeration."""

from fractions import Fraction


def main():
    q = Fraction(1, 10)
    anchor = 2 * q / (1 - q)
    exponent_bound = Fraction(2, 15)
    exp_majorant = 1 / (1 - exponent_bound)
    small = anchor * exp_majorant
    tail_base = Fraction(3**4, 2**12)
    tail = 36 * tail_base
    total = small + tail
    margin = 1 - total

    print("scope: exact rational constants only; author diagnostic, not an independent review")
    print("q_bound =", q)
    print("anchor_prefactor =", anchor)
    print("exponent_bound =", exponent_bound)
    print("geometric_majorant_for_exp =", exp_majorant)
    print("small_negative_ratio_bound =", small)
    print("tail_geometric_base =", tail_base)
    print("tail_ratio_bound_at_d_1 =", tail)
    print("sum_of_ratio_bounds =", total)
    print("strict_remaining_margin =", margin)
    print("tail_base_below_one =", tail_base < 1)
    print("margin_positive =", margin > 0)

    assert small == Fraction(10, 39)
    assert tail == Fraction(729, 1024)
    assert total == Fraction(38671, 39936)
    assert margin == Fraction(1265, 39936)


if __name__ == "__main__":
    main()
