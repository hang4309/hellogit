# Q: one odd reply closes D5 and the second prefix merge

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:** `f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For odd d>=3 set

$$W_d=(1,2,1,0,1,d).$$

We prove

$$\boxed{G(W_d)=2\qquad(d\ge3\text{ odd}).}\tag{1}$$

The two actual applications are

$$
(1,1,1,1,0,1,d)\longrightarrow W_d,
\qquad
(1,2,1,1,1,d)\longrightarrow W_d.
\tag{2}
$$

The first merges the second and third 1s; the second decrements its
fourth coordinate. Thus the D5 and M23 children of X_d(6,0) both
avoid 2 on the stated domain. All operation indices below are local
to the displayed parent. The letters for auxiliary families in this
note are local, not names of other project modules.

## 1. Exact inputs and dependency boundary

Write **Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, **Old**
for `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, and **New B** for the
separately frozen `CRIM4_Q_SIX_LEFT_D4_ODD_B.md`. New B's original
SHA-256 is `754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8`.
Its Section 2 proves Lambda_c=(2,0,1,c) has SG 2 for even c>=2.
Only that short auxiliary is needed here; B_d itself is not a premise.

We also use the separately frozen `CRIM4_Q_THREE_TWO_ZERO_ROW.md`,
SHA-256 `7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4`:

$$L_c=(3,0,0,c),\qquad G(L_c)=2\ (c\text{ positive odd}),\quad
G(L_c)=1\ (c\text{ positive even}).\tag{3}$$

That proof uses only fixed old inputs; it assumes none of the new
families below, no other current author proof, and no parent equality.

| Fixed positive input | Source and exact domain used |
|---|---|
| G(2,0,c)=2 at positive even c | Four II (0.1) |
| G(1,1,0,c)=1 at positive even c | Four II (0.1) |
| G(1,1,0,1)=2 | Four II.2, the explicit B-star proof |
| G(1,1,0,1,c)=1 at even c>=2 | Four II.2, equation (2.1) |
| G(2,1,d)=2 at odd d>=3 | Four II.4, equation (4.2) |
| G(2,1,0,d)=1 at odd d>=3 | Four II.4, equation (4.3) |
| G(3,1,c)=1 at even c>=2 | Four III.4 |
| G(2,0,1)=1 | Four II.1 |
| G(3,1,0)=1 | Old Lemma 2, initial spike 3 and one intervening 1 |
| G(3,0,0,1)=G(3,1,0,0,1)=2 | Old Theorem 4, respectively q=0 and q=1, initial spike 3 and zero count 2 |

The old positive source proofs are reused, not repeated. Legal moves
come from `CRIM4_COMPOSITION_GAME.md`, Sections 1–2. Conjugation
reverses the boundary word and exchanges E/N, as explicitly stated
in Old Section 3.2. The fixed 17-state DFA is used only for P/N.
Its accepting states are {0,1,2,4,10,14,16}.

## 2. Two short lower bounds, without an exact-value assumption

We need only that the following two fixed terminal positions avoid 1
and 2. Each has literal children of values 0,1,2:

| Position | SG-0 child | SG-1 child | SG-2 child |
|---|---|---|---|
| X=(2,1,0,1) | Drop to (2,1,0), protected even ends | Decrement the final 1 to (2,1,0,0), conjugate to old (3,1,0) | Decrement initial 2 to (1,1,0,1), fixed B-star |
| Y=(3,1,0,1) | Decrement the final 1 to (3,1,0,0), protected even ends | Drop to old (3,1,0) | Decrement the second coordinate to old (3,0,0,1) |

The conjugate equality in the first row is exactly

$$(2,1,0,0)'=(3,1,0).$$

The two protected-end children have canonical lengths 6 and 8.
Hence

$$G(X)\ge3,\qquad G(Y)\ge3.\tag{4}$$

These are lower bounds from three displayed witnesses, not incomplete
claims of an exact mex value.

## 3. The first-one extension of the two-zero row

For positive c define

$$P_c=(3,1,0,0,c).$$

We prove

$$\boxed{G(P_c)=2\ (c\text{ odd}),\qquad G(P_c)=1\ (c\text{ even}).}\tag{5}$$

The actual base is P1=(3,1,0,0,1)=F_(3,2)(1), of value 2 by
Old Theorem 4. No P0 value is invoked.

There are eight raw operations and six distinct children; the three
merges M23,M34,M45 all coincide. The complete table for c>=2 is:

| Operation(s) | Child | Positive even c | Odd d=c>=3 |
|---|---|---|---|
| D1 | (2,1,0,0,c) | P, state 2 | Merge first 2+1 to L_d=2 |
| D2 | (3,0,0,0,c) | P, state 2 | Merge adjacent zeros to L_d=2 |
| D5 | P_(c-1) | Value 2 by induction | Value 1 by induction |
| M12 | (4,0,0,c) | P, state 2 | Decrement first 4 to L_d=2 |
| M23,M34,M45 | (3,1,0,c) | P, state 2 | Decrement its internal 1 to L_d=2 |
| Drop c | (3,1,0,0) | P, state 2 | P, state 2 |

