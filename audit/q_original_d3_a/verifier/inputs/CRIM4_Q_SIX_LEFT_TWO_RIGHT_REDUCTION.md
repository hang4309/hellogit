# Q: the exact eighteen-child reduction for X_d(6,2)

**Current checkpoint:** [Q Section 38](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#38-the-o-m89-reply-closes-o-and-two-original-parent-rows-1-december-2026)
and the [O-M89 proof](CRIM4_Q_O_M89_REPLY_TWO.md) prove
O_d=(1,1,1,0,0,1,d,1,1)=2 for all odd d>=3. The proof
first closes O-M89 by W=(1,2,0,0,1,d,2)=2, then uses the
actual O1 base and strict central descent; all c=2 boundaries
are separate complete proofs, not domain extrapolations.

The original D4 child (1,1,1,0,1,1,d,1,1) has local D5 to O.
The original D5 child (1,1,1,1,0,1,d,1,1) has local D4 to O.
These are two different rows, each now proved to avoid two.

| Parameter | Closed rows | Remaining original operations |
|---|---:|---|
| odd d>=5 | 15/18 | D3,M23,M45 |
| d=3 | 14/18 | D3,D7,M23,M45 |

The open tuples are D3=(1,1,0,1,1,1,d,1,1),
M23=(1,2,1,1,1,d,1,1), M45=(1,1,1,2,1,d,1,1), plus
D7=(1,1,1,1,1,1,2,1,1) only at d=3. Parent equality,
X5(6,2)=2, general Q=3 and the staircase formula remain open.
See the [independent audit](../audit/CRIM4_Q_O_M89_REVIEW.md).
The body from the original Status marker below is preserved byte-for-byte
history, including its initial counts. Continue only Q, next original D3.
PR #5 remains Draft; no merge, main edit or baseline synchronization.

**Status:** independently reviewed for the stated auxiliary lemmas,
conditional reductions and certificate obstructions. The target
X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md).
Review requirements in the preserved author body have been met for
this stated scope; frozen originals and revisions remain archived.
**Fixed accepted-input checkpoint:**
`5275716774783ba7434176e07e4f6d64d6062fac`.

Write

$$P_d=X_d(6,2)=(1,1,1,1,1,1,d,1,1),\qquad d\ge3\text{ odd}.$$

This note supplies a complete symbolic one-step ledger and the exact
scope of its already justified exclusions. In particular its selected
target is P5. It does not infer a positive value from a rejecting DFA
state or from a parameter sample.

## 1. Fixed inputs and the eight immediate exclusions

All the following are accepted inputs at the fixed checkpoint:

| Name | Exact statement used |
|---|---|
| Composition | `CRIM4_COMPOSITION_GAME.md`, Section 2: positive decrement, leading-zero trimming, adjacent merge, and final deletion |
| Old | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`: odd spike with odd outer total is P; Section 3.3 Theorem 3 gives the specified OAE-prefix terminal-zero value one |
| V2 | `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1): G(X_t(4,2))=2 for every odd t>=3 |
| Odd6 | `CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md`, equation (1): G(X_t(6,0))=2 for every odd t>=3 |
| P/N | The accepted 17-state DFA, read as a literal transition table only; no old checker is executed |

The prefix S6=(1^6) is OAE. Old's specific lift, applied to
Y_d(1)=(d,1,0), gives G(1^6,d,1,0)=1. This is not a general
claim that OAE prefixes preserve positive Grundy values.

The already proved zero and one witnesses of P_d are respectively
its final deletion X_d(6,1)=0 and its final decrement
(1^6,d,1,0)=1. Both hold throughout odd d>=3. Their proofs
are reused, rather than redone here.

## 2. Complete parent option table

D_i decrements coordinate i of P_d; M_ij merges its adjacent
coordinates i,j. Indices in a reply are local to the displayed child.

