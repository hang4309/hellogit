# Q: the short right-side candidate is never two

**Author draft.** Fixed source checkpoint:
`6495f318a05ab106f31f42c5a8a606964a938a08`, on
`crim4-staircase-sg-20261129`. Independent review is required before
promotion. All indices are local to the displayed composition.

For every odd integer d>=3, we prove

\[
 B_d=(2,1,0,0,1,d),\qquad G(B_d)=2,
 \qquad K_d=(1,1,1,0,0,1,d),\qquad G(K_d)\ne2.       \tag{1}
\]

The legal reply is K_d --M12--> B_d. This rejects two proposed
value-two replies in the current O reduction. It does not establish
the value of either source option, of O, or of original D4.

## 1. Exact accepted inputs

The game is positive-coordinate decrement, trimming only leading
zeros; adjacent merge; or deletion of the last coordinate. Internal
and final zeros remain. Conjugation reverses the canonical boundary
word and exchanges E and N, preserving G.

| Contract | Statement and source at the fixed checkpoint |
|---|---|
| R-odd | G(2,0,0,0,t)=1 for every positive odd t: `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 2, (5), including its actual t=1 base. |
| L-odd | G(1,1,0,0,0,t)=2 for every positive odd t: the same note, Section 3, (6), including t=1. |
| M-row | G(2,0,0,t)=3 for odd t, 0 for positive even t: `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part I.6. |
| C-row | G(1,1,0,0,t)=1 for odd t, 2 for positive even t: the same Part I.6. |
| Hooks | G(1,0^k,t)=3 when k+t is even, and 0 otherwise, for k>=0,t>=1: the stated hook input of Four, Part III; only k=3,4 are used. |
| Fixed drop | G(4,1)=3: `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.1, (2.1). |
| Fixed tail | G(1,3,1,0)=3: Four Part III.3, the V formula at c=1. |
| Y | G(t,1^n,0)=1 for odd t>=3 and odd n>=1: `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Section 2; used only at (t,n)=(5,1). |
| P/N | The accepted 17-state DFA in `crim4_family_automaton_check.py`, used only to prove zero, never a positive nimber. |

No positive theorem below depends on the desired K or O equality.
The R and L symbols in this note are short supports, not the retired
R=(1,1,1,0,1,1,d,1) route or any M45/M12/M34 symbol.

## 2. Two complementary even supports

Put R_c=(2,0,0,0,c) and L_c=(1,1,0,0,0,c).
Their odd values are already proved by the first two contracts.

For even c>=2 the complete R table is:

| Operation(s) | Exact child | Value |
|---|---|---:|
| D1 | (1,0,0,0,c) | 0, hook k=3 |
| D5 | R_(c-1) | 1, R-odd at positive odd c-1 |
| M12,M23,M34,M45 | (2,0,0,c) | 0, M-row |
| drop | (2,0,0,0) | 0, DFA/protected ends |

There are seven raw operations and four distinct children. Their
value set is {0,1}, so G(R_c)=2 for every even c>=2.
In particular c=2 uses the actual previously proved R_1.

For even c>=2 the complete L table is:

| Operation(s) | Exact child | Value |
|---|---|---:|
| D1 and leading trim | (1,0,0,0,c) | 0, hook k=3 |
| D2 | (1,0,0,0,0,c) | 3, hook k=4 |
| D6 | L_(c-1) | 2, L-odd at positive odd c-1 |
| M12 | R_c | 2, preceding complete table |
| M23,M34,M45,M56 | (1,1,0,0,c) | 2, C-row |
| drop | (1,1,0,0,0) | 3, conjugate to (4,1) |

There are nine raw operations and six distinct children, with value
set {0,2,3}. Therefore

\[
 G(R_c)=2,\qquad G(L_c)=1\qquad(c\ge2\text{ even}).       \tag{2}
\]

These are direct consequences of already proved odd values, not a
joint induction using the new families below.

## 3. The three-zero support and its real first boundary

Define V_c=(2,1,0,0,0,c) for c>=0. The needed formula is

\[
 G(V_c)=2\quad(c\ge2\text{ even}),\qquad
 G(V_d)=1\quad(d\ge3\text{ odd}).                         \tag{3}
\]

The formula is deliberately not asserted at c=1. Instead the actual
V_1 has three explicit options:

| V_1 operation | Target | Value |
|---|---|---:|
| drop | (2,1,0,0,0) | 0, even-length protected ends |
| D6 | V_0=(2,1,0,0,0,0) | 1, conjugate to (5,1,0)=Y_5(1) |
| D1 | L_1=(1,1,0,0,0,1) | 2, accepted L-odd base |

Thus G(V_1)>=3, in particular G(V_1)!=2. This is all that the
first even step needs. The V_0 conjugate words are `EENENNNNN`
and `EEEEENENN`. No discarded final zero is used as a base.

For c>=2, V has three positive decrements, five adjacent merges and
drop: nine raw operations and the following six distinct children.

