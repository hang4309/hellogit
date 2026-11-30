# Independent review: the direct third-decrement witness reduction

## Verdict

**APPROVE the frozen conditional reduction on its stated odd-d>=3 domain.
P0: none. P1: none.** No SG-1 witness is established.

The statement covers every odd d>=3, not a checked finite range. Its
thirteen composition operations give exactly twelve distinct children;
the six remaining no-one obligations are complete. The option set always
contains 0 and 2. Consequently G(Y_d)=1 exactly when the six listed
children all avoid 1; if any has value 1, then G(Y_d)>=3.

**P2, acknowledged limitation:** none of the six exclusions is proved by
this reduction, including at d=5. X5(6,0)'s missing witness and remaining
no-two conditions remain unresolved.

## Input and actual execution

Original target:
`/workspace/scratch/261f044369bd/six_one_alternatives/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md`.

Its SHA-256 was recomputed and matched before content read:
`a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058`.
All source blobs were read from fixed Git commit
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`, and their digests matched the
draft's source manifest.

The independent execution was:

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/d3_review/check_d3.py --repo /workspace/scratch/261f044369bd/open-math-research --input /workspace/scratch/261f044369bd/six_one_alternatives/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md --out /workspace/scratch/261f044369bd/six_boundary_reviewer/d3_review
```

It exited **0** and passed **133 exact structural/domain assertions**.
The actual stdout and exit code are in `execution.txt`; every collision
equation, fixed DFA function, exact state, and domain assertion is recorded
in `observations.json`. `frozen_d3_note.md` preserves the original bytes.

No author checker or result was read. No SG recurrence/evaluator, parameter
sample, game-tree search, old program/test/certificate execution, or CI was
used. The exact count of assertions describes the execution, not a proof
score. The arguments below supply the mathematical interpretation of the
structural checks.

## 1. Symbolic operations and distinctness for the whole domain

Write d=3+2h with integer h>=0. Each increment is represented as an affine
pair (constant, coefficient of h). Applying the three composition rules to
Y_d=(1,1,0,1,1,1,d) gives six legal decrements, all six adjacent merges,
and final deletion. There is no decrement of the third coordinate because
it is zero. The resulting affine tuples exactly match the draft.

The checker solves the coordinatewise affine equality for every pair of
the thirteen operation results. This establishes distinctness throughout
the domain, rather than at selected parameters. Only M23 and M34 are equal
for all h>=0; every other pair has incompatible coordinates or an equality
root outside the nonnegative-integer domain. Thus the count is exactly
twelve distinct children for every odd d>=3.

## 2. DFA claims are exact for arbitrary h

The literal transition table printed in the draft was compared against
the accepted fixed transition-data blob and matched exactly. An independent
finite-function calculation then established

\[
\delta_E^2=\delta_E^4
\]

as maps on **all seventeen states**. Therefore
\(\delta_E^{a+2h}=\delta_E^a\) for every a>=2 and integer h>=0, by
composition/induction. Each variable E block in this draft has one of the
exponents 3+2h, 2+2h, or 4+2h. All are within that identity's domain.
There is at most one variable block per child.

Replacing those blocks by their exactly equal fixed transformations gives
the following states for the entire odd-d domain. This is not evaluation at
the single parameter d=3; the equality of the transformations has already
removed the parameter for all h>=0.

| Operation(s) | Child | State | Relevant information |
|---|---|---:|---|
| D1 | (1,0,1,1,1,d) | 5 | A legal old SG-1 reply excludes 1. |
| D2 | U1=(1,0,0,1,1,1,d) | 8 | No-one open. |
| D4 | U2=(1,1,0,0,1,1,d) | 8 | No-one open. |
| D5 | U3=(1,1,0,1,0,1,d) | 9 | No-one open. |
| D6 | (1,1,0,1,1,0,d) | 14 | SG 0. |
| D7 | U4=(1,1,0,1,1,1,d-1) | 9 | No-one open; d-1>=2 even. |
| M12 | (2,0,1,1,1,d) | 2 | SG 0. |
| M23 / M34 | (1,1,1,1,1,d) | 14 | SG 0. |
| M45 | U5=(1,1,0,2,1,d) | 9 | No-one open. |
| M56 | (1,1,0,1,2,d) | 14 | SG 0. |
| M67 | U6=(1,1,0,1,1,d+1) | 9 | No-one open; d+1>=4 even. |
| Drop | (1,1,0,1,1,1) | 12 | Exactly 2 by the fixed Interface input and conjugation. |

There are four distinct P children, with accepting states 2 or 14. States
5,8,9,12 are used only for nonzeroness; none supplies a positive SG value.

## 3. The two fixed positive inputs and the complete mex

For the D1 child, merge its first 1 with the following zero. The result is
(1,1,1,1,d). Four Part II gives value 1 for every positive odd final
increment; d>=3 odd is in range. This legal reply proves that the D1 child
avoids SG 1. Its exact value is not required or assigned.

The fixed drop child is conjugate to (1,1,1,2,1). Both boundary-word
reversal/swap and direct row-diagram transposition yield this identity.
The Interface statement applies at positive even c=2 and gives value 2.
No value is taken from an old computational table.

These facts account for all twelve distinct children: four P children,
the D1 exclusion, the exact-2 drop child, and the six unresolved U_i. There
is an actual zero option and an actual two option. Hence

\[
G(Y_d)=1\iff \bigwedge_{i=1}^{6}G(U_i(d))\ne1.
\]

If at least one U_i has value 1, the option set contains {0,1,2}; its mex
is at least 3. Thus G(Y_d) cannot be 0 or 2, regardless of which side of
the displayed equivalence holds.

At d=5, Y5 is exactly the third-decrement child of X5(6,0). This reduction
describes the conditions for that one candidate to serve as an SG-1
witness. It neither eliminates the other candidates nor proves any of
the six conditions for Y5.

## 4. Dependency and authority limits

The positive imports are only the fixed Four II row theorem and fixed
Interface theorem. All remaining established child information is from
the accepted P/N DFA. The proof does not depend on the new central route,
new endpoint, or another unreviewed author's statement.

This review does not inspect a descendant tree or propose repairs to the
open conditions. Its universal calculation is a finite automaton-function
identity plus finite affine equations for the operation types. It does
not extend the theorem below d=3.

The raw report, checker, exact input copy, actual execution log, and
observations are bound by `SHA256SUMS.txt`. The repository remained clean
at the assigned fixed HEAD throughout this execution.
