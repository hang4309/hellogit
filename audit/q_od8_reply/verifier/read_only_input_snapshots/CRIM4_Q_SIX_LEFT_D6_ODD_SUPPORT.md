# Q: the original D6 child has value one for every odd d >= 3

**Status:** independently reviewed for the stated scope. See the
[D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) for separate
Reviewer and fresh-context Verifier judgments. Frozen author
statements below are retained as historical provenance; the
current result and remaining obligations are in
[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026).

**Fixed accepted input:**
`6eacee8f915d56d170e84354bb65e81f395f6e90`, research branch
`crim4-staircase-sg-20261129`, PR #5 Open and Draft.

For an arbitrary odd integer d>=3, let

\[
H_d=(1,1,1,1,1,0,d,1,1).
\]

This is the original D6 child of X_d(6,2)=(1^6,d,1,1). We prove

\[
\boxed{G(H_d)=1\qquad(d\ge3\text{ odd}).}                 \tag{1}
\]

Its complete ledger has 17 raw composition operations and 16 distinct
children. Seven children are P. Each of the other nine has one actual
legal reply of value one. The new short interface

\[
A_d=(1,1,1,1,0,d,1),\qquad G(A_d)=1
\]

supplies the two endpoint replies. Its proof is included in full and
does not assume the value of the literal common D5/D6 child defined in Section 6. The other
seven replies use four separately proved terminal-zero supports, one
exact old OAE suffix lift, the accepted D8 support C_d, and the even
five-left interface at c=d+1>=4. No old theorem is extended to c=2.

Only the original D6 exclusion of value two is concluded. This proof
does not assign the parent X_d(6,2) a value or close another original
parent row, general Q, or a staircase conjecture.

## 1. Exact accepted inputs and the separate support manuscript

All accepted files below are read at the fixed commit above. Names are
local abbreviations; the displayed tuples and domains determine each use.

| Name | Exact accepted statement and location | Domain used here |
|---|---|---|
| Game | [Composition game](CRIM4_COMPOSITION_GAME.md), Sections 1-2: positive decrement with leading-zero trimming, adjacent merge, final deletion | All displayed canonical increment tuples; internal and trailing zeros remain |
| DFA | Literal transitions in `crim4_family_automaton_check.py`; accepting states {0,1,2,4,10,14,16} | P/N only; the old program is never run |
| Old | [Positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), Theorem 3: G(mu meld(d,1^n,0))=1 for OAE mu, odd d>=3 and odd n>=1 | n=1, same odd d>=3, precisely the prefixes specified below and in the separate support note |
| OldT | [Four-left reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part II Section 4 equation (4.3): G(2,1,0,d)=1 | Same odd d>=3 |
| OldCRow | Four-left reduction, Part I Section 6 and Part II table (0.1): G(1,1,0,0,t)=1 for positive odd t | t=d>=3 |
| ThreeOddInterface | [Three-left interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), equation (1): G(1,1,1,t,1)=1 for positive odd t | t=d>=3 |
| Ustar | [Five-left odd terminal zero](CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md), Section 2 equation (3): G(2,1,1,0,d,0)=1 | Same odd d>=3 |
| EvenU | [Six-left even row](CRIM4_Q_SIX_LEFT_EVEN_ROW.md), Section 2 equation (2): G(2,1,1,0,c)=1 for every even c>=0 | c=d+1>=4 |
| FourOddRow | Four-left reduction, Part II statement: G(1,1,1,1,t)=1 for positive odd t | t=d>=3 |
| D8C | [D8 support](CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md), Section 5, family C: G(1^5,0,d,0,0)=1 | Every odd d>=3, including its explicit support endpoint d=3 |
| FiveEven | [Five-left even interface](CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md), equation (1): G(1^5,c,1)=1 | c=d+1 even and >=4 |

The four other reply targets are proved unconditionally in the separate
frozen manuscript [D6 terminal supports](CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md):

\[
\begin{aligned}
T1_d&=(1,0,1,1,1,0,d,1,0),\\
T2_d&=(1,1,1,0,1,0,d,1,0),\\
T3_d&=(2,1,1,1,0,d,1,0),\\
T4_d&=(1,1,2,1,0,d,1,0),
\end{aligned}
\qquad G(Ti_d)=1\quad(d\ge3\text{ odd}).                 \tag{2}
\]

That manuscript gives every move, every collision, and every actual
reply for these four families and four shorter supports. It uses only
accepted Game/DFA and Old Theorem 3 with the exact prefixes (2,0) and
S4. It has no dependency on A_d, H_d, or any new family in this note.
The author read its complete proof and matched its frozen SHA-256:

`45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de`.

The two manuscripts form the complete new proof package; acceptance of
(1) requires independent checking of both frozen texts.

### Move labels and the mex rule

D_i decrements positive coordinate i. If the first coordinate becomes
zero, all resulting leading zeros are trimmed in that same move.
M_ij, j=i+1, merges those adjacent coordinates. `drop` deletes the
final coordinate, including a retained final zero. Labels on a reply
refer to its displayed child, never to an earlier ancestor.

We use only this mex inference: a P child has value zero; a child with
a legal option of value one cannot itself have value one. A complete
child list containing a zero and containing no one therefore gives
parent value one. A rejecting DFA state alone never supplies a positive
value or an exclusion of value one.

## 2. Complete-domain DFA identities and collision accounting

Every parameterized child below has word u E^(d+b) v, with fixed
prefix u and fixed tail v. The profile cited in its table records

\[
q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).
\]

