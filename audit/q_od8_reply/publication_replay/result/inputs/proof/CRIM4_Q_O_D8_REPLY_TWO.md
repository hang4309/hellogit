# Q: a complete value-two reply closes O's local D8 row

**Author mathematical manuscript, frozen for independent review.**
Accepted-source input: e223fab2ac62853f5fba48fcc040e4f5ea14294a.

For every odd d>=3 define the three complete positions

\[
O_d=(1,1,1,0,0,1,d,1,1),\qquad
S_d=(1,1,1,0,0,1,d,0,1),\qquad
E_d=(2,1,0,0,1,d,0,1).
\]

We prove

\[
\boxed{G(E_d)=2,\qquad G(S_d)\ne2\quad(d\ge3\text{ odd}).}\tag{1}
\]

The actual edges are O_d --D8--> S_d and S_d --M12--> E_d.
Thus precisely O's local D8 row is newly closed. No exact value of S
or O is asserted. The noncentral O obligations at the fixed input
reduce from D2,D8,M89 to D2,M89.

## 1. Inputs and dependency order

All move indices are local to the complete tuple beside them.
Game is CRIM4_COMPOSITION_GAME.md, Sections 1-2: decrement a positive
increment, trim only newly leading zeros, merge an adjacent pair,
or delete the last increment. Internal and terminal zeros remain.

Zero assertions use only the accepted literal 17-state DFA in
crim4_family_automaton_check.py, initial state 0, E/N columns and
accepting set {0,1,2,4,10,14,16}. That old program is not executed,
and rejection never supplies an exact positive value.

The three new mathematical companions are:

| Companion | Full imported value and domain | Frozen SHA-256 |
|---|---|---|
| [Odd middle support](CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md) | G(F_d)=2, F_d=(2,1,0,0,d,0,1), odd d>=3 | c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405 |
| [Even left reply](CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md) | G(R_c)=2, R_c=(2,0,0,0,c,0,1), even c>=4 | a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4 |
| [Three-zero reply](CRIM4_Q_O_D8_THREE_ZERO_REPLY.md) | G(V_d)=2, V_d=(3,0,0,0,d,0,1), odd d>=3, with its separately proved R2 boundary | 742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd |

Each companion must pass independent acceptance before its value is
used to accept this main theorem. The V proof depends on R-even at
even d-1>=4 and on its separate exact R2 at d=3. F has its own
terminal-one support and the separately accepted CF2 endpoint.
None of these proofs assumes E, S, O, or a parent equality.

Three previously accepted positive contracts are used directly here:

| Contract | Complete tuple and value | Source and exact domain |
|---|---|---|
| CF_c | G(1,1,0,0,c,0,1)=2 | CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md, Part I Section 7; even c>=4 |
| U_d | G(2,1,0,0,1,d,0,0)=1 | CRIM4_Q_O_M12_RIGHT_SUPPORT.md, Section 3, equation (6); odd d>=3 |
| B_d | G(2,1,0,0,1,d)=2 | CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md, Section 4 and equation (1); odd d>=3 |

