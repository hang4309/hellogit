#!/usr/bin/env python3
"""Dump the author's exact p_10 interpolation and compare it with the
transcribed Appendix-B formula. A mismatch is recorded, not hidden.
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
    print("INTERPOLATED p_10 =", expr)
    print("INTERPOLATED p_10(9,9) =", expr.subs({"m":9,"n":9}))
    print("TRANSCRIBED p_10(9,9) =", p10(9,9))
    mismatches=[]
    for m,n in nodes:
        value=expr.subs({"m":m,"n":n})
        got=Fraction(int(value.p),int(value.q))
        expected=p10(m,n)
        if got != expected:
            mismatches.append((m,n,got,expected))
    print(f"TRANSCRIPTION MISMATCHES: {len(mismatches)} / {len(nodes)}")
    for item in mismatches[:10]:
        print("mismatch:", item)
    if not mismatches:
        print("PASS: Appendix-B p_10 formula matches all 25 interpolation nodes.")
    else:
        print("STOP: the PDF transcription is inconsistent with the author's exact interpolation.")
        print("Do not use the transcribed formula for boundary corrections.")

if __name__=="__main__":
    main()
