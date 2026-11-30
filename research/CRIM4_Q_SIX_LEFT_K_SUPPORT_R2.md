# Q: an even-one and odd-two K row for the remaining middle merge

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).

The first frozen object misclassified the odd M23 child `(1,3,0,d)`
as P. The independent Reviewer found its actual DFA state is 12.
This revision replaces that false zero claim by the literal merge
to Pi_d=(4,0,d)=2. The original object and failed check remain
archived; no result from that failed complete check is treated as a pass.
**Fixed accepted-source checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

Define the narrow auxiliary row

$$\mathcal K_t=(1,1,2,0,t).$$

We prove

$$\boxed{G(\mathcal K_c)=1\quad(c\ge0\text{ even}),\qquad
G(\mathcal K_d)=2\quad(d\ge3\text{ odd}).}\tag{1}$$

This is a support lemma for the currently selected M34 obligation.
It does not by itself exclude 2 from M34 or establish a parent
X_d(6,0) equality. Its new prerequisite is the shorter Pi row proved
within this same note. No other current author result is a premise.

## 1. Exact fixed inputs

Write **Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, **Old**
for `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, and **Closure** for
`CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, all at the fixed commit.
The composition rules are decrement with leading-zero trimming,
adjacent merge and final deletion; a trailing zero is retained.

| Exact positive input | Fixed source and domain |
|---|---|
| G(4,0,1)=2 | Old Theorem 4, F_(4,1)(0), with 4+1 odd |
| G(3,0,d)=3 for odd d>=3 | Four II.4, equation (4.2) |
| G(4,d)=3 for positive odd d | Four I.3, the explicit elementary two-row assertion |
| G(1,2,0)=1 | Four II dependency table: L_c=(1,c,0)=1 for positive even c, used at c=2 |
| G(1,0,2,0)=2 | Four III.2, the displayed A_c=(1,0,c,0) argument for positive even c, used at c=2 |
| G(1,1,1,0)=2 | Four III.1, the displayed conjugate of C=(2,1,1)=2 |
| G(2,2,0)=2 | Four II.1's complete short mex |
| G(1,1,2)=2 | Four II dependency table, R-star at positive even parameter 2 |
| G(1,1,2,0,0)=1 | Closure Section 2.1, equation (2.1), the exact conjugate of (3,0,1,1)=1 |

P assertions use the adopted fixed 17-state DFA, only for zero
classification. Section 5 supplies exact EE identities for the
new variable P rows. The fixed positive proofs are reused without
re-proving them. Their arguments do not assume (1) or the Pi row.

## 2. The shorter Pi row

For positive c put Pi_c=(4,0,c). Then

$$G(\mathrm{Pi}_c)=2\ (c\text{ odd}),\qquad
G(\mathrm{Pi}_c)=1\ (c\text{ even}).\tag{2}$$

The actual base Pi1=(4,0,1) is the old F_(4,1)(0)=2. For c>=2,
the two decrements, two merges and final deletion have exactly four
distinct outcomes; only M12=M23 coincide:

| Operation(s) | Child | Positive even c | Odd c>=3 |
|---|---|---|---|
| D1 | (3,0,c) | P, state 2 | 3 by Four II.4 |
| D3 | Pi_(c-1) | 2 by the preceding odd step | 1 by the preceding even step |
| M12 or M23 | (4,c) | P, state 2 | 3 by Four I.3 |
| Drop c | (4,0) | P, state 2 | P, state 2 |

The four children are distinct for c>=2: the two decrement types
have length three and different initial coordinates; the two shorter
types have last coordinates c and 0. The actual c=1 value is the
old base, not an assumed Pi0 call.

Induction on positive c gives even mex{0,2}=1 and odd mex{0,1,3}=2.
The least even step uses Pi1, and the first subsequent odd step is 3.
This proves (2) on precisely the stated positive domain.

## 3. The even K row

The c=0 base is exactly the fixed Closure value

$$\mathcal K_0=(1,1,2,0,0),\qquad G(\mathcal K_0)=1.$$

For every even c>=2 there are four positive decrements, four
adjacent merges and final deletion: nine operations and eight
different children. Only M34=M45 coincide.

| Operation(s) | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,2,0,c) | Delete c to fixed (1,2,0)=1 |
| D2 | (1,0,2,0,c) | P, state 2 |
| D3 | (1,1,1,0,c) | P, state 2 |
| D5 | K_(c-1) | Decrement its last coordinate again to K_(c-2)=1 |
| M12 | (2,2,0,c) | P, state 2 |
| M23 | (1,3,0,c) | Merge its first 1+3 to Pi_c=1 by (2) |
| M34 or M45 | (1,1,2,c) | P, state 2 |
| Drop c | (1,1,2,0) | P, state 2 |