The full fixed prefix u is determined by the displayed child tuple;
the machine-readable author ledger also writes u explicitly for every
row. Every admissible parameter is d=3+2k with k>=0. The exact EE
fixed point therefore establishes the listed final state s on the
entire domain. The minimum E exponent may be 1 in a central-decrement
child of the new even support, and its fixed-point identity is checked
at that actual exponent. No parameter sampling or extrapolation occurs.

All adjacent merges and final deletions are listed, and there is one
decrement for every positive coordinate. Several labels in one row
give identical affine tuples. For two different rows, equality requires
matching lengths and every coordinate equation
(a_i-a'_i)d+(b_i-b'_i)=0. Solving these equations exactly and intersecting
with odd d>=3 gives no further equality. There are 330 pair comparisons
across the nine tables below. The grouped collisions are therefore
exhaustive, including the least parameter d=3.

The simple structure also explains the count in the final H table.
All decrement children except D1 have length nine and have either a
new zero at a distinct coordinate or the central d-1>=2. D1, all
merge children and drop have length eight. Their first four entries
distinguish the new 2's, while the remaining shapes differ by the
presence or location of the old zero and by terminal 1 versus 2.
Only the two merges incident to the old zero, M56 and M67, coincide.

## 3. Four elementary all-P supports

We first prove

\[
\begin{aligned}
B_d&=(2,0,1,d,0),\\
E^v_c&=(2,0,1,0,c,0),\\
E^j_c&=(2,1,0,0,c,0),\\
E^p_c&=(3,1,0,c,0).
\end{aligned}
\]

Their exact domains and values are

\[
G(B_d)=1\quad(d\ge3\text{ odd}),\qquad
G(E^v_c)=G(E^j_c)=G(E^p_c)=1\quad(c\ge2\text{ even}).       \tag{3}
\]

To keep all profiles in one parameter convention, the even families
are displayed as Ev_d=E^v_(d-1), Ej_d=E^j_(d-1), Ep_d=E^p_(d-1),
with the same arbitrary odd d>=3. This is a bijective reparameterization
of the full even c>=2 domain, not a restriction to selected values.

Every child in each of the following four tables is P. Thus each
parent has a nonempty option set of values {0}, proving (3).
These full tables include the first-E exception to a protected-ends
argument, all terminal-N deletions, and the c=2 boundary.

### 3.1 B: `(2,0,1,d,0)`

