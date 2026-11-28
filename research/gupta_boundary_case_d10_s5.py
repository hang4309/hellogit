#!/usr/bin/env python3
"""Exact transfer certificate for Gupta's first central boundary stripe.

Target: d=10, s=5 in Conjecture 5.18 of the expanded manuscript
"Height functions on the m x n Miura-ori flip graph".

The source's Theorem 5.1 proves, for each fixed d,s, that
  B_d^(s)(n) = sum_{ell=0}^{d-3} beta_ell * binom(n-d+1, ell)
for n >= d-1. Thus for d=10 the polynomial degree is at most 7.
Eight exact consecutive values n=9,...,16 determine all Newton coefficients.
We independently compute E_10(5,n) with the author's Numba transfer and
cross-check it against the author's separate Python pair-DP implementation.
We subtract the published p_10 polynomial and test whether beta_5,beta_6,beta_7
vanish. Two additional values n=17,18 are hold-outs.

This is a finite exact certificate for one (d,s) case, conditional on the
source's polynomiality theorem and p_10 formula. It is NOT a proof of the
uniform Conjecture 5.18.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from math import comb

CODE = os.environ.get("GUPTA_CODE_DIR")
if not CODE:
    raise SystemExit("GUPTA_CODE_DIR is required")
sys.path.insert(0, CODE)

from fast_dp_nb2 import Ed_DP_capped_nb2
from column_dp import Ed_DP
from transfer_matrix import vpoly
import sympy as sp

D = 10
S = 5
NODES = list(range(9, 17))
HOLDOUTS = [17, 18]


def p10(m: int, n: int) -> F:
    m, n = F(m), F(n)
    return (
        F(1, 10080) * (m**8 + n**8)
        - F(1, 840) * (m**7 + n**7)
        + F(13, 90) * (m**6*n + m*n**6)
        + F(4, 15) * (m**5*n**2 + m**2*n**5)
        + F(7, 18) * (m**4*n**3 + m**3*n**4)
        + F(67, 720) * (m**6 + n**6)
        - F(21, 20) * (m**5*n + m*n**5)
        + F(91, 3) * (m**4*n**2 + m**2*n**4)
        + F(472, 9) * m**3*n**3
        + F(101, 30) * (m**5 + n**5)
        + F(2101, 18) * (m**4*n + m*n**4)
        + F(3407, 18) * (m**3*n**2 + m**2*n**3)
        - F(421393, 1440) * (m**4 + n**4)
        - F(120535, 36) * (m**3*n + m*n**3)
        - F(10004, 3) * m**2*n**2
        - F(562697, 120) * (m**3 + n**3)
        - F(159259, 5) * (m**2*n + m*n**2)
        + F(455062963, 2520) * (m**2 + n**2)
        + F(19134272, 45) * m*n
        - F(137300147, 30) * (m+n)
        - 885004
    )


def forward_newton(values: list[F]) -> list[F]:
    """Return beta_l = Delta^l f(0) for f(x)=sum beta_l*binom(x,l)."""
    row = list(values)
    out = []
    while row:
        out.append(row[0])
        row = [row[i+1] - row[i] for i in range(len(row)-1)]
    return out


def eval_newton(beta: list[F], x: int) -> F:
    return sum(beta[l] * comb(x, l) for l in range(len(beta)))


def main() -> int:
    print("Gupta Conjecture 5.18: first central stripe (d=10, s=5)")
    print(f"Author code revision: {os.environ.get('GUPTA_COMMIT', 'UNRECORDED')}")
    print("Computing Numba transfer E_10(5,n), n=9..18 ...", flush=True)
    fast = Ed_DP_capped_nb2(S, max(HOLDOUTS), D)
    print("Computing separate Python pair-DP for cross-check ...", flush=True)
    ref = Ed_DP(S, max(HOLDOUTS))
    print("Computing independent anchored full-polynomial transfer for cross-check ...", flush=True)

    rows = {}
    for n in NODES + HOLDOUTS:
        ef = int(fast[n].get(D, 0))
        er = int(ref[n].get(D, 0))
        efull = int(vpoly(S, n, anchor=True).get(D, 0))
        if ef != er or ef != efull:
            raise AssertionError(f"transfer engines disagree at n={n}: numba={ef}, pair-DP={er}, full-poly={efull}")
        pv = p10(S, n)
        b = F(ef) - pv
        rows[n] = b
        print(f"n={n:2d} E_10(5,n)={ef} p_10(5,n)={pv} B_10^(5)(n)={b}")

    beta = forward_newton([rows[n] for n in NODES])
    print("\nNewton coefficients beta_l in B_10^(5)(n) = sum beta_l * C(n-9,l):")
    for l, value in enumerate(beta):
        print(f"beta_{l} = {value}")

    predicted = {n: eval_newton(beta, n-9) for n in HOLDOUTS}
    holdout_ok = all(predicted[n] == rows[n] for n in HOLDOUTS)
    print("\nHold-out checks:")
    for n in HOLDOUTS:
        print(f"n={n}: predicted={predicted[n]} observed={rows[n]} "
              f"match={predicted[n] == rows[n]}")

    target_ok = all(beta[l] == 0 for l in range(5, 8))
    print("\nConclusion for this one case:")
    if target_ok and holdout_ok:
        print("PASS: beta_5=beta_6=beta_7=0; exact degree bound deg B_10^(5) <= 4.")
    elif not target_ok:
        print("COUNTEREXAMPLE: at least one of beta_5,beta_6,beta_7 is nonzero.")
    else:
        print("INCONSISTENT: degree-7 Newton polynomial fails hold-out values.")

    print("Scope: one (d,s) case only; relies on Theorem 5.1 polynomiality and the "
          "published p_10 formula. Not a proof of the uniform conjecture.")
    if not holdout_ok:
        return 2
    if not target_ok:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
