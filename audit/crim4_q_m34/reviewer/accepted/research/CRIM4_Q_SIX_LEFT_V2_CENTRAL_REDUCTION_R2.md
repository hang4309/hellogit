# Q: a finite reduction of the central child of X5(6,2)

**Current update:** Section 5 below is the accepted historical D8
ledger. The [new D8 proof](CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md)
closes its mex at SG 1 for odd d>=5; the [separate endpoint](CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md)
closes d=3. The original mathematical body is retained below.
Its protected-suffix theorem in Section 2.1 still has even c>=4;
the new fixed c=2 support is not a general extension of that theorem.

**Status:** independently reviewed for the stated auxiliary lemmas,
conditional reductions and certificate obstructions. The target
X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).
Review requirements in the preserved author body have been met for
this stated scope; frozen originals and revisions remain archived.
**Fixed input checkpoint:** 5275716774783ba7434176e07e4f6d64d6062fac.

This note proves the following conditional reduction for every even c>=4:

\[
 G(X_c(6,2))=1\quad\Longleftrightarrow\quad
 G(X_c(5,2))\ne1.                                      \tag{1}
\]

A sufficient condition for either side is

\[
 G(1,1,1,1,1,c+1,1)=1,                                 \tag{2}
\]

because X_c(5,2) merges c with its first following 1 to the tuple in
(2). No value for (2), or for X_c(5,2), is assumed in the proof of
(1). In particular c=4 is the central child of the selected parent
X5(6,2). Unless (2), or another exclusion of 1 for X4(5,2), is
established independently, this note does not close that parent child.

The other direct result recorded below is the unconditional exclusion
of 2 for the parent's right-interface merge, for every odd d>=3.
The separate odd-zero-final-one child is left explicitly open.

## 1. Fixed inputs and exact notation

Concatenation below means meld of canonical boundary words, equivalently
concatenation of increment tuples. A trailing zero is retained. The
legal operations are a positive-coordinate decrement and leading-zero
trim, an adjacent merge, and final-coordinate deletion. We use the
fixed 17-state DFA solely for P status; a rejecting state is never an
exact positive value.

The accepted inputs are:

- **Old:** `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 1 (EE/NN
  even-length P words), Corollary 1.1 (odd EEE/NNN words have value 1),
  Lemmas 3.1--3.2 (OAE words, P preservation for EE-initial suffixes,
  and legal paired prefix contractions), and Theorem 3 (the specific
  OAE lift of (d,1^n,0), odd d>=3 and odd n>=1).
- **Even:** `CRIM4_Q_SIX_LEFT_EVEN_ROW.md`, Sections 2--4 and (1).
  The six-left even row and every prefix row listed below have value
  1 for even c>=4, inside their accepted domains.
- **Four:** `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, III.4, for the
  additional row (3,1,c)=1 at even c>=2.
- **Odd:** `CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md`, (1):
  G(X_d(6,0))=2 for every odd d>=3.

All old proofs are reused. The new positive statements are confined to
specified terminal-zero helpers and the eight explicit rows in Section 3.
They do not assert preservation of arbitrary positive SG values by OAE.

Write these fixed prefixes as follows:

| Name | Prefix P | Fixed value G(P,c), even c>=4 |
|---|---|---:|
| V | (2,0,1,1) | 1, Even (2) |
| U | (2,1,1,0) | 1, Even (2) |
| R | (3,1,1,1) | 1, Even (2) |
| W | (5,1) | 1, Even (2) |
| R0 | (3,1) | 1, Four III.4 |
| S | (1,1,3,1) | 1, Even (3) |
| T | (2,0,1,1,1) | 1, Even (4) |
| J | (2,1,1,0,1) | 1, Even (4) |

All indices in a move table are local to its displayed parent.

## 2. New value-one terminal-zero helpers

### 2.1 The specified protected suffix lift

For every OAE prefix mu and every even c>=4,

\[
 G(\mu\diamond(c,0,0))=1.                              \tag{3}
\]

Here is the complete short argument for this specific suffix. The bare
suffix begins EEEE or more, ends NNN, and has odd length, so every
child is P and still starts EE. The same holds after adding any even
number to c. By Old Lemma 3.1 every suffix child after mu is P.
For a prefix move, reply with its partner from Old Lemma 3.2: the result
has a shorter OAE prefix and c unchanged or increased by an even spill.
The total word is shorter by at least two letters; trimming can remove
additional leading Ns. Strong induction on the total word length therefore
gives a value-one reply. The partner remains legal by the exact
survival/trim statement of that fixed lemma. Thus the complete move
classification supplies a zero and excludes one, proving (3). This is
a restricted extension of the existing paired-prefix argument, not a
claim for an arbitrary SG-1 suffix.

We will use (3) only with mu=S6 and with the explicit prefix S when
helpful. The parameter c=4 is allowed, including the decrement of its
initial run to length 3 in the bare suffix.

### 2.2 Five all-P terminal families

For P in {V,U,R,W,R0}, and even c>=4, define

