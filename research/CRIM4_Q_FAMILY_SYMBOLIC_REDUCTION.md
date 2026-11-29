# CRIM Q-family: symbolic response reduction

**Target:** prove
`G(Q(a,b))=3` for `a,b>=0`, `a+b` odd, `a+b>=5`, where
`Q(a,b)=(1^a,4,1^b)`.

**Status:** the complete symbolic move/response geometry is now derived below. This is a reduction, **not yet an infinite Grundy proof**. The remaining positive-nimber inputs are stated explicitly; no finite table is promoted to a theorem.

## 1. Single-spike notation and partition form

For (d\ge 1), put
[
X_d(a,b)=(1^a,d,1^b),\qquad N=a+b.
]
Its bottom-to-top row lengths are
[
1,2,\ldots,a,\ a+d,\ a+d+1,\ldots,a+d+b.
]
Equivalently, as a partition in decreasing order,
[
\lambda_d(a,b)=
(a+b+d, a+b+d-1,\ldots,a+d, a,a-1,\ldots,1),
]
with the empty tail omitted when (a=0), and the initial descending block reduced to its single term when (b=0). Thus
[
Q(a,b)=X_4(a,b)=S_a\diamond[4]\diamond S_b.
]
The number of rows is (N+1), the largest part is (N+d), and the Dyson rank is (d-1).

The canonical boundary word is
[
(EN)^a E^dN(EN)^b.
]

## 2. Exact symbolic move taxonomy for (X_d(a,b))

Use the proved increment-game encoding: a column deletion decrements one positive increment; an internal row deletion merges adjacent increments; deleting the top row drops the last increment.

Every move from (X_d(a,b)) is in exactly one of these classes.

1. **Central-column deletion.** Any of the (d) columns in the central gap decrements (d) to (d-1), giving (X_{d-1}(a,b)).
2. **Left-staircase column deletion.** A column in the left staircase decrements one of the left-hand 1-increments. If it is the first column, leading-zero trimming gives (X_d(a-1,b)); otherwise it creates one zero increment.
3. **Right-staircase column deletion.** A column in the right staircase creates one zero increment among the right-hand 1-increments.
4. **Left-staircase row deletion.** Merging two adjacent left 1-increments creates a 2; deleting the row immediately below the central gap merges (1+d) to (d+1).
5. **Right-staircase row deletion.** Merging two adjacent right 1-increments creates a 2; deleting the central row (when a right staircase exists) merges (d+1) to (d+1).
6. **Top-row deletion.** If (b>0), this gives (X_d(a,b-1)). If (b=0), the top row is the central row and the result is the staircase (S_a).

These cases are exhaustive because the increment encoding has only the three legal move types: decrement a positive increment, merge adjacent increments, or delete the final increment.

## 3. Perpendicular-response lemma

For a row deletion, define its perpendicular response to be deletion of the column whose index equals the length of the deleted row. For a column deletion (j), define its perpendicular response to be deletion of the row whose index equals the height of column (j) in the original partition. The boundary cases where that response is unavailable are handled directly below.

**Lemma.** Every non-central move from (X_d(a,b)), except the top-row deletion when (b=0), either is already (X_d(a-1,b)) or (X_d(a,b-1)), or has a legal perpendicular response whose resulting position is exactly one of those two positions.

In particular, the response target is independent of the location of the deleted row/column within its staircase block.

**Proof.**

Write (N=a+b), so the partition has (N+1) rows.

- Suppose column (j) is deleted in the left staircase, with (2\le j\le a). Its height is
  [
  \lambda'_j=N+2-j.
  ]
  In increment coordinates, the first move changes the (j)-th increment from 1 to 0. Deleting row (\lambda'_j) is, in bottom-to-top indexing, deletion of row (j). This merges the zero increment with the next increment. If (j<a), that next increment is 1; if (j=a), it is the central (d). In either case the resulting sequence is (X_d(a-1,b)). For (j=1), the first move itself trims the leading zero and already gives (X_d(a-1,b)).

- Suppose column (j=a+d+k) is deleted in the right staircase, where (1\le k\le b). Its height is (b+1-k). The first move creates a zero at the right-hand increment indexed (a+1+k). The perpendicular response deletes precisely the row corresponding to that zero increment. It merges the zero with the next 1, or drops the final zero when (k=b), and gives (X_d(a,b-1)).

- Suppose a row in the left staircase is deleted. If its bottom-to-top index is (t<a), the first move merges two 1-increments into 2; the deleted row has length (t), and column (t) lies in that new increment 2. Deleting it decrements 2 to 1. If (t=a), the first move merges (1+d) into (d+1), and column (a) lies in that merged increment; deleting it decrements (d+1) to (d). Both responses give (X_d(a-1,b)).

- Suppose a non-top row in the right staircase is deleted. If it is the central row and (b>0), the first move merges (d+1) into (d+1), and deleting column (a+d) decrements it back to (d), giving (X_d(a,b-1)). If it is farther up the right staircase, the first move creates a 2 from two adjacent 1-increments; the deleted row's length is the first column in that new 2-increment, so deleting that column decrements 2 to 1 and gives (X_d(a,b-1)).

- Deleting the top row directly gives (X_d(a,b-1)) when (b>0). When (b=0), it gives (S_a); there is no column of length (a+d) left in the resulting staircase, so this is the genuine exceptional boundary case.

This covers all non-central row and column moves. \(\square\)

## 4. What the response lemma gives for Q

Take (N=a+b\) odd, (N\ge5), and (Q(a,b)=X_4(a,b)).

The following three mex witnesses are explicit:

- **SG 0 candidate:** delete a central column, giving (X_3(a,b)). The existing unrestricted P/N classification says (X_3(a,b)) is P when (a+b) is odd.
- **SG 1 candidate:** if (a>0), delete the first column to get (X_4(a-1,b)); if (a=0), delete the top row to get (X_4(0,b-1)). The target has even total at least 4.
- **SG 2 candidate:** delete the row immediately adjacent to the central gap on a nonempty side. This merges (4) with a neighboring 1 and gives (X_5(a-1,b)) or (X_5(a,b-1)), again with even total at least 4.

The perpendicular-response lemma also gives the key exclusion reduction: every non-central child of Q, apart from the exceptional top-row deletion when (b=0), has a reply to an even-total (X_4) position. Therefore, **if** the even-total single-spike lemma
[
G(X_4(u,v))=1\quad(u+v\text{ even},\ u+v\ge4)
]
is established, none of those children can have Grundy value 3.

The remaining exceptions/inputs are not being hidden:

1. The even-total (X_4) SG-1 lemma is still unproved.
2. The even-total (X_5) SG-2 lemma is still unproved.
3. When (b=0), deleting the top row gives (S_a). To complete the no-SG-3 clause at this boundary, one needs the weaker statement (G(S_a)\ne3) for odd (a\ge5); the exact staircase conjecture would of course imply it, but cannot be assumed here.

Consequently, the symbolic response geometry is proved, but **(G(Q(a,b))=3) is not yet promoted to a theorem**. The next attack is to prove the (X_4)-even and (X_5)-even single-spike lemmas (and isolate the one-sided staircase boundary), rather than extend the finite Q table.

## 5. Research hygiene

- The P/N statement for (X_3(a,b)) is an application of the already-public CRIM automaton/theorem, not a new result.
- The 40-parent / 840-child T audit remains finite evidence only.
- No Grundy value for (X_4), (X_5), or the Q family is claimed from finite recursion.
- PR #5 must remain Draft.
