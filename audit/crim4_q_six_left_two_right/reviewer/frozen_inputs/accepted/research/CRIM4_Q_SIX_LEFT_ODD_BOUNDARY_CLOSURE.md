# Q: the six-left zero-right boundary is closed for every odd spike

**Status:** independently reviewed proof, relative to the fixed inputs.
See the [review record](../audit/CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_REVIEW.md) for the separate Reviewer and
fresh-context Verifier evidence. Review requirements in the preserved
author text below have been met for this note's stated scope.
Frozen input hashes identify the archived author objects, before these
publication-only status edits. The combined current conclusion is in
[the odd-boundary assembly](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md).
**Fixed accepted-source checkpoint:**
`f03275461ca53370cce7fc7686566c8dbeb6a59d`.

The result is

$$\boxed{G(X_d(6,0))=G(1,1,1,1,1,1,d)=2
\qquad(d\ge3\text{ odd}).}\tag{1}$$

In particular G(X5(6,0))=2, closing the selected parent. The
complete new assembly below checks the entire stated odd domain;
it does not infer a general statement from the d=5 ledger alone.
Previously proved positive inputs and their proofs are reused.

## 1. Fixed inputs and four new reply targets

The fixed old inputs are the move rules, the odd-spike/odd-total
P theorem, the even-staircase zero theorem, Four Part II's exact
four-left-one formula, Interface Section 6's short value
G(1,1,1,2,1)=2, and the accepted theorem

$$G(X_c(6,0))=1\qquad(c\ge2\text{ even}).\tag{2}$$

Here **Four** means `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`,
**Interface** means `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md`,
and (2) is `CRIM4_Q_SIX_LEFT_EVEN_ROW.md`. The zero theorems
and the already established boundary ledger are in Q Sections 4,
7.2,20 and `CRIM4_Q_SIX_LEFT_BOUNDARY.md` at the fixed commit.
All those source results predate the present new reply theorems.

The four new SG-2 targets, each valid for all odd d>=3, are:

| Target | Frozen proof object | SHA-256 |
|---|---|---|
| B_d=(1,1,0,1,1,d) | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md` | `754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8` |
| W_d=(1,2,1,0,1,d) | `CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md` | `b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2` |
| G_d=(2,1,1,1,0,d) | `CRIM4_Q_SIX_LEFT_G_RESPONSE.md` | `d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b` |
| Z_d=(1,1,2,1,0,d) | `CRIM4_Q_SIX_LEFT_M34_Z_RESPONSE.md` | `dae5ba5426645fa28ece99ac21e97fd1a6094dc5d97cfd0202d505e0c4d0e9e4` |

The local label G_d in this table denotes the tuple, whereas G( )
denotes its Grundy value. Each of these four proofs has its own
complete mex, independent of (1). All supporting new inputs must
pass their separate independent reviews. In particular Z uses the
revised K proof and its actual one-witness Y_d=(2,2,1,0,d)=1;
the superseded false P assertion in the first K draft is not used.

## 2. Complete fourteen-child mex

For every odd d>=3, the parent has seven positive coordinates.
The legal operations are seven decrements, six adjacent merges,
and one final deletion. The fourteen resulting tuples are distinct:

| Parent operation | Complete child | Value or valid exclusion of 2 |
|---|---|---|
| D1 and leading-zero trim | (1,1,1,1,1,d)=X_d(5,0) | 0 by the old odd-spike/odd-total P theorem |
| D2 | (1,0,1,1,1,1,d) | >=3 by Section 3's old-value witnesses |
| D3 | (1,1,0,1,1,1,d) | Drop d to (1,1,0,1,1,1), conjugate to fixed (1,1,1,2,1)=2 |
| D4 | (1,1,1,0,1,1,d) | D1 and trim to new B_d=2 |
| D5 | (1,1,1,1,0,1,d) | Merge local coordinates 2,3 to new W_d=2 |
| D6 | (1,1,1,1,1,0,d) | Merge local coordinates 1,2 to new G_d=2 |
| D7 | (1,1,1,1,1,1,d-1)=X_(d-1)(6,0) | 1 by the fixed even-row theorem (2) |
| M12 | (2,1,1,1,1,d) | Decrement local coordinate 5 to new G_d=2 |
| M23 | (1,2,1,1,1,d) | Decrement local coordinate 4 to new W_d=2 |
| M34 | (1,1,2,1,1,d) | Decrement local coordinate 5 to new Z_d=2 |
| M45 | (1,1,1,2,1,d) | Drop d to fixed (1,1,1,2,1)=2 |
| M56 | (1,1,1,1,2,d) | >=3 by Section 3's old-value witnesses |
| M67 | (1,1,1,1,1,d+1)=X_(d+1)(5,0) | >=3 by Section 3's old-value witnesses |
| Drop d | (1,1,1,1,1,1)=S6 | 0 by the old even-staircase theorem |

The D2--D7 children have seven coordinates. D2--D6 have their
single zero in different positions, while D7 has no zero and has
last coordinate d-1>=2. The other children have six coordinates.
D1 ends in d with all earlier entries 1; M12--M56 have a single
2 in one of their first five entries; M67 ends in d+1; the final
drop ends in 1. Thus there are no collisions even at d=3.

Every operation is represented. Each reply in the table is a single
legal move on its displayed child, using local indices. The complete
option set contains 0 and 1 and omits 2, proving (1).

At d=3, the one-witness uses exactly X2(6,0)=1. The four new
targets use their proved least odd parameter 3. Their internal
zero and one bases were checked in their separate proofs; there
is no call here to an unproved odd-parameter value at 1.

## 3. Domain check for the three fixed lower-bound rows

The d=5 ledger already used these actual 0,1,2 witnesses. To
extend its assembly to every odd d>=3, we check the symbolic
parameters against the existing exact Four formula:

$$G(1,1,1,1,t)=1\ (t>0\text{ odd}),\qquad
G(1,1,1,1,t)=2\ (t>0\text{ even}).$$

| Parent child | Actual 0 option | Actual 1 option | Actual 2 option |
|---|---|---|---|
| D2=(1,0,1,1,1,1,d) | M12 removes the zero, giving X_d(5,0) | D1 and trim the two leading zeros, giving (1,1,1,1,d) | Drop d to (1,0,1,1,1,1), conjugate to (1,1,1,1,2) |
| M56=(1,1,1,1,2,d) | Decrement its 2 to 1, giving X_d(5,0) | Merge 2+d to (1,1,1,1,d+2) | Drop d to (1,1,1,1,2) |
| M67=(1,1,1,1,1,d+1) | Decrement d+1, giving X_d(5,0) | Merge its last 1 with d+1 to (1,1,1,1,d+2) | D1 and trim, giving (1,1,1,1,d+1) |

All odd Four calls are at d>=3 or d+2>=5, and all even calls
are at 2 or d+1>=4. Therefore their source domains hold throughout
the claimed range, including its least endpoint. The zeros use
odd spike d>=3 and odd total 5. The two short conjugations in
this note are exactly those already recorded in the fixed boundary
ledger; they are literal boundary-word reversal/interchange identities.

Each of these three children has 0,1,2 as actual option values,
so each has Grundy value at least 3. No exact larger value is
asserted, and no old short positive proof is repeated.

## 4. Direct Q consequences and the next boundary

At d=5, the completed equality gives two immediate Q exclusions:

$$
Q(7,0)=(1^7,4)\longrightarrow(1^6,5)=X5(6,0),
$$
$$
Q(6,1)=(1^6,4,1)\longrightarrow(1^6,5)=X5(6,0).
$$

The first move merges the last left 1 with 4; the second merges
4 with the terminal 1. Both are literal adjacent merges. Hence

$$\boxed{G(Q(7,0))\ne2,\qquad G(Q(6,1))\ne2.}\tag{3}$$

No exact value 3 follows from these exclusions alone. The remaining
even-even X5 domain, general Q exclusion, exact Q=3 and the staircase
conclusion remain open. The completed u=4 positive-even-right strip
is reused unchanged, and axes are not interchanged.

A concrete next Q target is X5(6,2). Its zero and one witnesses
are already fixed: final deletion gives X5(6,1)=0 by odd total,
and decrementing its last 1 gives (1^6,5,1,0)=1 by Old Corollary
3.1 (even u=6, positive even right side v=2). Its remaining task
is the complete no-two condition. Nothing in (1) supplies that
condition automatically, and no exact X5(6,2) value is asserted.
The older direct-D3 route for X5(6,0) is no longer a required task.

## 5. Acyclic assembly and verification scope

The fixed even-X theorem predates every new odd helper and proves
its one-witness without assuming (1). Each new B/W/G/Z target is
proved before this parent assembly and does not assume any parent
value. Z's self-induction decreases its own odd final parameter
by two from the fixed old Z1 base; it is not an induction on the
parent. Thus the new dependency graph is acyclic after those
explicitly decreasing helper inductions are separated.

Independent review must bind all four frozen new target proofs,
check this complete affine parent table and all literal replies,
and read the actual fixed source domains used in Section 3. It
must not promote a rejecting DFA state into a positive value or
treat a conditional helper as proved. This note uses no SG
evaluator/recursion, game-tree search or expansion, parameter sweep,
old test/certificate execution or CI run.
