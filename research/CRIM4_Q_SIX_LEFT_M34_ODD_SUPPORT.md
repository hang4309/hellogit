# Q: the original M34 child at two right ones has value one

**Status:** independently reviewed and verified for the stated scope; see the [M34 review](../audit/CRIM4_Q_M34_REVIEW.md). This note's local L_d is L^{M34}_d=(1,1,2,1,1,d,1,1), distinct from L^{M12} and L^{M45}; its proved value remains one for every odd d>=3. Only this navigation header changes. The frozen mathematical body and its historical authorship wording remain preserved. Current work is [Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026).

**Fixed accepted input:**
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
All accepted source contracts below refer to their bytes at this commit.

For every odd integer d>=3 define

\[
 A_d=(1,2,1,1,d,1),\qquad
 L_d=(1,1,2,1,1,d,1,1).
\]

The original M34 move in X_d(6,2)=(1^6,d,1,1) reaches exactly L_d.
This note proves the two scoped assertions

\[
\boxed{G(A_d)=1,\qquad G(L_d)=1\quad(d\ge3\text{ odd}).} \tag{1}
\]

Consequently this original M34 child is excluded from value two.
No value of the original parent X_d(6,2), no other unresolved
original-parent row, and no full Q or staircase conclusion is a
premise or conclusion here.

The A proof precedes the L proof. It supplies both endpoint replies
in L: the D1 child drops its final 1 to A, and the final-deletion
child decrements its first 1 and trims to A. Their supports are
proved from complete legal tables and mex, without assuming that
two differently named candidates share a positive value.

## 1. Exact inputs and move conventions

The accepted [composition rules](CRIM4_COMPOSITION_GAME.md),
Sections 1-2, supply all legal moves. D_i decrements positive
coordinate i; only resulting leading zero coordinates are trimmed.
M_ij, j=i+1, merges that adjacent pair. `drop` deletes the final
coordinate, including a zero. All reply indices refer to the
displayed child on which the reply is made. Internal and trailing
zeros are retained until an actual move removes them.

The accepted DFA is used only for P/N. Its accepting set is
{0,1,2,4,10,14,16}; acceptance means SG zero. No exact positive
value is obtained from a rejecting state. The literal transitions
and accepting set in `crim4_family_automaton_check.py` are the
fixed data, not an executed source program.

The following positive-value source contracts are used exactly in
their stated domains. Abbreviations denote the linked accepted
notes, not new general principles.

