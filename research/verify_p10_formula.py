#!/usr/bin/env python3
"""Cross-check the transcribed Appendix-B p_10 polynomial against the author's
exact high-region interpolation at the 25 unisolvent nodes.
"""
from __future__ import annotations
import os, sys
from fractions import Fraction
from pathlib import Path

CODE=os.environ["GUPTA_CODE_DIR"]
sys.path.insert(0,CODE)
sys.path.insert(0,str(Path(__file__).resolve().parent))

from interp_pd import nodes_for
from compute_p10 import compute_pd
from gupta_boundary_case_d10_s5 import p10

def main():
    print("Recomputing p_10 from the author's 25 high-region transfer nodes...")
    expr=compute_pd(10)
    nodes=nodes_for(10)
    print(f"interpolated p_10 has {len(nodes)} unisolvent nodes")
    for m,n in nodes:
        got=Fraction(int(expr.subs({"m":m,"n":n}))) if expr.subs({"m":m,"n":n}).q == 1 else Fraction(int(expr.subs({"m":m,"n":n}).p),int(expr.subs({"m":m,"n":n}).q))
        expected=p10(m,n)
        if got != expected:
            raise AssertionError(f"p_10 mismatch at ({m},{n}): interpolated={got}, transcribed={expected}")
    print("PASS: the Appendix-B p_10 formula matches the author's exact interpolation at all 25 nodes.")
    print(f"p_10 expression: {expr}")

if __name__=="__main__":
    main()