The four reply-bearing odd rows have DFA state 5; the central row
has state 8 in the even step and 5 in the odd step. These rejecting
states do not supply positive values.

Induct on positive c. The even option set is exactly {0,2}, so its
mex is 1. At odd c>=3 the central child has value 1, final deletion
has value 0, and every other child has its stated SG-2 reply from
the independent L theorem. Thus 2 is absent and the mex is 2.
The c=2 step uses P1, and the d=3 step uses P2 and L3, all in
their already established domains. This proves (5).

## 4. Two shorter odd rows needed by the main replies

### 4.1 R_d=(3,0,1,d) has SG 1

Fix odd d>=3. There are seven raw operations and six distinct
children, with only M12=M23 duplicated:

| Operation(s) | Child | DFA state | Why the child avoids 1 |
|---|---|---:|---|
| D1 | (2,0,1,d) | 2 | P |
| D3 | L_d=(3,0,0,d) | 8 | Exact value 2 by (3) |
| D4 | (3,0,1,d-1) | 2 | P |
| M12,M23 | (3,1,d) | 8 | Decrement d to fixed (3,1,d-1)=1 |
| M34 | (3,0,d+1) | 2 | P |
| Drop d | (3,0,1) | 5 | Decrement initial 3 to fixed (2,0,1)=1 |

The first positive reply uses d-1 even and at least 2, exactly in
Four III.4's domain. The complete table has zero and no one, so

$$\boxed{G(R_d)=1\qquad(d\ge3\text{ odd}).}\tag{6}$$

### 4.2 F_d=(1,2,0,1,d) has SG 2

This parent has nine operations and eight distinct children, with
only M23=M34 duplicated. Its complete table is:

| Operation(s) | Child | DFA state | Value or actual SG-2 reply |
|---|---|---:|---|
| D1 | (2,0,1,d) | 2 | P |
| D2 | (1,1,0,1,d) | 12 | Drop d to fixed (1,1,0,1)=2 |
| D4 | (1,2,0,0,d) | 12 | Merge first 1+2 to L_d=2 |
| D5 | (1,2,0,1,d-1) | 12 | Decrement first 1 and trim to Lambda_(d-1)=(2,0,1,d-1)=2, New B Section 2 |
| M12 | R_d=(3,0,1,d) | 5 | Exact value 1 by (6) |
| M23,M34 | (1,2,1,d) | 12 | Decrement first 1 and trim to fixed (2,1,d)=2 |
| M45 | (1,2,0,d+1) | 12 | Decrement first 1 and trim to fixed (2,0,d+1)=2 |
| Drop d | (1,2,0,1) | 14 | P |

Every reply is one legal operation. At d=3 the Lambda parameter is
2 and the final reply parameter is 4, both within their exact even
domains. Hence zero and one occur, and two does not. We obtain

$$\boxed{G(F_d)=2\qquad(d\ge3\text{ odd}).}\tag{7}$$

No exact value at even parameter is asserted for F. Its even
predecessor in the table is excluded from 2 solely by its literal
move to the already proved even Lambda.

## 5. Two even replies, with different lower bounds

### 5.1 E_c=(2,1,0,c), even c>=4

The seven raw operations give six distinct children, with only
M23=M34 duplicated:

| Operation(s) | Child | Value and source |
|---|---|---|
| D1 | (1,1,0,c) | 1, Four II (0.1) |
| D2 | (2,0,0,c) | 0, DFA state 2 |
| D4 | (2,1,0,c-1) | 1, Four II.4 (4.3), because c-1 is odd and at least 3 |
| M12 | (3,0,c) | 0, DFA state 2 |
| M23,M34 | (2,1,c) | 0, DFA state 2 |
| Drop c | (2,1,0) | 0, DFA state 2 |

Thus the complete option-value set is {0,1}, proving

$$\boxed{G(E_c)=2\qquad(c\ge4\text{ even}).}\tag{8}$$

The bound 4 is retained; this argument does not invoke the old
odd-row theorem at parameter 1.

### 5.2 A_c=(2,1,0,1,c), even c>=2

There are nine raw operations and eight distinct children, with
only M23=M34 duplicated:

| Operation(s) | Child | Value and source |
|---|---|---|
| D1 | (1,1,0,1,c) | 1, fixed Four II.2 (2.1) |
| D2 | (2,0,0,1,c) | 0, DFA state 2 |
| D4 | (2,1,0,0,c) | 0, DFA state 2 |
| D5 | (2,1,0,1,c-1) | 0, DFA state 2, including c=2 |
| M12 | (3,0,1,c) | 0, DFA state 2 |
| M23,M34 | (2,1,1,c) | 0, DFA state 2 |
| M45 | (2,1,0,c+1) | 1, Four II.4 (4.3), because c+1 is odd and at least 3 |
| Drop c | X=(2,1,0,1) | At least 3 by (4) |

The c=2 central child is the actual P position (2,1,0,1,1).
Zero and one occur and two is absent, so

$$\boxed{G(A_c)=2\qquad(c\ge2\text{ even}).}\tag{9}$$

This is a direct mex proof, with no A induction or odd A positive
value used. In particular the main d=3 use of A2 is included.

