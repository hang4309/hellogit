# Q: the H-star support row for the last middle-merge reply

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For nonnegative t define

$$\mathcal H_t=(1,0,2,0,0,t).$$

This note proves precisely the support values

$$\boxed{G(\mathcal H_c)=1\quad(c\ge0\text{ even}),\qquad
G(\mathcal H_d)=2\quad(d\ge3\text{ odd}).}\tag{1}$$

This local H-star notation is separate from any earlier H family.
The argument does not assume a value of the longer middle-merge
candidate or of the six-left parent. Its sole new external input is
the separately frozen positive-parameter L row.

## 1. Exact inputs and domains

All old inputs below are read at the fixed commit above. Write
**Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` and
**Closure** for `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`.

| Input | Exact source and domain |
|---|---|
| Three legal move types | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: positive decrement with leading-zero trimming, adjacent merge, final deletion; trailing zeros remain |
| G(2,0,0,d)=3 | Four Part II, equation (0.1), every positive odd d; only d>=3 is used here |
| G(1,0,1,0,0)=2 | Closure Section 4A.1, the displayed conjugate of (3,2) |
| G(1,0,2,0)=2 | Closure Section 1, item 6, and Section 4A.1; equivalently Four III.2 at the explicitly allowed even parameter 2 |
| G(1,0,2,0,0,0)=1 | Closure Section 4A.1, the exact conjugate of its proved (4,0,2)=1 |
| P classification | The fixed adopted 17-state P/N DFA; only accepting states are used to infer SG 0 |
| New G(L_c)=1 for positive even c and G(L_d)=2 for positive odd d, where L_t=(3,0,0,t) | `CRIM4_Q_THREE_TWO_ZERO_ROW.md`, equation (1) |

The new L author object was frozen at
`/workspace/scratch/261f044369bd/d5_d6_author/CRIM4_Q_THREE_TWO_ZERO_ROW.md`,
SHA-256
`7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4`.
Its proof uses old F_(3,2)(0) as the positive base and a complete
four-child parity induction. It assumes neither (1) nor any later
Z or parent equality. It must be independently reviewed together
with this note before promotion.

The L result has a positive-parameter domain. Every invocation here
uses c>=2 or d>=3. In particular the separate H-star base at c=0
does not call L0 or extend the L theorem to zero.

## 2. Complete first-move table

For t>=2 there are three positive decrement operations, five
adjacent merges, and one final deletion. These nine operations have
exactly six distinct outcomes:

| Operation(s), indexed in H-star | Complete child |
|---|---|
| D1 | (2,0,0,t), after trimming the two leading zeros |
| D3 | (1,0,1,0,0,t) |
| D6 | (1,0,2,0,0,t-1)=H-star_(t-1) |
| M12 or M23 | (1,2,0,0,t) |
| M34, M45 or M56 | (1,0,2,0,t) |
| Delete t | (1,0,2,0,0) |

There is no other decrement because coordinates 2,4,5 are zero.
The two pairs of merge collisions follow literally from their zero
coordinates: M12=M23 and M34=M45=M56. The decrement D1 has four
coordinates. D3 and D6 have six, and their third coordinates are
1 and 2. The three remaining distinct rows have five coordinates;
M12 has second coordinate 2, and the last two have different last
coordinates t and 0. Thus the stated collisions are the only ones,
including at the least even parameter 2 and least odd parameter 3.

## 3. The even H-star row

Use the actual fixed base

$$G(\mathcal H_0)=G(1,0,2,0,0,0)=G(4,0,2)=1.$$

The equality under conjugation and the value on the right are both
explicit in Closure Section 4A.1. Trailing zeros are retained in
this base.

For even c>=2 the complete table becomes:

| Operation(s) | Child | Exclusion of value 1 |
|---|---|---|
| D1 | (2,0,0,c) | P, final DFA state 2 |
| D3 | (1,0,1,0,0,c) | P, final DFA state 2 |
| D6 | H-star_(c-1) | Decrement its last coordinate again to H-star_(c-2)=1 |
| M12 or M23 | (1,2,0,0,c) | Merge its first 1+2 to L_c=(3,0,0,c)=1 |
| M34, M45 or M56 | (1,0,2,0,c) | P, final DFA state 2 |
| Delete c | (1,0,2,0,0) | P, final DFA state 2 |

Induct on nonnegative even c in steps of two. In the central row,
c-1>=1 makes the second decrement legal; its target c-2 is an
earlier nonnegative even parameter. For c=2 it reaches exactly the
separate H-star0 base. The other reply calls the already frozen
L result at the positive even parameter c. No exact odd H-star
value is an input to this induction.

Four children are P, and each of the other two has an actual
SG-1 option, so neither of those two can itself have value 1.
The complete option set contains 0 and omits 1. Its mex is 1,
proving the even half of (1).

## 4. The odd H-star row

For every odd d>=3 resolve the same complete table as follows:

| Operation(s) | Child | Exact value or actual SG-2 reply |
|---|---|---|
| D1 | (2,0,0,d) | 3 by Four Part II, equation (0.1) |
| D3 | (1,0,1,0,0,d) | Delete d to fixed (1,0,1,0,0)=2 |
| D6 | H-star_(d-1) | 1 by Section 3 |
| M12 or M23 | (1,2,0,0,d) | Merge the initial 1+2 to L_d=(3,0,0,d)=2 |
| M34, M45 or M56 | (1,0,2,0,d) | Delete d to fixed (1,0,2,0)=2 |
| Delete d | (1,0,2,0,0) | P, final DFA state 2 |

Each displayed reply is a single legal operation. The two deletions
remove a positive final parameter, and the merge uses the initial
adjacent positive pair 1,2. Thus three children have options of
value 2 and cannot themselves have value 2. The other three have
exact values 3,1,0. The complete mex therefore contains 0 and 1
and omits 2, proving the odd half of (1).

At d=3 the only even H-star call is H-star2, established by the
first step above, and the only new L call is L3, within its positive
odd domain. No parameter-zero or stronger odd lower-bound theorem
is invoked.

## 5. Exact finite-state checks

Use the canonical word
word(x)=E^x1 N ... E^xr N, read from state 0 in the fixed DFA.
Every variable zero assertion in Section 3 has a final block
E^(2+2h)N for arbitrary h>=0. The following literal transitions
give the entire unbounded domain:

| Constant prefix before the variable last block | State after prefix | State after E^2 | State after an additional EE | State after final N |
|---|---:|---:|---:|---:|
| word(2,0,0) | 5 | 5 | 5 | 2 |
| word(1,0,1,0,0) | 5 | 5 | 5 | 2 |
| word(1,0,2,0) | 5 | 5 | 5 | 2 |

State 2 is accepting. The constant drop word(1,0,2,0,0) also
ends in state 2. These are exact EE fixed-point identities, not
a finite parameter sweep. No rejecting state is interpreted as
an exact positive SG value.

## 6. Source hashes, scope, and dependency order

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| research/crim4_family_automaton_check.py, literal transition data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The dependency order is fixed old inputs -> new L parity row ->
even H-star induction -> odd H-star direct mex. The even induction
excludes its odd predecessor from value 1 by an earlier even reply;
it does not assume the later odd equality. This proves only (1),
not a longer Z equality, M34 exclusion, or parent value.

This proof uses complete new symbolic one-step tables, literal
replies, source-domain checks, exact collision arguments, and static
DFA transitions. It uses no SG evaluator, recursive game computation,
game-tree search or expansion, parameter sweep, old test/certificate
execution, or CI run. Independent review is required before promotion.
