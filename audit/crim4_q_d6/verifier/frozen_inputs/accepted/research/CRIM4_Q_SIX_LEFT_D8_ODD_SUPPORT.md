# Q: the D8 terminal-zero child has value one for odd d >= 5

**Status:** independently reviewed for the stated scope. See the
[D8 review record](../audit/CRIM4_Q_D8_REVIEW.md) for the separate
Reviewer and fresh-context Verifier evidence. The combined all-odd
D8 result is stated in [Q Section 25](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#25-terminal-zero-replies-close-original-d8-30-november-2026).

**Fixed accepted source:**
`b0d32b10887aee19d98c3dde1443591f208e63d5`, PR #5 research branch.
Only Q is treated. The parent equality and the full Q statement remain
outside this proof.

Let

\[
 K_d=(1,1,1,1,1,1,d,0,1).
\]

This is the original D8 child of X_d(6,2). We prove

\[
 \boxed{G(K_d)=1\qquad(d\ge5\text{ odd}).} \tag{1}
\]

The existing 17-operation / 16-child table has seven P children.
Every one of its nine non-P children now has an actual one-move
SG-1 reply. Five principal new double-zero supports and eleven short
supports are proved below for all odd d >= 3. The restriction d >= 5
in (1) occurs only at the old protected-even reply with c=d-1>=4.
No assertion at c=2, and no conclusion about K_3, is inferred here.

## 1. Exact inputs, notation, and proof rule

All source files in this section are read at the fixed commit above.

| Name | Accepted statement and exact domain used |
|---|---|
| Game | [Composition game](CRIM4_COMPOSITION_GAME.md), Sections 1-2: decrement a positive coordinate and trim leading zeros; merge adjacent coordinates; delete the final coordinate. Internal and trailing zeros remain. |
| DFA | The accepted 17-state P/N DFA, literal transitions in `crim4_family_automaton_check.py`; accepting states {0,1,2,4,10,14,16}. Only its transition data are read. |
| Old | [Positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), Lemma 1 and Corollary 1.1: a canonical word with EE/NN ends is P exactly at even length; a word with EEE/NNN ends at odd length has SG 1. |
| FirstMerge | [First left merge](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md), Section 3.1 equation (5): J3_d=(2,1,1,1,d,0,0) and J4_d=(2,1,1,1,1,d,0,0) have SG 1 for odd d>=3. |
| FiveLeftZero | [Five-left odd terminal zero](CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md), equation (1): Z_d=(1^5,d,0) has SG 1 for odd d>=3. |
| CentralR2 | [Central reduction R2](CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md), Section 2.1 equation (3): G(mu meld(c,0,0))=1 for OAE mu and even c>=4. Here mu=S6 and c=d-1, so the use is restricted to odd d>=5. Its Section 5 is the accepted K table. |

The canonical word of `(a1,...,ar)` is
`E^a1 N ... E^ar N`. Local D_i, M_ij and drop labels always refer
to the tuple on which that move is performed, not to the original
X_d parent. A tuple displayed as a reply is obtained by exactly the
one displayed legal move. In particular two successive leading D1
moves occurring in a proof are recorded as two different turns;
leading-zero trimming is included in each turn.

The proof uses only the following mex rule. A P child has SG 0.
A child with an option of SG 1 cannot itself have SG 1. Thus a
complete move table with at least one P row and a legal SG-1 reply
for every non-P row proves that the parent has SG 1. A non-P state
alone is never treated as a positive-value certificate.

## 2. Why every DFA classification is uniform in d

Each row below has a single variable E block. It is written as
`u E^(d+b) v`, with fixed u and v. In the appendix, a profile records

\[
 q=\delta(0,u),\quad r=\delta(q,E^{m+b}),\quad
 \delta(r,EE)=r,\quad s=\delta(r,v),
\]

where m=3 for the support families and m=5 for K. Since every
admissible d is m+2k with k>=0, the fixed-point identity gives the
displayed terminal state s for the entire claimed infinite domain.
These are exact transition identities, not parameter samples or a
bounded extrapolation. Every exponent m+b is nonnegative.

Each complete table lists every positive-coordinate decrement,
every adjacent merge, and the final deletion. Several operations can
give one identical child; they appear together in a single row.
The only further possible coincidence would require equality of two
distinct affine tuples. The accompanying narrow checker solves those
coordinate equations exactly over odd d>=m and confirms none. This
also checks the support endpoint d=3 without assuming that a generic
shape count persists there.

## 3. Short supports and protected replies

All families in Sections 3-5 have domain odd d>=3. Their dependencies
are used in this order:

\[
 J1,J0,J2,R0,R1,R2,R3,H1,H2,H3,H4,A,B,C,U,V.
\]

Every named dependency points to an earlier entry or to an accepted
source in Section 1. There is no induction in d and no use of K_d in
any support proof.

Several replies below invoke Old Corollary 1.1 directly. For clarity,
the full list of those target shapes is

\[
\begin{gathered}
(d+1,0,0),\quad (3,0,d,0,0),\quad (4,d,0,0),\\
(3,0,1,1,d,0,0),\quad (3,1,1,0,d,0,0),\\
(4,1,1,d,0,0),\quad (3,1,2,d,0,0).
\end{gathered}
\]

Their word lengths are respectively d+4, d+8, d+8, and d+12
for each of the last four shapes. Each length is odd, each initial
E run has length at least 3, and each word ends in NNN. Hence every
option is P and each displayed target has SG 1. This uses the exact
protected-end corollary, not a preservation claim about arbitrary
positive values under an OAE prefix.

### J1: `(2,1,d,0,0)`

Domain: odd d >= 3. 8 raw operations, 6 distinct children: 6 P and 0 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D2 | `(2,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(2,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,d,0,0)` | 2 / p4 | P, hence SG 0 |
| M23 | `(2,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M34, M45, drop | `(2,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(J1_d)=1.

### J0: `(2,d,0,0)`

Domain: odd d >= 3. 6 raw operations, 4 distinct children: 3 P and 1 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,d,0,0)` | 9 / p7 | M12 to `(d+1,0,0)` = 1 (Old Corollary 1.1) |
| D2 | `(2,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(d+2,0,0)` | 2 / p8 | P, hence SG 0 |
| M23, M34, drop | `(2,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(J0_d)=1.

### J2: `(2,1,1,d,0,0)`

Domain: odd d >= 3. 10 raw operations, 8 distinct children: 7 P and 1 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,d,0,0)` = 1 (J1) |
| D2 | `(2,0,1,d,0,0)` | 2 / p4 | P, hence SG 0 |
| D3 | `(2,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D4 | `(2,1,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(2,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M34 | `(2,1,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M45, M56, drop | `(2,1,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(J2_d)=1.

### R0: `(1,0,d,0,0)`

Domain: odd d >= 3. 7 raw operations, 4 distinct children: 3 P and 1 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(d,0,0)` | 2 / p9 | P, hence SG 0 |
| D3 | `(1,0,d-1,0,0)` | 2 / p10 | P, hence SG 0 |
| M12, M23 | `(1,d,0,0)` | 9 / p7 | M12 to `(d+1,0,0)` = 1 (Old Corollary 1.1) |
| M34, M45, drop | `(1,0,d,0)` | 2 / p11 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(R0_d)=1.

### R1: `(1,0,1,1,d,0,0)`

Domain: odd d >= 3. 11 raw operations, 8 distinct children: 7 P and 1 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D3 | `(1,0,0,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D4 | `(1,0,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(1,0,1,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,d,0,0)` = 1 (J1) |
| M34 | `(1,0,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45 | `(1,0,1,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M56, M67, drop | `(1,0,1,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(R1_d)=1.

### R2: `(1,1,1,0,d,0,0)`

Domain: odd d >= 3. 11 raw operations, 8 distinct children: 5 P and 3 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,d,0,0)` | 12 / p12 | D1 to `(1,0,d,0,0)` = 1 (R0) |
| D2 | `(1,0,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,0,0,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D5 | `(1,1,1,0,d-1,0,0)` | 2 / p10 | P, hence SG 0 |
| M12 | `(2,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,2,0,d,0,0)` | 9 / p13 | M12 to `(3,0,d,0,0)` = 1 (Old Corollary 1.1) |
| M34, M45 | `(1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,d,0,0)` = 1 (J1) |
| M56, M67, drop | `(1,1,1,0,d,0)` | 2 / p11 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(R2_d)=1.

### R3: `(1,1,2,d,0,0)`

Domain: odd d >= 3. 10 raw operations, 8 distinct children: 5 P and 3 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,2,d,0,0)` | 12 / p14 | D1 to `(2,d,0,0)` = 1 (J0) |
| D2 | `(1,0,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,d,0,0)` = 1 (J1) |
| D4 | `(1,1,2,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,3,d,0,0)` | 9 / p15 | M12 to `(4,d,0,0)` = 1 (Old Corollary 1.1) |
| M34 | `(1,1,d+2,0,0)` | 2 / p16 | P, hence SG 0 |
| M45, M56, drop | `(1,1,2,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(R3_d)=1.

## 4. Four further all-P supports

Each of H1,H2,H3,H4 has eight distinct children and every child has
terminal DFA state 2. The tables include the potentially exceptional
first-E decrement and all deletions in the double-zero suffix.
Consequently no extra prefix-lifting assertion is needed.

### H1: `(2,0,1,1,0,d,0,0)`

Domain: odd d >= 3. 12 raw operations, 8 distinct children: 8 P and 0 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(2,0,0,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D4 | `(2,0,1,0,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D6 | `(2,0,1,1,0,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(2,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M34 | `(2,0,2,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45, M56 | `(2,0,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M67, M78, drop | `(2,0,1,1,0,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(H1_d)=1.

### H2: `(2,1,2,0,d,0,0)`

Domain: odd d >= 3. 11 raw operations, 8 distinct children: 8 P and 0 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,2,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D2 | `(2,0,2,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(2,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(2,1,2,0,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,2,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(2,3,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M34, M45 | `(2,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M56, M67, drop | `(2,1,2,0,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(H2_d)=1.

### H3: `(2,0,1,2,d,0,0)`

Domain: odd d >= 3. 11 raw operations, 8 distinct children: 8 P and 0 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(2,0,0,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D4 | `(2,0,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(2,0,1,2,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(2,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M34 | `(2,0,3,d,0,0)` | 2 / p4 | P, hence SG 0 |
| M45 | `(2,0,1,d+2,0,0)` | 2 / p17 | P, hence SG 0 |
| M56, M67, drop | `(2,0,1,2,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(H3_d)=1.

### H4: `(2,1,3,d,0,0)`

Domain: odd d >= 3. 10 raw operations, 8 distinct children: 8 P and 0 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,3,d,0,0)` | 2 / p4 | P, hence SG 0 |
| D2 | `(2,0,3,d,0,0)` | 2 / p4 | P, hence SG 0 |
| D3 | `(2,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D4 | `(2,1,3,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,3,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(2,4,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M34 | `(2,1,d+3,0,0)` | 2 / p18 | P, hence SG 0 |
| M45, M56, drop | `(2,1,3,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(H4_d)=1.

## 5. The five principal double-zero supports

The five targets A,B,C,U,V below are the final-1-decrement replies
needed for the K rows D2,D4,D6,M34,M56 respectively. The accepted
J4_d target supplies the corresponding reply for the K row M12.

### A: `(1,0,1,1,1,1,d,0,0)`

Domain: odd d >= 3. 15 raw operations, 12 distinct children: 11 P and 1 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D3 | `(1,0,0,1,1,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D4 | `(1,0,1,0,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(1,0,1,1,0,1,d,0,0)` | 2 / p4 | P, hence SG 0 |
| D6 | `(1,0,1,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D7 | `(1,0,1,1,1,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(1,1,1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,1,1,d,0,0)` = 1 (J3) |
| M34 | `(1,0,2,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45 | `(1,0,1,2,1,d,0,0)` | 2 / p4 | P, hence SG 0 |
| M56 | `(1,0,1,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M67 | `(1,0,1,1,1,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M78, M89, drop | `(1,0,1,1,1,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(A_d)=1.

### B: `(1,1,1,0,1,1,d,0,0)`

Domain: odd d >= 3. 15 raw operations, 12 distinct children: 9 P and 3 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,1,1,d,0,0)` | 12 / p14 | D1 to `(1,0,1,1,d,0,0)` = 1 (R1) |
| D2 | `(1,0,1,0,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,0,0,1,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D5 | `(1,1,1,0,0,1,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D6 | `(1,1,1,0,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D7 | `(1,1,1,0,1,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,1,0,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,2,0,1,1,d,0,0)` | 9 / p13 | M12 to `(3,0,1,1,d,0,0)` = 1 (Old Corollary 1.1) |
| M34, M45 | `(1,1,1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,1,1,d,0,0)` = 1 (J3) |
| M56 | `(1,1,1,0,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M67 | `(1,1,1,0,1,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M78, M89, drop | `(1,1,1,0,1,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(B_d)=1.

### C: `(1,1,1,1,1,0,d,0,0)`

Domain: odd d >= 3. 15 raw operations, 12 distinct children: 7 P and 5 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,1,0,d,0,0)` | 12 / p12 | D1 to `(1,1,1,0,d,0,0)` = 1 (R2) |
| D2 | `(1,0,1,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,0,1,1,0,d,0,0)` | 9 / p13 | M12 to `(2,0,1,1,0,d,0,0)` = 1 (H1) |
| D4 | `(1,1,1,0,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(1,1,1,1,0,0,d,0,0)` | 2 / p1 | P, hence SG 0 |
| D7 | `(1,1,1,1,1,0,d-1,0,0)` | 2 / p10 | P, hence SG 0 |
| M12 | `(2,1,1,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,2,1,1,0,d,0,0)` | 9 / p13 | M12 to `(3,1,1,0,d,0,0)` = 1 (Old Corollary 1.1) |
| M34 | `(1,1,2,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45 | `(1,1,1,2,0,d,0,0)` | 9 / p13 | M12 to `(2,1,2,0,d,0,0)` = 1 (H2) |
| M56, M67 | `(1,1,1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,1,1,d,0,0)` = 1 (J3) |
| M78, M89, drop | `(1,1,1,1,1,0,d,0)` | 2 / p11 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(C_d)=1.

### U: `(1,1,2,1,1,d,0,0)`

Domain: odd d >= 3. 14 raw operations, 12 distinct children: 9 P and 3 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,2,1,1,d,0,0)` | 12 / p14 | D1 to `(2,1,1,d,0,0)` = 1 (J2) |
| D2 | `(1,0,2,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,1,1,d,0,0)` = 1 (J3) |
| D4 | `(1,1,2,0,1,d,0,0)` | 2 / p4 | P, hence SG 0 |
| D5 | `(1,1,2,1,0,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D6 | `(1,1,2,1,1,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,2,1,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,3,1,1,d,0,0)` | 9 / p15 | M12 to `(4,1,1,d,0,0)` = 1 (Old Corollary 1.1) |
| M34 | `(1,1,3,1,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45 | `(1,1,2,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M56 | `(1,1,2,1,d+1,0,0)` | 2 / p5 | P, hence SG 0 |
| M67, M78, drop | `(1,1,2,1,1,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(U_d)=1.

### V: `(1,1,1,1,2,d,0,0)`

Domain: odd d >= 3. 14 raw operations, 12 distinct children: 7 P and 5 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,2,d,0,0)` | 12 / p14 | D1 to `(1,1,2,d,0,0)` = 1 (R3) |
| D2 | `(1,0,1,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D3 | `(1,1,0,1,2,d,0,0)` | 9 / p13 | M12 to `(2,0,1,2,d,0,0)` = 1 (H3) |
| D4 | `(1,1,1,0,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(1,1,1,1,1,d,0,0)` | 9 / p7 | M12 to `(2,1,1,1,d,0,0)` = 1 (J3) |
| D6 | `(1,1,1,1,2,d-1,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,1,1,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M23 | `(1,2,1,2,d,0,0)` | 9 / p13 | M12 to `(3,1,2,d,0,0)` = 1 (Old Corollary 1.1) |
| M34 | `(1,1,2,2,d,0,0)` | 2 / p2 | P, hence SG 0 |
| M45 | `(1,1,1,3,d,0,0)` | 9 / p15 | M12 to `(2,1,3,d,0,0)` = 1 (H4) |
| M56 | `(1,1,1,1,d+2,0,0)` | 2 / p16 | P, hence SG 0 |
| M67, M78, drop | `(1,1,1,1,2,d,0)` | 2 / p6 | P, hence SG 0 |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(V_d)=1.

## 6. Complete D8 table and conclusion

For this table d is odd and d>=5. Write

\[
 E_d=(1^6,d-1,0,0).
\]

The accepted CentralR2 theorem applies because S6 has OAE word
`(ENEN)^3`, while c=d-1 is even and at least 4. Thus G(E_d)=1.
This is the sole use in this manuscript whose domain excludes d=3.

The seven P rows and nine non-P rows of the accepted K table are
reproduced in full, with their actual replies attached. The two
merges M78 and M89 are the sole duplicate: both remove the internal
zero and give `(1^6,d,1)`. There is no D8 operation in this local
table because K's eighth coordinate is zero.

### K: `(1,1,1,1,1,1,d,0,1)`

Domain: odd d >= 5. 17 raw operations, 16 distinct children: 7 P and 9 non-P.

| Operation(s) | Exact child | DFA state / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,1,1,d,0,1)` | 12 / p19 | drop to `(1,1,1,1,1,d,0)` = 1 (Z) |
| D2 | `(1,0,1,1,1,1,d,0,1)` | 8 / p20 | D9 to `(1,0,1,1,1,1,d,0,0)` = 1 (A) |
| D3 | `(1,1,0,1,1,1,d,0,1)` | 14 / p21 | P, hence SG 0 |
| D4 | `(1,1,1,0,1,1,d,0,1)` | 8 / p20 | D9 to `(1,1,1,0,1,1,d,0,0)` = 1 (B) |
| D5 | `(1,1,1,1,0,1,d,0,1)` | 14 / p21 | P, hence SG 0 |
| D6 | `(1,1,1,1,1,0,d,0,1)` | 8 / p22 | D9 to `(1,1,1,1,1,0,d,0,0)` = 1 (C) |
| D7 | `(1,1,1,1,1,1,d-1,0,1)` | 8 / p23 | D9 to `(1,1,1,1,1,1,d-1,0,0)` = 1 (E) |
| D9 | `(1,1,1,1,1,1,d,0,0)` | 2 / p24 | P, hence SG 0 |
| M12 | `(2,1,1,1,1,d,0,1)` | 8 / p20 | D8 to `(2,1,1,1,1,d,0,0)` = 1 (J4) |
| M23 | `(1,2,1,1,1,d,0,1)` | 14 / p21 | P, hence SG 0 |
| M34 | `(1,1,2,1,1,d,0,1)` | 8 / p20 | D8 to `(1,1,2,1,1,d,0,0)` = 1 (U) |
| M45 | `(1,1,1,2,1,d,0,1)` | 14 / p21 | P, hence SG 0 |
| M56 | `(1,1,1,1,2,d,0,1)` | 8 / p20 | D8 to `(1,1,1,1,2,d,0,0)` = 1 (V) |
| M67 | `(1,1,1,1,1,d+1,0,1)` | 14 / p25 | P, hence SG 0 |
| M78, M89 | `(1,1,1,1,1,1,d,1)` | 2 / p26 | P, hence SG 0 |
| drop | `(1,1,1,1,1,1,d,0)` | 5 / p27 | D1 to `(1,1,1,1,1,d,0)` = 1 (Z) |

The displayed P rows supply a zero option. Each remaining child has the displayed legal reply of value one, so it cannot itself have value one. The complete mex is therefore G(K_d)=1.

This proves (1). In the original X_d(6,2) no-2 argument, the D8
row is therefore excluded from value 2 for every odd d>=5. Nothing
in this result supplies the remaining original rows, the parent
equality, or the full Q statement.

## 7. Independence and boundary accounting

The supports do not use I_d=1, an even-interface value that depends
on K, a guessed value of the parent, or an arbitrary positive-value
preservation rule. All new dependencies are explicitly listed in the
tables and form the finite order in Section 3. In particular the
reply J3 is the already accepted *shorter* double-zero family;
neither Z_d nor any newly proved support calls back to K_d.

At d=3 the sixteen support statements and eight noncentral K replies
remain in their stated domains. The central reply would require
G(1^6,2,0,0)=1, which is not covered by CentralR2's c>=4 theorem.
That is a separate endpoint obligation. This manuscript deliberately
does not conclude K_3=1 or invoke c=2 by analogy.

## Appendix A. Exact DFA profiles

For each profile the `EE` column asserts the equality
delta(r,EE)=r exactly. The full tail v is shown, so the displayed
last state can be reproduced from the literal 17-state transition
table. No positive nimber is obtained from this DFA.

| Profile | m | q | Seed E exponent m+b | r | delta(r,EE) | Tail v | Last state |
|---|---:|---:|---:|---:|---:|---|---:|
| p1 | 3 | 10 | 3 | 4 | 4 | `NNN` | 2 |
| p2 | 3 | 2 | 3 | 4 | 4 | `NNN` | 2 |
| p3 | 3 | 5 | 2 | 5 | 5 | `NNN` | 2 |
| p4 | 3 | 8 | 3 | 5 | 5 | `NNN` | 2 |
| p5 | 3 | 5 | 4 | 5 | 5 | `NNN` | 2 |
| p6 | 3 | 5 | 3 | 8 | 8 | `NN` | 2 |
| p7 | 3 | 3 | 3 | 11 | 11 | `NNN` | 9 |
| p8 | 3 | 0 | 5 | 4 | 4 | `NNN` | 2 |
| p9 | 3 | 0 | 3 | 4 | 4 | `NNN` | 2 |
| p10 | 3 | 7 | 2 | 5 | 5 | `NNN` | 2 |
| p11 | 3 | 7 | 3 | 8 | 8 | `NN` | 2 |
| p12 | 3 | 13 | 3 | 15 | 15 | `NNN` | 12 |
| p13 | 3 | 9 | 3 | 11 | 11 | `NNN` | 9 |
| p14 | 3 | 12 | 3 | 15 | 15 | `NNN` | 12 |
| p15 | 3 | 14 | 3 | 16 | 16 | `NNN` | 9 |
| p16 | 3 | 10 | 5 | 4 | 4 | `NNN` | 2 |
| p17 | 3 | 8 | 5 | 5 | 5 | `NNN` | 2 |
| p18 | 3 | 5 | 6 | 5 | 5 | `NNN` | 2 |
| p19 | 5 | 3 | 5 | 11 | 11 | `NNEN` | 12 |
| p20 | 5 | 5 | 5 | 8 | 8 | `NNEN` | 8 |
| p21 | 5 | 12 | 5 | 15 | 15 | `NNEN` | 14 |
| p22 | 5 | 7 | 5 | 8 | 8 | `NNEN` | 8 |
| p23 | 5 | 10 | 4 | 2 | 2 | `NNEN` | 8 |
| p24 | 5 | 10 | 5 | 4 | 4 | `NNN` | 2 |
| p25 | 5 | 3 | 6 | 9 | 9 | `NNEN` | 14 |
| p26 | 5 | 10 | 5 | 4 | 4 | `NEN` | 2 |
| p27 | 5 | 10 | 5 | 4 | 4 | `NN` | 5 |

## Appendix B. Reproducibility and exact source ledger

The author checker `check_crim4_q_d8_odd_terminal_zero.py` reads the
old automaton file through `ast.parse` and `ast.literal_eval` only;
it never imports or executes that file. It constructs only the
one-step tables of the seventeen named families, checks each
prescribed reply by direct application of its stated operation,
checks affine coincidences, verifies the profile identities, and
checks that every non-P reply has an earlier support or an exact
accepted source with a valid domain. It contains no SG evaluator,
SG recursion, game-tree expansion, parameter sweep, or old test run.

The actual author run completed with exit code 0 and reported:

```text
all stated symbolic obligations checked
{"distinct_children": 154, "families": 17, "literal_nonP_replies": 36, "raw_operations": 197}
K: seven P children and nine literal replies; d>=5 only.
Sixteen support families: odd d>=3. No c=2 extension is used.
```

Its JSON output preserves every tuple, duplicate operation group,
transition profile, and reply. These checks guard the finite symbolic
transcription. The infinite mathematical inference is the fixed-point
argument and the complete mex proof above. An author check is not an
independent review.

The accepted files at b0d32b are fixed by these SHA-256 digests:

| Accepted file | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |
| `research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md` | `38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
