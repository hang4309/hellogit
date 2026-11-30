# Q: two terminal replies and their shorter supports for original D4

**Status:** independently reviewed for the exact support and conditional scopes. See the [D4 review record](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and [current Q Section 28](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#28-original-d4-complete-reductions-and-two-short-gap-conditions-30-november-2026). Original D4 remains open. The frozen mathematical body below is preserved. Earlier five- and three-condition Bgap statements are valid intermediate stages; the [odd-gap supplement](CRIM4_Q_D4_ODD_GAP_REPLIES.md) gives the current two-condition test.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
All parameters in this note are arbitrary odd integers d>=3. Define

$$V_d=(1,0,2,d,1,0),\quad F_d=(3,0,2,d,1,0),$$
$$T^{(2)}_d=(1,0,1,0,1,1,d,1,0),\quad
T^{(56)}_d=(1,1,1,0,2,d,1,0).$$

We prove that each of these four exact families has SG 1. The names
V2,F2,T2,T56 in the tables denote these four families in the same order.
Only T2 and T56 are principal replies: they are reached by decrementing
the final 1 of the local D2 and M56 children of
H_d=(1,1,1,0,1,1,d,1,1), respectively. V2 and F2 are shorter supports.
No value of H_d, its candidate short endpoint, the original parent
X_d(6,2), general Q, or a staircase is assumed or concluded.

## 1. Exact accepted inputs and inference rule

[Game](CRIM4_COMPOSITION_GAME.md), Sections 1-2, supplies positive
coordinate decrement, leading-zero trimming only, adjacent merge and
final-coordinate deletion. Internal and terminal zeros remain.
Operation labels in replies are local to the displayed child.

The only accepted positive theorem used is
[Old Theorem 3](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#33-the-sg-1-lifting-theorem),
with the exact suffix Y_d(1)=(d,1,0) and OAE prefix S2=(1,1)
or S4=(1,1,1,1). These yield

$$G(1,1,d,1,0)=G(1,1,1,1,d,1,0)=1\qquad(d\ge3\text{ odd}).$$

Their words are ENEN and ENEN|ENEN; their top-to-bottom rows and
left-to-right column heights are (2,1) and (4,3,2,1), respectively.
Odd-indexed entries are even. This verifies exactly the OAE condition;
no arbitrary positive-value prefix lift is used.

The fixed DFA has transition columns (E,N), initial state 0 and
accepting states {0,1,2,4,10,14,16}. It is used only to establish P
(value zero). A rejecting state gives no positive nimber. A child
with a displayed SG-1 option cannot have value 1. Thus a complete
table containing a P child and no SG-1 child has mex 1.

## 2. Complete domains, profiles, and collision proof

Each variable tuple has word u E^(d+b) v, with u and v fixed by
that tuple. Its table records q=delta(0,u), r=delta(q,E^(3+b)),
delta(r,EE)=r and the final state delta(r,v). Writing d=3+2k,
for arbitrary integer k>=0, the EE identity proves the state for
the full domain; this is not a parameter sample. The smallest
exponent is 2 at a d-1 coordinate.

The listed operations consist of every positive decrement, every
adjacent merge and final deletion. Grouped labels are identical
affine tuples. For different rows the complete affine equality
equations (a_i-a'_i)d+(b_i-b'_i)=0 have no common odd solution
d>=3. This was solved for all 188 distinct-row pairs: 28 for
V2, 28 for F2, 66 for T2 and 66 for T56. In T56 the potential
same-prefix coincidence M56=M67 would require d=0, outside the domain.
No additional collision occurs at d=3.

The dependency order is OldS2/OldS4, then V2 and F2, then T2 and
T56. No induction is needed. Each row's actual one-move reply is
checked below, before any larger family uses its value.

## 3. V2: `(1,0,2,d,1,0)`

10 raw operations, 8 distinct children: 7 P and 1 N.

| Operation(s) | Exact child | State | Exact SG-1 reply / value |
|---|---|---:|---|
| D1 | `(2,d,1,0)` | 2 | P, hence value 0 |
| D3 | `(1,0,1,d,1,0)` | 2 | P, hence value 0 |
| D4 | `(1,0,2,d-1,1,0)` | 2 | P, hence value 0 |
| D5 | `(1,0,2,d,0,0)` | 2 | P, hence value 0 |
| M12, M23 | `(1,2,d,1,0)` | 9 | D2 to OldS2 |
| M34 | `(1,0,d+2,1,0)` | 2 | P, hence value 0 |
| M45 | `(1,0,2,d+1,0)` | 2 | P, hence value 0 |
| M56, drop | `(1,0,2,d,1)` | 2 | P, hence value 0 |

The complete table contains a zero option and excludes value one from every option. Its mex is one.

| Operation(s) | Fixed prefix u | q | 3+b | r and delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EEN` | 5 | 3 | 8 | `NENN` | 2 |
| D3 | `ENNEN` | 5 | 3 | 8 | `NENN` | 2 |
| D4 | `ENNEEN` | 2 | 2 | 2 | `NENN` | 2 |
| D5 | `ENNEEN` | 2 | 3 | 4 | `NNN` | 2 |
| M12, M23 | `ENEEN` | 12 | 3 | 15 | `NENN` | 9 |
| M34 | `ENN` | 7 | 5 | 8 | `NENN` | 2 |
| M45 | `ENNEEN` | 2 | 4 | 2 | `NN` | 2 |
| M56, drop | `ENNEEN` | 2 | 3 | 4 | `NEN` | 2 |

## 4. F2: `(3,0,2,d,1,0)`

10 raw operations, 8 distinct children: 8 P and 0 N.

| Operation(s) | Exact child | State | Exact SG-1 reply / value |
|---|---|---:|---|
| D1 | `(2,0,2,d,1,0)` | 2 | P, hence value 0 |
| D3 | `(3,0,1,d,1,0)` | 2 | P, hence value 0 |
| D4 | `(3,0,2,d-1,1,0)` | 2 | P, hence value 0 |
| D5 | `(3,0,2,d,0,0)` | 2 | P, hence value 0 |
| M12, M23 | `(3,2,d,1,0)` | 2 | P, hence value 0 |
| M34 | `(3,0,d+2,1,0)` | 2 | P, hence value 0 |
| M45 | `(3,0,2,d+1,0)` | 2 | P, hence value 0 |
| M56, drop | `(3,0,2,d,1)` | 2 | P, hence value 0 |

The complete table contains a zero option and excludes value one from every option. Its mex is one.

| Operation(s) | Fixed prefix u | q | 3+b | r and delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNEEN` | 5 | 3 | 8 | `NENN` | 2 |
| D3 | `EEENNEN` | 5 | 3 | 8 | `NENN` | 2 |
| D4 | `EEENNEEN` | 2 | 2 | 2 | `NENN` | 2 |
| D5 | `EEENNEEN` | 2 | 3 | 4 | `NNN` | 2 |
| M12, M23 | `EEENEEN` | 5 | 3 | 8 | `NENN` | 2 |
| M34 | `EEENN` | 5 | 5 | 8 | `NENN` | 2 |
| M45 | `EEENNEEN` | 2 | 4 | 2 | `NN` | 2 |
| M56, drop | `EEENNEEN` | 2 | 3 | 4 | `NEN` | 2 |

## 5. T2: `(1,0,1,0,1,1,d,1,0)`

15 raw operations, 12 distinct children: 11 P and 1 N.

| Operation(s) | Exact child | State | Exact SG-1 reply / value |
|---|---|---:|---|
| D1 | `(1,0,1,1,d,1,0)` | 2 | P, hence value 0 |
| D3 | `(1,0,0,0,1,1,d,1,0)` | 2 | P, hence value 0 |
| D5 | `(1,0,1,0,0,1,d,1,0)` | 2 | P, hence value 0 |
| D6 | `(1,0,1,0,1,0,d,1,0)` | 2 | P, hence value 0 |
| D7 | `(1,0,1,0,1,1,d-1,1,0)` | 2 | P, hence value 0 |
| D8 | `(1,0,1,0,1,1,d,0,0)` | 2 | P, hence value 0 |
| M12, M23 | `(1,1,0,1,1,d,1,0)` | 9 | M23 to OldS4 |
| M34, M45 | `(1,0,1,1,1,d,1,0)` | 2 | P, hence value 0 |
| M56 | `(1,0,1,0,2,d,1,0)` | 2 | P, hence value 0 |
| M67 | `(1,0,1,0,1,d+1,1,0)` | 2 | P, hence value 0 |
| M78 | `(1,0,1,0,1,1,d+1,0)` | 2 | P, hence value 0 |
| M89, drop | `(1,0,1,0,1,1,d,1)` | 2 | P, hence value 0 |

The complete table contains a zero option and excludes value one from every option. Its mex is one.

| Operation(s) | Fixed prefix u | q | 3+b | r and delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNENEN` | 5 | 3 | 8 | `NENN` | 2 |
| D3 | `ENNNNENEN` | 5 | 3 | 8 | `NENN` | 2 |
| D5 | `ENNENNNEN` | 5 | 3 | 8 | `NENN` | 2 |
| D6 | `ENNENNENN` | 5 | 3 | 8 | `NENN` | 2 |
| D7 | `ENNENNENEN` | 2 | 2 | 2 | `NENN` | 2 |
| D8 | `ENNENNENEN` | 2 | 3 | 4 | `NNN` | 2 |
| M12, M23 | `ENENNENEN` | 12 | 3 | 15 | `NENN` | 9 |
| M34, M45 | `ENNENENEN` | 5 | 3 | 8 | `NENN` | 2 |
| M56 | `ENNENNEEN` | 5 | 3 | 8 | `NENN` | 2 |
| M67 | `ENNENNEN` | 8 | 4 | 8 | `NENN` | 2 |
| M78 | `ENNENNENEN` | 2 | 4 | 2 | `NN` | 2 |
| M89, drop | `ENNENNENEN` | 2 | 3 | 4 | `NEN` | 2 |

## 6. T56: `(1,1,1,0,2,d,1,0)`

14 raw operations, 12 distinct children: 9 P and 3 N.

| Operation(s) | Exact child | State | Exact SG-1 reply / value |
|---|---|---:|---|
| D1 | `(1,1,0,2,d,1,0)` | 12 | D1 to V2 |
| D2 | `(1,0,1,0,2,d,1,0)` | 2 | P, hence value 0 |
| D3 | `(1,1,0,0,2,d,1,0)` | 2 | P, hence value 0 |
| D5 | `(1,1,1,0,1,d,1,0)` | 2 | P, hence value 0 |
| D6 | `(1,1,1,0,2,d-1,1,0)` | 2 | P, hence value 0 |
| D7 | `(1,1,1,0,2,d,0,0)` | 2 | P, hence value 0 |
| M12 | `(2,1,0,2,d,1,0)` | 2 | P, hence value 0 |
| M23 | `(1,2,0,2,d,1,0)` | 9 | M12 to F2 |
| M34, M45 | `(1,1,1,2,d,1,0)` | 9 | D4 to OldS4 |
| M56 | `(1,1,1,0,d+2,1,0)` | 2 | P, hence value 0 |
| M67 | `(1,1,1,0,2,d+1,0)` | 2 | P, hence value 0 |
| M78, drop | `(1,1,1,0,2,d,1)` | 2 | P, hence value 0 |

The complete table contains a zero option and excludes value one from every option. Its mex is one.

| Operation(s) | Fixed prefix u | q | 3+b | r and delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNEEN` | 9 | 3 | 11 | `NENN` | 12 |
| D2 | `ENNENNEEN` | 5 | 3 | 8 | `NENN` | 2 |
| D3 | `ENENNNEEN` | 5 | 3 | 8 | `NENN` | 2 |
| D5 | `ENENENNEN` | 5 | 3 | 8 | `NENN` | 2 |
| D6 | `ENENENNEEN` | 2 | 2 | 2 | `NENN` | 2 |
| D7 | `ENENENNEEN` | 2 | 3 | 4 | `NNN` | 2 |
| M12 | `EENENNEEN` | 5 | 3 | 8 | `NENN` | 2 |
| M23 | `ENEENNEEN` | 12 | 3 | 15 | `NENN` | 9 |
| M34, M45 | `ENENENEEN` | 12 | 3 | 15 | `NENN` | 9 |
| M56 | `ENENENN` | 7 | 5 | 8 | `NENN` | 2 |
| M67 | `ENENENNEEN` | 2 | 4 | 2 | `NN` | 2 |
| M78, drop | `ENENENNEEN` | 2 | 3 | 4 | `NEN` | 2 |

## 7. Legal reply details and boundary

For V2 the sole N child is (1,2,d,1,0); decrementing its 2 reaches
OldS2. All eight F2 children are P, including the common last merge
and drop child (3,0,2,d,1); the final-N exceptions are therefore
explicitly covered.

For T2 its sole N child is (1,1,0,1,1,d,1,0). M23 merges its
second 1 and the following zero, giving exactly OldS4. In its D1
row both newly leading zeros are trimmed, leaving (1,0,1,1,d,1,0).

T56 has exactly three N children. Its D1 child
(1,1,0,2,d,1,0) decrements its first 1 and trims the leading zero,
reaching V2. Its M23 child (1,2,0,2,d,1,0) merges the initial
1+2 to F2. Its common M34/M45 child (1,1,1,2,d,1,0)
decrements the 2 to reach OldS4. Every reply is one legal operation.

All Old calls use the same odd d>=3, including d=3. No old
c>=4 theorem is invoked at c=2. The central d-1 children are
proved P by their own full-domain DFA identities. No positive value
for an even family is needed in this proof.

The four tables contain 49 raw operations and 40 distinct successors,
with 35 P rows and exactly five specified SG-1 reply rows. This proves
the four stated SG-1 equalities and only the corresponding two H-row
exclusions of value one. It does not close original D4's exclusion of
value two; that would require a separate complete proof about H.

## 8. Scope of author evidence and unpromoted exploration

The author first inspected T2, T5=(1,1,1,0,0,1,d,1,0), and T56.
T5's table has four N rows and was not proved. A subsequent named
one-step inspection considered V0=(1,0,0,1,d,1,0),
F0=(2,0,0,0,1,d,1,0), F1=(3,0,0,1,d,1,0), and
E=(2,1,0,0,d+1,1,0), as well as the used V2 and F2.
No positive value is asserted for V0,F0,F1,E or T5. They are not
dependencies of any theorem in this manuscript. The initial idea
that these candidate short supports might all be all-P was rejected
by their actual non-P terminal or merge rows.

The recorded scripts enumerate only explicitly named one-step tables,
solve affine collisions, and verify literal finite-state identities.
The final author assembly reuses those archived inventories and
checks only the five specified replies and the two OAE prefixes.
It is not an independent grade. There is no SG evaluation, SG
recursion, game-tree expansion, parameter sweep, old program/test
execution or CI run. Every actual execution, including any failure,
is retained. Independent mathematical review is required before
publication promotes any of the four equalities.

### Accepted source hashes

| Path | SHA-256 |
|---|---|

| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