Induct in steps of two from the separate c=0 base. The central
child has positive final coordinate c-1, so its second decrement
is legal. Its target c-2 is even and nonnegative; at c=2 it is
exactly the fixed K0. No exact odd-K value is assumed here.

The complete table contains five P children and three children
with literal SG-1 replies. Thus zero occurs and one does not.
Its mex is 1, proving the even half of (1).

## 4. The odd K row

For odd d>=3 the same complete eight-child table is resolved as follows:

| Operation(s) | Child | Value or actual SG-2 reply |
|---|---|---|
| D1 | (1,2,0,d) | P, state 14 |
| D2 | (1,0,2,0,d) | Delete d to fixed (1,0,2,0)=2 |
| D3 | (1,1,1,0,d) | Delete d to fixed (1,1,1,0)=2 |
| D5 | K_(d-1) | 1 by Section 3 |
| M12 | (2,2,0,d) | Delete d to fixed (2,2,0)=2 |
| M23 | (1,3,0,d) | Merge its first 1+3 to Pi_d=(4,0,d)=2 by Section 2 |
| M34 or M45 | (1,1,2,d) | Delete d to fixed (1,1,2)=2 |
| Drop d | (1,1,2,0) | P, state 2 |

There are two zeros, one exact one, and five children with actual
options of value 2. Hence every child avoids 2, while both 0 and 1
occur. Its complete mex is 2, proving the odd half of (1).
At d=3, the only even-K call is K2, already proved in Section 3.
Four replies are literal final deletions to the listed fixed
SG-2 positions. The fifth is the initial merge to Pi_d, whose
positive odd domain contains d=3. None needs an extended parameter range.

For either positive domain, D2,D3,D5 have length five and distinct
zero patterns or third coordinates. D1 and the remaining children
have length four. D1 starts 1,2; M12 starts 2,2; M23 starts 1,3;
M34=M45 starts 1,1,2 and ends in the positive unchanged parameter,
whereas the drop ends in 0. Thus the sole duplicate remains
M34=M45 even at c=2 or d=3.

## 5. Exact finite-state and dependency checks

Read word(x)=E^x1 N ... E^xr N in the accepted DFA from state 0.
Every variable zero assertion above has a last block E^(b+2h)N,
where h is an arbitrary nonnegative integer. The state after the
constant prefix and E^b is fixed by EE:

| Zero row | Least exponent b | State before final N after E^b | State after one additional EE | Final state |
|---|---:|---:|---:|---:|
| Pi_even D1: (3,0,c) | 2 | 5 | 5 | 2 |
| Pi_even merged child: (4,c) | 2 | 5 | 5 | 2 |
| K_even D2 | 2 | 5 | 5 | 2 |
| K_even D3 | 2 | 5 | 5 | 2 |
| K_even M12 | 2 | 5 | 5 | 2 |
| K_even M34=M45 | 2 | 5 | 5 | 2 |
| K_odd D1 | 3 | 11 | 11 | 14 |

The constant Pi drop (4,0) and K drop (1,1,2,0) both end in
state 2. The odd M23 child is not P: its prefix plus E^3 reaches
state 15, EE fixes state 15, and the final N reaches rejecting
state 12. Its exclusion of 2 comes only from the explicit Pi_d
reply, not from that N classification. These exact identities cover all h, without sampling
parameters. No rejecting DFA state determines a positive value.

The dependency order is fixed old inputs -> Pi parity induction ->
even K induction -> odd K direct mex. The even K proof excludes
its odd predecessor from 1 by a smaller-even reply; it does not
use the later odd-K equality. Thus the dependency is well founded.

## 6. Exact scope

Equation (1) supplies a short SG-2 candidate for explicit further
replies in the M34 analysis. For example (1,1,1,1,0,d) may merge
its third and fourth 1s to K_d and is therefore not SG 2. This
agrees with the separate odd-U failed-reply certificate, but neither
certificate is used as an input here.

No SG-1 witness or complete no-two list for the longer M34 reply
candidate is asserted in this note. Such a claim requires its own
complete proof. The parent value and M34 exclusion remain separate.

## 7. Fixed source hashes and verification scope

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

Only complete new symbolic one-step tables, literal replies, source
domains, exact affine distinctness and static finite-state identities
are used. No SG evaluator, SG recursion, exploratory game-tree
search, parameter sweep, old test/certificate or CI execution is used.
This frozen author object requires both independent review roles
before promotion.
