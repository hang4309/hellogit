# Q: an even short support and the exact remaining D4 short-gap test

**Status:** independently reviewed for the exact support and conditional scopes. See the [D4 review record](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and [current Q Section 28](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#28-original-d4-complete-reductions-and-two-short-gap-conditions-30-november-2026). Original D4 remains open. The frozen mathematical body below is preserved. Earlier five- and three-condition Bgap statements are valid intermediate stages; the [odd-gap supplement](CRIM4_Q_D4_ODD_GAP_REPLIES.md) gives the current two-condition test.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
All operation labels are local to the displayed tuple. In this note c is even and d is odd.

Define

$$S_c=(1,0,0,2,c),\qquad
B_d=(1,0,0,1,1,d,1),\qquad Z_d=(1,0,0,2,d,1).$$

We prove

$$\boxed{G(S_c)=1\quad(c\ge0\text{ even}),\qquad
G(Z_d)\ne1\quad(d\ge3\text{ odd}).}\tag{1}$$

The last exclusion is the actual M56 reply from Z_d to S_(d+1).
It rules out using Z_d itself as an SG-1 reply for B_d. It does not
assign B_d a value. Section 4 gives B_d's complete ten-child ledger
and an exact five-condition residual test.

## 1. Accepted sources and domains

All source statements are read at the fixed input, including their actual positive values.

| Name | Exact accepted result and source |
|---|---|
| Game | [Composition](CRIM4_COMPOSITION_GAME.md), Sections 1-2: positive decrement, leading-zero trimming only, adjacent merge, final deletion; internal and final zeros remain. |
| DFA | Literal `TRANSITIONS` and `ACCEPTING` in `crim4_family_automaton_check.py`, parsed by AST only; the accepted R07 P/N theorem is used only for zero versus nonzero. |
| S0 | [Four-left base closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md), Section 1 item 6: G(1,0,0,2,0)=1; it cites the independently accepted Four Part III Sections 1-2. |
| H | [Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part II Section 2 equation (2.2): G(1,0,0,1,t)=1 for positive odd t and 2 for positive even t. |
| Y | Four Part III Section 3 equation (3.1): G(1,2,c)=1 for even c>=0. Only c>=2 is used here. |
| Hook | Four Part III's stated published hook input: G(1,0^k,t)=3 when k+t is even, for k>=0 and t>=1. Here k=2 and t=c+2 or t=2. |
| K | [S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), Section 2.1 equation (2.1): G(1,d,1)=1 for positive odd d. Here d>=3. |

S0 is the actual final-zero position, not a drop position and not a numerical SG lookup.
No unproved B, A, original D4, or parent X_d(6,2) value is a premise.

## 2. Complete mex proof of the even S support

The actual base is S0=(1,0,0,2,0)=1 by the accepted source above.
For c>=2 even, the positive coordinates are 1,4,5. There are three
decrements, four merges, and final deletion: eight raw operations.
Only M12=M23=M34 coincide, leaving six distinct children.

| S operation(s) | Exact child | Why its value is not one |
|---|---|---|
| D1 with leading trimming | (2,c) | P; final DFA state 2 |
| D4 | (1,0,0,1,c) | H_c has value 2, since c is positive even |
| D5 | (1,0,0,2,c-1) | D5 replies to S_(c-2)=1 by induction |
| M12,M23,M34 | (1,0,2,c) | M12 replies to Y_c=(1,2,c)=1 |
| M45 | (1,0,0,c+2) | Hook with k=2 and positive even t=c+2 has value 3 |
| drop | (1,0,0,2) | Hook with k=2,t=2 has value 3 |

Induct on the nonnegative integer c/2. The only induction call is
S_(c-2), whose rank is smaller by one. The child coordinate c-1 is
positive, so its D5 reply is legal. At c=2 this reply is literally
(1,0,0,2,1) -> (1,0,0,2,0)=S0; the final zero is retained.
All other inputs have their stated parameter domains. There is a
zero option and no one in this complete option set, so its mex is 1.
This proves the first part of (1), including the true c=0 base.

For distinctness, the D1 child has length two. The two length-five
children differ at their fourth coordinate (1 versus 2). Of the
three length-four children, the zero-merge child has third entry 2,
whereas the other two have third entry 0 and distinct final values
c+2>=4 versus 2. No least-parameter collision is omitted.

## 3. The actual exclusion for Z

For every odd d>=3,

$$(1,0,0,2,d,1)\xrightarrow{M56}(1,0,0,2,d+1)=S_{d+1}.$$

The target parameter is even and at least 4, within Section 2.
Therefore Z_d has an SG-1 option and cannot have SG 1. This is a
one-edge exclusion, not an exact value for Z_d. There is no claim
that a longer tuple can be reached by a reversed move.

## 4. Complete B table and its five exact residual conditions

B_d has five positive coordinates 1,4,5,6,7. Its five decrements,
six merges and final deletion give twelve operations. The sole
collision group is M12=M23=M34, giving ten different successors.

Define the unresolved rows

$$\begin{aligned}
U_1(d)&=(1,0,0,1,0,d,1),\\
U_2(d)&=(1,0,0,1,1,d-1,1),\\
U_3(d)&=(1,0,0,1,1,d,0),\\
U_4(d)&=(1,0,1,1,d,1),\\
U_5(d)&=(1,0,0,1,d+1,1).
\end{aligned}$$

| B operation(s) | Exact child | DFA state | Information about exclusion of one |
|---|---|---:|---|
| D1, trimming the two following leading zeros | (1,1,d,1) | 2 | P, hence value 0 |
| D4 | (1,0,0,0,1,d,1) | 5 | D1 with all leading zeros trimmed replies to K_d=(1,d,1)=1 |
| D5 | U1=(1,0,0,1,0,d,1) | 12 | OPEN: G(U1)!=1 |
| D6 | U2=(1,0,0,1,1,d-1,1) | 12 | OPEN: G(U2)!=1 |
| D7 | U3=(1,0,0,1,1,d,0) | 12 | OPEN: G(U3)!=1 |
| M12,M23,M34 | U4=(1,0,1,1,d,1) | 5 | OPEN: G(U4)!=1 |
| M45 | Z=(1,0,0,2,d,1) | 12 | M56 replies to S_(d+1)=1, Section 3 |
| M56 | U5=(1,0,0,1,d+1,1) | 5 | OPEN: G(U5)!=1 |
| M67 | (1,0,0,1,1,d+1) | 12 | M56 replies to H_(d+2)=(1,0,0,1,d+2)=1 |
| drop | (1,0,0,1,1,d) | 14 | P, hence value 0 |

For the last positive reply, d+2 is odd and at least 5, within H's
positive-odd domain. The two zero rows are proved uniformly by
Section 5, not inferred by parameter sampling.

The exact residual theorem is therefore

$$\boxed{G(B_d)=1\quad\Longleftrightarrow\quad
G(U_i(d))\ne1\text{ for every }1\le i\le5.}\tag{2}$$

Equivalently, B_d avoids 1 exactly when at least one of these five
literal children has value 1. The table already contains a zero;
all five other rows are excluded from 1. Thus the equivalence
follows directly from mex. No side of this alternative is proved.
No exact value, lower bound beyond nonzero, or parent exclusion is
silently assigned to B_d.

The candidate short interface A_d=(1,1,0,1,1,d,1) has D2 child
exactly B_d. Consequently this note neither supplies the wanted
exclusion B_d!=1 nor refutes A_d=1. It does rigorously invalidate
the proposed Z_d=1 reply route and reduce B's test to (2).

## 5. Uniform finite-state identities and affine collisions

For a variable tuple use its literal word u E^(p+b) v, with p=c in
the S table and p=d in the B table. The rows below give
q=delta(0,u), r=delta(q,E^(m+b)), delta(r,EE)=r, and the final state
s=delta(r,v), where m=2 for S and m=3 for B. Since all allowed
parameters equal m+2h, h>=0, these identities prove the states on
the full domain. A rejecting state never supplies a positive value.

### S_even profiles

| Operations | Prefix u | q | Initial E exponent | r=delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EEN` | 5 | 2 | 5 | `N` | 2 |
| D4 | `ENNNEN` | 10 | 2 | 2 | `N` | 5 |
| D5 | `ENNNEEN` | 12 | 1 | 15 | `N` | 12 |
| M12,M23,M34 | `ENNEEN` | 2 | 2 | 2 | `N` | 5 |
| M45 | `ENNN` | 3 | 4 | 9 | `N` | 12 |
| drop | fixed word `ENNNEEN` | — | — | — | — | 12 |

### B_odd profiles

| Operations | Prefix u | q | Initial E exponent | r=delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENEN` | 10 | 3 | 4 | `NEN` | 2 |
| D4 | `ENNNNEN` | 5 | 3 | 8 | `NEN` | 5 |
| D5 | `ENNNENN` | 13 | 3 | 15 | `NEN` | 12 |
| D6 | `ENNNENEN` | 3 | 2 | 9 | `NEN` | 12 |
| D7 | `ENNNENEN` | 3 | 3 | 11 | `NN` | 12 |
| M12,M23,M34 | `ENNENEN` | 5 | 3 | 8 | `NEN` | 5 |
| M45 | `ENNNEEN` | 12 | 3 | 15 | `NEN` | 12 |
| M56 | `ENNNEN` | 10 | 4 | 2 | `NEN` | 5 |
| M67 | `ENNNENEN` | 3 | 4 | 9 | `N` | 12 |
| drop | `ENNNENEN` | 3 | 3 | 11 | `N` | 14 |

For two displayed affine tuples, equality requires equal lengths and
all coordinate equations (a-a')p+(b-b')=0. Solving these equations
exactly and intersecting with the parameter's parity and lower bound
shows no additional collision. There are 15 such different-row
comparisons for S and 45 for B. These count all pairs, including
those excluded immediately by unequal lengths or constants.

The only new mathematical induction is S at even c, anchored in
accepted S0. Accepted source values feed S, then S feeds the Z
exclusion and the B residual. B or A is never used in this chain.

## 6. Author execution and scope boundary

This proof uses newly written symbolic one-step tables, exact affine
collision solving, finite DFA seeds with EE fixed points, and the
six literal reply identities. No SG evaluation, recursion, game-tree
expansion, parameter sampling/sweep, old-program/test/certificate
execution, or CI run occurred. The old DFA file is parsed as literal
AST data only. Source bytes were matched to the fixed commit.

The author is not an independent reviewer. This frozen text needs
separate mathematical review before its conclusions are promoted.
Exploratory inventories for T=(1,0,0,1,1,d,0) and Y=(1,0,1,1,d,0)
are retained in author evidence but add no positive-value theorem.
An attempted even-B profile check was stopped by a genuine failed
EE-fixed-point assertion at the c=2 boundary; it is retained and is
not a premise of any result here. There is no repaired or accepted
even-B claim. The initial tentative thought that B might already be
proved 1 was corrected immediately upon reading B's full table.
No such tentative value was included in this proof or promoted.

## Appendix. Fixed source hashes

| Accepted source | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | `ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
