# Q: an odd B row supplies the D4 no-two reply

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-input checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For odd d>=3, put

$$B_d=(1,1,0,1,1,d).$$

This note proves the user's proposed lemma

$$\boxed{G(B_d)=2\qquad(d\ge3\text{ odd}).}\tag{1}$$

The proof has one necessary short auxiliary: the even-row position
Lambda_c=(2,0,1,c) has value 2. The fixed Four note only used a
no-one assertion for that position; an exact value is not imported from
that weaker assertion. Section 2 supplies its complete six-child mex.

The resulting actual move

$$
(1,1,1,0,1,1,d)\longrightarrow(1,1,0,1,1,d)=B_d
$$

decrements the first 1 and trims the resulting leading zero. It proves
that the D4 child of X_d(6,0) avoids 2 for every odd d>=3.
At d=5 this closes D4 in the current parent ledger. The other five
parent no-two obligations are not proved by this note.

## 1. Exact fixed inputs

All statements in the table below refer to the fixed commit above.
Write **Four** for
[the four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
Indices for operations are always local to the displayed parent.

| Input | Exact accepted statement used |
|---|---|
| Composition rules | [Composition game](CRIM4_COMPOSITION_GAME.md), Sections 1–2: decrement a positive increment, trimming leading zeros; merge an adjacent pair; or delete the last increment. Trailing zeros remain. |
| D row | Four I.2, also II (0.1): G(2,0,c)=1 for positive odd c and 2 for positive even c. |
| Short drop | Four II.1: G(2,0,1)=1. |
| P row | Four II.2: P_c=(1,0,1,c) has value 2 for positive odd c and 0 for positive even c. In particular P_1=(1,0,1,1)=2. |
| Short B-star | Four II.2: B_*=(1,1,0,1) has complete option-value set {0,1,3}, hence SG 2. |
| Four-left row | Four II statement: A_c=(1,1,1,1,c) has value 1 for positive odd c and 2 for positive even c. |
| Z row | Four II.2 (2.1): Z_c=(1,1,0,1,c) has value 1 for every even c>=2. |
| Zero classification | The adopted fixed 17-state P/N DFA, used only to identify zero/nonzero; accepting states {0,1,2,4,10,14,16}. Its exact one-variable calculations are in Section 4. |
| Current parent ledger | [Q Section 20](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#20-the-six-left-even-row-supplies-the-one-witness-30-november-2026): X4(6,0)=1 supplies the one-witness for X5(6,0); D4,D5,D6,M12,M23,M34 remain its six no-two obligations. |

The short values P_1 and B_* are exact analytic inputs, not finite SG
table lookups. Their fixed proofs do not use (1), Lambda_c, or the
new six-left even-row theorem. No other positive value is assumed.

## 2. The required even-row target has SG 2

For even c>=2 define

$$\Lambda_c=(2,0,1,c).$$

We prove directly, without induction or an odd-Lambda value assumption,

$$\boxed{G(\Lambda_c)=2\qquad(c\ge2\text{ even}).}\tag{2}$$

There are three positive decrements, three adjacent merges and final
deletion: seven operations and six distinct children. Only the two
merges adjacent to its zero coincide.

| Operation(s) | Complete child | Value and justification |
|---|---|---|
| D1 | (1,0,1,c)=P_c | 0, Four II.2; also fixed DFA state 2 |
| D3 | (2,0,0,c) | 0, fixed DFA state 2 |
| D4 | (2,0,1,c-1) | 0, fixed DFA state 2, including c=2 |
| M12 or M23 | (2,1,c) | 0, fixed DFA state 2 |
| M34 | (2,0,c+1) | 1, fixed D row at positive odd c+1 |
| Delete c | (2,0,1) | 1, fixed short drop value |

Every child value is therefore either 0 or 1, and both occur. Its
complete mex is 2. In particular, the middle predecessor at c=2 is
the actual P position (2,0,1,1); the proof makes no Lambda_0 call.

The children of length four have distinct initial coordinates or zero
locations; the three shorter children (2,1,c), (2,0,c+1), (2,0,1)
are distinct because c>=2. Thus no endpoint creates another collision.

## 3. Complete ten-child mex for B_d

For odd d>=3 there are five positive decrements, five adjacent merges
and final deletion: eleven operations. The two merges on either side
of the third-coordinate zero coincide, leaving exactly ten children.

| Operation(s) in B_d | Child | DFA state | Value or no-two certificate |
|---|---|---:|---|
| D1 | (1,0,1,1,d) | 5 | Delete d to fixed P_1=(1,0,1,1)=2 |
| D2 | (1,0,0,1,1,d) | 14 | SG 0 |
| D4 | (1,1,0,0,1,d) | 14 | SG 0 |
| D5 | (1,1,0,1,0,d) | 14 | SG 0 |
| D6 | (1,1,0,1,1,d-1) | 9 | Merge its second 1 with its following zero to A_(d-1)=(1,1,1,1,d-1)=2 |
| M12 | (2,0,1,1,d) | 8 | Merge its last 1 with d to Lambda_(d+1)=(2,0,1,d+1)=2 by (2) |
| M23 or M34 | (1,1,1,1,d)=A_d | 8 | SG 1, fixed Four II statement |
| M45 | (1,1,0,2,d) | 14 | SG 0 |
| M56 | (1,1,0,1,d+1)=Z_(d+1) | 9 | SG 1, fixed Four II.2 (2.1) |
| Delete d | (1,1,0,1,1) | 12 | Delete its last 1 to fixed B_*=(1,1,0,1)=2 |

This explicitly identifies the four targets in the user's proposal:

| B child requiring a no-two reply | Actual SG-2 target |
|---|---|
| M12 | (2,0,1,d+1) |
| Final deletion | (1,1,0,1) |
| D6 | (1,1,1,1,d-1) |
| D1 | (1,0,1,1) |

All four replies are single legal moves. Their targets are separately
proved or fixed exact SG-2 positions, so the four children cannot
have value 2. The other six distinct children consist of four zeros
and two ones. Hence 0 and 1 occur among the options and 2 does not.
The complete mex is 2, proving (1).

There is no induction in d and no use of a value for B_(d-1). That
even predecessor is excluded from value 2 by its explicit reply to
A_(d-1), regardless of its own exact positive value.

### 3.1 The d=3 endpoint

At the least permitted parameter, the two variable SG-2 replies have
parameters d+1=4 and d-1=2. These lie in (2)'s even c>=2 domain
and Four II's positive-even domain respectively. The Z reply value
uses c=d+1=4>=2. A_d uses positive odd d=3. The other two targets
are the fixed positions P_1 and B_*.

Thus none of the replies relies on an unproved parameter 0 or an
odd-spike theorem whose lower bound is 5. No extension to d=1 is
claimed or needed.

### 3.2 Distinctness for the full domain

D2,D4,D5,D6 have length six and different zero positions. The
central decrement D6 retains a positive final parameter d-1>=2.
The remaining six distinct children have length five. D1 has its
zero in the second coordinate; M12 begins with 2; A_d has no zero;
M45 has fourth coordinate 2; and M56 versus final deletion have the
same first four coordinates but final coordinates d+1>=4 and 1.
The only identical operation pair is M23=M34. This covers every
odd d>=3 without selecting a finite set of parameter examples.

## 4. Exact all-parameter P/N certificates

For a tuple x, let word(x)=E^x1 N ... E^xr N. Read it in the fixed
DFA from state 0; transition columns are (E,N). Parameterize an
arbitrary odd d as d=3+2h, h>=0, and an arbitrary even c as c=2+2h.
Each variable child above has a constant prefix followed by E^(b+2h)N.
After the prefix and E^b, its state is fixed by EE in every row below.
Consequently the displayed final state is valid for all h>=0.

| Table row | Base exponent b | State after constant prefix and E^b | State after EE | State after final N |
|---|---:|---:|---:|---:|
| Lambda D1 | 2 | 5 | 5 | 2 |
| Lambda D3 | 2 | 5 | 5 | 2 |
| Lambda D4 | 1 | 5 | 5 | 2 |
| Lambda M12=M23 | 2 | 5 | 5 | 2 |
| Lambda M34 | 3 | 4 | 4 | 8 |
| B D1 | 3 | 8 | 8 | 5 |
| B D2 | 3 | 11 | 11 | 14 |
| B D4 | 3 | 11 | 11 | 14 |
| B D5 | 3 | 11 | 11 | 14 |
| B D6 | 2 | 12 | 12 | 9 |
| B M12 | 3 | 4 | 4 | 8 |
| B M23=M34 | 3 | 4 | 4 | 8 |
| B M45 | 3 | 11 | 11 | 14 |
| B M56 | 4 | 12 | 12 | 9 |

The two constant final-deletion children end in states 8 for Lambda
and 12 for B. Their positive classifications come from the explicit
fixed values or replies above, not from these rejecting states.

The P assertions in this proof use only accepting states 2 and 14.
No positive Grundy value is inferred from any DFA state. Complete
symbolic move lists and these exact finite-state identities replace
all numerical parameter checks.

## 5. Consequence and remaining Q scope

For every odd d>=3, the literal legal edge

$$
\mathcal D_4(d)=(1,1,1,0,1,1,d)
\xrightarrow{\text{decrement first 1 and trim}}
B_d
$$

and (1) imply $G(\mathcal D_4(d))\ne2$. In particular D4 is excluded
from value 2 in the selected parent X5(6,0).

The current parent already has the SG-0 child S6 and SG-1 child
X4(6,0). Of its former six no-two obligations, this note closes
exactly D4. Its remaining set is

$$\boxed{D5,D6,M12,M23,M34.}$$

No value is asserted here for those five children, for X5(6,0), for
general Q, or for the staircase conclusion. The proof does not
reopen the older direct-D3 witness route.

## 6. Frozen source bindings and review boundary

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

This author proof must receive separate independent review and a
fresh-context verification before promotion. The permitted checks
are complete new symbolic one-step tables, exact affine collisions,
literal reply identities, finite DFA orbits and source/domain bindings.
No SG evaluator or recursion, exploratory game-tree search, numerical
parameter sweep, old program/test/certificate execution or CI run is
part of this proof. The old DFA Python file is a literal-data source,
not an executable test. Existing accepted positive proofs are inputs
and are not re-proved here.