## 6. The actual SG-1 child of W_d

For odd d>=3 define K_d=(3,1,0,1,d). Its nine operations give
eight distinct children; only M23=M34 duplicate a child:

| Operation(s) | Child | DFA state | Value |
|---|---|---:|---|
| D1 | (2,1,0,1,d) | 2 | 0 |
| D2 | (3,0,0,1,d) | 2 | 0 |
| D4 | P_d=(3,1,0,0,d) | 8 | 2 by (5) |
| D5 | (3,1,0,1,d-1) | 2 | 0 |
| M12 | (4,0,1,d) | 2 | 0 |
| M23,M34 | (3,1,1,d) | 2 | 0 |
| M45 | (3,1,0,d+1) | 2 | 0 |
| Drop d | Y=(3,1,0,1) | 5 | At least 3 by (4) |

There are six zero children, one value-two child and one child with
the fixed lower bound at least 3. Thus the complete mex is 1:

$$\boxed{G(K_d)=1\qquad(d\ge3\text{ odd}).}\tag{10}$$

## 7. Complete ten-child mex at W_d

There are five positive decrements, five adjacent merges and final
deletion. M34=M45 is the sole duplicate, giving ten distinct children:

| Operation(s) in W_d | Child | DFA state | Value or actual SG-2 reply |
|---|---|---:|---|
| D1 | (2,1,0,1,d) | 2 | P |
| D2 | (1,1,1,0,1,d) | 5 | Merge its second and third 1s to F_d=2 |
| D3 | (1,2,0,0,1,d) | 12 | Merge its two zeros to F_d=2 |
| D5 | (1,2,1,0,0,d) | 12 | Merge its first 1+2 to P_d=2 |
| D6 | (1,2,1,0,1,d-1) | 12 | Decrement first 1 and trim to A_(d-1)=2 |
| M12 | K_d=(3,1,0,1,d) | 5 | Exact value 1 by (10) |
| M23 | (1,3,0,1,d) | 12 | Decrement its 3 to 2, reaching F_d=2 |
| M34,M45 | (1,2,1,1,d) | 12 | Decrement its third coordinate to zero, reaching F_d=2 |
| M56 | (1,2,1,0,d+1) | 12 | Decrement first 1 and trim to E_(d+1)=2 |
| Drop d | (1,2,1,0,1) | 14 | P |

The seven reply-bearing rows cannot take value 2. The other three
rows supply two zeros and the already proved one. Therefore the
complete mex is 2, proving (1).

At d=3, the two even reply parameters are d-1=2 for A and d+1=4
for E. Those are exactly their included lower bounds; the proof does
not silently use E2. All other uses remain at odd parameter at least
3, including L3,P3,R3,F3,K3. No smaller W value is a premise.

## 8. Parent consequences and exact remaining scope

The two edges (2) prove, for every odd d>=3,

$$G(1,1,1,1,0,1,d)\ne2,\qquad
G(1,2,1,1,1,d)\ne2.\tag{11}$$

At the selected d=5, these close D5 and M23 in the X5(6,0)
ledger. Combined with the separate New B D4 result, the remaining
unsettled ledger rows are D6,M12,M34 unless separately proved by
other current work. This note does not assert their exclusion or
G(X5(6,0))=2.

For clarity, the tempting first-decrement target of D5 is
(1,1,1,0,1,d). It has the F_d=2 reply in the W table, so it
cannot itself be an SG-2 witness. The successful D5 reply instead
merges its second and third coordinates as in (2).

## 9. All-parameter and dependency verification scope

Each symbolic table is a complete list of positive-coordinate
decrements, adjacent merges and final deletion. Its stated collisions
come only from merging at either side of a zero or from a run of two
zeros. The remaining symbolic children have different lengths,
constant prefixes or zero locations. No valid least parameter makes
an additional pair equal; variable last coordinates have only the
displayed offsets, so distinctness can also be checked by exact affine
collision equations.

For every variable DFA row, write the parameter as its displayed least
value plus 2h, for arbitrary integer h>=0. After the constant prefix
and the first allowed E block, the current state is one of
{2,4,5,8,9,11,12,14,15,16}. Each of those states is fixed by EE in
the accepted automaton. The final N then gives exactly the table's
state, uniformly for all h. Fixed terminal positions are checked
directly. Rejecting states never determine a positive SG value.

The positive dependency order is: fixed inputs and the two fixed short
lower bounds; separate L and Lambda theorems; P parity induction;
R then F; the two direct even E/A lemmas; K; finally W and the
parent exclusions. The only self-induction is P, which decreases c
from positive c to c-1 and has the actual P1 base. No current U/G
author theorem, unresolved parent condition, general Q theorem or
future W value is assumed. L's separate parity induction is already
closed and independent.

This author proof uses new complete symbolic move tables, fixed
P/N identities, explicit replies and source-domain checks. It uses
no SG evaluator or SG recursion, game-tree search, numerical parameter
sweep, old test/certificate execution or CI run. Author transcription
is not independent approval; the frozen mathematical object must
receive separate Reviewer and fresh-context Verifier checks.
