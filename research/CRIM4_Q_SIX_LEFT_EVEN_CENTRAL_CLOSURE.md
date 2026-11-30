# Q: the even central child closes through the five-left interface

**Status:** independently reviewed for the stated new support lemmas,
odd terminal-zero and even-interface values, and the scoped central
application. The parent X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).
Review requirements in the preserved author body have been met for
its stated scope; the original frozen hashes and evidence are archived.
**Fixed accepted-source checkpoint:**
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`.

For every even integer c>=4, the new five-left interface theorem gives

$$G(X_c(5,1))=1.$$

This note applies that new theorem and the already accepted central
reduction R2 to prove

$$\boxed{G(X_c(5,2))\ge3,\qquad G(X_c(6,2))=1
\quad(c\ge4\text{ even}).}\tag{1}$$

Consequently the D7 child of the odd parent X_d(6,2) has value 1
for every odd d>=5. This closes one additional exclusion of 2 in
the selected parent X5(6,2); its nine other exclusions remain open.
No exact value of that parent or of X_c(5,2) is asserted.

## 1. Exact old and new inputs

All old inputs in this table are read at the fixed commit above.
As usual X_t(a,b)=(1^a,t,1^b). Move indices are local to the
displayed position. Decrementing a positive coordinate, merging
adjacent coordinates, and deleting the final coordinate are the
three composition operations.

| Input | Exact statement and domain used |
|---|---|
| Composition rules | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2 |
| Odd-spike P theorem | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, opening fixed-input statement: X_t(a,b) is P for odd t>=3 and odd a+b |
| Four-left two-right theorem | `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1): G(X_t(4,2))=2 for every odd t>=3 |
| Central R2 | `CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md`, equation (1): G(X_c(6,2))=1 iff G(X_c(5,2))!=1, for even c>=4 |
| Parent ledger | `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md`, Section 2: complete eighteen distinct children and eight previously closed exclusions for odd d>=3 |
| New even interface | `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, equation (1): G(X_c(5,1))=1, even c>=4; separately frozen and reviewed with this application |

The frozen new interface input is
`/workspace/scratch/261f044369bd/even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`,
SHA-256
`fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c`.
Its dependency is the separately frozen odd terminal-zero theorem
`CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`, SHA-256
`f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3`,
with its short support SHA-256
`eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb`.
The hashes were matched and the new statements and dependency
direction read before this application was frozen. None is silently
attributed to the fixed old commit. All new proofs require the
separate independent mathematical review before publication.

R2's equivalence is an accepted theorem independent of the old
candidate I_d=1. Its sufficient candidate is not used here. The
new odd-zero proof instead establishes I_d!=1 for odd d>=3 by
decrementing its final 1. That exclusion does not invalidate R2.

## 2. Three actual options give the lower bound

Fix any even c>=4 and write

$$A_c=X_c(5,2)=(1,1,1,1,1,c,1,1).$$

The following are three individual legal moves; a full new option
table for A_c is not needed to prove this lower bound.

| Move from A_c | Exact child | Established value |
|---|---|---:|
| D6, decrement the central c | (1^5,c-1,1,1)=X_(c-1)(5,2) | 0 by the old odd-spike P theorem |
| Delete the final 1 | (1^5,c,1)=X_c(5,1) | 1 by the new even-interface theorem |
| M56, merge the last left 1 with c | (1^4,c+1,1,1)=X_(c+1)(4,2) | 2 by the accepted four-left theorem |

For the zero option, c-1 is odd and at least 3, and the outer
total is 5+2=7, which is odd. For the value-one option, c stays
even and at least 4. For the value-two option, c+1 is odd and at
least 5, within the accepted t>=3 domain. All move coordinates
are positive where a decrement is used. The three children are
different: the first has eight coordinates, the other two have
seven, and their fifth coordinates are respectively 1 and c+1.

Thus 0, 1 and 2 all occur among A_c's option values. By mex,

$$G(X_c(5,2))\ge3.$$

In particular G(X_c(5,2))!=1, the exact residual condition in
R2. Applying R2 on its stated even c>=4 domain yields

$$G(X_c(6,2))=1,$$

proving (1). The lower bound does not assert equality to 3.
No old R2 auxiliary proof or eighteen-child table is repeated.

## 3. What this closes in the odd parent

The accepted parent ledger labels the central decrement of

$$X_d(6,2)=(1,1,1,1,1,1,d,1,1)$$

as D7. Its child is exactly X_(d-1)(6,2). For odd d>=5, put
c=d-1; then c is even and at least 4, so (1) gives

$$\boxed{G(D7(X_d(6,2)))=1\qquad(d\ge5\text{ odd}).}\tag{2}$$

At the selected d=5, the child is X4(6,2) and has value 1.
This excludes 2 for D7. Reusing the eight accepted parent rows,
the closed labels are now

$$D1,D2,D7,D9,M56,M67,M78,M89,\text{ final deletion}.$$

Precisely nine original parent exclusions remain:

$$D3,D4,D5,D6,D8,M12,M23,M34,M45.$$

Their independent status is unchanged. In particular refuting
I_d=1 does not assign a value to the first-merge residual or close
M12. Old zero/one witnesses for the parent are not enough to
conclude G(X5(6,2))=2 while these nine exclusions remain open.

For d=3 the central parameter would be c=2, outside (1) and R2
as used here. No D7 closure is asserted at that boundary. The
old eight closed parent rows remain valid there; this note leaves
its ten previously open exclusions open. Nor does (1) assert the
even-interface theorem or central value at c=2.

## 4. Source hashes and verification scope

| Fixed source at afe4b996 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_BASE_D3.md | d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd |
| research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md | 38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc |

The dependency order is the separately reviewed short support and
odd terminal-zero theorem, the new even interface, the three
literal edges above, and the accepted R2 application. The only
additional parent edge is D7. No current parent conclusion is
used as a premise, and no I_d=1 hypothesis is used anywhere.

The new verification scope is exact literal edges, source hashes,
parameter substitutions, mex lower-bound logic and the difference
between the old and new parent-obligation sets. It does not require
SG evaluation, recursive SG computation, a game-tree search,
parameter sampling or a sweep, an old test/certificate rerun, or CI.
General Q!=2, exact Q=3 and the staircase conclusion remain open.
