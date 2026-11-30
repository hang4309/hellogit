# Q: an odd terminal support reduces the D4 short gap to two conditions

**Status:** independently reviewed for the exact support and conditional scopes. See the [D4 review record](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and [current Q Section 28](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#28-original-d4-complete-reductions-and-two-short-gap-conditions-30-november-2026). Original D4 remains open. The frozen mathematical body below is preserved. Earlier five- and three-condition Bgap statements are valid intermediate stages; the [odd-gap supplement](CRIM4_Q_D4_ODD_GAP_REPLIES.md) gives the current two-condition test.

**Fixed accepted input:** `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.

For arbitrary odd integers d>=3, define

$$J_d=(1,0,2,d),\qquad W_d=(1,0,0,2,d,0).$$

We prove

$$\boxed{G(J_d)=G(W_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}$$

Then the actual M45 reply from U3=(1,0,0,1,1,d,0) reaches W_d,
proving G(U3)!=1. Together with two old-value replies below, this
reduces the companion's five-condition B test to exactly two
unsettled exclusions. No value of B, the larger endpoint A,
original D4 H, the original parent, or general Q is assigned here.

## 1. Source contracts and the separately frozen dependency

[Game](CRIM4_COMPOSITION_GAME.md), Sections 1-2, gives positive
decrement with leading-zero trimming, adjacent merge, and final
deletion. Internal and final zeros remain. Every reply index below
belongs to its displayed child.

The companion [even short support](CRIM4_Q_D4_GAP_S_SUPPORT.md)
has frozen SHA-256
`d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c`.
It proves S_c=(1,0,0,2,c)=1 for all even c>=0, with the actual S0
base. Its complete ten-child B table and five-condition equivalence
are reused unchanged. That manuscript uses no J,W or any theorem
in this supplement. The present proof is conditional only on its
separate mathematical acceptance and the accepted inputs below.

| Abbreviation | Exact accepted value | Source and domain used |
|---|---|---|
| S2Rows | G(2,t)=G(1,0,t)=3 | [S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), Section 2.2; positive odd t=d or d+2 |
| Pold | G(1,0,1,d)=2 | [Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part II Section 2; positive odd d |
| Yold | G(1,2,t)=2 for odd t>=1, 1 for even t>=0 | Four Part III Section 3, equation (3.1); t=d and t=d-1>=2 |
| Hold | G(1,0,0,1,t)=1 for positive odd t | Four Part II Section 2, equation (2.2); t=d and d+2 |
| Brect | G(1,0,0,t,0)=3 for positive odd t | Four Part III Section 2, equation (2.3); t=d+2>=5 |
| Three | G(1,1,1,d,1)=1 for positive odd d | [Three-left interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), equation (1); same d>=3 |

The accepted 17-state DFA is used solely for P/N. It starts at 0,
has transition columns E,N and accepting states {0,1,2,4,10,14,16}.
The literal data are read by AST, not by executing the old program.
A rejecting state gives no positive nimber. Every non-P row below
has either an exact accepted value other than 1, or a specified
legal move to value 1. Both full tables therefore have a zero
option and omit 1, which proves their mex is 1.

## 2. All-parameter profile and collision convention

Each variable tuple has word u E^(d+b) v. The table records
q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r and final state
delta(r,v). Since d=3+2k for arbitrary k>=0, this proves each
listed state for the entire domain. The fixed drop word of J is
read directly. No parameter is sampled or extrapolated.

For distinct displayed rows, equality is tested by all affine
coordinate equations with equal tuple length, intersected with
odd d>=3. All 15 pairs for each table are unequal throughout that
domain. The grouped zero merges and final merge/drop are exactly
the duplicate groups shown; no additional endpoint collision occurs.

## 3. Complete J table: `(1,0,2,d)`

7 raw operations, 6 distinct children: 1 P and 5 N.

| Operation(s) | Exact child | DFA state | Complete exclusion of one |
|---|---|---:|---|
| D1 | `(2,d)` | 5 | 3 by S2 Section 2.2: (2,d), positive odd d |
| D3 | `(1,0,1,d)` | 5 | 2 by Four II.2: (1,0,1,d), positive odd d |
| D4 | `(1,0,2,d-1)` | 5 | M12 to old (1,2,d-1)=1, even d-1>=2 |
| M12, M23 | `(1,2,d)` | 12 | 2 by Four III.3 (3.1): (1,2,d), positive odd d |
| M34 | `(1,0,d+2)` | 5 | 3 by S2 Section 2.2: (1,0,d+2), positive odd d+2 |
| drop | `(1,0,2)` | 2 | P, value 0 |

All legal positive decrements, adjacent merges, and final deletion are listed. The full option set contains zero and omits one, so this family has SG 1.

| Operation(s) | Prefix u | q | 3+b | r=delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EEN` | 5 | 3 | 8 | `N` | 5 |
| D3 | `ENNEN` | 5 | 3 | 8 | `N` | 5 |
| D4 | `ENNEEN` | 2 | 2 | 2 | `N` | 5 |
| M12, M23 | `ENEEN` | 12 | 3 | 15 | `N` | 12 |
| M34 | `ENN` | 7 | 5 | 8 | `N` | 5 |
| drop | fixed `ENNEEN` | - | - | - | - | 2 |

## 4. Complete W table: `(1,0,0,2,d,0)`

9 raw operations, 6 distinct children: 1 P and 5 N.

| Operation(s) | Exact child | DFA state | Complete exclusion of one |
|---|---|---:|---|
| D1 | `(2,d,0)` | 2 | P, value 0 |
| D4 | `(1,0,0,1,d,0)` | 5 | drop to old H_d=(1,0,0,1,d)=1 |
| D5 | `(1,0,0,2,d-1,0)` | 12 | drop to companion S_(d-1)=1 |
| M12, M23, M34 | `(1,0,2,d,0)` | 5 | drop to new J_d=1 |
| M45 | `(1,0,0,d+2,0)` | 12 | 3 by Four III.2 (2.3), parameter d+2 odd |
| M56, drop | `(1,0,0,2,d)` | 12 | D5 to companion S_(d-1)=1 |

All legal positive decrements, adjacent merges, and final deletion are listed. The full option set contains zero and omits one, so this family has SG 1.

| Operation(s) | Prefix u | q | 3+b | r=delta(r,EE) | Tail v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | `EEN` | 5 | 3 | 8 | `NN` | 2 |
| D4 | `ENNNEN` | 10 | 3 | 4 | `NN` | 5 |
| D5 | `ENNNEEN` | 12 | 2 | 12 | `NN` | 12 |
| M12, M23, M34 | `ENNEEN` | 2 | 3 | 4 | `NN` | 5 |
| M45 | `ENNN` | 3 | 5 | 11 | `NN` | 12 |
| M56, drop | `ENNNEEN` | 12 | 3 | 15 | `N` | 12 |

## 5. Actual moves, least parameter, and dependency direction

In J's D1 operation both the new first zero and the following old
zero are trimmed. In W's D1 operation all three leading zeros are
trimmed, leaving (2,d,0). Only leading zeros are removed this way.

The J central child has even parameter d-1>=2. M12 merges 1+0,
reaching (1,2,d-1), within Yold's full even domain. This proves J
without an induction or a value at J1. W then uses the already
proved J as a reply from its common zero-merge child.

W's D5 child is (1,0,0,2,d-1,0); deleting its final zero gives
exactly S_(d-1). Its common M56/drop child is S_d at an odd
parameter; decrementing that child's fifth coordinate reaches the
same S_(d-1). No value for odd S_d is asserted. The companion S
theorem is only called at even d-1>=2, including S2 when d=3.
The other new supports use old odd-domain values at d>=3 or d+2>=5.
No theorem restricted to even c>=4 is applied at c=2.

The dependency graph is accepted old inputs -> J, and accepted
inputs plus the independent even S theorem plus J -> W. Then W
feeds the U3 exclusion below. There is no backward dependence on
B, A, H, or a later positive-value assertion.

## 6. The remaining B test has two unresolved children

Write B_d=(1,0,0,1,1,d,1). Its full 12-operation/10-child table
in the frozen companion has two P rows; three other rows already
avoid 1; and five unresolved rows U1,...,U5. The following three
literal replies settle U3,U4,U5:

| B child | One legal reply | Proven value of target |
|---|---|---|
| U3=(1,0,0,1,1,d,0) | M45 -> W_d=(1,0,0,2,d,0) | 1, equation (1) |
| U4=(1,0,1,1,d,1) | M12 -> (1,1,1,d,1) | 1, Three at odd d>=3 |
| U5=(1,0,0,1,d+1,1) | M56 -> (1,0,0,1,d+2) | 1, Hold at odd d+2>=5 |

Each of these three children therefore differs from 1. Reusing
the companion's complete table gives the sharpened exact theorem

$$\boxed{G(B_d)=1\quad\Longleftrightarrow\quad
G(1,0,0,1,0,d,1)\ne1\quad\text{and}\quad
G(1,0,0,1,1,d-1,1)\ne1.}\tag{2}$$

Equivalently, B_d differs from 1 exactly when at least one of these
two remaining children has value 1. Neither alternative is proved
here. The earlier five-condition and three-condition formulations
remain logically valid stages of the reduction; equation (2) is
the current sharper statement. This supplement does not turn a
child's having an SG-1 reply into any exclusion of value 2 or 3.

## 7. Evidence boundary

The new mathematical checks concern exactly two named one-step
tables (16 raw operations, 12 distinct successors, 30 pair
comparisons) and the eight specified reply identities above.
There is no SG evaluator, recursive game expansion, parameter
sampling/sweep, execution of old programs/tests/certificates, or CI.
This author object requires separate Reviewer and fresh-context
Verifier acceptance. The full earlier frozen manuscripts are not
edited to erase their intermediate states or prior unsuccessful
candidate routes.

### Accepted source hashes

| Source | SHA-256 |
|---|---|

| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | `39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126` |
