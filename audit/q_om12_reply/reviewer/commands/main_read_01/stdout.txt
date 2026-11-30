# Q: the local O-M12 child has value one

**Author mathematical manuscript.** Fixed accepted repository input:
30f25b37b1f39a9080e8f2e5ce915bb01853c821.
Independent acceptance requires separate review of this manuscript and
both exact frozen companions named below.

For every odd integer d>=3, put

\[
O_d=(1,1,1,0,0,1,d,1,1),\qquad
V^{12}_d=(2,1,0,0,1,d,1,1).
\]

The actual local edge is O_d --M12--> V^{12}_d. We prove

\[
\boxed{G(V^{12}_d)=1\quad(d\ge3\text{ odd}).}\tag{1}
\]

Consequently this O child avoids two. This closes precisely O's local
M12 row, reducing its four noncentral residual conditions to three:
D2,D8,M89. It does not close the original parent's separately numbered
M12, which was already proved, or establish O=2.

## 1. Exact inputs and frozen companions

The game rules are [the composition encoding](CRIM4_COMPOSITION_GAME.md),
Sections 1-2: decrement any positive coordinate, trimming only newly
leading zeros; merge adjacent coordinates; or drop the final coordinate.
Every internal or final zero is retained. All operation indices in this
note are local to the source tuple written beside them.

The 17-state DFA in crim4_family_automaton_check.py supplies only
P positions, of value zero, versus non-P positions. Its initial state
is 0; its accepting states are {0,1,2,4,10,14,16}. The literal E/N
transition data are read without executing that old program.

The two old positive contracts are:

| Contract | Exact accepted statement and source |
|---|---|
| Cgap | G(1,1,0,0,1,t,1)=1 for odd t>=3, [Cgap obstruction](CRIM4_Q_D4_CGAP_OBSTRUCTION.md), equation (1). |
| Wj | G(2,1,0,0,t,1)=1 for odd t>=3, [D6 odd supports](CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md), Section 4.2 and equation (4). |

The frozen new companion inputs are:

| Companion | SHA-256 | Exact result used |
|---|---|---|
| [Left support](CRIM4_Q_O_M12_LEFT_SUPPORT.md) | 5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c | G(Z_d)=1 for Z_d=(2,1,0,0,0,d,1,0), odd d>=3. |
| [Right supports](CRIM4_Q_O_M12_RIGHT_SUPPORT.md) | 2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b | G(U_d)=1 for U_d=(2,1,0,0,1,d,0,0), odd d>=3; its proof first establishes G(R_d)=1 for R_d=(2,0,0,1,d,0,0). |

These exact companion bytes were hash-checked before use. Their proofs
use only already accepted input, followed by complete mex arguments;
neither depends on V^{12}, O, or an assertion in this manuscript.
The left support uses the old exact value-two family
(1,1,0,0,0,d,1,0) on odd d>=3. The right supports use only Game/DFA
for their new exact values. Its separate Wj reply is also stated
directly from the old contract here.

The short letters Z,R,U are scoped to the displayed tuples. In
particular the non-P first child called Z in the right companion is
(1,1,0,0,1,d,0,0), not the left companion's Z_d.

## 2. The complete V12 option table

Coordinates 1,2,5,6,7,8 of V^{12}_d are positive. Six decrements,
seven adjacent merges and final deletion give fourteen raw operations.
Exactly M23=M34=M45 coincide, leaving twelve distinct children.