Domain: odd d>=3. 8 raw operations, 6 distinct children: 6 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,1,d,0)` | 2 / p1 | P, hence SG 0 |
| D3 | `(2,0,0,d,0)` | 2 / p1 | P, hence SG 0 |
| D4 | `(2,0,1,d-1,0)` | 2 / p2 | P, hence SG 0 |
| M12, M23 | `(2,1,d,0)` | 2 / p1 | P, hence SG 0 |
| M34 | `(2,0,d+1,0)` | 2 / p3 | P, hence SG 0 |
| M45, drop | `(2,0,1,d)` | 2 / p4 | P, hence SG 0 |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

### 3.2 Ev: `(2,0,1,0,d-1,0)`

Domain: odd d>=3. 9 raw operations, 6 distinct children: 6 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,1,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| D3 | `(2,0,0,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| D5 | `(2,0,1,0,d-2,0)` | 2 / p6 | P, hence SG 0 |
| M12, M23 | `(2,1,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| M34, M45 | `(2,0,1,d-1,0)` | 2 / p2 | P, hence SG 0 |
| M56, drop | `(2,0,1,0,d-1)` | 2 / p7 | P, hence SG 0 |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

### 3.3 Ej: `(2,1,0,0,d-1,0)`

Domain: odd d>=3. 9 raw operations, 6 distinct children: 6 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,0,d-1,0)` | 2 / p8 | P, hence SG 0 |
| D2 | `(2,0,0,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| D5 | `(2,1,0,0,d-2,0)` | 2 / p6 | P, hence SG 0 |
| M12 | `(3,0,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| M23, M34, M45 | `(2,1,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| M56, drop | `(2,1,0,0,d-1)` | 2 / p7 | P, hence SG 0 |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

### 3.4 Ep: `(3,1,0,d-1,0)`

Domain: odd d>=3. 8 raw operations, 6 distinct children: 6 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(2,1,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| D2 | `(3,0,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| D4 | `(3,1,0,d-2,0)` | 2 / p6 | P, hence SG 0 |
| M12 | `(4,0,d-1,0)` | 2 / p5 | P, hence SG 0 |
| M23, M34 | `(3,1,d-1,0)` | 2 / p5 | P, hence SG 0 |
| M45, drop | `(3,1,0,d-1)` | 2 / p7 | P, hence SG 0 |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

## 4. Three short replies before the isolated zero

Define

\[
\begin{aligned}
Wv_d&=(2,0,1,0,d,1),\\
Wj_d&=(2,1,0,0,d,1),\\
Wp_d&=(3,1,0,d,1).
\end{aligned}
\]

The complete tables below prove

\[
\boxed{G(Wv_d)=G(Wj_d)=G(Wp_d)=1\quad(d\ge3\text{ odd}).} \tag{4}
\]

Their central-decrement children are answered by decrementing the
final 1 to the new even supports (3), using c=d-1>=2. The other
needed old targets are exactly OldT_d and OldCRow_d. Wv has one
additional non-P child; decrementing its final 1 reaches B_d.
Every reply is one operation. No W family assumes an A or H value,
and there is no induction on d.

### 4.1 Wv: `(2,0,1,0,d,1)`

Domain: odd d>=3. 10 raw operations, 8 distinct children: 5 P and 3 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D3 | `(2,0,0,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D5 | `(2,0,1,0,d-1,1)` | 8 / p10 | D6 to `(2,0,1,0,d-1,0)` = 1 (Ev_d = E^v_(d-1), equation (3)) |
| D6 | `(2,0,1,0,d,0)` | 2 / p1 | P, hence SG 0 |
| M12, M23 | `(2,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M34, M45 | `(2,0,1,d,1)` | 8 / p11 | D5 to `(2,0,1,d,0)` = 1 (B_d, equation (3)) |
| M56 | `(2,0,1,0,d+1)` | 2 / p12 | P, hence SG 0 |
| drop | `(2,0,1,0,d)` | 5 / p13 | M12 to `(2,1,0,d)` = 1 (OldT, Four Part II (4.3)) |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

### 4.2 Wj: `(2,1,0,0,d,1)`

Domain: odd d>=3. 10 raw operations, 8 distinct children: 6 P and 2 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,0,d,1)` | 2 / p14 | P, hence SG 0 |
| D2 | `(2,0,0,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D5 | `(2,1,0,0,d-1,1)` | 8 / p10 | D6 to `(2,1,0,0,d-1,0)` = 1 (Ej_d = E^j_(d-1), equation (3)) |
| D6 | `(2,1,0,0,d,0)` | 2 / p1 | P, hence SG 0 |
| M12 | `(3,0,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M23, M34, M45 | `(2,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M56 | `(2,1,0,0,d+1)` | 2 / p12 | P, hence SG 0 |
| drop | `(2,1,0,0,d)` | 5 / p13 | D1 to `(1,1,0,0,d)` = 1 (OldCRow, Four Part I.6) |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

### 4.3 Wp: `(3,1,0,d,1)`

Domain: odd d>=3. 9 raw operations, 8 distinct children: 6 P and 2 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(2,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D2 | `(3,0,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D4 | `(3,1,0,d-1,1)` | 8 / p10 | D5 to `(3,1,0,d-1,0)` = 1 (Ep_d = E^p_(d-1), equation (3)) |
| D5 | `(3,1,0,d,0)` | 2 / p1 | P, hence SG 0 |
| M12 | `(4,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M23, M34 | `(3,1,d,1)` | 2 / p9 | P, hence SG 0 |
| M45 | `(3,1,0,d+1)` | 2 / p12 | P, hence SG 0 |
| drop | `(3,1,0,d)` | 5 / p13 | D1 to `(2,1,0,d)` = 1 (OldT, Four Part II (4.3)) |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

## 5. The new four-left isolated-zero interface

Let A_d=(1,1,1,1,0,d,1). We prove

\[
\boxed{G(A_d)=1\qquad(d\ge3\text{ odd}).}                \tag{5}
\]

Five of its twelve children are P. The D3, D4 and M23 children
each merge their first two coordinates and reach respectively
Wv_d, Wj_d, Wp_d. This is the purpose of the short supports (4).
The other four non-P rows reply to exact accepted values: the odd
three-left interface, Ustar_d, EvenU_(d+1), and the odd four-left row.
All seven replies are in the next complete table.

### 5.1 Complete A table: `(1,1,1,1,0,d,1)`

Domain: odd d>=3. 13 raw operations, 12 distinct children: 5 P and 7 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,0,d,1)` | 5 / p15 | M34 to `(1,1,1,d,1)` = 1 (ThreeOddInterface) |
| D2 | `(1,0,1,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| D3 | `(1,1,0,1,0,d,1)` | 9 / p16 | M12 to `(2,0,1,0,d,1)` = 1 (Wv_d, equation (4)) |
| D4 | `(1,1,1,0,0,d,1)` | 9 / p17 | M12 to `(2,1,0,0,d,1)` = 1 (Wj_d, equation (4)) |
| D6 | `(1,1,1,1,0,d-1,1)` | 14 / p18 | P, hence SG 0 |
| D7 | `(1,1,1,1,0,d,0)` | 9 / p19 | M12 to `(2,1,1,0,d,0)` = 1 (Ustar, FiveLeftZero (3)) |
| M12 | `(2,1,1,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M23 | `(1,2,1,0,d,1)` | 9 / p16 | M12 to `(3,1,0,d,1)` = 1 (Wp_d, equation (4)) |
| M34 | `(1,1,2,0,d,1)` | 2 / p9 | P, hence SG 0 |
| M45, M56 | `(1,1,1,1,d,1)` | 2 / p14 | P, hence SG 0 |
| M67 | `(1,1,1,1,0,d+1)` | 9 / p20 | M12 to `(2,1,1,0,d+1)` = 1 (EvenU at c=d+1>=4) |
| drop | `(1,1,1,1,0,d)` | 12 / p21 | M45 to `(1,1,1,1,d)` = 1 (FourOddRow at t=d) |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

For D1, M34 merges the third 1 with its following zero, producing
exactly (1,1,1,d,1), not a four-left interface. For drop, M45 removes
the isolated zero and produces exactly (1^4,d). The M67 row calls
EvenU only at the even parameter d+1>=4. The Ustar call uses the same
odd d>=3 and keeps its final zero. These are all within the accepted
domains listed in Section 1.

## 6. The exact OAE reply and the literal common child

The fifth terminal-zero target needed by H is

\[
T5_d=(1,1,1,1,0,0,d,1,0).
\]

Its prefix mu=(1,1,1,1,0,0) has word

`ENEN | ENEN | NN`.

Directly, its top-to-bottom row lengths are (4,4,4,3,2,1) and its
left-to-right column heights are (6,5,4,3). Every odd-indexed row
length and every odd-indexed column height is even, so mu is OAE.
The suffix is precisely (d,1,0)=Y_d(1). Old Theorem 3 therefore gives

\[
\boxed{G(T5_d)=1\quad(d\ge3\text{ odd}).}                 \tag{6}
\]

This uses the stated suffix theorem, not an arbitrary OAE preservation
rule. Its parameter is d itself, including d=3; no even-spike lift
is involved.

The literal common child of original D5 and original D6

\[
J^{\mathrm{shared}}_d=(1,1,1,1,0,0,d,1,1)
\]

is given this local label only; no historical candidate attribution is
asserted. It can decrement its final 1 to T5_d, so its value is different from
one. Its exact value is neither needed nor asserted. In particular
it is not used as a value-one reply. It occurs only as the H table's
local D5 child, where (6) provides the required exclusion.

## 7. Complete original-D6 mex and conclusion

The tuple H_d has eight positive coordinates: there is no local D6
operation because that coordinate is zero. Its eight decrements,
eight adjacent merges and final deletion give 17 raw operations.
Exactly M56=M67 coincide, both producing X_d(5,2)=(1^5,d,1,1), a P
position. Hence there are 16 distinct children.

The P rows are exactly

\[
D3,D7,D9,M23,M45,M56=M67,M89.
\]

The nine other rows have the literal value-one replies recorded below.
The D1 reply deletes the last 1 to A_d. The final-deletion child
decrements its first 1 and trims that leading zero to the same A_d.
Thus these two endpoint replies use the new proved equation (5), not
an unsupported shared-candidate value. Four middle rows use (2),
D5 uses (6), D8 uses accepted D8C, and M78 merges away its zero to
FiveEven with c=d+1>=4.

### 7.1 Complete H table: `(1,1,1,1,1,0,d,1,1)`

Domain: odd d>=3. 17 raw operations, 16 distinct children: 7 P and 9 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,1,0,d,1,1)` | 12 / p22 | drop to `(1,1,1,1,0,d,1)` = 1 (A_d, equation (5)) |
| D2 | `(1,0,1,1,1,0,d,1,1)` | 8 / p23 | D9 to `(1,0,1,1,1,0,d,1,0)` = 1 (T1_d, separate support (2)) |
| D3 | `(1,1,0,1,1,0,d,1,1)` | 14 / p24 | P, hence SG 0 |
| D4 | `(1,1,1,0,1,0,d,1,1)` | 8 / p23 | D9 to `(1,1,1,0,1,0,d,1,0)` = 1 (T2_d, separate support (2)) |
| D5 | `(1,1,1,1,0,0,d,1,1)` | 8 / p25 | D9 to `(1,1,1,1,0,0,d,1,0)` = 1 (Old with prefix (1^4,0,0), equation (6)) |
| D7 | `(1,1,1,1,1,0,d-1,1,1)` | 2 / p26 | P, hence SG 0 |
| D8 | `(1,1,1,1,1,0,d,0,1)` | 8 / p27 | D9 to `(1,1,1,1,1,0,d,0,0)` = 1 (accepted D8 C_d, odd d>=3) |
| D9 | `(1,1,1,1,1,0,d,1,0)` | 2 / p28 | P, hence SG 0 |
| M12 | `(2,1,1,1,0,d,1,1)` | 8 / p23 | D8 to `(2,1,1,1,0,d,1,0)` = 1 (T3_d, separate support (2)) |
| M23 | `(1,2,1,1,0,d,1,1)` | 14 / p24 | P, hence SG 0 |
| M34 | `(1,1,2,1,0,d,1,1)` | 8 / p23 | D8 to `(1,1,2,1,0,d,1,0)` = 1 (T4_d, separate support (2)) |
| M45 | `(1,1,1,2,0,d,1,1)` | 14 / p24 | P, hence SG 0 |
| M56, M67 | `(1,1,1,1,1,d,1,1)` | 14 / p29 | P, hence SG 0 |
| M78 | `(1,1,1,1,1,0,d+1,1)` | 8 / p30 | M56 to `(1,1,1,1,1,d+1,1)` = 1 (FiveEven at c=d+1>=4) |
| M89 | `(1,1,1,1,1,0,d,2)` | 2 / p31 | P, hence SG 0 |
| drop | `(1,1,1,1,1,0,d,1)` | 5 / p15 | D1 to `(1,1,1,1,0,d,1)` = 1 (A_d, equation (5)) |

The table supplies a zero option and excludes value one from every option. Its complete mex is one.

Consequently G(H_d)=1 for every odd d>=3, proving (1). In particular
the original D6 child of X_d(6,2) is excluded from value two on this
entire domain. No conclusion about the exact positive values of H's
nine N children is needed.

## 8. Endpoint and dependency audit

At d=3 the three new even support values used in Section 4 are
E^v_2,E^j_2,E^p_2, established directly by their full all-P tables in
Section 3. Their central-decrement children have actual parameter 1;
the displayed DFA profiles cover those tuples without a discarded
zero or an unstated larger-parameter assumption.

The old even five-left interface is called at c=d+1=4, its accepted
endpoint. EvenU is also called at d+1=4 inside its even c>=0 domain.
OldT, OldCRow, ThreeOddInterface, Ustar, FourOddRow, D8C, all four
separate terminal supports, and the exact OAE suffix lift are called
at the same odd d=3. Their stated domains include that parameter.
The central H child at d-1=2 is itself P by its exact DFA profile;
no positive-value theorem is invoked for that child.

The new dependence order is

\[
\text{accepted inputs}\longrightarrow B,E^v,E^j,E^p
\longrightarrow Wv,Wj,Wp\longrightarrow A\longrightarrow H.
\]

Independently, accepted Old proves the separate eight-support chain
ending in T1,T2,T3,T4, and proves T5 directly. Those feed into H.
Accepted D8C and FiveEven also feed into H. There is no arrow from H
or A back to any preceding accepted or new support, and no induction
in d. In particular no old I_d=1 assumption, parent SG=2 assumption,
or shared D5/D6 positive-value guess enters the proof.

## Appendix A. Exact DFA profiles for the nine tables in this note

The seed parameter is m=3 in every profile. Each row's own prefix u
is recovered from its explicit tuple, and q=delta(0,u). A profile may
be shared by different prefixes with the same reached state q.

| Profile | q | Seed E exponent 3+b | r | delta(r,EE) | Tail v | Final state |
|---|---:|---:|---:|---:|---|---:|
| p1 | 5 | 3 | 8 | 8 | `NN` | 2 |
| p2 | 8 | 2 | 8 | 8 | `NN` | 2 |
| p3 | 2 | 4 | 2 | 2 | `NN` | 2 |
| p4 | 8 | 3 | 5 | 5 | `N` | 2 |
| p5 | 2 | 2 | 2 | 2 | `NN` | 2 |
| p6 | 5 | 1 | 8 | 8 | `NN` | 2 |
| p7 | 5 | 2 | 5 | 5 | `N` | 2 |
| p8 | 10 | 2 | 2 | 2 | `NN` | 2 |
| p9 | 2 | 3 | 4 | 4 | `NEN` | 2 |
| p10 | 5 | 2 | 5 | 5 | `NEN` | 8 |
| p11 | 8 | 3 | 5 | 5 | `NEN` | 8 |
| p12 | 5 | 4 | 5 | 5 | `N` | 2 |
| p13 | 5 | 3 | 8 | 8 | `N` | 5 |
| p14 | 10 | 3 | 4 | 4 | `NEN` | 2 |
| p15 | 7 | 3 | 8 | 8 | `NEN` | 5 |
| p16 | 9 | 3 | 11 | 11 | `NEN` | 9 |
| p17 | 3 | 3 | 11 | 11 | `NEN` | 9 |
| p18 | 13 | 2 | 12 | 12 | `NEN` | 14 |
| p19 | 13 | 3 | 15 | 15 | `NN` | 9 |
| p20 | 13 | 4 | 12 | 12 | `N` | 9 |
| p21 | 13 | 3 | 15 | 15 | `N` | 12 |
| p22 | 13 | 3 | 15 | 15 | `NENEN` | 12 |
| p23 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| p24 | 9 | 3 | 11 | 11 | `NENEN` | 14 |
| p25 | 10 | 3 | 4 | 4 | `NENEN` | 8 |
| p26 | 7 | 2 | 5 | 5 | `NENEN` | 2 |
| p27 | 7 | 3 | 8 | 8 | `NNEN` | 8 |
| p28 | 7 | 3 | 8 | 8 | `NENN` | 2 |
| p29 | 3 | 3 | 11 | 11 | `NENEN` | 14 |
| p30 | 7 | 4 | 5 | 5 | `NEN` | 8 |
| p31 | 7 | 3 | 8 | 8 | `NEEN` | 2 |

## Appendix B. Exact accepted-source and author evidence binding

The nine accepted files below are the only accepted mathematical
sources used directly by this manuscript. Their current bytes are
bound to the fixed commit in Section 1. Transitive old proofs are
reused within their stated scope; no old executable is run.

| Accepted file | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md` | `6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e` |
| `research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md` | `48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |

The separate new terminal-support manuscript is bound by the hash in
Section 1. Its auxiliary name T1/T2/T3/T4 corresponds exactly to the
targets in the H table; no tuple is identified merely by its name.

The new author checker `check_d6_symbolic.py` contains exactly the nine
named one-step tables in this manuscript. It checks the listed move
labels against direct composition operations, solves affine collision
equations over the complete domain, verifies every seed/EE identity,
and applies each prescribed reply once. It checks earlier-support
ordering and the exact OAE prefix in Section 6. It reads only the old
DFA's literal transition tuple via `ast.parse`/`ast.literal_eval`.
It has no SG evaluator, mex calculator, recursive game-tree routine,
successor search, parameter sample/sweep, or old test/certificate/CI call.

The real author run in `check_d6_symbolic_run1.log` exited with code 0,
with empty stderr, and reported these aggregate transcription counts:

```text
{"P_children": 53, "affine_pair_checks": 330, "distinct_children": 76,
 "families": 9, "literal_N_replies": 23, "raw_operations": 93}
Author transcription checks completed; independent acceptance is not claimed.
```

The complete JSON ledger preserves every affine tuple, operation group,
prefix word, profile, prescribed reply, and pairwise collision result.
With the separate auxiliary manuscript, the combined new package has
17 named families, 193 raw operations, 156 distinct children, and 33
actual non-P-to-value-one reply checks. These are symbolic-transcription
counts, not counts of evaluated game positions or an infinite theorem
inferred from finite data. The mathematical inference is the complete
mex argument plus the exact EE fixed points and source-domain calls.

The initial author development considered and discarded shorter
candidate routes; `AUTHOR_DEVELOPMENT.md` records those corrections.
No discarded positive-value guess enters the frozen proof. The author
does not grade this manuscript or the separate support manuscript as
independently accepted. Their publication requires the separate Reviewer
and fresh-context Verifier process requested for this project.
