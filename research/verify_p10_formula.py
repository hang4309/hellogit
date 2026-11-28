#!/usr/bin/env python3
"""Compare exact transfer interpolation with the literal Appendix-B p_10.

The checked paper copy prints -137300147/30*(m+n), while the author's
p_10 interpolation code returns -137300147/210*(m+n). This script records
and proves that exact affine discrepancy rather than treating the expressions
as identical. Since the difference has degree one, it cannot change the
degree bound for the (d,s)=(10,5) correction.
"""
import os, sys
from fractions import Fraction
from pathlib import Path

CODE=os.environ["GUPTA_CODE_DIR"]
sys.path.insert(0,CODE)
sys.path.insert(0,str(Path(__file__).resolve().parent))

import sympy as sp
from interp_pd import nodes_for
from compute_p10 import compute_pd
from gupta_boundary_case_d10_s5 import p10

def main():
    print("Recomputing p_10 from the author's 25 high-region transfer nodes...")
    expr=sp.expand(compute_pd(10))
    nodes=nodes_for(10)
    print(f"interpolated p_10 has {len(nodes)} unisolvent nodes")
    m,n=sp.symbols("m n")
    delta=sp.expand(expr-p10(m,n))
    expected=sp.Rational(137300147,35)*(m+n)
    print("INTERPOLATED MINUS PRINTED APPENDIX-B FORMULA =",delta)
    if sp.expand(delta-expected)!=0:
        raise AssertionError(f"unexpected p_10 discrepancy: {delta}")
    print("PASS: exact discrepancy is +137300147/35 * (m+n), an affine polynomial.")
    checked=0
    for x,y in nodes:
        value=expr.subs({m:x,n:y})
        got=Fraction(int(value.p),int(value.q))
        expected_value=p10(x,y)+Fraction(137300147,35)*(x+y)
        if got!=expected_value:
            raise AssertionError((x,y,got,expected_value))
        checked+=1
    print(f"PASS: affine discrepancy verified at all {checked} unisolvent nodes.")
    print("Consequence: Newton coefficients beta_l for l>=2 are identical under")
    print("the interpolated and printed p_10 formulas; the target beta_5..beta_7")
    print("vanishing is unaffected. The source/code coefficient discrepancy")
    print("should still be referred to the author for clarification.")

if __name__=="__main__":
    main()