The current parent scope comes from the fixed input's
[Q Section 34](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#34-the-local-o-m12-child-has-value-one-1-december-2026)
and CRIM4_Q_D4_O_TWO_REDUCTION.md, including its actual O1=2 and
conditional central response. Previously closed rows are accepted
inputs; this note adds only the single O-D8 exclusion.

## 2. Complete legal successors of E

E_d has five positive-coordinate decrements, seven adjacent merges,
and drop: thirteen raw operations and ten distinct children.

| E operation(s) | Complete child | DFA final state | Complete exclusion of value two |
|---|---|---:|---|
| D1 | (1,1,0,0,1,d,0,1) | 12 | M56 reaches CF_(d+1)=(1,1,0,0,d+1,0,1)=2 |
| D2 | (2,0,0,0,1,d,0,1) | 5 | M56 reaches R_(d+1)=(2,0,0,0,d+1,0,1)=2 |
| D5 | (2,1,0,0,0,d,0,1) | 5 | M12 reaches V_d=(3,0,0,0,d,0,1)=2 |
| D6 | (2,1,0,0,1,d-1,0,1) | 5 | M56 reaches F_d=(2,1,0,0,d,0,1)=2 |
| D8 | (2,1,0,0,1,d,0,0) | 5 | Exactly 1 by the old U_d contract |
| M12 | (3,0,0,1,d,0,1) | 5 | D4 reaches V_d=(3,0,0,0,d,0,1)=2 |
| M23,M34,M45 | (2,1,0,1,d,0,1) | 5 | D4 reaches F_d=(2,1,0,0,d,0,1)=2 |
| M56 | (2,1,0,0,d+1,0,1) | 5 | D1 reaches CF_(d+1)=(1,1,0,0,d+1,0,1)=2 |
| M67,M78 | (2,1,0,0,1,d,1) | 5 | drop reaches B_d=(2,1,0,0,1,d)=2 |
| drop | (2,1,0,0,1,d,0) | 2 | Exactly 0 by DFA |

The eight displayed replies start at E's children. Each is a single
legal move; they are not direct value-two options of E.

In particular, the central D6 child's M56 merges 1 with d-1, so its
target parameter is d, not d-1 or d+1. The zero-merge child's D4
deletes its isolated 1 and retains that coordinate as zero. The
M12 child's D4 does the same in its shorter tuple.

For D1, D2 and M56, the new even parameter d+1 is at least four.
The smallest calls are therefore CF4 and R4. The F, V, U and B
calls all keep the original odd d>=3. F3 and V3 are available only
because their companion proofs handle their actual CF2/R2 boundaries.

## 3. Exact word identities and all-domain row separation

Write d=3+2n, n>=0. Each row word is u E^(d+b) v. The table records
q=delta(0,u), the actual least exponent 3+b, r after that exponent,
EE(r), and the final state after v. Every seed r is EE-fixed.

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENENNNEN | 3 | 3 | 11 | 11 | NNEN | 12 |
| D2 | EENNNNEN | 8 | 3 | 5 | 5 | NNEN | 5 |
| D5 | EENENNNN | 2 | 3 | 4 | 4 | NNEN | 5 |
| D6 | EENENNNEN | 5 | 2 | 5 | 5 | NNEN | 5 |
| D8 | EENENNNEN | 5 | 3 | 8 | 8 | NNN | 5 |
| M12 | EEENNNEN | 8 | 3 | 5 | 5 | NNEN | 5 |
| M23,M34,M45 | EENENNEN | 8 | 3 | 5 | 5 | NNEN | 5 |
| M56 | EENENNN | 5 | 4 | 5 | 5 | NNEN | 5 |
| M67,M78 | EENENNNEN | 5 | 3 | 8 | 8 | NEN | 5 |
| drop | EENENNNEN | 5 | 3 | 8 | 8 | NN | 2 |

The final zero of the drop child is retained, and its word ends NN.
Its accepting state 2 holds over the entire odd domain. The D8 child
ends NNN and has rejecting state 5; its value one is supplied by the
old exact U theorem, not by that rejecting state.

M23=M34=M45 and M67=M78 are the complete duplicate groups.
For the remaining 45 unordered row pairs, unequal lengths separate
different-size tuples. Within equal lengths, the simultaneous affine
coordinate equations have either inconsistent constants, inconsistent
roots, or no root in the odd d>=3 domain. No additional collision
occurs at d=3. Thus the ten displayed rows are the complete distinct
option set at every stated parameter.

## 4. Complete mex, actual O-D8 reply and dependency boundary

The drop row gives zero and D8 gives one. Every other row has a legal
option of value two, so cannot itself have value two. All ten rows
are covered. Hence mex is exactly two:

\[
G(2,1,0,0,1,d,0,1)=2\qquad(d\ge3\text{ odd}).
\]

This strengthens the previously accepted no-one statement for this
exact family by a new complete proof; no implication from no-one
to exact two is assumed.

The actual local edges are

\[
O_d\xrightarrow{D8}S_d
\xrightarrow{M12}E_d.
\]

The second edge merges S's first two 1s into 2. Since its target E
has value two, S itself differs from two. Therefore O's D8 row is
closed. No exact S value is needed.

The acyclic dependence is: old contracts; separately F and R-even;
R2 from old contracts and V from R2/R-even; E from F/R/V and the
three old contracts; finally the single S-to-E reply. There is no
E or O induction and no smaller E premise.

## 5. Exact remaining O criterion

At the fixed input, Q Section 34 leaves exactly D2,D8,M89 as the
universal noncentral O exclusions, plus the separate central child

\[
C_d=(1,1,1,0,0,1,d-1,1,1).
\]

Remove only the newly proved D8 exclusion. The remaining noncentral
children are exactly:

| O operation | Complete child still requiring exclusion of two |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For any fixed odd d>=3, the accepted complete O table and its zero
and one witnesses give

\[
G(O_d)=2
\ \Longleftrightarrow\
G(C_d)\ne2,\quad
G(1,0,1,0,0,1,d,1,1)\ne2,\quad
G(1,1,1,0,0,1,d,2)\ne2.
\tag{4}
\]

There are three pointwise conditions in general. At d=3 the central
child's actual D7 reply reaches O1, whose value two was proved in
the old O reduction; only the two noncentral conditions remain.
For larger d that reply reaches O_(d-2), and its value two must
already be established before the central condition is removed.

Using rank n=(d-3)/2 and the actual O1 base, the all-odd statement
G(O_d)=2 is equivalent to the two universal noncentral exclusions.
This is an equivalence, not a proof of either side.

The original parent X_d(6,2) remains 13/18 closed for odd d>=5:
D3,D4,D5,M23,M45 are still open. At d=3 original D7 is also open,
so the count remains 12/18. O's local D8 is not the original
parent's already closed D8. O=2, original D4, the original-parent
equality, general Q=3 and the staircase formula remain unproved.

## 6. Proof-object accounting and evidence scope

This main proof contributes one complete table: 13 raw operations,
10 distinct rows, 45 whole-domain row pairs, 10 EE profiles, eight
reply edges and the two O/S orientation edges.

Across the four frozen manuscripts the complete new proof objects are:

| Manuscript | Complete tables | Raw operations | Sum of within-table distinct rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Odd middle T/F | 2 | 21 | 14 | 43 | 0 | 14 | 0 |
| Even R | 1 | 10 | 6 | 15 | 0 | 6 | 0 |
| Actual R2 and odd V | 2 | 20 | 12 | 15 | 15 | 6 | 6 |
| Main E | 1 | 13 | 10 | 45 | 0 | 10 | 0 |
| Total | 6 | 64 | 42 | 118 | 15 | 36 | 6 |

The fixed R2 table and its three exact conjugacies are complete
symbolic boundary arguments with old inputs. They are not an SG
recursion or a parameter sweep. There are six complete mex proofs.
Rows are counted within their tables, not as globally unique
positions; the 133 pair comparisons split into 118 affine and 15
fixed comparisons. The unused five-table L=1 exploration is not
part of these manuscripts, their dependencies or these counts.

Independent acceptance must bind the exact manuscript hashes, actual
implementations and real execution evidence. Author checks alone do
not provide independent acceptance. No SG evaluator, recursive game
tree, numerical parameter sweep, old mathematical checker/certificate
or CI is run. The fixed accepted classification and old positive
theorems are inputs, not transitive proofs re-established here.

## 7. Fixed direct-source identities

| Accepted research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_O_M12_RIGHT_SUPPORT.md | 2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b |
| CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md | 75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a |
| CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48 |
| CRIM4_Q_D4_O_TWO_REDUCTION.md | 22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836 |
