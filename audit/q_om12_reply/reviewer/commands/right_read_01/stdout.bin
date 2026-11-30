# Q: two right-side value-one replies for the O-M12 child

**Author mathematical manuscript.** Accepted-source checkpoint:
`30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
Independent review and fresh verification are required before acceptance.
All move indices are local to the complete tuple displayed beside them.

For every odd d>=3, define the two supports

\[
\mathcal R_d=(2,0,0,1,d,0,0),\qquad
\mathcal U_d=(2,1,0,0,1,d,0,0).
\]

We prove

\[
\boxed{G(\mathcal R_d)=G(\mathcal U_d)=1\quad(d\ge3\text{ odd}).}\tag{1}
\]

The symbols here are local names for these exact tuples, not the older
short R, original-D4 R, or other U families in the repository. The result
gives an actual one-step value-one reply from

\[
E_d=(2,1,0,0,1,d,0,1)
\xrightarrow{D8}\mathcal U_d.
\tag{2}
\]

A second right-side reply needs only an already accepted theorem:

\[
F_c=(2,1,0,0,1,c,1)
\xrightarrow{M56}(2,1,0,0,c+1,1),\qquad c\ge4\text{ even}.
\tag{3}
\]

Its target has value one. Thus E_d and F_c both avoid one on precisely
these domains. In the complete table of
`P_d=(2,1,0,0,1,d,1,1)`, they are the D7 and M67 children,
respectively, with c=d+1 in the latter. This note alone does not assign
P a value or close O-M12; its other children remain a separate obligation.

## 1. Exact inputs

The game rules are `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement any positive coordinate, trimming only newly leading zeros;
merge adjacent coordinates by their sum; or drop the final coordinate.
Internal and terminal zero increments are retained.

For zero values we use the accepted 17-state DFA from
`crim4_family_automaton_check.py`, initial state 0, E/N columns,
accepting states `{0,1,2,4,10,14,16}`. Only its literal transition and
accepting-state data are used; no old program is executed. Rejecting
states provide no positive-value conclusion.

The sole imported positive theorem is

\[
G(2,1,0,0,t,1)=1\qquad(t\ge3\text{ odd}),\tag{Wj}
\]

from `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 4.2 and equation (4).
It is used in (3) at t=c+1>=5. There is no extension of that contract
to even t or to t=1. The two new support proofs need only Game/DFA;
they do not depend on Wj, P, O, or another unproved parent.

## 2. The complete all-P table for the shorter support

For `R=(2,0,0,1,d,0,0)`, there are three positive-coordinate decrements,
six adjacent merges and drop: ten operations, six distinct children.

| R operation(s) | Complete child | Final DFA state | Value |
|---|---|---:|---:|
| D1 | (1,0,0,1,d,0,0) | 2 | 0 |
| D4 | (2,0,0,0,d,0,0) | 2 | 0 |
| D5 | (2,0,0,1,d-1,0,0) | 2 | 0 |
| M12,M23,M34 | (2,0,1,d,0,0) | 2 | 0 |
| M45 | (2,0,0,d+1,0,0) | 2 | 0 |
| M56,M67,drop | (2,0,0,1,d,0) | 2 | 0 |

The decrement D1 retains its initial 1; no trimming occurs. The three
operations in the last row each remove exactly one of the two final
zeros. The remaining final zero is retained. Section 4 proves every
zero over the whole odd domain, including d=3. The complete option-value
set is `{0}`, so

\[
\boxed{G(2,0,0,1,d,0,0)=1\quad(d\ge3\text{ odd}).}\tag{4}
\]

## 3. The complete U table and its non-P first decrement

For `U=(2,1,0,0,1,d,0,0)`, there are four positive decrements,
seven adjacent merges and drop: twelve operations, eight children.

| U operation(s) | Complete child | Final DFA state | Why it is not one |
|---|---|---:|---|
| D1 | Z_d=(1,1,0,0,1,d,0,0) | 9 | M12 reaches R_d=(2,0,0,1,d,0,0)=1 by (4) |
| D2 | (2,0,0,0,1,d,0,0) | 2 | P, value 0 |
| D5 | (2,1,0,0,0,d,0,0) | 2 | P, value 0 |
| D6 | (2,1,0,0,1,d-1,0,0) | 2 | P, value 0 |
| M12 | (3,0,0,1,d,0,0) | 2 | P, value 0 |
| M23,M34,M45 | (2,1,0,1,d,0,0) | 2 | P, value 0 |
| M56 | (2,1,0,0,d+1,0,0) | 2 | P, value 0 |
| M67,M78,drop | (2,1,0,0,1,d,0) | 2 | P, value 0 |

U is deliberately **not** claimed to have only P children: Z_d is the
unique non-P row. Its actual first merge is

\[
(1,1,0,0,1,d,0,0)\xrightarrow{M12}(2,0,0,1,d,0,0).
\tag{5}
\]

Since the target has value one by (4), Z_d cannot have value one.
The seven other rows have value zero. Thus zero occurs and every option
avoids one, proving

\[
\boxed{G(2,1,0,0,1,d,0,0)=1\quad(d\ge3\text{ odd}).}\tag{6}
\]

There is no induction here. The order is the complete R proof, then
the single Z-to-R reply, then the complete U proof.

## 4. Whole-domain word identities and row distinctness

Write each child's canonical word as `u E^(d+b) v`, with d=3+2n,
n>=0. In the table, q is the state after u; seed=3+b is the actual
minimum exponent; r is the state after that seed; and EE(r) is its
image after one further `EE`. In every row EE(r)=r. The displayed
suffix v therefore gives the same final state for every n>=0.

### R children

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNEN` | 10 | 3 | 4 | 4 | `NNN` | 2 |
| D4 | `EENNNN` | 2 | 3 | 4 | 4 | `NNN` | 2 |
| D5 | `EENNNEN` | 5 | 2 | 5 | 5 | `NNN` | 2 |
| M12,M23,M34 | `EENNEN` | 8 | 3 | 5 | 5 | `NNN` | 2 |
| M45 | `EENNN` | 5 | 4 | 5 | 5 | `NNN` | 2 |
| M56,M67,drop | `EENNNEN` | 5 | 3 | 8 | 8 | `NN` | 2 |

