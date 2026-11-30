# Q: a terminal-two obstruction for the local O-D2 third decrement

**Author mathematical manuscript; independent review and fresh verification
are separate.** Fixed accepted repository input:
`ad41ccec394051a4014da064dd8f3180041d728f`.

For every odd d>=3 define the complete source positions

$$A_d=(1,0,1,0,0,1,d,1,1),\qquad
C_d=(1,0,0,0,0,1,d,1,1),\qquad
J_d=(1,0,0,0,0,1,d,2).$$

A is the local D2 child of O_d=(1,1,1,0,0,1,d,1,1).
The indices in this note are local to the full tuple beside them.
We prove

$$\boxed{G(J_d)=2,\qquad G(C_d)\ne2\quad(d\ge3\text{ odd}).}\tag{1}$$

The actual edges are A_d --D3--> C_d and C_d --M89--> J_d.
Thus C cannot be a value-two reply from A. This is an obstruction
to this candidate, not a proof that A avoids two. It closes no O row
and assigns no exact value to A or C.

## 1. Exact accepted inputs

The game rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement a positive coordinate, trimming only newly leading zeros;
merge an adjacent pair; or delete the last coordinate. All internal
and terminal zeros remain.

Zero assertions use the accepted literal 17-state DFA in
`crim4_family_automaton_check.py`, with initial state 0, E/N columns,
and accepting set {0,1,2,4,10,14,16}. Its literal table is read as
data; the old program is not executed. Rejection supplies no exact
positive value.

Only three old positive contracts are used:

| Name here | Complete accepted value | Exact source and domain |
|---|---|---|
| BareTwo(t) | G(t,2)=2 | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.4, first paragraph; odd t>=3 |
| EvenA(c) | G(1,0,0,0,0,c,2)=1 | `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 3, equation (3); even c>=2 |
| OldE(t) | G(1,0,0,0,1,t)=2 | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, Section 2, equation (3); positive odd t |

The uses are t=d for BareTwo, c=d+1 for EvenA, and t=d or d+2
for OldE. Thus the actual minimum calls are BareTwo(3), EvenA(4),
OldE(3) and OldE(5). The larger old domain of EvenA is not needed
at c=2 here. No new theorem for a four-zero row, no smaller J,
and no current A/O value is a premise.

The accepted theorem OldE concerns exactly three zeros before its
isolated 1. It is reached below by a legal merge that removes one
zero from a displayed four-zero source. Positive values are not
transferred by resemblance between zero blocks.

## 2. Complete terminal-two table

J has positive coordinates 1,6,7,8, seven adjacent pairs, and a
last coordinate. These give twelve raw operations and eight
distinct children.

| J operation(s) | Complete child | Exact value or actual reply excluding two |
|---|---|---|
| D1, leading trim | (1,d,2) | Its D1 reaches (d,2)=2 by BareTwo(d) |
| D6 | (1,0,0,0,0,0,d,2) | P, value 0 |
| D7 | (1,0,0,0,0,1,d-1,2) | P, value 0 |
| D8 | (1,0,0,0,0,1,d,1) | P, value 0 |
| M12,M23,M34,M45,M56 | (1,0,0,0,1,d,2) | P, value 0 |
| M67 | (1,0,0,0,0,d+1,2) | Exactly 1 by EvenA(d+1) |
| M78 | (1,0,0,0,0,1,d+2) | Its M12 reaches OldE(d+2)=(1,0,0,0,1,d+2)=2 |
| drop | (1,0,0,0,0,1,d) | Its M12 reaches OldE(d)=(1,0,0,0,1,d)=2 |

The first J decrement removes its initial 1 and all four newly
leading zeros, leaving exactly (1,d,2). The further D1 displayed
in that row starts from this child, leaving (d,2). These are two
different moves at two different sources; only the latter supplies
the child's exclusion from two.

In the last two rows, M12 merges the first 1 and the following
zero. Exactly three zeros remain before the isolated 1, so the
target is literally the OldE tuple. The final parameter remains
d+2 or d. The M67 row instead merges J's isolated 1 with d,
giving the even value-one target EvenA(d+1).

Section 3 gives whole-domain zero identities for the four P rows.
The complete table therefore supplies zero and one. The three
other children have actual value-two options, so cannot have value
two themselves. Every child is covered, proving the complete mex

$$G(J_d)=2\qquad(d\ge3\text{ odd}).\tag{2}$$

This is a direct complete proof for each parameter, with no
induction and no asserted J1 value.

## 3. Literal word identities and complete distinctness

Write d=3+2n, n>=0, and each child word as u E^(d+b) v.
The table records q=delta(0,u), the actual minimum exponent 3+b,
the resulting seed r, EE(r), and delta(r,v). Every seed is
EE-fixed, so the identity holds throughout odd d>=3.

| J operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | EN | 3 | 3 | 11 | 11 | NEEN | 12 |
| D6 | ENNNNNN | 7 | 3 | 8 | 8 | NEEN | 2 |
| D7 | ENNNNNEN | 10 | 2 | 2 | 2 | NEEN | 2 |
| D8 | ENNNNNEN | 10 | 3 | 4 | 4 | NEN | 2 |
| M12,M23,M34,M45,M56 | ENNNNEN | 5 | 3 | 8 | 8 | NEEN | 2 |
| M67 | ENNNNN | 3 | 4 | 9 | 9 | NEEN | 9 |
| M78 | ENNNNNEN | 10 | 5 | 4 | 4 | N | 8 |
| drop | ENNNNNEN | 10 | 3 | 4 | 4 | N | 8 |

The central D7 child starts with the real exponent d-1=2 at d=3.
Its zero value is directly covered by that seed and EE identity.
The rejecting M67 state 9 is not a value-one certificate; its
exact one comes from EvenA on the displayed in-range substitution.

The five zero-block merges are precisely the duplicate group.
All other row pairs are distinct over the full odd domain. The
D1 row has length three; the other decrement rows have length
eight and differ at coordinate 6 or the last coordinate. All
merge/drop rows have length seven. The zero-block merge has 1
in coordinate 5, whereas the other three have zero there. M67
has d+1 in coordinate 6, whereas M78 and drop have 1; equality
would require d=0. The latter two have distinct final increments
d+2 and d. Thus all 28 pairs are separated, including d=3.

## 4. Exact obstruction at the A-D3 candidate

Decrementing A's third coordinate 1 creates the four-zero block:

$$A_d=(1,0,1,0,0,1,d,1,1)
\xrightarrow{D3}(1,0,0,0,0,1,d,1,1)=C_d.$$

The two final 1s of C are adjacent, and their merge is

$$C_d\xrightarrow{M89}(1,0,0,0,0,1,d,2)=J_d.$$

By (2), this is an actual value-two option of C. Hence G(C_d)!=2,
proving (1). It rules out this proposed value-two response from
A. The two-edge chain A -> C -> J is not a single A option.

For the complete record of the explicitly investigated candidate,
C has five positive decrements, eight adjacent merges and drop:
fourteen raw operations and ten distinct children.

| C operation(s) | Complete child | DFA final state |
|---|---|---:|
| D1, leading trim | (1,d,1,1) | 14 |
| D6 | (1,0,0,0,0,0,d,1,1) | 5 |
| D7 | (1,0,0,0,0,1,d-1,1,1) | 5 |
| D8 | (1,0,0,0,0,1,d,0,1) | 5 |
| D9 | (1,0,0,0,0,1,d,1,0) | 5 |
| M12,M23,M34,M45,M56 | (1,0,0,0,1,d,1,1) | 5 |
| M67 | (1,0,0,0,0,d+1,1,1) | 12 |
| M78 | (1,0,0,0,0,1,d+1,1) | 5 |
| M89 | J_d=(1,0,0,0,0,1,d,2) | 5 |
| drop | (1,0,0,0,0,1,d,1) | 2 |

The first and last rows have value zero. The M89 row has value
two by the complete new J proof. No positive values are assigned
to the other seven rows from their rejecting states, and no exact
C value is inferred from this inventory.

Its literal whole-domain profiles use the same d=3+2n convention:

| C operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | EN | 3 | 3 | 11 | 11 | NENEN | 14 |
| D6 | ENNNNNN | 7 | 3 | 8 | 8 | NENEN | 5 |
| D7 | ENNNNNEN | 10 | 2 | 2 | 2 | NENEN | 5 |
| D8 | ENNNNNEN | 10 | 3 | 4 | 4 | NNEN | 5 |
| D9 | ENNNNNEN | 10 | 3 | 4 | 4 | NENN | 5 |
| M12,M23,M34,M45,M56 | ENNNNEN | 5 | 3 | 8 | 8 | NENEN | 5 |
| M67 | ENNNNN | 3 | 4 | 9 | 9 | NENEN | 12 |
| M78 | ENNNNNEN | 10 | 4 | 2 | 2 | NEN | 5 |
| M89 | ENNNNNEN | 10 | 3 | 4 | 4 | NEEN | 5 |
| drop | ENNNNNEN | 10 | 3 | 4 | 4 | NEN | 2 |

The same complete coordinate comparison excludes all 45 further
row pairs. Different lengths first separate D1, other decrements,
and shorter rows. Within equal lengths, the decrements differ at
coordinate 6,7,8 or 9. The zero-merge row differs at coordinate 5
from the other short rows. Equality with the M67 row would require
d=0; the remaining rows differ in coordinate 7 or 8. No extra
collision occurs at d=3.

## 5. Scope and proof-object accounting

There is one new exact positive-value family J=2 and one consequence
C!=2, both only for odd d>=3. The proof of J uses exactly three
old positive contracts and three displayed value-two reply edges;
the two source/application edges then identify A-D3 and exclude C.
There is no dependency on any newly proposed four-zero row value,
current sibling manuscript, or future A/O equality.

The complete J proof contributes one table, 12 raw operations,
8 distinct rows, 28 full-domain pair comparisons, 8 child EE
profiles and one complete mex. The C candidate inventory contributes
one further complete table, 14 raw operations, 10 distinct rows,
45 pair comparisons and 10 child EE profiles, but no additional
mex or exact positive value. The combined bookkeeping is thus
2 tables, 26 raw operations, 18 within-table rows, 73 affine
pairs and 18 child profiles, with 5 specified edges. Rows are
counted within their tables, not as globally unique positions.

The earlier B=(1,0,1,0,0,0,d,1,1) inspection was stopped after
its exact accepted obstruction was located in
`CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md`, Sections 3-4.
It is not a new theorem, a dependency of this proof, or part of
the counts above. Its author exploration is retained separately.
The already excluded W=2 route is likewise not reopened.

No O no-two row, original-parent row, or general-Q obligation is
closed by this candidate obstruction. The result does not prove
A=2 or A!=2, O=2, original D4, the original-parent equality,
general Q=3 or a staircase formula.

The author's code only reconstructs the two explicitly named
one-layer tables, solves their full-domain affine collisions,
checks literal seed/EE/suffix identities, and checks the five
specified legal edges and exact old-contract substitutions.
No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker/certificate or CI is executed. Author
bookkeeping is not independent mathematical acceptance.

## 6. Fixed source identities

All source bytes are read by git show at the fixed accepted pin.

| Accepted research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md | dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d |
| CRIM4_Q_D4_U2_OBSTRUCTION.md | 20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975 |