| Operation(s) | Exact child | Even c>=2 | Odd c>=3 |
|---|---|---|---|
| D1 | L_c | 1 by (2) | 2 by L-odd |
| D2 | A_c=(2,0,0,0,0,c) | 0 by DFA | M12 reaches R_c=1, so A_c!=1 |
| D6 | V_(c-1) | !=2 from the preceding odd case, or the actual V_1 bound | 2 from the preceding even case |
| M12 | C_c=(3,0,0,0,c) | 0 by DFA | D1 reaches R_c=1, so C_c!=1 |
| M23,M34,M45,M56 | E_c=(2,1,0,0,c) | 0 by DFA | D1 reaches (1,1,0,0,c)=1, so E_c!=1 |
| drop | (2,1,0,0,0) | 0 | 0 |

Induct on c from the displayed c=1 inequality. At every even step,
zero and one occur and no child has value two. Hence the mex is two.
At every odd step c>=3, zero occurs and each child avoids one; the
mex is one. Every recurrence call is at c-1. In particular c=2
uses V_1!=2, not the false substitution V_1=1.

The odd no-one replies in the table are literal single moves to old
theorems at the same positive odd c. They make no assumption about
the other positive values of A_c,C_c,E_c.

## 4. The complete B table

For odd d>=3, B_d=(2,1,0,0,1,d) has four positive decrements,
five merges and drop: ten raw operations and eight distinct children.

| Operation(s) | Exact child | Value |
|---|---|---:|
| D1 | (1,1,0,0,1,d) | 0, DFA |
| D2 | (2,0,0,0,1,d) | 0, DFA |
| D5 | V_d=(2,1,0,0,0,d) | 1 by (3) |
| D6 | (2,1,0,0,1,d-1) | 0, DFA |
| M12 | (3,0,0,1,d) | 0, DFA |
| M23,M34,M45 | (2,1,0,1,d) | 0, DFA |
| M56 | (2,1,0,0,d+1) | 0, DFA |
| drop | (2,1,0,0,1) | 3, conjugate to (1,3,1,0) |

The entire option-value set is {0,1,3}. Its mex is two, proving the
first part of (1), including d=3.

## 5. Full-domain zero certificates and distinctness

For each variable zero claim write the canonical word as u E^c v,
or u E^(d+b) v. With the least allowed parameter, q=delta(0,u)
and r=delta(q,E^seed), the table records an exact EE fixed point
delta(r,EE)=r and final state s=delta(r,v). These finite identities
cover every even c=2+2n or odd d=3+2n, n>=0.

| Row | u | q | seed | r with EE fixed | v | s |
|---|---|---:|---:|---:|---|---:|
| V_even D2 | `EENNNNN` | 5 | 2 | 5 | `N` | 2 |
| V_even M12 | `EEENNNN` | 5 | 2 | 5 | `N` | 2 |
| V_even M23 | `EENENNN` | 5 | 2 | 5 | `N` | 2 |
| B_odd D1 | `ENENNNEN` | 3 | 3 | 11 | `N` | 14 |
| B_odd D2 | `EENNNNEN` | 8 | 3 | 5 | `N` | 2 |
| B_odd D6 | `EENENNNEN` | 5 | 2 | 5 | `N` | 2 |
| B_odd M12 | `EEENNNEN` | 8 | 3 | 5 | `N` | 2 |
| B_odd M23 | `EENENNEN` | 8 | 3 | 5 | `N` | 2 |
| B_odd M56 | `EENENNN` | 5 | 4 | 5 | `N` | 2 |

All fixed zero claims have the explicit words `EENNNN` or
`EENENNNN`, both of which are even-length canonical words with
protected EE/NN ends. The fixed positive conjugations are

\[
 (1,1,0,0,0)'=(4,1),\quad
 (2,1,0,0,0,0)'=(5,1,0),\quad
 (2,1,0,0,1)'=(1,3,1,0).
\]

The tables list every positive decrement, every adjacent merge, and
drop. Affine equality of tuples means equality in every coordinate.
The only duplicate operations are exactly the zero-block merges
grouped above. Different-length tuples cannot coincide; among the
same-length rows, the changed first/second/penultimate coordinate
or the variable coordinate distinguishes them. This applies at c=2
and d=3 as well. The author checker solves the corresponding affine
equations, rather than testing a finite set of parameters.

## 6. Consequence for the current O route

K_d has the actual option

\[
 (1,1,1,0,0,1,d)\xrightarrow{M12}(2,1,0,0,1,d)=B_d.
\]

Hence G(K_d)!=2 for every odd d>=3. In the current O table,

\[
 V89_d=(1,1,1,0,0,1,d,2)\xrightarrow{drop}K_d,
\]
\[
 V78_d=(1,1,1,0,0,1,d+1,1)\xrightarrow{M78}K_{d+2}.
\]

Both targets therefore fail the proposed value-two requirement.
These edges do not prove V89_d!=2 or V78_d!=2. Both remain genuine
residual conditions. The accepted K_1!=2 result in the old O note
is consistent and is not needed in this new proof.

No value of O, H, original X_d(6,2), general Q, or a staircase is
assigned. The proof uses no SG evaluation, game-tree recursion,
parameter sweep, or CI theorem certification.