### U children

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENENNNEN` | 3 | 3 | 11 | 11 | `NNN` | 9 |
| D2 | `EENNNNEN` | 8 | 3 | 5 | 5 | `NNN` | 2 |
| D5 | `EENENNNN` | 2 | 3 | 4 | 4 | `NNN` | 2 |
| D6 | `EENENNNEN` | 5 | 2 | 5 | 5 | `NNN` | 2 |
| M12 | `EEENNNEN` | 8 | 3 | 5 | 5 | `NNN` | 2 |
| M23,M34,M45 | `EENENNEN` | 8 | 3 | 5 | 5 | `NNN` | 2 |
| M56 | `EENENNN` | 5 | 4 | 5 | 5 | `NNN` | 2 |
| M67,M78,drop | `EENENNNEN` | 5 | 3 | 8 | 8 | `NN` | 2 |

The minimum exponents 2, 3 and 4 are all valid at d=3; no value theorem
is applied at parameter zero or one. All fourteen profiles are exact
infinite-domain identities, not a finite list of evaluated d values.

The displayed duplicate groups are full tuple identities. Distinct rows
of different lengths cannot coincide. For each pair of rows of the same
length, equating all affine coordinates gives either an inconsistent
equation or an integer outside the stated domain. Checking the 15 pairs
in R and the 28 pairs in U gives no additional collision, including at
d=3. The raw operation and row totals are 22 and 14, respectively; the
latter is a sum within the two tables, not a global count of positions.

## 5. The two actual right-side replies and exact scope

In E_d=(2,1,0,0,1,d,0,1), D8 decreases its final positive 1 to zero,
giving exactly U_d. Equation (6) therefore gives

\[
G(E_d)\ne1\quad(d\ge3\text{ odd}).\tag{7}
\]

In F_c=(2,1,0,0,1,c,1), M56 merges its fifth coordinate 1 with
its sixth coordinate c. The target is exactly `(2,1,0,0,c+1,1)`.
For even c>=4, the new parameter c+1 is odd and at least 5, within
the Wj contract. Hence

\[
G(F_c)\ne1\quad(c\ge4\text{ even}).\tag{8}
\]

For the intended parent P_d=(2,1,0,0,1,d,1,1), its own D7 gives
E_d, and its M67 gives F_(d+1). The least d=3 maps to c=4 and
then to Wj_5 in (3). The operations in (2), (3), and (5) are each
single moves from their displayed source. Only (7) and (8) are claimed
for E and F; neither is assigned an exact positive value here.

These two exclusions are ingredients for a separate full P mex proof.
No exact P value, O-M12 closure, O equality, original-parent equality,
general Q theorem, or staircase theorem follows from this note alone.

## 6. Source bytes and author bookkeeping

The accepted inputs were read with `git show` at the stated checkpoint.

| research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| crim4_family_automaton_check.py | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |

The author's named one-layer bookkeeping checks the 22 operations,
14 displayed rows, all 43 row pairs, 14 DFA profiles, the three proof
reply edges, and the two parent-identification edges. It records the
single Wj substitution with its parity and lower bound. Such author
observations are not independent acceptance. The mathematical argument
is the complete mex reasoning and exact source contract given above.

No SG evaluator, recursive game tree, parameter sweep, old mathematical
checker, or CI is executed. No arbitrary positive-value prefix lift is
assumed. The initial exploratory E/F inventories are not added to this
manuscript's table denominators.
