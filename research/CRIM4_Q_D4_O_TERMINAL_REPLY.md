# Q: the remaining O child of original D4 has an exact terminal reply

**Status:** independently reviewed and independently verified for the exact stated scope. See the [separate review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). The frozen mathematical body below is preserved. The terminal target has value one and O avoids one for every odd d>=3; O=2 and original D4 remain unproved.

**Fixed accepted input:** `629f24039300527772a9952a8ee9517f85623701`,
branch `crim4-staircase-sg-20261129`. Every imported source was read
with `git show` at this commit and its bytes compared with the working
file. The exact bindings are recorded at the end of this manuscript.

For every odd integer d>=3, define

$$O_d=(1,1,1,0,0,1,d,1,1),\qquad
T_d=(1,1,1,0,0,1,d,1,0).$$

Here T is precisely the previously unresolved T5 candidate in the
accepted original-D4 reduction and terminal-support manuscript. We prove

$$\boxed{G(T_d)=1,\qquad G(O_d)\ne1\quad(d\ge3\text{ odd}).}\tag{1}$$

The actual reply is `O_d --D9--> T_d`. This resolves the O no-one
condition in the complete H table; it does not by itself assign H a
value or resolve original D4's exclusion of two.

## 1. Exact source contracts and proof order

All move indices are local to the displayed composition. The rules from
`CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are positive-coordinate
decrement, trimming only leading zeros; adjacent merge; and deletion of
the final coordinate. Internal and final zeros are retained.

Only the following two accepted positive values are needed:

| Contract | Exact accepted source and domain |
|---|---|
| Cgap | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, (1): G(1,1,0,0,1,d,1)=1 for every odd d>=3. The published file has SHA-256 `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1`. |
| Wj | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 4.2, (4): G(2,1,0,0,d,1)=1 for every odd d>=3. |

Both values are already accepted at the fixed input. Neither proof
depends on O, T, or any new family in this manuscript. In particular the
old Cgap!=1 and A=1 proposals are not assumed: the accepted Cgap=1
theorem supplies exactly one of T's actual replies.

For P positions we use the accepted 17-state DFA, with initial state 0,
transition columns E,N, and accepting states `{0,1,2,4,10,14,16}`.
The literal data were parsed by AST from the pinned
`crim4_family_automaton_check.py`; the old program was never executed.
Rejecting states give no exact positive nimber. A child with a legal
SG-1 option cannot itself have SG 1. Thus a complete table with a zero
option and no one-valued option proves mex one.

The five shorter support families are

$$\begin{aligned}
Z^0_d&=(2,0,0,0,1,d,0),&
Z^1_d&=(3,0,0,1,d,0),\\
F^0_d&=(2,0,0,0,1,d,1,0),&
F^1_d&=(3,0,0,1,d,1,0),\\
E_d&=(2,1,0,0,d+1,1,0).
\end{aligned}$$

Their positive dependency order is

`Game/DFA -> Z0,Z1 -> F0,F1`, independently `Wj -> E`, then
`Cgap + F0 + F1 + E -> T -> O!=1`.

Every arrow used below is one legal move. No induction, parity
extension of a positive theorem, generic prefix lift, or exact value
of a larger parent is needed.

## 2. Two short all-P supports

### 2.1 Z0: `(2,0,0,0,1,d,0)`

There are three positive decrements, six merges and drop: ten raw
operations and six distinct children. Every child is P.

| Operation(s) | Complete child | Final state | Value |
|---|---|---:|---:|
| D1 | (1,0,0,0,1,d,0) | 2 | 0 |
| D5 | (2,0,0,0,0,d,0) | 2 | 0 |
| D6 | (2,0,0,0,1,d-1,0) | 2 | 0 |
| M12,M23,M34,M45 | (2,0,0,1,d,0) | 2 | 0 |
| M56 | (2,0,0,0,d+1,0) | 2 | 0 |
| M67,drop | (2,0,0,0,1,d) | 2 | 0 |

This includes the initial-2 decrement, where an EE protected-ends
argument alone would lose its hypothesis, and both terminal-N
deletions. Their actual DFA identities appear in Section 7. The entire
option-value set is `{0}`, so

$$G(Z^0_d)=1\qquad(d\ge3\text{ odd}).\tag{2}$$

### 2.2 Z1: `(3,0,0,1,d,0)`

Its three decrements, five merges and drop give nine raw operations,
six distinct children, again all P.

| Operation(s) | Complete child | Final state | Value |
|---|---|---:|---:|
| D1 | (2,0,0,1,d,0) | 2 | 0 |
| D4 | (3,0,0,0,d,0) | 2 | 0 |
| D5 | (3,0,0,1,d-1,0) | 2 | 0 |
| M12,M23,M34 | (3,0,1,d,0) | 2 | 0 |
| M45 | (3,0,0,d+1,0) | 2 | 0 |
| M56,drop | (3,0,0,1,d) | 2 | 0 |

The last row is explicitly P; it is not omitted merely because deleting
a final zero changes the ending NN to N. Thus

$$G(Z^1_d)=1\qquad(d\ge3\text{ odd}).\tag{3}$$

## 3. The F0 terminal support

For `F0=(2,0,0,0,1,d,1,0)`, four positive decrements, seven merges
and drop give twelve raw operations and eight distinct children.

| Operation(s) | Complete child | State | Complete exclusion of one |
|---|---|---:|---|
| D1 | (1,0,0,0,1,d,1,0) | 2 | P, value 0 |
| D5 | (2,0,0,0,0,d,1,0) | 2 | P, value 0 |
| D6 | (2,0,0,0,1,d-1,1,0) | 2 | P, value 0 |
| D7 | (2,0,0,0,1,d,0,0) | 2 | P, value 0 |
| M12,M23,M34,M45 | (2,0,0,1,d,1,0) | 2 | P, value 0 |
| M56 | (2,0,0,0,d+1,1,0) | 2 | P, value 0 |
| M67 | (2,0,0,0,1,d+1,0) | 2 | P, value 0 |
| M78,drop | (2,0,0,0,1,d,1) | 8 | D7 reaches Z0_d, value 1 by (2) |

The sole N child's seventh coordinate is the final 1. Decrementing it
produces exactly `(2,0,0,0,1,d,0)`, including its final zero. There is
no appeal to an inferred positive value for the state-8 child.

Zero occurs and one is absent in this complete option set, hence

$$G(F^0_d)=1\qquad(d\ge3\text{ odd}).\tag{4}$$

## 4. The F1 terminal support

For `F1=(3,0,0,1,d,1,0)`, four decrements, six merges and drop give
eleven raw operations and eight distinct children.

| Operation(s) | Complete child | State | Complete exclusion of one |
|---|---|---:|---|
| D1 | (2,0,0,1,d,1,0) | 2 | P, value 0 |
| D4 | (3,0,0,0,d,1,0) | 2 | P, value 0 |
| D5 | (3,0,0,1,d-1,1,0) | 2 | P, value 0 |
| D6 | (3,0,0,1,d,0,0) | 2 | P, value 0 |
| M12,M23,M34 | (3,0,1,d,1,0) | 2 | P, value 0 |
| M45 | (3,0,0,d+1,1,0) | 2 | P, value 0 |
| M56 | (3,0,0,1,d+1,0) | 2 | P, value 0 |
| M67,drop | (3,0,0,1,d,1) | 8 | D6 reaches Z1_d, value 1 by (3) |

Again the last row has a one-step final-coordinate decrement to a
previously proved support. Therefore

$$G(F^1_d)=1\qquad(d\ge3\text{ odd}).\tag{5}$$

## 5. The support with the even central parameter

The only E family claimed here is

$$E_d=(2,1,0,0,d+1,1,0),\qquad d\ge3\text{ odd}.$$

Equivalently its displayed central entry ranges over all even c>=4.
No positive assertion at c=2 is needed or made. There are four
decrements, six merges and drop: eleven raw operations and eight
distinct children.

| Operation(s) | Complete child | State | Complete exclusion of one |
|---|---|---:|---|
| D1 | (1,1,0,0,d+1,1,0) | 2 | P, value 0 |
| D2 | (2,0,0,0,d+1,1,0) | 2 | P, value 0 |
| D5 | (2,1,0,0,d,1,0) | 2 | P, value 0 |
| D6 | (2,1,0,0,d+1,0,0) | 2 | P, value 0 |
| M12 | (3,0,0,d+1,1,0) | 2 | P, value 0 |
| M23,M34,M45 | (2,1,0,d+1,1,0) | 2 | P, value 0 |
| M56 | (2,1,0,0,d+2,0) | 2 | P, value 0 |
| M67,drop | (2,1,0,0,d+1,1) | 8 | D5 reaches Wj_d=(2,1,0,0,d,1), accepted value 1 |

The non-P child's D5 reduces its central d+1, not its final 1.
The exact old theorem is applied at the same odd d>=3. At d=3 the
move changes 4 to 3 and reaches the included Wj_3 endpoint.

Consequently zero occurs and every child avoids one, proving

$$G(E_d)=1\qquad(d\ge3\text{ odd}).\tag{6}$$

## 6. Complete T table and the actual reply from O

For `T=(1,1,1,0,0,1,d,1,0)`, six positive decrements, eight merges
and drop give fifteen raw operations and twelve distinct children.
There are eight P rows and four N rows.

| Operation(s) | Complete child | State | Complete exclusion of one |
|---|---|---:|---|
| D1 | (1,1,0,0,1,d,1,0) | 12 | Drop its final zero to Cgap_d, accepted value 1 |
| D2 | (1,0,1,0,0,1,d,1,0) | 2 | P, value 0 |
| D3 | (1,1,0,0,0,1,d,1,0) | 9 | M12 reaches F0_d, value 1 by (4) |
| D6 | (1,1,1,0,0,0,d,1,0) | 2 | P, value 0 |
| D7 | (1,1,1,0,0,1,d-1,1,0) | 2 | P, value 0 |
| D8 | (1,1,1,0,0,1,d,0,0) | 2 | P, value 0 |
| M12 | (2,1,0,0,1,d,1,0) | 2 | P, value 0 |
| M23 | (1,2,0,0,1,d,1,0) | 9 | M12 reaches F1_d, value 1 by (5) |
| M34,M45,M56 | (1,1,1,0,1,d,1,0) | 2 | P, value 0 |
| M67 | (1,1,1,0,0,d+1,1,0) | 9 | M12 reaches E_d, value 1 by (6) |
| M78 | (1,1,1,0,0,1,d+1,0) | 2 | P, value 0 |
| M89,drop | (1,1,1,0,0,1,d,1) | 2 | P, value 0 |

The four literal replies are worth making explicit:

$$\begin{aligned}
(1,1,0,0,1,d,1,0)&\xrightarrow{drop}(1,1,0,0,1,d,1),\\
(1,1,0,0,0,1,d,1,0)&\xrightarrow{M12}(2,0,0,0,1,d,1,0),\\
(1,2,0,0,1,d,1,0)&\xrightarrow{M12}(3,0,0,1,d,1,0),\\
(1,1,1,0,0,d+1,1,0)&\xrightarrow{M12}(2,1,0,0,d+1,1,0).
\end{aligned}$$

All four targets have value one by already established inputs or earlier
sections. In particular the first reply deletes a retained terminal
zero; it does not decrement the central parameter or use the false
Cgap!=1 proposal.

Every option in the complete T table avoids one, and zero occurs.
Thus `G(T_d)=1`. The ninth coordinate of O is a positive 1, so

$$O_d=(1,1,1,0,0,1,d,1,1)\xrightarrow{D9}
T_d=(1,1,1,0,0,1,d,1,0).$$

An option cannot have its parent's SG value, proving `G(O_d)!=1` and
finishing (1). No exact value of O is assigned.

## 7. Whole-domain DFA profiles and the d=3 endpoint

For each listed child write its canonical word as `u E^(d+b) v`.
The tables below give

$$q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).$$

Every odd d>=3 is 3+2k for an arbitrary integer k>=0. Therefore the
seed followed by the exact EE fixed-point identity proves the final
state for the full unbounded domain. No parameter sweep or interpolation
is involved. The d=3 case is the stated seed of each row, with the
smallest d-1 coordinate equal to 2 and the largest d+2 seed equal to 5.

### 7.1 Z0 and Z1

| Parent and row | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| Z0 D1 | ENNNNEN | 5 | 3 | 8 | NN | 2 |
| Z0 D5 | EENNNNN | 5 | 3 | 8 | NN | 2 |
| Z0 D6 | EENNNNEN | 8 | 2 | 8 | NN | 2 |
| Z0 zero merges | EENNNEN | 5 | 3 | 8 | NN | 2 |
| Z0 M56 | EENNNN | 2 | 4 | 2 | NN | 2 |
| Z0 M67,drop | EENNNNEN | 8 | 3 | 5 | N | 2 |
| Z1 D1 | EENNNEN | 5 | 3 | 8 | NN | 2 |
| Z1 D4 | EEENNNN | 5 | 3 | 8 | NN | 2 |
| Z1 D5 | EEENNNEN | 8 | 2 | 8 | NN | 2 |
| Z1 zero merges | EEENNEN | 5 | 3 | 8 | NN | 2 |
| Z1 M45 | EEENNN | 2 | 4 | 2 | NN | 2 |
| Z1 M56,drop | EEENNNEN | 8 | 3 | 5 | N | 2 |

### 7.2 F0 and F1

| Parent and row | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| F0 D1 | ENNNNEN | 5 | 3 | 8 | NENN | 2 |
| F0 D5 | EENNNNN | 5 | 3 | 8 | NENN | 2 |
| F0 D6 | EENNNNEN | 8 | 2 | 8 | NENN | 2 |
| F0 D7 | EENNNNEN | 8 | 3 | 5 | NNN | 2 |
| F0 zero merges | EENNNEN | 5 | 3 | 8 | NENN | 2 |
| F0 M56 | EENNNN | 2 | 4 | 2 | NENN | 2 |
| F0 M67 | EENNNNEN | 8 | 4 | 8 | NN | 2 |
| F0 M78,drop | EENNNNEN | 8 | 3 | 5 | NEN | 8 |
| F1 D1 | EENNNEN | 5 | 3 | 8 | NENN | 2 |
| F1 D4 | EEENNNN | 5 | 3 | 8 | NENN | 2 |
| F1 D5 | EEENNNEN | 8 | 2 | 8 | NENN | 2 |
| F1 D6 | EEENNNEN | 8 | 3 | 5 | NNN | 2 |
| F1 zero merges | EEENNEN | 5 | 3 | 8 | NENN | 2 |
| F1 M45 | EEENNN | 2 | 4 | 2 | NENN | 2 |
| F1 M56 | EEENNNEN | 8 | 4 | 8 | NN | 2 |
| F1 M67,drop | EEENNNEN | 8 | 3 | 5 | NEN | 8 |

### 7.3 E

| Row | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENENNN | 10 | 4 | 2 | NENN | 2 |
| D2 | EENNNN | 2 | 4 | 2 | NENN | 2 |
| D5 | EENENNN | 5 | 3 | 8 | NENN | 2 |
| D6 | EENENNN | 5 | 4 | 5 | NNN | 2 |
| M12 | EEENNN | 2 | 4 | 2 | NENN | 2 |
| M23,M34,M45 | EENENN | 2 | 4 | 2 | NENN | 2 |
| M56 | EENENNN | 5 | 5 | 8 | NN | 2 |
| M67,drop | EENENNN | 5 | 4 | 5 | NEN | 8 |

### 7.4 T

| Row | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENENNNEN | 3 | 3 | 11 | NENN | 12 |
| D2 | ENNENNNEN | 5 | 3 | 8 | NENN | 2 |
| D3 | ENENNNNEN | 12 | 3 | 15 | NENN | 9 |
| D6 | ENENENNNN | 7 | 3 | 8 | NENN | 2 |
| D7 | ENENENNNEN | 10 | 2 | 2 | NENN | 2 |
| D8 | ENENENNNEN | 10 | 3 | 4 | NNN | 2 |
| M12 | EENENNNEN | 5 | 3 | 8 | NENN | 2 |
| M23 | ENEENNNEN | 12 | 3 | 15 | NENN | 9 |
| M34,M45,M56 | ENENENNEN | 5 | 3 | 8 | NENN | 2 |
| M67 | ENENENNN | 3 | 4 | 9 | NENN | 9 |
| M78 | ENENENNNEN | 10 | 4 | 2 | NN | 2 |
| M89,drop | ENENENNNEN | 10 | 3 | 4 | NEN | 2 |

No imported positive theorem is called below its lower bound. Cgap and
Wj are both called at odd d>=3, including d=3. E's central even entry
is d+1>=4 and its odd reply entry is d>=3. All other positive values
are proved by their own complete tables on the same odd domain.
Because no induction is used, there is no hidden smaller-parameter
base or mutual-recursion assumption to discharge.

## 8. Exact collision and completeness obligations

For each named parent, the displayed decrements are exactly its
positive coordinates. All adjacent pairs and the final deletion are
included. The duplicate groups in the six tables are literal affine
identities, including all merges inside or at the edges of zero blocks
and the final merge/drop duplicate caused by a final zero.

For every pair of different displayed rows, equality requires equal
tuple length and simultaneous coordinate equations

`(a_i-a'_i)d + (b_i-b'_i) = 0`.

The fresh author bookkeeping solves these exact equations over all
odd d>=3. No pair has a solution in that domain. The pair counts are

| Table | Raw operations | Distinct rows | P rows | Distinct-row pairs |
|---|---:|---:|---:|---:|
| Z0 | 10 | 6 | 6 | 15 |
| Z1 | 9 | 6 | 6 | 15 |
| F0 | 12 | 8 | 7 | 28 |
| F1 | 11 | 8 | 7 | 28 |
| E | 11 | 8 | 7 | 28 |
| T | 15 | 12 | 8 | 66 |
| Total | 68 | 48 | 41 | 180 |

The seven remaining non-P rows have all seven specified SG-1 replies:
one each in F0,F1,E and four in T. These are exactly the rows needed
for the six mex-one assertions. There is no extra coincidence or
missing operation at d=3.

## 9. Effect on the original-D4 reduction

The accepted original-D4 note, Section 9, has

$$H_d=(1,1,1,0,1,1,d,1,1),$$

and its local D5 child is precisely O_d. Its complete mex equivalence
at the fixed input is

$$G(H_d)=1\iff G(S^{end}_d)\ne1,\ G(O_d)\ne1,\ G(R_d)\ne1,$$

where

$$S^{end}_d=(1,1,0,1,1,d,1,1),\qquad
R_d=(1,1,1,0,1,1,d,1).$$

Substituting (1) therefore gives the narrower exact residual

$$\boxed{G(H_d)=1\iff G(S^{end}_d)\ne1\ \text{and}\ G(R_d)\ne1.}\tag{7}$$

This manuscript makes no assertion that either remaining inequality
holds. The accepted A>=3 result is not a value-one witness for either
endpoint. The separate route through a possible R=2 also remains
outside this manuscript. Original D4's parent obligation is not marked
closed merely because one of H's three local conditions has been
settled.

## 10. Author evidence and scope

All new work resides in the author directory `q30_o_author`; the
repository and other authors' directories were not modified. The
actual source reads and execution results are retained:

- `run_01`: pinned source bytes, working-byte equality and SHA-256
  bindings for the read context and candidate inputs; true exit 0.
- `run_02`: new named O,T,F0,F1,E one-step inventories, affine pair
  equations and full-domain DFA profiles; true exit 0.
- `run_03`: new named Z0,Z1 one-step inventories, pair equations and
  profiles, plus the seven local replies and O's final-decrement edge;
  true exit 0.

Each run has its executed source, exact command, stdout, stderr and
real exit status. No failed run is overwritten. The complete O table
is retained as exploration only; no claim about its exact positive
nimber or the values of its other eleven non-P children is made.
The O conclusion uses only its single explicitly proved reply to T.

The older terminal-support note correctly left T5,F0,F1,E unproved
when their terminal N rows lacked positive replies. That historical
exploration is not treated as a theorem here. The newly supplied Z0/Z1
supports, exact Wj reply and accepted Cgap reply supply the missing
arguments. Every P claim has its own complete-domain identity, and no
rejecting state has been promoted to a positive value.

No SG evaluator, SG recursion, recursive game-tree expansion, parameter
sweep, execution of an old mathematical script/test/certificate, or CI
was used. The author executions are bookkeeping, not an independent
review grade. Independent Reviewer and fresh-context Verifier must
bind and accept the frozen mathematical object before publication.

## Appendix. Mathematical source byte bindings

All five files below were retrieved at
`629f24039300527772a9952a8ee9517f85623701` and were byte-identical to
their working counterparts when captured.

| Source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md | 1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973 |
| research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md | e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2 |