\[
 A_P(c)=(P,c-1,1,0),\qquad B_P(c)=(P,c,0,0).
\]

Every option of every displayed A_P and B_P is P; consequently

\[
 G(A_P(c))=G(B_P(c))=1.                                \tag{4}
\]

This assertion has a complete new one-step check, not an SG evaluation.
The attached symbolic ledger lists every positive decrement, adjacent
merge and final deletion, coalescing equal tuples. Every resulting DFA
state is 2. For an independent analytic check, all five families have
odd word length and EE/NN ends. Every letter deletion except a possible
initial-E or final-N deletion retains protected EE/NN and even length.
For R,W,R0 the initial E-run has length at least three, so there is no
initial exception. For V and U the initial-E child is P as well. The
only final-N exception in A_P is (P,c-1,1), and it is P; B_P has three
terminal Ns so has no final exception. These exceptional DFA chains
are the same exact c-1 odd >=3 chains recorded in the ledger.

For the prefix S=(1,1,3,1), we also have

\[
 G(A_S(c))=G(B_S(c))=1.                                \tag{5}
\]

The only non-P children in either complete list are D1 and M23.
D1 decrements its first 1 and trims to A_R0 or B_R0. M23 merges
its initial 1+4 to A_W or B_W. These are actual SG-1 replies from
(4). Every other child is P, and a P option exists. This proves (5).

### 2.3 Two further all-P terminal families

For P in {T,J}, even c>=4, all children of each of

\[
 B_P(c)=(P,c,0,0),\qquad C_P(c)=(P,c+1,0)
\]

are P, giving value 1. The symbolic ledger contains their complete
one-step lists, every final state again 2. They can also be checked by
the EE/NN protected-ends deletion classification: the first-E exception
is P, and the sole final-N exception in C_P is (P,c+1), also P. No
c=0 or odd-parameter base is used. Notice that we do not assert an
all-P property for (T,c-1,1,0) or (J,c-1,1,0); those unneeded families
have additional non-P children.

## 3. Eight explicit extended even rows

For each prefix P in the preceding table set

\[
 E_P(c)=(P,c,1,1),\qquad c\ge4\text{ even}.
\]

We prove

\[
 \boxed{G(E_P(c))=1\quad(P=V,U,R,W,R0,S,T,J).}          \tag{6}
\]

For P in {V,U,R,W,R0}, the complete list of non-P children contains
exactly these three types. All remaining positive decrements, merges,
and final deletion types are P in the complete one-step ledger.

| Child type | Single SG-1 reply |
|---|---|
| (P,c-1,1,1), decrement c | Decrement final 1 to A_P(c), value 1 by (4) |
| (P,c,0,1), decrement first following 1 | Decrement final 1 to B_P(c), value 1 by (4) |
| (P,c,1), final deletion | Delete final 1 to fixed (P,c)=1 |

Zero is present, for example by decrementing the last 1; the three
other classes each have a value-one reply. This proves (6) for these
five prefixes without a recurrence in c.

For P=S there are exactly two further non-P children:

| Move and child | Single SG-1 reply |
|---|---|
| D1: (1,3,1,c,1,1) | Decrement first 1 and trim to E_R0(c) |
| M23: (1,4,1,c,1,1) | Merge initial 1+4 to E_W(c) |

The three common suffix classes use (5) and the fixed S row. Thus
G(E_S(c))=1 with these already-proved replies.

For P=T and P=J, the complete list of non-P children instead consists
of the following four types:

| Move and child | Single SG-1 reply |
|---|---|
| D7: (P,c,0,1) | Decrement final 1 to B_P(c)=1 from Section 2.3 |
| M56: (V,c+1,1,1) for T; (U,c+1,1,1) for J | Decrement c+1 to E_V(c) or E_U(c), value 1 above |
| M67: (P,c+1,1) | Decrement final 1 to C_P(c)=1 from Section 2.3 |
| Final deletion: (P,c,1) | Delete final 1 to fixed (P,c)=1 |

All other children, including the central-decrement child, are P.
The raw counts are 15 operations/14 distinct children for each of
T,J; the only collision is its pair of merges adjacent to the
prefix zero. A P child exists. This proves their complete mex 1
and finishes (6). No statement about an odd E_P value is assumed.

## 4. Complete eighteen-child central reduction

Let H_c=X_c(6,2)=(1,1,1,1,1,1,c,1,1), even c>=4. Its nine
decrements, eight merges and final deletion yield eighteen distinct
children. The following is the complete table:

| Operation | Child | Exclusion of 1 |
|---|---|---|
| D1 | (1,1,1,1,1,c,1,1)=X_c(5,2) | The sole open condition in (1) |
| D2 | (1,0,1,1,1,1,c,1,1) | P, DFA state 2 |
| D3 | (1,1,0,1,1,1,c,1,1) | Merge first two 1s to E_T(c)=1 |
| D4 | (1,1,1,0,1,1,c,1,1) | P, state 2 |
| D5 | (1,1,1,1,0,1,c,1,1) | Merge first two 1s to E_J(c)=1 |
| D6 | (1,1,1,1,1,0,c,1,1) | P, state 2 |
| D7 | (1^6,c-1,1,1) | Decrement final 1 to (1^6,c-1,1,0)=1 by Old Theorem 3 |
| D8 | (1^6,c,0,1) | Decrement final 1 to (1^6,c,0,0)=1 by (3) |
| D9 | (1^6,c,1,0) | P, state 2 |
| M12 | (2,1,1,1,1,c,1,1) | P, state 2 |
| M23 | (1,2,1,1,1,c,1,1) | Merge initial 1+2 to E_R(c)=1 |
| M34 | (1,1,2,1,1,c,1,1) | P, state 2 |
| M45 | (1,1,1,2,1,c,1,1) | Merge local third 1 with 2 to E_S(c)=1 |
| M56 | (1,1,1,1,2,c,1,1) | P, state 2 |
| M67 | (1^5,c+1,1,1) | P, state 14 |
| M78 | (1^6,c+1,1) | P, state 2 |
| M89 | (1^6,c,2) | P, state 2 |
| Final deletion | (1^6,c,1) | Delete final 1 to fixed X_c(6,0)=1 |

In D7, c-1 is odd and at least 3, and S6 is OAE, so Old's exact
terminal-zero suffix theorem applies. Every other positive input is
proved earlier in this note or accepted at the fixed checkpoint.
The eighteen-child set contains 0 independently of the first row.
Every row except D1 avoids 1. Its mex is therefore 1 if and only if
D1 avoids 1, proving (1). If D1 has value 1, the mex is at least 2;
no stronger value is assigned.

The first six coordinates of every tuple and c>=4 keep all operation
images distinct: internal zeros occur in different locations, merges
have their unique 2 in different locations, the parameter-decrement
contains c-1>=3, and each parameter-plus-one image has its own length
or terminal suffix. The attached affine collision calculation verifies
that no pair becomes equal anywhere in the even c>=4 domain.

## 5. The direct right-interface exclusion and open zero-gap child

For every odd d>=3 the parent's M78 child has the actual move

\[
 X_{d+1}(6,1)=(1^6,d+1,1)\longrightarrow
 (1^6,d+2)=X_{d+2}(6,0),
\]

merging its last two coordinates. The target has value 2 by the fixed
Odd theorem at odd d+2>=5. Hence G(X_{d+1}(6,1))!=2. At d=5 this
is the literal reply X6(6,1)->X7(6,0)=2.

The parent's D8 child K_d=(1^6,d,0,1) remains open. It has seventeen
raw operations and sixteen distinct children; its only repetition is
the two merges adjacent to its displayed suffix zero. The complete
new one-step table is as follows; accepting states give zero, while
every other row remains an explicit no-two obligation for this candidate.

| Operation | Complete child | DFA state | Status |
|---|---|---:|---|
| D1 | (1^5,d,0,1) | 12 | N; no positive value assigned |
| D2 | (1,0,1,1,1,1,d,0,1) | 8 | N; open |
| D3 | (1,1,0,1,1,1,d,0,1) | 14 | P |
| D4 | (1,1,1,0,1,1,d,0,1) | 8 | N; open |
| D5 | (1,1,1,1,0,1,d,0,1) | 14 | P |
| D6 | (1,1,1,1,1,0,d,0,1) | 8 | N; open |
| D7 | (1^6,d-1,0,1) | 8 | N; open even F target |
| D9 | (1^6,d,0,0) | 2 | P |
| M12 | (2,1,1,1,1,d,0,1) | 8 | N; open |
| M23 | (1,2,1,1,1,d,0,1) | 14 | P |
| M34 | (1,1,2,1,1,d,0,1) | 8 | N; open |
| M45 | (1,1,1,2,1,d,0,1) | 14 | P |
| M56 | (1,1,1,1,2,d,0,1) | 8 | N; open |
| M67 | (1^5,d+1,0,1) | 14 | P |
| M78 or M89 | (1^6,d,1) | 2 | P |
| Final deletion | (1^6,d,0) | 5 | N; open |

This table alone supplies only P/N information about K_d. A possible
direct exclusion of 2 for K_d would be the central reply
K_d->(1^6,d-1,0,1), if that even-spike target is independently proved
2. None of the existing four-left F theorems covers a six-left prefix,
and Section 2 proves only a terminal-zero one-witness, not the full F
value. We do not make that substitution without a proof.

## 6. Verification scope and dependency order

The new checker constructs only the displayed, explicitly named
one-step tables, literal replies, finite E-transition orbits, and
pairwise affine collision equations. It computes no SG value and
contains no recursion, game-tree expansion, parameter sample or sweep.
The DFA's exact eventual E cycles prove all parameter statements;
they are not finite tests at selected c or d values.

The dependency order is restricted protected suffix lift and all-P
terminal families, then V/U/R/W/R0 extensions, then S and T/J extensions,
then the conditional H_c reduction. The unresolved interface (2) and
the unresolved K_d target are not used in any proved new helper.