| V12 operation(s) | Complete child | Final DFA state | Why this child is not one |
|---|---|---:|---|
| D1 | (1,1,0,0,1,d,1,1) | 14 | P, value 0 |
| D2 | (2,0,0,0,1,d,1,1) | 2 | P, value 0 |
| D5 | J_d=(2,1,0,0,0,d,1,1) | 8 | D8 reaches Z_d=(2,1,0,0,0,d,1,0)=1 by the left support |
| D6 | (2,1,0,0,1,d-1,1,1) | 2 | P, value 0 |
| D7 | E_d=(2,1,0,0,1,d,0,1) | 8 | D8 reaches U_d=(2,1,0,0,1,d,0,0)=1 by the right support |
| D8 | (2,1,0,0,1,d,1,0) | 2 | P, value 0 |
| M12 | (3,0,0,1,d,1,1) | 2 | P, value 0 |
| M23,M34,M45 | (2,1,0,1,d,1,1) | 2 | P, value 0 |
| M56 | (2,1,0,0,d+1,1,1) | 2 | P, value 0 |
| M67 | F_(d+1)=(2,1,0,0,1,d+1,1) | 8 | M56 reaches (2,1,0,0,d+2,1)=1 by Wj at odd d+2>=5 |
| M78 | (2,1,0,0,1,d,2) | 2 | P, value 0 |
| drop | F_d=(2,1,0,0,1,d,1) | 5 | D1 reaches (1,1,0,0,1,d,1)=1 by Cgap at odd d>=3 |

D1 changes the initial 2 to 1, without trimming. D8 retains its
terminal zero, so it is not the last-deletion row. The three coincident
merges each remove one of the two consecutive internal zeros. All
remaining internal zeros stay.

Section 4 gives exact word identities for every displayed row. The
eight accepting rows therefore have value zero over the entire domain.
The remaining four are not assigned positive values from their DFA
states: the literal replies in Section 3 prove that each avoids one.

## 3. Four actual replies and the complete mex

The four required single moves are

\[
\begin{aligned}
(2,1,0,0,0,d,1,1)&\xrightarrow{D8}(2,1,0,0,0,d,1,0),\\
(2,1,0,0,1,d,0,1)&\xrightarrow{D8}(2,1,0,0,1,d,0,0),\\
(2,1,0,0,1,d+1,1)&\xrightarrow{M56}(2,1,0,0,d+2,1),\\
(2,1,0,0,1,d,1)&\xrightarrow{D1}(1,1,0,0,1,d,1).
\end{aligned}\tag{2}
\]

Every target has exact value one by its stated contract. A position
with a value-one option cannot itself equal one, so each of these four
sources avoids one. These are replies from V12's children; none is
miscounted as a value-one option of V12.

Zero occurs among the twelve complete options, and all twelve avoid
one. The mex is therefore exactly one, proving (1). This is a direct
argument at each d, without induction on V12 or an assumed value of
any smaller V12.

At the least d=3, the two new supports are invoked at exactly 3;
the Cgap call is exactly Cgap_3; and the Wj call is exactly Wj_5.
The central zero row has parameter d-1=2 and is proved zero directly
by its DFA identity. No positive source theorem is used outside its
stated lower bound, and no value at d=1 is needed.

## 4. Whole-domain word identities and exact distinctness

Write each canonical child word as u E^(d+b) v. For d=3+2n, n>=0,
q is the state after u, seed=3+b, r is the state after the seed,
and EE(r)=r is the exact two-E transition. The suffix v gives the
listed final state for every n. All exponents below are actual
minimum exponents, rather than an assumed stabilized state.

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENENNNEN | 3 | 3 | 11 | 11 | NENEN | 14 |
| D2 | EENNNNEN | 8 | 3 | 5 | 5 | NENEN | 2 |
| D5 | EENENNNN | 2 | 3 | 4 | 4 | NENEN | 8 |
| D6 | EENENNNEN | 5 | 2 | 5 | 5 | NENEN | 2 |
| D7 | EENENNNEN | 5 | 3 | 8 | 8 | NNEN | 8 |
| D8 | EENENNNEN | 5 | 3 | 8 | 8 | NENN | 2 |
| M12 | EEENNNEN | 8 | 3 | 5 | 5 | NENEN | 2 |
| M23,M34,M45 | EENENNEN | 8 | 3 | 5 | 5 | NENEN | 2 |
| M56 | EENENNN | 5 | 4 | 5 | 5 | NENEN | 2 |
| M67 | EENENNNEN | 5 | 4 | 5 | 5 | NEN | 8 |
| M78 | EENENNNEN | 5 | 3 | 8 | 8 | NEEN | 2 |
| drop | EENENNNEN | 5 | 3 | 8 | 8 | NEN | 5 |

