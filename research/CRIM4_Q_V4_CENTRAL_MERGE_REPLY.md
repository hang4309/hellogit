# Q module: a direct central merge closes M6,7

**Status:** proved by one legal merge and the established v=2 base.
**Input checkpoint:** 58318f773fc9d1d340ce6a120122b224ab9d7089.
**Origin:** the user pointed out the direct merge below after the v=4 review.

Write X_d(a,b)=(1^a,d,1^b), and put
$$
B_d=(1,1,1,1,d,2,1,1).
$$
In the eighteen-child list of X_d(4,4), this is row M6,7. We prove
$$
\boxed{G(B_d)\ne2\quad(d\ge1\text{ odd}).}
\tag{1}
$$
For the current v=4 reduction, only odd d>=5 is needed. This result
removes M6,7 from the unresolved list; the current count is fifteen
closed children and three remaining exclusions on that domain.

## 1. The legal one-step reply

The [composition move rules](CRIM4_COMPOSITION_GAME.md#2-exact-translation-of-legal-moves)
allow any adjacent pair of increments to be merged into its sum.
Coordinates five and six of B_d are d and 2. Merging them gives
$$
(1,1,1,1,d,2,1,1)
\longrightarrow
(1,1,1,1,d+2,1,1)=X_{d+2}(4,2).
\tag{2}
$$
This is one move from B_d. No coordinate decrement, second reply,
or leading-zero normalization is needed.

The [endpoint-completed v=2 base](CRIM4_Q_FOUR_LEFT_BASE_D3.md),
equation (1), states G(X_e(4,2))=2 for every odd e>=3.
For odd d>=1, e=d+2 is odd and at least three. Thus the target in
(2) has value 2. Since a position's SG value differs from every
option value, (1) follows. No exact value of B_d is asserted.

The earlier [v=2 base](CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md#4-full-mex-of-x_d42-for-odd-d5)
already suffices for odd d>=3, because d+2>=5. In particular the
entire v=4 domain odd d>=5 was covered before the d=3 endpoint
extension. Only the optional d=1 instance of (1) needs that extension.
At d=5 the reply is B_5 -> X_7(4,2), whose value 2 was already proved.

## 2. Corrected eighteen-child reduction

The [current eighteen-child table](CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md)
retains all eighteen children and changes the classification of M6,7.
The other fourteen established exclusions are unchanged. For odd
d>=5, exactly these three exclusions remain in the research ledger:
$$
\begin{aligned}
G(2,1,1,d,1,1,1,1)&\ne2,\\
G(1,2,1,d,1,1,1,1)&\ne2,\\
G(1,1,1,1,d,1,2,1)&\ne2.
\end{aligned}
\tag{3}
$$
The parent already has zero and one witnesses. Therefore its desired
value 2 is equivalent to all three exclusions (3) together. This is
not a proof of G(X_d(4,4))=2.

The old-input subtotal is twelve, including M6,7; the previously
proved Z and C inputs add one and two respectively, giving fifteen.
The earlier 11+1+2=14 ledger overlooked the elementary reply (2).
This is a correction of the obstruction accounting, not a new proof
of the v=2 base or an additional positive-value J theorem.

## 3. What this changes about the J route

The former proposed reply B_d -> (1^4,d,2,0,1) is still a legal move,
but its target's SG-2 value remains unproved. It is no longer needed
to exclude SG 2 from B_d. No S4-prefixed J equality is inferred.

The two left-merge children in (3) still have the common sufficient
candidate (3,1,d,1,1,1,1), whose value 2 is unproved. The remaining
right-merge child still has the proposed target (1^4,d-1,1,2,1),
also unproved. Neither candidate is a necessary route.

The complete v=4 reduction retains odd d>=5; (1) does not lower the
domains of the independent Z or D/C strip theorems. General even-even
X5, the full u=4 strip, general Q exclusion and the staircase claim
remain open. The argument is the single symbolic move (2) and an
existing theorem-domain substitution; it uses no SG computation,
parameter sweep, old-test rerun, or reproof of earlier lemmas.