| Accepted source | Exact contract used |
|---|---|
| [Old positive lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), Lemma 1 and Corollary 1.1 | EE-initial, NN-terminal words of even length are P; EEE-initial, NNN-terminal words of odd length have SG 1 |
| Old Lemma 2 | G(a,1^n,0)=1 for odd a>=3 and odd n>=1; fixed calls here include (3,1,0) and (5,1,0) |
| Old Theorem 3 | An OAE prefix before exactly Y_d(1)=(d,1,0) has SG 1 for odd d>=3; the particular prefix used below is checked explicitly |
| Old Theorem 4 | G(a,1^q,0^k,1)=2 for a>=3, k>=1, q>=0, a+k odd; fixed calls are (4,0,1) and (4,1,0,1) |
| [S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), Section 2.1 | G(a,1)=0 for positive odd a; G(a,0)=2 for positive odd a; in particular G(5,1)=0 and G(5,0)=2 |
| S2 Section 2.2 | G(2,t)=3 and G(1,1,t)=1 for positive odd t |
| [Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part I.3 | G(4,t)=3 for positive odd t |
| Four Part II | G(1^4,t)=1 for positive odd t |
| Four Part III.3, equations (3.1) and the V formula | G(1,2,t)=2 for positive odd t, and 1 for nonnegative even t, with the displayed actual t=0 base; G(1,3,t,0)=3 for positive odd t, including t=1 |
| Four Part III.4 | G(3,1,c)=1 for every even c>=2 |
| [Three-left interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), equation (1) | G(1,1,1,d,1)=1 for positive odd d |
| [Five-left zero M45 support](CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md), Section 2, equation (3) | G(3,d,0)=G(5,d,0)=1 for odd d>=3 |
| [Six-left first merge](CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md), Section 2, equation (3), fixed prefix P3=(2,2,1,1) | G(2,2,1,1,d,1,0)=1 for every odd d>=3 |
| Six-left first merge, Section 7.2 | G(3,1,1,d,0)=1 for every odd d>=3 |
| [Accepted D6 support](CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md), Section 4.3, Wp | G(3,1,0,d,1)=1 for every odd d>=3 |
| [Accepted D6 terminal supports](CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md), Section 10, T4 | G(1,1,2,1,0,d,1,0)=1 for every odd d>=3 |
| [Accepted D8 support](CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md), Section 5, U | G(1,1,2,1,1,d,0,0)=1 for every odd d>=3 |
| [Five-left even interface](CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md), equation (1) | G(1^5,c,1)=1 for even c>=4, used only at c=d+1>=4 |

The separately authored terminal-support manuscript establishes

\[
\begin{aligned}
Z_d&=(1,1,2,2,d,1,0),\\
U_d&=(1,3,1,1,d,0,1),\\
V_d&=(1,0,2,1,1,d,1,0),
\end{aligned}
\qquad G(Z_d)=G(U_d)=G(V_d)=1 \quad(d\ge3\text{ odd}). \tag{2}
\]

Its complete proofs, source contracts, affine collision arguments,
and DFA profiles are in
[the separate terminal-support note](CRIM4_Q_M34_TERMINAL_SUPPORTS.md),
Sections 4, 5 and 6 respectively. Its frozen author hash is given
in Appendix C. These are new proof dependencies pending independent
review together with this note; they are not silently attributed
to the accepted input commit. They do not use A, L, or any support
introduced in this note.

## 2. Complete-table and exact-domain method

Every new support table lists each positive decrement, each adjacent
merge, and final deletion. Grouped labels denote exactly the same
tuple. No unlisted children are discarded on the basis of their
anticipated value. Every different pair of affine table rows is
checked on the entire stated parameter domain: equality requires
equal lengths and simultaneous equations
(a_i-a'_i)t+(b_i-b'_i)=0. The tables' accompanying arguments exclude
all additional collisions, including the least admitted parameter.

For a variable child its canonical word is u E^(t+b) v. The DFA
profile states q=delta(0,u), r=delta(q,E^(t0+b)),
delta(r,EE)=r, and s=delta(r,v), where the exact seed t0 is the
domain's least odd or even parameter. Since t=t0+2k for arbitrary
integer k>=0, the EE identity proves the state for the full domain.
It is not a finite parameter sample. Fixed children have their
literal boundary words and final states stated directly.

The mex inference is explicit: P children have value zero. Each
remaining child either has an established value different from one
or has the displayed legal move to a value-one target, which itself
excludes the child's value one. Once a zero option is present and
one absent from the complete option set, the parent's mex is one.

## 3. The even J reply for A's M23 child

For even integers c>=0 put

\[
J_c=(1,3,1,c,1),\qquad H_c=(4,1,c,0).
\]

We prove G(J_c)=1 for every even c>=0. In consequence, for every
odd d>=3 the literal child (1,3,1,d,1) has the legal D4 reply to
J_(d-1), and hence cannot have value one. This is precisely the
M23 obligation in A_d=(1,2,1,1,d,1).

### 3.1 The all-P H support includes the required c=2 endpoint

For every even c>=2, H_c has three positive-coordinate decrements,
three adjacent merges, and final deletion. The seven operations
have exactly the following six distinct children:

| Operation(s) | Exact child | Final DFA state |
|---|---|---:|
| D1 | (3,1,c,0) | 2 |
| D2 | (4,0,c,0) | 2 |
| D3 | (4,1,c-1,0) | 2 |
| M12 | (5,c,0) | 2 |
| M23 | (4,c+1,0) | 2 |
| M34, drop | (4,1,c) | 2 |

The coordinate 4 is zero, so D4 is not a legal operation. The
last two operations both remove that final zero. The three
four-coordinate children are separated by their first coordinate,
their second coordinate, or the position of their zero. The three
three-coordinate children are separated by first coordinate 5,
second coordinate c+1>=3, or second coordinate 1. Thus no further
collision occurs, including at c=2.

The table's P classifications are exact finite transition
identities, given below. Alternatively, every deletion other than
one of the last two N letters preserves initial EE, terminal NN
and even length; the two exceptional deletions coincide at
(4,1,c), which is P. Thus the complete option-value set is {0},
and G(H_c)=1 for all even c>=2. This is an independent proof at
c=2; it does not extend the older five-left interface's c>=4
statement by assumption.

At c=0, the tuple H_0=(4,1,0,0) has canonical word length 9,
begins with EEEE and ends with NNN. Accepted Old Corollary 1.1
therefore gives G(H_0)=1 directly.

### 3.2 The actual J0 base

At c=0 the internal zero remains: J_0=(1,3,1,0,1). Its four
decrements, four merges and final deletion give nine operations
and exactly eight distinct children:

| Operation(s) | Exact child | Final DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (3,1,0,1) | 5 | drop reaches (3,1,0)=Y_3(1)=1 by Old Lemma 2 |
| D2 | (1,2,1,0,1) | 14 | P |
| D3 | (1,3,0,0,1) | 14 | P |
| D5 | (1,3,1,0,0) | 9 | M12 reaches H_0=(4,1,0,0)=1 |
| M12 | (4,1,0,1) | 8 | Exactly 2 by Old Theorem 4, F_(4,1)(1), since 4+1 is odd |
| M23 | (1,4,0,1) | 14 | P |
| M34, M45 | (1,3,1,1) | 14 | P |
| drop | (1,3,1,0) | 12 | Exactly 3 by Four Part III.3's V formula at odd parameter 1 |

The only collision is the pair of merges on the two sides of
the actual zero. The remaining literal tuples differ. Every
non-P child avoids value one for the stated reason, and P
children supply zero. The complete mex gives G(J_0)=1.

These base calls use the exact domains of the accepted sources:
Y_3(1) has odd first parameter 3 and odd tail length 1;
F_(4,1)(1) has first parameter 4>=3, one zero and one intervening
one; the V formula explicitly covers every positive odd
parameter, including 1. No c>=4 theorem is called at this base.

### 3.3 Complete even induction for J

For every even c>=2, all five coordinates of J_c are positive.
Its five decrements, four merges and final deletion give ten
distinct children:

| Operation | Exact child | Final DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (3,1,c,1) | 5 | drop reaches old (3,1,c)=1, Four Part III.4, even c>=2 |
| D2 | (1,2,1,c,1) | 14 | P |
| D3 | (1,3,0,c,1) | 14 | P |
| D4 | (1,3,1,c-1,1) | 9 | D4 reaches J_(c-2)=1 by the preceding even induction case |
| D5 | (1,3,1,c,0) | 9 | M12 reaches H_c=1, Section 3.1 |
| M12 | (4,1,c,1) | 8 | D4, decrement its final 1, reaches H_c=1 |
| M23 | (1,4,c,1) | 14 | P |
| M34 | (1,3,c+1,1) | 14 | P |
| M45 | (1,3,1,c+1) | 14 | P |
| drop | (1,3,1,c) | 12 | D1 and leading-zero trim reach old (3,1,c)=1 |

Among the five-coordinate children, different changed coordinates
separate the four rows D2-D5. Among the six four-coordinate
children, the initial coordinates 3 or 4, second coordinate 4,
or second coordinate 3 separate all except the last three.
For those last three, M34=M45 would require c+1=1 and hence c=0;
M34=drop would require both c=0 and c=1; M45=drop would require
c+1=c. None is possible on even c>=2. The noninitial decrement children D2-D5 have length five and
cannot collide with any merge/deletion child. The initial
decrement D1 was included among the six length-four children.

In the central reply, c-1>=1, so its D4 decrement is legal.
At c=2 it reaches the actual tuple J_0 with a retained internal
zero, whose value was proved in Section 3.2. At every subsequent
step it reaches the strictly earlier even case. All other
positive calls have parameters c>=2. Thus induction from c=0
in steps of two is well founded. Each step's complete option
set contains zero and excludes one, so G(J_c)=1 for every even
c>=0.

### 3.4 Exact DFA identities

For c=2+2k and each variable child, write its canonical word as
u E^(c+b) v. In the following tables q=delta(0,u),
r=delta(q,E^(2+b)), delta(r,EE)=r, and s=delta(r,v).
Each child's u is determined by its displayed tuple. These
identities prove its state for every integer k>=0.

| Family/child | q | 2+b | r | delta(r,EE) | v | s |
|---|---:|---:|---:|---:|---|---:|
| H D1 | 2 | 2 | 2 | 2 | NN | 2 |
| H D2 | 2 | 2 | 2 | 2 | NN | 2 |
| H D3 | 5 | 1 | 8 | 8 | NN | 2 |
| H M12 | 8 | 2 | 8 | 8 | NN | 2 |
| H M23 | 5 | 3 | 8 | 8 | NN | 2 |
| H M34=drop | 5 | 2 | 5 | 5 | N | 2 |
| J D1 | 2 | 2 | 2 | 2 | NEN | 5 |
| J D2 | 12 | 2 | 12 | 12 | NEN | 14 |
| J D3 | 12 | 2 | 12 | 12 | NEN | 14 |
| J D4 | 9 | 1 | 11 | 11 | NEN | 9 |
| J D5 | 9 | 2 | 9 | 9 | NN | 9 |
| J M12 | 5 | 2 | 5 | 5 | NEN | 8 |
| J M23 | 12 | 2 | 12 | 12 | NEN | 14 |
| J M34 | 14 | 3 | 16 | 16 | NEN | 14 |
| J M45 | 9 | 3 | 11 | 11 | N | 14 |
| J drop | 9 | 2 | 9 | 9 | N | 12 |

The fixed J0 children have literal canonical words:

| Child operation(s) | Word | Final state |
|---|---|---:|
| D1 | EEENENNEN | 5 |
| D2 | ENEENENNEN | 14 |
| D3 | ENEEENNNEN | 14 |
| D5 | ENEEENENNN | 9 |
| M12 | EEEENENNEN | 8 |
| M23 | ENEEEENNEN | 14 |
| M34=M45 | ENEEENENEN | 14 |
| drop | ENEEENENN | 12 |

The accepting set is the fixed {0,1,2,4,10,14,16}. It is used
only for zero/nonzero status. Positive values in the proofs come
from the exact accepted source contracts, the newly proved H
support, or the strict even induction, not from rejecting states.

## 4. A short even reply for A's final merge

For every even c>=2 let

\[
E_c^{\mathrm{short}}=(3,1,1,c).
\]

Its four decrements, three merges and final deletion give eight
different children:

| Operation | Exact child | Exclusion of value one |
|---|---|---|
| D1 | (2,1,1,c) | P |
| D2 | (3,0,1,c) | P |
| D3 | (3,1,0,c) | P |
| D4 | (3,1,1,c-1) | P |
| M12 | (4,1,c) | P |
| M23 | (3,2,c) | P |
| M34 | (3,1,c+1) | D3 reaches old (3,1,c)=1, even c>=2 |
| drop | (3,1,1) | D3 reaches (3,1,0)=Y_3(1)=1 |

The four length-four children differ by their first coordinate,
the locations of their zeros, or having no zero. The length-three
children differ by initial 4, second coordinate 2, or last coordinate
c+1 versus 1. The last possible equality would require c=0, outside
the domain. Thus all eight remain different for every even c>=2.

For D1,D2,D3,M12,M23 the prefix before E^c reaches state 5;
EE fixes 5 and final N reaches accepting state 2. For D4 the
prefix reaches state 8, E^(c-1) has the exact seed E taking 8
to 5, and EE fixes 5 before final N again reaches 2. These exact
identities include c=2. The remaining two children have the
literal value-one replies displayed above. Six P children supply
zero, every option avoids one, and the complete mex proves

\[
\boxed{G(E_c^{\mathrm{short}})=1\quad(c\ge2\text{ even}).} \tag{3}
\]

For the needed A child (1,2,1,1,d+1), its M12 move gives
E_(d+1)^short. Here d+1>=4 is even, so (3) excludes value one
from this A child. No A or original-parent value was used in (3).

## 5. The odd P reply for A's M34 child

Let

$$B_d=(2,2,d),\qquad P_d=(3,2,d,1),\qquad d\ge1\text{ odd},$$

and let $F=(5,0,1)$. We prove $G(B_d)=G(F)=G(P_d)=1$.
Consequently the required child $(1,2,2,d,1)$, for odd $d\ge3$,
has the single legal reply M12 to $P_d$ and cannot have SG 1.

Here Bare denotes the accepted five-left zero M45 support, Section 2; Old, Four and S2 are the accepted sources in Section 1.

### 5.1 The six-child direct mex for B_d

All three coordinates are positive. The three decrements, two merges
and final deletion give exactly six distinct children throughout the
odd domain $d\ge1$:

| Move | Child | Exclusion of value one |
|---|---|---|
| D1 | $(1,2,d)$ | SG 2 by Four III.3 |
| D2 | $(2,1,d)$ | D1 reaches $(1,1,d)$ of SG 1 by S2 2.2 |
| D3 | $(2,2,d-1)$ | D1 reaches $(1,2,d-1)$ of SG 1 by Four III.3, including its explicit $d-1=0$ base |
| M12 | $(4,d)$ | SG 3 by Four I.3 |
| M23 | $(2,d+2)$ | SG 3 by S2 2.2 |
| drop | $(2,2)$ | P, DFA state 2 |

The length-three children are distinguished by initial 1, middle 1,
or the unchanged initial pair $(2,2)$ with the decreased final
coordinate. Among the length-two children, the first has initial 4;
the other two end in $d+2\ge3$ and 2. Thus no additional collision
occurs, including at $d=1$.

The final row supplies zero. Each other row is an exact old value
different from one or has the displayed legal SG-1 option. Hence
$G(B_d)=1$ directly, without induction or a larger candidate's value.

### 5.2 The actual four-child base support F

For $F=(5,0,1)$, the middle coordinate has no decrement. The five
legal operations have four distinct children:

| Move(s) | Child | Exact value |
|---|---|---|
| D1 | $(4,0,1)$ | 2 by Old Theorem 4, $F_{4,1}(0)=(4,0,1)$ |
| D3 | $(5,0,0)$ | 0 by Old Lemma 1: length 8, initial EE, terminal NN |
| M12, M23 | $(5,1)$ | 0 by S2 2.1 at odd parameter 5 |
| drop | $(5,0)$ | 2 by the S2 2.1 rectangle formula |

Only the two merges coincide; all other children have different
lengths or coordinate lists. The option-value set is exactly
$\{0,2\}$, and $G(F)=1$.

### 5.3 Complete odd induction for P_d

All four coordinates of $P_d$ are positive for every odd $d\ge1$.
There are exactly eight different children:

| Move | Child | Exclusion of value one |
|---|---|---|
| D1 | $(2,2,d,1)$ | P, state 2 |
| D2 | $(3,1,d,1)$ | P, state 2 |
| D3 | $(3,2,d-1,1)$ | At $d=1$, M12 reaches $F$; at odd $d\ge3$, D3 reaches $P_{d-2}$ |
| D4 | $(3,2,d,0)$ | P, state 2 |
| M12 | $(5,d,1)$ | D3 reaches $(5,d,0)=1$: Old at $d=1$, Bare at odd $d\ge3$ |
| M23 | $(3,d+2,1)$ | D3 reaches $(3,d+2,0)=1$ by Bare, since $d+2\ge3$ is odd |
| M34 | $(3,2,d+1)$ | P, state 2 |
| drop | $(3,2,d)$ | D1 reaches $B_d=1$ from Section 5.1 |

At $d=1$, the D3 child is the actual tuple $(3,2,0,1)$; its
first merge yields $(5,0,1)=F$. This is not a call to a negative
or zero odd-spike parameter. The other three positive replies are
already established at their displayed endpoints. Thus all eight
children avoid one and four supply zero, proving $G(P_1)=1$.

For odd $d\ge3$, the D3 child has positive third coordinate
$d-1\ge2$. Its D3 reply reaches $(3,2,d-2,1)=P_{d-2}$, with
$d-2\ge1$ odd. Induction on $(d-1)/2$, using the actual base just
proved, therefore establishes $G(P_d)=1$ for the whole odd domain.
In particular $P_3$ uses $P_1$, not a theorem restricted to
even parameters at least four.

The four length-four children differ by first coordinate 2, second
coordinate 1, decreased third coordinate, or final zero. The
length-three children have first coordinate 5, second coordinate
$d+2\ge3$, or the pair $(3,2)$ followed by $d+1$ and $d$.
These descriptions separate all pairs throughout $d\ge1$ odd.

### 5.4 Full-domain DFA certificates

For a tuple with one affine coordinate $d+b$, write its word as
$uE^{d+b}v$, where $u$ is the fixed prefix before that coordinate
and $v$ begins with its following N. In the table below $q$ is
the state after $u$, $s=\delta(q,E^{1+b})$, and each displayed
$s$ satisfies $\delta(s,EE)=s$. Since $d=1+2h$, these identities
prove the final state for every $h\ge0$, with no parameter sample.

| Family row | $q$ | $b$ | $s$ | $v$ | Final state |
|---|---:|---:|---:|---|---:|
| B D1 | 12 | 0 | 15 | N | 12 |
| B D2 | 5 | 0 | 8 | N | 5 |
| B D3 | 2 | -1 | 2 | N | 5 |
| B M12 | 5 | 0 | 8 | N | 5 |
| B M23 | 5 | 2 | 8 | N | 5 |
| P D1 | 2 | 0 | 4 | NEN | 2 |
| P D2 | 2 | 0 | 4 | NEN | 2 |
| P D3 | 5 | -1 | 5 | NEN | 8 |
| P D4 | 5 | 0 | 8 | NN | 2 |
| P M12 | 8 | 0 | 5 | NEN | 8 |
| P M23 | 8 | 2 | 5 | NEN | 8 |
| P M34 | 5 | 1 | 5 | N | 2 |
| P drop | 5 | 0 | 8 | N | 5 |

The fixed B drop word ends in accepting state 2. The four distinct
F children have final states 8, 2, 2 and 5 respectively. Hence
the P/N annotations and all non-P labels in the complete tables
agree with the adopted DFA. P/N data supply only zero information;
the positive values and exclusions are justified separately above.

### 5.5 The literal reply needed by the short M34 interface

For every odd $d\ge3$, the adjacent first coordinates of
$(1,2,2,d,1)$ merge as

$$ (1,2,2,d,1)\xrightarrow{M12}(3,2,d,1)=P_d. $$

The target has SG 1 by Section 5.3. Therefore the child on the left
cannot have SG 1. Dependencies proceed only from accepted sources
to B and F, then to the actual P base and odd induction, then this
one-step exclusion. None points back to the A-interface or original M34.

## 6. Complete proof of the shorter interface A

For odd d>=3, A=(1,2,1,1,d,1) has six decrements, five merges
and final deletion: twelve raw operations and twelve distinct
children. The complete table is:

| Operation | Exact child | DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (2,1,1,d,1) | 5 | D1 reaches (1,1,1,d,1)=1 by the accepted three-left interface |
| D2 | (1,1,1,1,d,1) | 2 | P |
| D3 | (1,2,0,1,d,1) | 14 | P |
| D4 | (1,2,1,0,d,1) | 9 | M12 reaches accepted D6 Wp=(3,1,0,d,1)=1 |
| D5 | (1,2,1,1,d-1,1) | 14 | P |
| D6 | (1,2,1,1,d,0) | 9 | M12 reaches old (3,1,1,d,0)=1 |
| M12 | (3,1,1,d,1) | 8 | D5, decrement its final 1, reaches old (3,1,1,d,0)=1 |
| M23 | (1,3,1,d,1) | 9 | D4 reaches J_(d-1)=1 by Section 3, with even d-1>=2 |
| M34 | (1,2,2,d,1) | 9 | M12 reaches P_d=(3,2,d,1)=1 by Section 5 |
| M45 | (1,2,1,d+1,1) | 14 | P |
| M56 | (1,2,1,1,d+1) | 9 | M12 reaches E_(d+1)^short=1 by Section 4 |
| drop | (1,2,1,1,d) | 12 | D2 reaches old (1^4,d)=1 |

The five length-six children D2-D6 have their changed coordinate
in different places. Among the seven length-five children, first
coordinates 2 or 3 separate D1 and M12. Second coordinate 3
separates M23, and third coordinate 2 separates M34. The remaining
M45,M56,drop share the prefix (1,2,1), but M45 has fourth
coordinate d+1>=4, whereas the other two have fourth coordinate
1. M56 and drop differ by last coordinate d+1 versus d. Thus
no additional collision occurs, including at d=3.

The exact DFA profiles are in Appendix A. Four P children supply
zero. All eight remaining children have literal one-move replies
of value one, established earlier or in the accepted sources.
Therefore the complete option set contains zero and excludes one:

\[
\boxed{G(A_d)=1\quad(d\ge3\text{ odd}).} \tag{4}
\]

## 7. Exact terminal and OAE supports for the long table

The new terminal supports Z,U,V in (2) have their own complete
proofs. Their applications here are the actual child-local moves
D7,D6,D8 respectively; in particular the U move decrements the
penultimate 1 in (1,3,1,1,d,1,1), not its final 1.

For the additional OAE call, the literal prefix

\[
\mu=(1,1,3,1)
\]

has top-to-bottom rows (6,5,2,1) and left-to-right column heights
(4,3,2,2,2,1). Its odd-indexed rows have lengths 6,2 and its
odd-indexed columns heights 4,2,2, all even. Equivalently its
word factors as ENEN | EE | ENEN. It is therefore OAE.
The exact suffix is Y_d(1)=(d,1,0), with odd d>=3 and odd tail
length 1. Accepted Old Theorem 3 gives precisely

\[
G(1,1,3,1,d,1,0)=1. \tag{5}
\]

This uses the stated terminal-zero suffix theorem, not a general
preservation of arbitrary positive Grundy values through OAE melds.

The auxiliary endpoint T=(1,2,2,d,1,0) has the direct D1 trim
to the accepted fixed-prefix target (2,2,d,1,0)=1, as recorded in
the separate terminal note, Section 2. Thus T!=1. In that proof,
Z's own D1 child is T; no edge from T to the longer Z is used.

## 8. Complete original-M34 mex

For odd d>=3, L=(1,1,2,1,1,d,1,1) has eight decrements,
seven merges and final deletion. These sixteen operations produce
sixteen distinct children:

| Operation | Exact child | DFA state | Exclusion of value one |
|---|---|---:|---|
| D1 | (1,2,1,1,d,1,1) | 12 | drop reaches A_d=1 by (4) |
| D2 | (1,0,2,1,1,d,1,1) | 8 | D8 reaches new V_d=1, terminal note Section 6 |
| D3 | (1,1,1,1,1,d,1,1) | 14 | P |
| D4 | (1,1,2,0,1,d,1,1) | 2 | P |
| D5 | (1,1,2,1,0,d,1,1) | 8 | D8 reaches accepted D6 T4=(1,1,2,1,0,d,1,0)=1 |
| D6 | (1,1,2,1,1,d-1,1,1) | 2 | P |
| D7 | (1,1,2,1,1,d,0,1) | 8 | D8 reaches accepted D8 U=(1,1,2,1,1,d,0,0)=1 |
| D8 | (1,1,2,1,1,d,1,0) | 2 | P |
| M12 | (2,2,1,1,d,1,1) | 8 | D7 reaches accepted fixed-prefix (2,2,1,1,d,1,0)=1 |
| M23 | (1,3,1,1,d,1,1) | 9 | D6, decrement the penultimate 1, reaches new U_d=1, terminal note Section 5 |
| M34 | (1,1,3,1,d,1,1) | 8 | D7 reaches (1,1,3,1,d,1,0)=1 by the exact OAE call (5) |
| M45 | (1,1,2,2,d,1,1) | 8 | D7 reaches new Z_d=1, terminal note Section 4 |
| M56 | (1,1,2,1,d+1,1,1) | 2 | P |
| M67 | (1,1,2,1,1,d+1,1) | 8 | D3, decrement its 2, reaches accepted (1^5,d+1,1)=1, even d+1>=4 |
| M78 | (1,1,2,1,1,d,2) | 2 | P |
| drop | (1,1,2,1,1,d,1) | 5 | D1 and leading-zero trim reach A_d=1 by (4) |

The seven length-eight children D2-D8 have their changed coordinate
in different places. Among the nine length-seven children,
D1,M12,M23,M34,M45 are separated by their respective initial
patterns (1,2), (2,2), (1,3), (1,1,3), (1,1,2,2).
The four remaining rows begin (1,1,2,1). M56 has fifth coordinate
d+1>=4; the other three have fifth coordinate 1. M78 has last
coordinate 2, separating it from M67 and drop, whose last
coordinate is 1. Those last two differ at the sixth coordinate,
d+1 versus d. This proves distinctness throughout odd d>=3.

The exact finite DFA profiles in Appendix A establish the six P
rows D3,D4,D6,D8,M56,M78. Every other row has the displayed
single legal reply of value one. All supports were proved before
this table or were exact accepted contracts; none uses L or its
original parent. Hence the complete option-value set contains zero
and excludes one, and

\[
\boxed{G(1,1,2,1,1,d,1,1)=1\quad(d\ge3\text{ odd}).} \tag{6}
\]

Since this tuple is exactly the original M34 child of X_d(6,2),
equation (6) proves that child's exclusion from value two.

## 9. Endpoints and dependency scope

At the least requested d=3, the A M23 reply uses J_2, whose
central reply reaches the separately proved J_0. Its H_2 support
has a direct complete all-P proof. No c>=4 theorem is substituted
at c=2. The A M34 reply is P_3, whose induction reaches the
actual P_1 base. Its auxiliary B_1 and fixed F base are proved in
Section 5. The A final-merge reply uses E_4^short, and the long
M67 row uses the accepted five-left even interface exactly at
c=4, within its stated c>=4 domain.

All other accepted odd targets retain parameter d>=3. The OAE
call uses exactly n=1. Every leading trim and internal or trailing
zero in the displayed moves is literal. The affine collision
arguments and seed/EE transition identities include each actual
least parameter; they do not infer uniformity from samples.

The dependency order is accepted contracts, H and the actual J0
base, the even J induction, Eshort, the short B/F supports and
actual P1 base, the odd P induction, then A. Independently, the
terminal-support manuscript proves Z/U/V from accepted contracts
and its own short all-P support. Finally these feed the complete
L table. There is no circular call to L, A from their supports,
the original parent, D5/D6 candidate identifications, or another
unproved original-parent row.

## Appendix A. Exact DFA profiles for A and L

For each row, d=3+2k, q=delta(0,u), r=delta(q,E^(3+b)),
and the column EE records delta(r,EE)=r. The fixed u is the
prefix read directly from that row's displayed tuple; v is the
remaining tail beginning with the N after the variable block.


### A profiles

| Operation | q | 3+b | r | EE | v | Final state |
|---|---:|---:|---:|---:|---|---:|
| D1 | 5 | 3 | 8 | 8 | `NEN` | 5 |
| D2 | 10 | 3 | 4 | 4 | `NEN` | 2 |
| D3 | 14 | 3 | 16 | 16 | `NEN` | 14 |
| D4 | 9 | 3 | 11 | 11 | `NEN` | 9 |
| D5 | 12 | 2 | 12 | 12 | `NEN` | 14 |
| D6 | 12 | 3 | 15 | 15 | `NN` | 9 |
| M12 | 8 | 3 | 5 | 5 | `NEN` | 8 |
| M23 | 9 | 3 | 11 | 11 | `NEN` | 9 |
| M34 | 9 | 3 | 11 | 11 | `NEN` | 9 |
| M45 | 12 | 4 | 12 | 12 | `NEN` | 14 |
| M56 | 12 | 4 | 12 | 12 | `N` | 9 |
| drop | 12 | 3 | 15 | 15 | `N` | 12 |

### L profiles

| Operation | q | 3+b | r | EE | v | Final state |
|---|---:|---:|---:|---:|---|---:|
| D1 | 12 | 3 | 15 | 15 | `NENEN` | 12 |
| D2 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| D3 | 3 | 3 | 11 | 11 | `NENEN` | 14 |
| D4 | 8 | 3 | 5 | 5 | `NENEN` | 2 |
| D5 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| D6 | 5 | 2 | 5 | 5 | `NENEN` | 2 |
| D7 | 5 | 3 | 8 | 8 | `NNEN` | 8 |
| D8 | 5 | 3 | 8 | 8 | `NENN` | 2 |
| M12 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| M23 | 14 | 3 | 16 | 16 | `NENEN` | 9 |
| M34 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| M45 | 2 | 3 | 4 | 4 | `NENEN` | 8 |
| M56 | 5 | 4 | 5 | 5 | `NENEN` | 2 |
| M67 | 5 | 4 | 5 | 5 | `NEN` | 8 |
| M78 | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| drop | 5 | 3 | 8 | 8 | `NEN` | 5 |

## Appendix B. Fixed accepted-source hashes

All sources are the accepted bytes at the fixed input commit. Only
literal automaton data are read from the Python source.

| Accepted source | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md` | `efbb3d31c5ada176213d2c65f53b73344b2cbe34c61ea1f6f4e44db640a584e4` |
| `research/CRIM4_Q_FIRST_LEFT_MERGE.md` | `8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617` |
| `research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |
| `research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |
| `research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md` | `48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea` |
| `research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |

## Appendix C. New source and authorship binding

The terminal-support mathematical manuscript was read after its
SHA-256 was matched:

`4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25`.

Its author object is
`/workspace/scratch/ed9e1de5dec9/m34_support_author/frozen/CRIM4_Q_M34_TERMINAL_SUPPORTS.md`.
The three dependencies used here are exactly its Sections 4-6;
the manuscript's Section 2 also establishes the T exclusion.

The root author's Eshort mathematical contribution was read after
matching SHA-256
`a06e00d84d374fdb9db2f5f435b0f2b8fb3e5a2dfa70581f7badce2b28ee5e21`
at `/workspace/scratch/ed9e1de5dec9/m34_root_support/PROOF.md`.
Its complete argument is included in Section 4.

The root author's B/F/P contribution was read after matching
SHA-256 `c2d315c1da85e9eadde170ecca0a3a38287b93cbe29b562bb7e2447685f80a6c`
at `/workspace/scratch/ed9e1de5dec9/m34_root_support/ODD_MERGE_REPLY.md`.
Section 5 includes its complete argument, renaming its R_d to B_d
to distinguish the separate terminal note's different R family.

All new statements remain author conclusions pending independent
review. Author scripts, their actual execution records, and the
preserved rejected exploratory routes are separate provenance
artifacts. This mathematical manuscript does not embed author-run
counts or self-grades as acceptance evidence.