The displayed duplicate group is a full tuple identity. All other
66 pairs of displayed rows are checked by equating every affine
coordinate and intersecting the resulting solution with odd d>=3.
Different lengths cannot coincide. Among same-length decrement rows,
the changed first, second, fifth, sixth, seventh or eighth entry
distinguishes each pair. Among the shorter rows, first entry 3,
the number and placement of internal zeros, or the final 2 separates
the corresponding rows. For the remaining comparisons with the variable
in consecutive positions, equating both affected coordinates is either
inconsistent or requires d+1=1, hence d=0, outside the domain. Rows
with the same variable position have different constant entries or
offsets. There is no additional endpoint collision.

## 5. Exactly one O closure and the residual criterion

The legal original edge

\[
(1,1,1,0,0,1,d,1,1)
\xrightarrow{M12}(2,1,0,0,1,d,1,1)
\tag{3}
\]

now has target value one, so this O option avoids two. The accepted
input's [Q Section 33](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#33-shared-even-replies-close-o-m23-and-o-m67-1-december-2026)
had noncentral residuals D2,D8,M12,M89. Removing exactly M12 leaves

| Remaining O operation | Complete unresolved child |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M89 | (1,1,1,0,0,1,d,2) |

For an arbitrary fixed odd d>=3, the central child
C_d=(1,1,1,0,0,1,d-1,1,1) remains separate. The complete old O
table, its established zero/one options and the now-proved exclusions
give precisely

\[
G(O_d)=2\ \Longleftrightarrow\
G(C_d)\ne2\ \text{and all three displayed noncentral children avoid 2}.
\tag{4}
\]

Thus there are four pointwise conditions in general. At d=3 the
actual old O1=2 reply excludes C3 from two, leaving three. For larger
d the central reply to O_(d-2) excludes two only once that smaller
O value has been proved. Using the old actual O1 base and strict
decrease by two, the universal O=2 statement is equivalent to the
three universal noncentral exclusions. Neither side is established
by this note. These facts use the unchanged induction in
[the original O reduction](CRIM4_Q_D4_O_TWO_REDUCTION.md), Sections 4-6.

The original X_d(6,2) parent remains 13/18 closed for odd d>=5,
with D3,D4,D5,M23,M45 open; at d=3 it remains 12/18, with original
D7 additionally open. O=2, original D4, the original-parent equality,
general Q=3 and the staircase formula remain unproved.

## 6. Source bindings and evidence accounting

All accepted source bytes were retrieved using git show at the fixed
repository input. New mathematical statements depend on the precise
old contracts and the separately reviewed companion bytes above.

| research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md | 1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973 |
| CRIM4_Q_D4_O_TWO_REDUCTION.md | 55e4c50257f9207a2e55a88b04bd3267098439d2cb88cabc4208a9be5fdb2ce8 |
| CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 211440b84b4be42336a7360ccadd6919f4d75b6151dff1b61e5c15fc4491003a |

This manuscript has one complete table: 14 raw operations, 12
distinct rows within that table, 66 exact row pairs and 12
whole-domain word profiles. It has four child-to-value-one replies
and the single O-to-V12 identification edge. The two companions
together add three complete tables, not additional O closures.

The author's named symbolic bookkeeping is not an independent
acceptance decision. No SG evaluator, recursive game-tree expansion,
numerical parameter sweep, old mathematical checker/certificate or
CI is run. No positive nimber is inferred from a rejecting DFA
state or an arbitrary prefix transformation.
