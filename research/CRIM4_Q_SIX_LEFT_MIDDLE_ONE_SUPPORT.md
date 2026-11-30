# Q: an actual SG-1 option for the last middle-merge reply

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

For odd d>=3, this note proves

$$\boxed{G(\mathcal Y_d)=1,\qquad \mathcal Y_d=(2,2,1,0,d).}\tag{1}$$

It also proves the short support values needed for that complete mex.
The proposed longer target `(1,1,2,1,0,d)` can merge its first two
increments to Y_d, but neither the longer target nor its parent is
assigned an exact value here. No value for that longer target is a
premise of the present proof.

## 1. Exact input boundary

Write **Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, **Old** for
`CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, at the fixed commit above.
Leading zeros are trimmed after a decrement; trailing zeros remain.
All tuple subscripts below refer to the tuple currently displayed.

The fixed positive inputs are:

| Exact input | Fixed source and actual use |
|---|---|
| G(3,1,0)=1 | Old Lemma 2, Y_3(1), within odd spike>=3 and odd tail>=1 |
| G(1,1,1,0)=2 | Four III.1, the conjugate of C=(2,1,1)=2 |
| G(2,2,1)=1 | Four II.1, the displayed short E mex |
| G(4,0,1)=2 | Old Theorem 4, F_(4,1)(0), with 4+1 odd |
| G(3,0,0,1)=2 | Old Theorem 4, F_(3,2)(0), with 3+2 odd |
| Odd word with EEE/NNN ends has SG 1 | Old Corollary 1.1; used for (4,1,0,0) |
| Even word with EE/NN ends is P | Old Lemma 1; used for the fixed short zeros |

The separate new inputs, each independently frozen, are:

| Input and exact domain | Frozen source object SHA-256 |
|---|---|
| L_c=(3,0,0,c): 1 at positive even c, 2 at positive odd c | `CRIM4_Q_THREE_TWO_ZERO_ROW.md`, `7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4` |
| U_d=(2,1,1,0,d)=2, odd d>=3 | `CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md`, `9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83` |
| Pi_c=(4,0,c): 1 at positive even c, 2 at positive odd c | `CRIM4_Q_SIX_LEFT_K_SUPPORT_R2.md`, Section 2, `f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f` |

Only the Pi theorem from the last source is required here, not its K
theorem. L, odd U and Pi use no lemma in the present note. All new
objects must pass independent review before promotion. The fixed
positive inputs are reused, not re-proved.

## 2. A fixed terminal value

First, N=(1,2,1,0) has actual children of values 0,1,2:

| Move from N | Target | Value |
|---|---|---|
| D1 and trim | (2,1,0) | 0, protected ends and length 6 |
| M12 | (3,1,0) | 1 by Old Lemma 2 |
| D2 | (1,1,1,0) | 2 by Four III.1 |

Thus G(N)>=3. This is only a lower bound; no complete N table is
needed or asserted.

Put E=(2,2,1,0). Its three decrements, three merges and final
deletion give precisely six distinct children; only M34 and drop
coincide:

| Operation(s) | Complete child | Exact value or bound |
|---|---|---|
| D1 | (1,2,1,0)=N | >=3 by the three witnesses above |
| D2 | (2,1,1,0) | 0, protected ends and length 8 |
| D3 | (2,2,0,0) | 0, protected ends and length 8 |
| M12 | (4,1,0) | 0, protected ends and length 8 |
| M23 | (2,3,0) | 0, protected ends and length 8 |
| M34 or drop | (2,2,1) | 1 by Four II.1 |

All six displayed tuples are different. Therefore 0 and 1 occur
and 2 does not, proving

$$G(E)=2.\tag{2}$$

## 3. Two even SG-1 support rows

Define

$$T_c=(2,2,0,0,c),\qquad A_c=(2,3,0,c).$$

We prove only the following even assertions:

$$G(T_c)=G(A_c)=1\qquad(c\ge0\text{ even}).\tag{3}$$

No positive odd value for either family is assumed or claimed.

### 3.1 Actual zero-parameter bases

At c=0 the complete distinct children of T0=(2,2,0,0,0) are:

| Operation(s) | Child | Value |
|---|---|---|
| D1 | (1,2,0,0,0) | 2, conjugate of old (4,0,1) |
| D2 | (2,1,0,0,0) | 0, protected ends and length 8 |
| M12 | (4,0,0,0) | 0, protected ends and length 8 |
| M23, M34, M45 or drop | (2,2,0,0) | 0, protected ends and length 8 |

These are seven operations and four distinct children. For
A0=(2,3,0,0), the six operations give four distinct children:

| Operation(s) | Child | Value |
|---|---|---|
| D1 | (1,3,0,0) | 2, conjugate of old (3,0,0,1) |
| D2 | (2,2,0,0) | 0, protected ends and length 8 |
| M12 | (5,0,0) | 0, protected ends and length 8 |
| M23, M34 or drop | (2,3,0) | 0, protected ends and length 8 |

The two conjugations follow by reversing and interchanging the
boundary letters, as in Old Section 3.2. Explicitly,

$$EN\,EE\,NNNN\longleftrightarrow EEEE\,NN\,EN,$$
$$EN\,EEE\,NNN\longleftrightarrow EEE\,NNN\,EN.$$

Both target values are old F bases in their exact stated domains.
Each option set is {0,2}, so both T0 and A0 have value 1.

### 3.2 Even T induction

For even c>=2, T_c has three decrements, four merges and one final
deletion: eight operations and six different children. Its only
duplicate group is M23=M34=M45.

| Operation(s) | Complete child | Exclusion of 1 |
|---|---|---|
| D1 | (1,2,0,0,c) | M12 to L_c=(3,0,0,c)=1 |
| D2 | (2,1,0,0,c) | P, state 2 |
| D5 | T_(c-1) | Decrement its last coordinate to T_(c-2)=1 |
| M12 | (4,0,0,c) | P, state 2 |
| M23, M34 or M45 | (2,2,0,c) | P, state 2 |
| Drop c | (2,2,0,0) | P, state 2 |

Induct by c-2 from T0. At c=2 the central child's last coordinate
is 1, and its second decrement reaches the actual T0. The L call
is at c>=2, never at 0. Four children are zero and the other two
have actual SG-1 replies. The complete mex is therefore 1.

### 3.3 Even A induction

For even c>=2, A_c has three decrements, three merges and one
deletion: seven operations and six different children, with the
sole duplicate M23=M34.

| Operation(s) | Complete child | Exclusion of 1 |
|---|---|---|
| D1 | (1,3,0,c) | M12 to Pi_c=(4,0,c)=1 |
| D2 | (2,2,0,c) | P, state 2 |
| D4 | A_(c-1) | Decrement its last coordinate to A_(c-2)=1 |
| M12 | (5,0,c) | P, state 2 |
| M23 or M34 | (2,3,c) | P, state 2 |
| Drop c | (2,3,0) | P, state 2 |

The same c-2 induction starts from the separate A0 base. Its Pi
call is at positive even c>=2. Again the complete table has zero
children and no child of value 1, proving the A assertion in (3).

The zero-parameter tables were treated separately because a final
deletion can coincide with zero-adjacent merges there. For c>=2,
the final coordinates c and 0 distinguish those rows; the other
listed rows differ in length, first coordinate or the position of
the changed coordinate. There are no further coincidences.

## 4. A short J row with even value 1 and odd value 2

Let J_t=(4,1,0,t). We prove

$$G(J_c)=1\ (c\ge0\text{ even}),\qquad
G(J_d)=2\ (d\ge3\text{ odd}).\tag{4}$$

The actual J0=(4,1,0,0) has word EEEE N E NNN, of length 9 with
EEE/NNN ends, so Old Corollary 1.1 gives its value 1.

For positive even c>=2 or odd d>=3, the complete table has seven
operations and six distinct children. Only M23=M34 coincide:

| Operation(s) | Child at parameter t | Even t=c>=2 | Odd t=d>=3 |
|---|---|---|---|
| D1 | (3,1,0,t) | P, state 2 | D2 to L_d=(3,0,0,d)=2 |
| D2 | (4,0,0,t) | P, state 2 | M12 to Pi_d=(4,0,d)=2 |
| D4 | J_(t-1) | Another last decrement reaches J_(c-2)=1 | J_(d-1)=1 by the even part |
| M12 | (5,0,t) | P, state 2 | D1 to Pi_d=(4,0,d)=2 |
| M23 or M34 | (4,1,t) | P, state 2 | D2 to Pi_d=(4,0,d)=2 |
| Drop t | (4,1,0) | P, state 2 | P, state 2 |

First prove the even part in steps of two from J0. All five
noncentral children are P. The central child has a legal reply to
the smaller even J of value 1, so no child has value 1 and zero
occurs. This proof uses no assigned odd J value.

For odd d>=3, the table then contains an exact zero and exact one.
Each of the four other children has the displayed one-step option
of value 2. Hence the complete mex is 2. At d=3 the only even call
is J2; the other new values are L3 and Pi3, all already in domain.

Length and initial entries distinguish D1,D2,D4 and the first two
shorter child types. The merged `(4,1,t)` differs from the drop
`(4,1,0)` because t>0. Thus the table's sole duplicate is exactly
the stated pair throughout both domains.

## 5. The complete Y mex and its actual use

For odd d>=3, Y_d=(2,2,1,0,d) has four decrements, four merges
and final deletion: nine operations and eight distinct children,
with only M34=M45 coinciding.

| Operation(s) | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,2,1,0,d) | P, state 14 |
| D2 | (2,1,1,0,d)=U_d | 2 by the separately frozen odd U theorem |
| D3 | (2,2,0,0,d)=T_d | Decrement its last coordinate to T_(d-1)=1 by (3) |
| D5 | (2,2,1,0,d-1) | P, state 2 |
| M12 | (4,1,0,d)=J_d | 2 by (4) |
| M23 | (2,3,0,d)=A_d | Decrement its last coordinate to A_(d-1)=1 by (3) |
| M34 or M45 | (2,2,1,d) | P, state 2 |
| Drop d | (2,2,1,0)=E | 2 by (2) |

Three children are zero, three are exactly 2, and the other two
have actual SG-1 replies. Every child avoids 1 and zero occurs,
so the complete mex is 1, proving (1). No value of an odd T or
odd A is needed; their even replies suffice. In particular d=3
calls T2,A2,J3,U3, all in the already proved domains.

The four decrement children have distinct changed coordinates.
The shorter merge children start with 4, then 2,3, then 2,2,1,
respectively. The drop has final 0 while the last merged child
has final d>=3. This excludes all extra collisions.

There is therefore an actual SG-1 witness edge

$$
(1,1,2,1,0,d)\xrightarrow{M12}(2,2,1,0,d)=\mathcal Y_d.
$$

The longer target still needs a complete zero witness and no-two
proof before an exact value can be concluded. This note proves
the one witness only and does not assume those other obligations.

## 6. Exact DFA identities and dependency order

Read the accepted word E^x1 N ... E^xr N from state 0. For each
variable zero above, set its final exponent to b+2h, h>=0. The
state after the indicated prefix and E^b is fixed by EE:

| Zero assertion | Constant prefix tuple | b | State after prefix and E^b | After EE | After final N |
|---|---|---:|---:|---:|---:|
| T_even D2 | (2,1,0,0) | 2 | 5 | 5 | 2 |
| T_even M12 | (4,0,0) | 2 | 5 | 5 | 2 |
| T_even zero-adjacent merges | (2,2,0) | 2 | 5 | 5 | 2 |
| A_even D2 | (2,2,0) | 2 | 5 | 5 | 2 |
| A_even M12 | (5,0) | 2 | 5 | 5 | 2 |
| A_even zero-adjacent merges | (2,3) | 2 | 5 | 5 | 2 |
| J_even D1 | (3,1,0) | 2 | 5 | 5 | 2 |
| J_even D2 | (4,0,0) | 2 | 5 | 5 | 2 |
| J_even M12 | (5,0) | 2 | 5 | 5 | 2 |
| J_even zero-adjacent merges | (4,1) | 2 | 5 | 5 | 2 |
| Y_odd D1 | (1,2,1,0) | 3 | 11 | 11 | 14 |
| Y_odd central child | (2,2,1,0) | 2 | 5 | 5 | 2 |
| Y_odd zero-adjacent merges | (2,2,1) | 3 | 5 | 5 | 2 |

All constants declared P above are protected-end words of even
length and also terminate in state 2. These identities cover the
whole unbounded parameter domain, not a parameter sample. Rejecting
states are not used to infer any positive value.

The acyclic dependency order is fixed inputs and the separate
L/Pi/odd-U proofs; then the fixed E and the independent T_even,
A_even,J_even inductions; then J_odd; then Y_odd. Each self-step
decreases an even parameter by two from a proved actual zero base.
There is no dependency on the longer Z target or on X_d(6,0).

## 7. Fixed source hashes and verification scope

| Fixed source at f032754 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The proof uses new complete named one-step tables, fixed exact
positive inputs, literal replies/conjugations and exact finite-state
identities. No SG evaluator, recursive game calculation, exploratory
game-tree search, parameter sweep, old test/certificate or CI execution
is used. Both independent review roles must verify the frozen proof,
its complete tables and its exact source domains before promotion.
