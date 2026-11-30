# Q: Cgap is one, and its proposed terminal reply is not one

**Status:** independently reviewed and checked by a fresh-context Verifier
for the exact statements and parameter domains below. Its stated companion
premises have also been accepted. Original D4 and the original parent remain open.
See the [review record](../audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md) and
[current Q Section 29](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#29-both-short-gaps-equal-one-the-a1-shortcut-is-refuted-30-november-2026).

The mathematical body from the accepted-input marker onward is preserved
byte-for-byte from the separately hashed author manuscript. Draft-stage
review requests and conditional acceptance wording there are historical.

**Old accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
The separately reviewed D4 reduction is now published at
`e4f01b60ba7d5db1d141c203be992667b8ca277f`; only its exact even-L
support is imported below. A new, separately frozen companion supplies
two explicitly identified short parity formulas. The present object is
conditional on that companion's independent mathematical acceptance.

For odd integers d>=3, set

$$C_d=(1,1,0,0,1,d,1),\qquad C^0_d=(1,1,0,0,1,d,0).$$

The result is the opposite of the proposed Cgap exclusion:

$$\boxed{G(C_d)=1,\qquad G(C^0_d)\ne1\quad(d\ge3\text{ odd}).}\tag{1}$$

Thus the final-coordinate decrement from Cgap cannot provide a value-one
reply. In fact Cgap itself is a value-one option of
`A_d=(1,1,0,1,1,d,1)`. Its already established zero and two options give

$$\boxed{G(A_d)\ge3\quad(d\ge3\text{ odd}).}\tag{2}$$

No exact value of A, original D4, H, R, the original parent, general Q,
or a staircase is concluded. No U2 theorem is used.

## 1. Exact contracts and dependency boundary

All operation indices below are local to the displayed composition.
Game means positive-coordinate decrement, with **only leading** zero
trimming, adjacent merge, or final-coordinate deletion. Internal and
final zeros remain. These are exactly the rules in
`CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

The following old positive assertions are used on their stated domains.
“S2” denotes `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`; “Four” denotes
`CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`.

| Name | Exact theorem and use |
|---|---|
| S2 bases | S2 Section 2.1, (2.1): G(1,4,0)=1, G(1,4,1)=2, G(4,1)=3. The parameter 4 is inside its positive-even domain. |
| OldK | S2 Section 2.1, (2.1): G(1,d,1)=1 for positive odd d; used at d>=3. |
| Hooks | Four Part III, stated hook input: G(1,0^k,t)=3 when k+t is even, and 0 otherwise, for k>=0 and t>=1. Here k=3,4 and odd t=d>=3. |
| Mrow | Four Part I Section 6: G(2,0,0,t)=3 for positive odd t. |
| Crow | Four Part I Section 6: G(1,1,0,0,t)=1 for positive odd t. Here t=d or d+2. |
| Crect | Four Part I Section 6: G(1,1,0,0,d,0)=2 for odd d>=3. |
| Three | `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`, (1): G(1,1,1,t,1)=1 for every positive odd t. The exact base call is t=3. |
| MergeTwo | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, Section 4, (1): G(1,1,0,1,d,1)=2 for odd d>=3. |
| OldB | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md`, (1): G(1,1,0,1,1,d)=2 for odd d>=3; used only for consequence (2). |
| EvenL | Published `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Section 7: G(2,0,0,c,1)=1 for even c>=4. The only use is c=d+1>=4. This is not extended to c=2. |

Conjugation preserves the game and G. For the four fixed identities
below, reverse the canonical boundary word and exchange E with N. Each
resulting composition is written explicitly; no positive value is
inferred from a conjugate's P/N state.

The frozen companion is
`CRIM4_Q_D4_U1_OBSTRUCTION.md`, SHA-256

`a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02`.

Its hash was checked before its text was read. Only these two precise
formulas are imported:

$$R_4(c)=(1,0,0,0,0,c,0),\qquad
G(R_4(c))=3\ (c\text{ odd}),\quad 1\ (c\text{ even}),\ c\ge1,\tag{3}$$

$$F_3(c)=(1,0,0,0,c,1),\qquad
G(F_3(c))=1\quad(c\ge2\text{ even}).\tag{4}$$

These are its equations (3) and the even half of (4), proved there from
actual c=1 bases and complete parity recurrences. Neither that proof nor
the old EvenL support uses the present J,L,K,N,C families. R4 is used at
odd d>=3 and even d-1>=2; F3 is used only at even d+1>=4.

The accepted DFA has initial state 0, columns E,N and accepting states
`{0,1,2,4,10,14,16}`. Its literal transition data are read from
`crim4_family_automaton_check.py`; the old program is not executed.
The DFA proves only value zero versus nonzero. Every positive value in
this note comes from an explicit theorem, actual base, or complete mex
argument.

## 2. A short row J has value one

Define `J_d=(2,0,0,0,d)` for positive odd d. Its actual d=1 base is

$$J_1=(2,0,0,0,1)\cong(1,4,0),\qquad G(J_1)=1$$

by the S2 base contract. The conjugate words are `EENNNNEN` and
`ENEEEENN`.

For odd d>=3 the following table is complete. There are two positive
decrements, four adjacent merges and drop: seven raw operations, four
distinct children.

| Operation(s) | Exact child | State | Reason its value is not one |
|---|---|---:|---|
| D1 | (1,0,0,0,d) | 5 | Hook, k=3 and d odd: exactly 3 |
| D5 | (2,0,0,0,d-1) | 5 | Its D5 move reaches J_(d-2), value 1 by induction |
| M12,M23,M34,M45 | (2,0,0,d) | 5 | Mrow: exactly 3 |
| drop | (2,0,0,0) | 2 | P, value 0 |

Induct on (d-1)/2. At d=3 the indicated reply is
`(2,0,0,0,2) -> (2,0,0,0,1)=J_1`, so it is legal and uses the actual
proved base. In general that reply lowers the induction rank by one.
The drop supplies zero and every child avoids one. Thus

$$\boxed{G(J_d)=1\quad(d\ge1\text{ odd}).}\tag{5}$$

## 3. A second short row L has value two

Define `L_d=(1,1,0,0,0,d)` for positive odd d. This local L is distinct
from the old even family named EvenL in Section 1. The actual base is

$$L_1=(1,1,0,0,0,1)\cong(1,4,1),\qquad G(L_1)=2.$$

The conjugate words are `ENENNNNEN` and `ENEEEENEN`. Also the fixed
drop `(1,1,0,0,0)` is conjugate to `(4,1)`, hence has value 3.

For odd d>=3 the complete three-decrement, five-merge and drop list has
nine raw operations and six distinct children.

| Operation(s) | Exact child | State | Exclusion of value two |
|---|---|---:|---|
| D1 | (1,0,0,0,d) | 5 | Hook value 3 |
| D2 | (1,0,0,0,0,d) | 14 | Hook value 0, also P |
| D6 | (1,1,0,0,0,d-1) | 9 | Its D6 move reaches L_(d-2), value 2 by induction |
| M12 | J_d=(2,0,0,0,d) | 8 | Exactly 1 by (5) |
| M23,M34,M45,M56 | (1,1,0,0,d) | 8 | Crow: exactly 1 |
| drop | (1,1,0,0,0) | 13 | Exactly 3 by its displayed conjugation |

Induct on (d-1)/2. The d=3 central child replies to L_1; all larger
calls have smaller positive odd parameter. The table contains zero and
one, and excludes two in every row. Therefore

$$\boxed{G(L_d)=2\quad(d\ge1\text{ odd}).}\tag{6}$$

## 4. A two-valued terminal support K

Let `K_d=(2,0,0,0,d,0)` for odd d>=3. Its two decrements, five merges
and drop are the following eight raw operations and four distinct
children.

| Operation(s) | Exact child | State | Exact value |
|---|---|---:|---:|
| D1 | (1,0,0,0,d,0) | 2 | 0 |
| D5 | (2,0,0,0,d-1,0) | 2 | 0 |
| M12,M23,M34,M45 | (2,0,0,d,0) | 2 | 0 |
| M56,drop | J_d=(2,0,0,0,d) | 8 | 1 by (5) |

The first three zero values follow from their own full-domain DFA
profiles below, including the central d-1=2 endpoint. Thus the entire
option-value set is exactly `{0,1}`, and

$$\boxed{G(K_d)=2\quad(d\ge3\text{ odd}).}\tag{7}$$

No exact value at an even parameter of K is used in this argument.

## 5. The one-valued terminal support N

Let `N_d=(1,1,0,0,0,d,0)` for odd d>=3. There are three positive
decrements, six merges and drop: ten raw operations, six distinct
children.

| Operation(s) | Exact child | State | Complete exclusion of one |
|---|---|---:|---|
| D1 | (1,0,0,0,d,0) | 2 | P, value 0 |
| D2 | R4(d)=(1,0,0,0,0,d,0) | 12 | Exactly 3 by companion (3) |
| D6 | (1,1,0,0,0,d-1,0) | 12 | D2 reaches R4(d-1), value 1 by companion (3) |
| M12 | K_d=(2,0,0,0,d,0) | 5 | Exactly 2 by (7) |
| M23,M34,M45,M56 | (1,1,0,0,d,0) | 5 | Exactly 2 by Crect |
| M67,drop | L_d=(1,1,0,0,0,d) | 12 | Exactly 2 by (6) |

The central-child reply changes its second 1 to zero and retains all
five later coordinates. Its target is exactly `(1,0,0,0,0,d-1,0)`.
At d=3 its even parameter is 2, inside the companion's explicit domain;
no c>=4 theorem is substituted there.

There is a zero option and every option avoids one. Hence

$$\boxed{G(N_d)=1\quad(d\ge3\text{ odd}).}\tag{8}$$

It immediately follows that the proposed terminal reply is not one:

$$C^0_d=(1,1,0,0,1,d,0)\xrightarrow{D5}
N_d=(1,1,0,0,0,d,0).\tag{9}$$

This is one legal operation. It does not assign an exact value to C0.

## 6. Complete Cgap proof, with the actual d=1 induction base

Only for the induction base, define the same literal composition at
d=1. It satisfies

$$C_1=(1,1,0,0,1,1,1)\cong(1,1,1,3,1),\qquad G(C_1)=1.$$

Its word is `ENENNNENENEN`; the reversed and exchanged word is
`ENENENEEENEN`. This is precisely the accepted Three theorem at t=3,
not an extrapolation of C's still-to-be-proved odd-d statement.

For every odd d>=3, C has five positive coordinates, six adjacent
merges and drop: twelve raw operations and ten distinct children.
The sole duplicate group is M23=M34=M45.

| Operation(s) | Exact child | State | Why its value is not one |
|---|---|---:|---|
| D1 | (1,0,0,1,d,1) | 2 | P, value 0 |
| D2 | (1,0,0,0,1,d,1) | 5 | D1 and leading trimming reaches OldK=(1,d,1), value 1 |
| D5 | (1,1,0,0,0,d,1) | 12 | D7 reaches N_d, value 1 by (8) |
| D6 | (1,1,0,0,1,d-1,1) | 12 | D6 reaches C_(d-2), value 1 by induction |
| D7 | C0_d=(1,1,0,0,1,d,0) | 12 | D5 reaches N_d, value 1 by (8) |
| M12 | (2,0,0,1,d,1) | 5 | M45 reaches (2,0,0,d+1,1), value 1 by EvenL |
| M23,M34,M45 | (1,1,0,1,d,1) | 12 | Exactly 2 by MergeTwo |
| M56 | (1,1,0,0,d+1,1) | 5 | D2 reaches F3(d+1)=(1,0,0,0,d+1,1), value 1 by (4) |
| M67 | (1,1,0,0,1,d+1) | 12 | M56 reaches (1,1,0,0,d+2), value 1 by Crow |
| drop | (1,1,0,0,1,d) | 14 | P, value 0 |

Induct on (d-1)/2 using the displayed d=1 base. All new supports in
Sections 2-5 are already proved and do not use C. The only C call is
the central row's one-step reply at parameter d-2. At d=3 the child
has central coordinate 2 and decrements to the actual C1. Thus every
induction call is legal and strictly smaller.

The EvenL parameter is d+1>=4; the F3 parameter is the same even
integer. The Crow parameter d+2 is positive odd. Each zero row has its
own profile in Section 7. There are zero options and no one-valued
options, so the complete mex is one. This proves (1).

In particular, the formerly rejected candidate `X=(2,0,0,1,d,1)`
and the merged value-two child are treated correctly: neither supplies
a value-one reply from C. They are rows to be excluded from one in
C's own mex proof.

## 7. Finite-state identities and exact collisions

Every variable row below has canonical word `u E^(d+b) v`.
The columns record

$$q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).$$

Since every odd d>=3 has form 3+2k with k>=0, the EE identity proves
the state on the **entire** domain. It is not a parameter sample.
Repeated references identify identical literal children in different
named tables. Fixed rows are read directly.

| Row(s) | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| J D1; L D1 | ENNNN | 7 | 3 | 8 | N | 5 |
| J D5 | EENNNN | 2 | 2 | 2 | N | 5 |
| J zero merges | EENNN | 5 | 3 | 8 | N | 5 |
| L D2 | ENNNNN | 3 | 3 | 11 | N | 14 |
| L D6 | ENENNNN | 13 | 2 | 12 | N | 9 |
| L M12; K last | EENNNN | 2 | 3 | 4 | N | 8 |
| L zero merges | ENENNN | 10 | 3 | 4 | N | 8 |
| K D1; N D1 | ENNNN | 7 | 3 | 8 | NN | 2 |
| K D5 | EENNNN | 2 | 2 | 2 | NN | 2 |
| K zero merges | EENNN | 5 | 3 | 8 | NN | 2 |
| N D2 | ENNNNN | 3 | 3 | 11 | NN | 12 |
| N D6 | ENENNNN | 13 | 2 | 12 | NN | 12 |
| N M12 | EENNNN | 2 | 3 | 4 | NN | 5 |
| N zero merges | ENENNN | 10 | 3 | 4 | NN | 5 |
| N last | ENENNNN | 13 | 3 | 15 | N | 12 |
| C D1 | ENNNEN | 10 | 3 | 4 | NEN | 2 |
| C D2 | ENNNNEN | 5 | 3 | 8 | NEN | 5 |
| C D5 | ENENNNN | 13 | 3 | 15 | NEN | 12 |
| C D6 | ENENNNEN | 3 | 2 | 9 | NEN | 12 |
| C D7 | ENENNNEN | 3 | 3 | 11 | NN | 12 |
| C M12 | EENNNEN | 5 | 3 | 8 | NEN | 5 |
| C zero merges | ENENNEN | 12 | 3 | 15 | NEN | 12 |
| C M56 | ENENNN | 10 | 4 | 2 | NEN | 5 |
| C M67 | ENENNNEN | 3 | 4 | 9 | N | 12 |
| C drop | ENENNNEN | 3 | 3 | 11 | N | 14 |

J's fixed drop has word `EENNNN`, state 2. L's fixed drop has word
`ENENNNN`, state 13; its positive value is supplied by the conjugation,
not by that rejecting state.

All variable coordinates are affine in d. For every pair of distinct
displayed rows, equality requires equal length and all coordinate
equations `(a_i-a'_i)d+(b_i-b'_i)=0` simultaneously. The fresh author
bookkeeping solves these exact equations over odd d>=3. The five
promoted tables J,L,K,N,C have respectively 6,15,6,15,45 such pairs,
87 in total, and no additional collision. The grouped labels above
are exactly all raw-operation duplicates. In particular there is no
new collision at d=3. The four fixed conjugations are literal finite
word identities, separately checked in the retained author source.

## 8. Consequence for A and precise scope

For `A_d=(1,1,0,1,1,d,1)`, the following three actual operations give
values zero, one and two:

| Move | Exact target | Value |
|---|---|---:|
| D6 | (1,1,0,1,1,d-1,1) | 0; published D4 reduction Section 8, full-domain state 14 |
| D4 | C_d=(1,1,0,0,1,d,1) | 1 by (1) |
| drop | (1,1,0,1,1,d) | 2 by OldB |

Therefore the mex of A's full option set is at least 3, proving (2).
No assertion about any other option is needed for this lower bound.
In particular A=1 is refuted independently of any Bgap value, and A
cannot serve as the proposed value-one reply from the two larger
endpoint children in the published D4 reduction.

This does not settle original D4 by a different route. The present
author stops at this finite obstruction rather than assigning values
to H or R.

## 9. Author evidence and unpromoted exploration

The promoted mathematical objects are the complete one-step tables
J,L,K,N,C: 46 raw operations, 30 distinct successor rows, and 87
distinct-row affine pair obligations. The positive dependency order is

`old inputs -> J -> K`, `old inputs + J -> L`,
`companion R4 + old Crect + K + L -> N`, then
`old inputs + published EvenL + companion F3 + N -> C`.

J,L,C each have their own explicit d=1 base and a strictly decreasing
odd-parameter induction. No support depends on the C conclusion.

The first fresh execution also inspected complete C0 and T5 tables,
where `T5=(1,1,1,0,0,1,d,1,0)`. They remain exploration; no positive
value of C0 or T5 is asserted. The final C0 exclusion uses only the
literal edge (9). The observed non-P rows were never assigned positive
values from DFA rejection. The initially intended C0=1 route was
abandoned after the N support showed the opposite exclusion.

`run_01` retains the exact source, stdout, stderr and real exit status
for the named C,C0,T5 inventories. `run_02` retains the corresponding
records for J,L,K,N, ten literal reply identities and four fixed
conjugations. Both mathematical runs returned exit 0. These are author
bookkeeping records, not independent review grades.

Only newly written symbolic one-step inventories, exact affine
collision equations, finite prefix/seed/EE/tail identities and literal
reply/conjugation checks were executed. The positive proofs are the
explicit mex arguments in this text. No SG evaluator, SG recursion,
recursive game-tree expansion, parameter sweep, old mathematical
program/test/certificate execution, or CI was used. Independent
Reviewer and fresh-context Verifier acceptance must bind this frozen
object and the frozen companion before promotion.

## Appendix. Source byte bindings

| Source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| CRIM4_Q_SECOND_ZERO_LAST_REPLY.md | ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd |
| CRIM4_Q_SIX_LEFT_D4_ODD_B.md | 98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f |
| Published CRIM4_Q_ORIGINAL_D4_REDUCTION.md at e4f01b6 | e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2 |
| Its separately reviewed frozen mathematical body | c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75 |
| Frozen companion CRIM4_Q_D4_U1_OBSTRUCTION.md | a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02 |
