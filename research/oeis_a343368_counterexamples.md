# Exact counterexamples to the strict cube-floor representation claim

**Status:** mathematically exhaustive finite counterexamples. The restored direct-enumeration Lean proof previously compiled successfully; the hardened current CI rerun is pending.  
**Target formula:**  
[
n=\left\lfloor\frac{a^3+b^3}{3}\right\rfloor+
  \left\lfloor\frac{c^3+d^3}{5}\right\rfloor,
\qquad a>b\ge0,\quad c\ge d\ge0.
]

The exact source is [OEIS A343368](https://oeis.org/A343368), whose definition is the representation count in the displayed formula and whose Conjecture 1 states that every nonnegative integer has a representation. A343326 is listed only as a related cross-reference. The counterexamples below refute the literal positivity claim at n=101 and n=108.

## Counterexample 1: n=101

If a representation existed, both summands would be at most 101. Hence
[
a^3+b^3<3(101+1)=306,qquad
c^3+d^3<5(101+1)=510.
]
Together with (a>b\ge0) and (c\ge d\ge0), this gives (a\le6) and (c\le7).

Exhaustively evaluating all pairs under those bounds gives the possible first summands
[
S_3=\{0,2,3,9,11,21,24,30,41,42,44,50,63,72,74,81,93\},
]
and possible second summands
[
S_5=\{0,1,3,5,7,10,12,13,14,18,25,26,30,37,43,44,48,50,56,68,70,74,81,86,93\}.
]
The complements (101-S_3) are
[
\{101,99,98,92,90,80,77,71,60,59,57,51,38,29,27,20,8\},
]
none of which belongs to (S_5). Therefore no representation exists.

## Counterexample 2: n=108

The same argument gives
[
a^3+b^3<3(109)=327,qquad c^3+d^3<5(109)=545,
]
so (a\le6), (c\le8). The first-summand set remains (S_3); the second-summand set becomes
[
S_5'=S_5\cup\{102,104,107\}.
]
The complements (108-S_3) are
[
\{108,106,105,99,97,87,84,78,67,66,64,58,45,36,34,27,15\},
]
none of which belongs to (S_5'). Therefore no representation exists.

## The strict inequality is decisive

If the condition (a>b) is relaxed to (a\ge b), both exceptions become representable:
[
101=\left\lfloor\frac{5^3+5^3}{3}\right\rfloor+
     \left\lfloor\frac{4^3+3^3}{5}\right\rfloor=83+18,
]
[
108=\left\lfloor\frac{5^3+5^3}{3}\right\rfloor+
     \left\lfloor\frac{5^3+0^3}{5}\right\rfloor=83+25.
]
Thus the failure is specifically tied to the strict (a>b) condition, not to a failure of the relaxed representation problem.

## Reproduction

- [Python exhaustive enumerator](oeis_a343368_counterexamples.py)
- [Lean formalization](../OEIS_A343368.lean)
- [CI workflow](../.github/workflows/oeis-a343368.yml)

The Python certificate uses exact integer arithmetic and finite bounds derived from the nonnegativity of both summands. The Lean file proves the two nonexistence statements and the relaxed representations, with `#print axioms` output requested. Do not describe the Lean result as compiled until its GitHub Actions log is checked.

## Related second conjecture

A separate variant replaces the first denominator 3 by 4. A bitset exhaustive search found no counterexample through (10^6), but this is only bounded computation and does not prove that variant.
