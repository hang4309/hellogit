#!/usr/bin/env python3
"""Check the printed p_10 formula against the author's exact interpolation.

The inspected Appendix-B formula has coefficient -137300147/30*(m+n).
The author's public interpolation code at the pinned revision yields
-137300147/210*(m+n). Their exact difference is affine:
  p10_interpolated - p10_printed = 137300147/35 * (m+n).

The 25 source nodes are unisolvent for the symmetric total-degree-eight
polynomial p_10, so checking the exact identity at all 25 nodes verifies
the polynomial identity. The affine difference cannot affect Newton
coefficients beta_l for l >= 2 in the fixed m=5 boundary correction.
"""
import os, sys
from fractions import Fraction
from pathlib import Path

CODE = os.environ["GUPTA_CODE_DIR"]
sys.path.insert(0, CODE)
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sympy as sp
from interp_pd import nodes_for
from compute_p10 import compute_pd
from gupta_boundary_case_d10_s5 import p10

def main():
    print("Recomputing p_10 from the author's 25 high-region transfer nodes...", flush=True)
    expr = sp.expand(compute_pd(10))
    nodes = nodes_for(10)
    m, n = sp.symbols("m n")
    print(f"interpolated p_10 has {len(nodes)} unisolvent nodes", flush=True)

    checked = 0
    for x, y in nodes:
        value = expr.subs({m: x, n: y})
        got = Fraction(int(value.p), int(value.q))
        expected = p10(x, y) + Fraction(137300147, 35) * (x + y)
        if got != expected:
            raise AssertionError((x, y, got, expected))
        checked += 1

    print("PASS: exact difference is +137300147/35 * (m+n), an affine polynomial.", flush=True)
    print(f"PASS: identity verified at all {checked} unisolvent nodes.", flush=True)
    print("Consequence: Newton coefficients beta_l for l>=2 are identical under", flush=True)
    print("the interpolated and printed p_10 formulas; beta_5..beta_7 vanishing", flush=True)
    print("and the degree-four conclusion are unaffected.", flush=True)
    print("The coefficient discrepancy still needs author clarification.", flush=True)

if __name__ == "__main__":
    main()