| Parent move | Complete child | Justification from the fixed inputs |
|---|---|---|
| D1 and trim | (1,1,1,1,1,d,1,1)=X_d(5,2) | 0 by Old, odd outer total 7 |
| D2 | (1,0,1,1,1,1,d,1,1) | Decrement the leading 1 and trim both leading zeros to X_d(4,2)=2 |
| D3 | (1,1,0,1,1,1,d,1,1) | Not closed by these fixed-input replies |
| D4 | (1,1,1,0,1,1,d,1,1) | Not closed by these fixed-input replies |
| D5 | (1,1,1,1,0,1,d,1,1) | Not closed by these fixed-input replies |
| D6 | (1,1,1,1,1,0,d,1,1) | Not closed by these fixed-input replies |
| D7 | (1,1,1,1,1,1,d-1,1,1)=X_(d-1)(6,2) | Not closed by these fixed-input replies |
| D8 | (1,1,1,1,1,1,d,0,1) | Not closed by these fixed-input replies |
| D9 | (1,1,1,1,1,1,d,1,0) | 1 by the specified Old OAE-prefix Y_d(1) theorem |
| M12 | (2,1,1,1,1,d,1,1) | Not closed by these fixed-input replies |
| M23 | (1,2,1,1,1,d,1,1) | Not closed by these fixed-input replies |
| M34 | (1,1,2,1,1,d,1,1) | Not closed by these fixed-input replies |
| M45 | (1,1,1,2,1,d,1,1) | Not closed by these fixed-input replies |
| M56 | (1,1,1,1,2,d,1,1) | Merge local coordinates 5,6 (2+d) to X_(d+2)(4,2)=2 |
| M67 | (1,1,1,1,1,d+1,1,1) | Merge local coordinates 5,6 (1+d+1) to X_(d+2)(4,2)=2 |
| M78 | (1,1,1,1,1,1,d+1,1) | Merge local coordinates 7,8 to X_(d+2)(6,0)=2 |
| M89 | (1,1,1,1,1,1,d,2) | Delete the final 2 to X_d(6,0)=2 |
| Delete final 1 | (1,1,1,1,1,1,d,1)=X_d(6,1) | 0 by Old, odd outer total 7 |

All nine coordinates are positive. Thus the nine decrements, eight
adjacent merges, and final deletion exhaust the legal operation types.
They give eighteen distinct children, including at d=3:

- D2--D9 have nine coordinates. Seven have one zero in mutually
  different positions; D7 has no zero and has d-1>=2 in position 7.
- The ten other children have eight coordinates. D1 and final deletion
  have their sole entry d>=3 in different positions. M12--M56 have
  d in position 6 and a 2 at a different one of positions 1--5.
  M67 and M78 have their sole entry d+1>=4 in positions 6 and 7.
  M89 has d in position 7 and a final 2. None can coincide.

Every recorded reply is one legal move, and each target parameter is
either odd d>=3 or odd d+2>=5. Hence V2 and Odd6 are used within
their exact proved domains. These eight exclusions do not depend on
the value of P_d or of an unproved smaller instance P_(d-2).

## 3. Exact P/N inventory and limits of the reduction

For reference, reading the complete child words through the fixed DFA
gives these exact final states throughout odd d>=3:

| Children | Final DFA state |
|---|---:|
| D1 | 14 |
| Final deletion | 2 |
| D3, D5, M23, M45, M67 | 12 |
| D2, D4, D6, D7, D8, D9, M12, M34, M56, M78, M89 | 5 |

Only states 14 and 2 in this inventory are accepting. A finite seed
at the least E-run exponent and an exact EE fixed point prove every
parameter assertion; this is a finite transition proof, not a sweep
over d. The nonaccepting states assert only N status, never an exact
positive Grundy value.

Consequently, using only the fixed-input replies above, the precise remaining
condition for G(P_d)=2 is that the following ten children all avoid 2:

$$D3,D4,D5,D6,D7,D8,M12,M23,M34,M45.$$

The existing witnesses already force G(P_d)>=2, but they cannot
distinguish value 2 from a larger value. The full no-two condition
is independent of those witnesses. No general Q exclusion, exact
Q=3, or staircase conclusion follows from this initial reduction.

## 4. New symbolic verification scope

The accompanying new checker constructs only this named parent's
one-step table, solves affine child-collision equations over odd d>=3,
checks the five individually specified reply identities, and evaluates
exact finite DFA orbits. It does not evaluate any Grundy function,
expand a game tree, sample parameter values, execute an old program,
or rerun a previous certificate. Positive values come from the precise
accepted theorem inputs above.

Independent mathematical review must bind this draft and all later
new helper inputs before publication. Publication checks are separate
byte/diff checks and must not repeat already completed mathematics.
