# Q continuation checkpoint: the partial X5(6,0) boundary ledger

**Historical checkpoint:** this file preserves the earlier partial ledger
and its original evidence. The [complete odd-boundary proof](CRIM4_Q_SIX_LEFT_ODD_BOUNDARY_CLOSURE.md)
now establishes G(X_d(6,0))=2 for every odd d>=3, including X5(6,0),
and closes all six rows left after the even-row one-witness. Subsequent
open/remaining statements in this file describe the historical checkpoint.
Current scope and the next X5(6,2) no-two task are in
[Q Section 21](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#21-the-six-left-odd-boundary-is-closed-30-november-2026).

**Status:** independently reviewed partial ledger; no parent SG value or SG-1 witness is proved.
**Fixed source checkpoint:** `51e8d15167099ac50de40762d6ab717c0592960a`.
**Review and publication scope:** the complete first-move ledger and its fixed-input
exclusions were independently checked in this continuation; see the
[review record](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md). The original
author draft is archived there without alteration. Its fixed source checkpoint
is intentionally older than the current continuation checkpoint.

This note preserves a first-move analysis of

$$
P=X_5(6,0)=(1,1,1,1,1,1,5).
$$

Its sources are only the fixed Q notes below. The independently checked
assembly proves the exclusions stated here, while the parent SG value, a one
witness, and seven no-two obligations remain unproved. The now-proved A
positive-even-right strip does not cover this zero-right-side boundary or
justify interchanging axes. The current follow-up reductions and failed
terminal replies are summarized in [Q Section 19](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#19-the-six-left-zero-right-boundary-remains-open-30-november-2026).

## 1. Exact fixed sources

All links point to the fixed commit, not a moving branch.

| Abbreviation | Exact source and sections used |
|---|---|
| Q | [CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md](https://github.com/hang4309/open-math-research/blob/51e8d15167099ac50de40762d6ab717c0592960a/research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md), Sections 2, 4, 7.2, 7.3 and 17 |
| Old | [CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md](https://github.com/hang4309/open-math-research/blob/51e8d15167099ac50de40762d6ab717c0592960a/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), Section 3 and Corollary 3.1 |
| Four | [CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](https://github.com/hang4309/open-math-research/blob/51e8d15167099ac50de40762d6ab717c0592960a/research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part II, exact four-left-one row formula |
| Interface | [CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md](https://github.com/hang4309/open-math-research/blob/51e8d15167099ac50de40762d6ab717c0592960a/research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), statement and Section 6 |
| Closure | [CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md](https://github.com/hang4309/open-math-research/blob/51e8d15167099ac50de40762d6ab717c0592960a/research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md), Sections 3.1 and 4A.3 |

The fixed Q Section 17 still explicitly leaves the even-u>=6, v=0 SG-1
witness gap open. Q Sections 7.2--7.3 provide the general exact-zero-option
classification and remaining mex conditions. Old Corollary 3.1's terminal-zero
one witness requires v>=2 and explicitly does not apply when v=0. Thus none
of these fixed theorems assigns G(X5(6,0))=2.

## 2. Complete one-step taxonomy

The parent has seven positive coordinates. Its legal increment operations
are seven decrements, six adjacent merges, and one final deletion. They give
the fourteen distinct compositions below. The indices refer to the seven
coordinates of (1,1,1,1,1,1,5).

By fixed Q Section 7.2, only D1 and the final-deletion child are P. Every
other listed child is N. The positive exclusions in the final column are
independently reviewed deductions from the fixed values.

| Operation | Exact child | Established information from fixed inputs |
|---|---|---|
| D1: decrement first left 1 and trim | (1,1,1,1,1,5) | SG 0: X5(5,0), by Q Sections 4 and 7.2 |
| D2: decrement second left 1 | (1,0,1,1,1,1,5) | SG>=3; the explicit 0,1,2 witnesses are in Section 3 below |
| D3: decrement third left 1 | (1,1,0,1,1,1,5) | SG!=2: drop final 5; the target is conjugate to (1,1,1,2,1)=2 by Interface Section 6 |
| D4: decrement fourth left 1 | (1,1,1,0,1,1,5) | No-two obligation open |
| D5: decrement fifth left 1 | (1,1,1,1,0,1,5) | No-two obligation open |
| D6: decrement sixth left 1 | (1,1,1,1,1,0,5) | No-two obligation open |
| D7: decrement central 5 | (1,1,1,1,1,1,4) | X4(6,0); no-two obligation open, and its candidate SG-1 value is not established |
| M12: merge coordinates 1 and 2 | (2,1,1,1,1,5) | No-two obligation open |
| M23: merge coordinates 2 and 3 | (1,2,1,1,1,5) | No-two obligation open |
| M34: merge coordinates 3 and 4 | (1,1,2,1,1,5) | No-two obligation open |
| M45: merge coordinates 4 and 5 | (1,1,1,2,1,5) | SG!=2: drop final 5 to (1,1,1,2,1)=2 by Interface Section 6 |
| M56: merge coordinates 5 and 6 | (1,1,1,1,2,5) | SG>=3; explicit witnesses in Section 3 |
| M67: merge last left 1 with 5 | (1,1,1,1,1,6) | X6(5,0); SG>=3, explicit witnesses in Section 3 |
| Delete final 5 | (1,1,1,1,1,1) | SG 0: even staircase S6, as in Q Section 7.2 |

The reviewed ledger therefore records seven no-two exclusions among
fourteen children: D1,D2,D3,M45,M56,M67 and final deletion. The remaining
seven no-two obligations are

$$
D4,\ D5,\ D6,\ D7,\ M12,\ M23,\ M34.
$$

This accounting does not establish an SG-1 child. In particular, the parent
has not been reduced to seven exclusions alone: a one witness is still needed.

## 3. Exact fixed positive values behind the exclusions

Let A=(1,1,1,1). Fixed Four Part II proves

$$
G(A\diamond(c))=
\begin{cases}
1,&c>0\text{ odd},\\
2,&c>0\text{ even}.
\end{cases}
$$

Fixed Interface Section 6 proves G(1,1,1,2,1)=2. The relevant conjugations,
obtained by reversing the boundary word and exchanging E/N, are

$$
(1,0,1^4)'=(1^4,2),\qquad
(1,1,0,1^3)'=(1^3,2,1).
$$

Thus the final-deletion targets from D2,D3,M45,M56 have the indicated
fixed SG-2 values. The three stronger lower bounds in the table have these
explicit single-move 0,1,2 witnesses:

| Child | SG-0 option | SG-1 option | SG-2 option |
|---|---|---|---|
| D2=(1,0,1^4,5) | Merge away its zero to X5(5,0), P by Q Section 4 | Decrement its first 1 and trim both leading zeros to (1^4,5), value 1 by Four II | Delete 5 to (1,0,1^4), conjugate to (1^4,2), value 2 by Four II |
| M56=(1^4,2,5) | Decrement 2 to 1, giving X5(5,0) | Merge 2+5 to (1^4,7), value 1 by Four II | Delete 5 to (1^4,2), value 2 by Four II |
| M67=(1^5,6) | Decrement 6 to 5, giving X5(5,0) | Merge its last left 1 with 6 to (1^4,7), value 1 by Four II | Decrement its first 1 and trim to (1^4,6), value 2 by Four II |

D2,M56,M67 are all at least 3 and therefore cannot serve as the missing
one witness. The
remaining possible one-witness set in this ledger is

$$
\{D3,D4,D5,D6,D7,M12,M23,M34,M45\}.
$$

No claim is made that any member of this set actually has SG 1.

## 4. The D4/M34 terminal-deletion route is not a value-two certificate

The superficially similar deletions are

$$
D4\longrightarrow(1,1,1,0,1,1),\qquad
M34\longrightarrow(1,1,2,1,1).
$$

The first target is conjugate to the second. Fixed Closure Section 3.1 proves
G(1,1,2,0,1)=2, and Section 4A.3 explicitly uses the legal response

$$
(1,1,2,1,1)\longrightarrow(1,1,2,0,1).
$$

Therefore the common target/conjugacy class is not SG 2. Its exact value
is not needed. Consequently these final-deletion moves cannot supply
SG-2 replies for D4 or M34; the successful neighboring rows do not extend
to the middle pair by analogy.

## 5. Recommended next continuation and exact logical gap

Keep the next selected parent as X5(6,0), with the missing SG-1 witness
stated first. Fixed Q Section 7.3 identifies the natural central candidate

$$
G(X_4(6,0))=G(1^6,4)=1,
$$

but does not prove it. This candidate equality is a sufficient route to a
one witness, not a necessary condition for G(X5(6,0))=2. Another child
could provide the one witness. Even proving the central candidate would
leave the other six currently unclosed no-two obligations.

For this particular central route, Q Section 7.3 also records the separate
necessary no-one check for its central child X3(6,0)=(1^6,3). The fixed DFA
only establishes that X3(6,0) is nonzero; it does not establish G!=1.
This is a dependency warning inside Q, not authorization to begin a broad
X3/T classification or change the active module.

The current continuation keeps this same parent. The
[central reduction](CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md) and
[direct D3 reduction](CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md) record
separate conditional routes; neither supplies an SG-1 witness. The
[short endpoint proof](CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md) explains
why final deletion cannot supply SG-2 replies for any of the seven open rows.
Continue only Q, without SG recursion, sweeps or old-test reruns.

## 6. Method and authority limits

This note was assembled by reading fixed Git objects and applying existing
named theorems to explicit one-step moves and conjugate positions. No SG
evaluator, recursion, game-tree expansion, parameter sweep, old test or CI
was run. The separate [audit](../audit/CRIM4_Q_SIX_LEFT_BOUNDARY_REVIEW.md)
records independent verification of this ledger and the current follow-up
notes. The old C3 and A strip proofs remain fixed inputs and were not redone.
