# CRIM Q-family: symbolic response reduction

**Target:** prove `G(Q(a,b))=3` for `a,b>=0`, `a+b` odd, `a+b>=5`, where `Q(a,b)=(1^a,4,1^b)`.

**Status:** the symbolic move/response geometry is derived below. This is a reduction, **not yet an infinite Grundy proof**. The remaining positive-nimber inputs are stated explicitly; no finite table is promoted to a theorem.

## 1. Single-spike notation and partition form

For `d>=1`, put

```
X_d(a,b) = (1^a, d, 1^b),       N = a+b.
```

Its bottom-to-top row lengths are

```
1, 2, ..., a, a+d, a+d+1, ..., a+d+b.
```

Equivalently, as a partition in decreasing order,

```
lambda_d(a,b) =
(N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

The empty lower tail is omitted when `a=0`. Thus

```
Q(a,b) = X_4(a,b) = S_a ⋄ [4] ⋄ S_b.
```

There are `N+1` rows, the largest part is `N+d`, and the Dyson rank is `d-1`. The canonical boundary word is

```
(EN)^a E^d N (EN)^b.
```

## 2. Exact symbolic move taxonomy for X_d(a,b)

Use the proved increment-game encoding: a column deletion decrements one positive increment; an internal row deletion merges adjacent increments; deleting the top row drops the last increment.

Every move from `X_d(a,b)` is in exactly one of these classes.

1. **Central-column deletion.** Any of the `d` columns in the central gap decrements `d` to `d-1`, giving `X_(d-1)(a,b)`.
2. **Left-staircase column deletion.** A column in the left staircase decrements one of the left-hand 1-increments. Deleting the first column trims the leading zero and gives `X_d(a-1,b)`; any other such deletion creates one zero increment.
3. **Right-staircase column deletion.** A column in the right staircase creates one zero increment among the right-hand 1-increments.
4. **Left-staircase row deletion.** Merging two adjacent left 1-increments creates a 2; deleting the row immediately below the central gap merges `1+d` to `d+1`.
5. **Right-staircase row deletion.** Merging two adjacent right 1-increments creates a 2; deleting the central row, when a right staircase exists, merges `d+1` to `d+1`.
6. **Top-row deletion.** If `b>0`, this gives `X_d(a,b-1)`. If `b=0`, the top row is the central row and the result is the staircase `S_a`.

These cases are exhaustive because the increment encoding has only three legal move types: decrement a positive increment, merge adjacent increments, or delete the final increment.

## 3. Perpendicular-response lemma

For a row deletion, define its perpendicular response to be deletion of the column whose index equals the length of the deleted row. For a column deletion `j`, define its perpendicular response to be deletion of the row whose index equals the height of column `j` in the original partition. Boundary cases where that response is unavailable are handled directly below.

**Lemma.** Every non-central move from `X_d(a,b)`, except the top-row deletion when `b=0`, either is already `X_d(a-1,b)` or `X_d(a,b-1)`, or has a legal perpendicular response whose resulting position is exactly one of those two positions.

In particular, the response target is independent of the location of the deleted row or column within its staircase block.

**Proof.** Write `N=a+b`, so the partition has `N+1` rows.

- Suppose column `j` is deleted in the left staircase, with `2<=j<=a`. Its height is `N+2-j`. In increment coordinates, the first move changes the `j`-th increment from 1 to 0. Deleting row `N+2-j` is, in bottom-to-top indexing, deletion of row `j`. This merges the zero increment with the next increment. If `j<a`, that next increment is 1; if `j=a`, it is the central `d`. In either case the resulting sequence is `X_d(a-1,b)`. For `j=1`, the first move itself trims the leading zero and already gives `X_d(a-1,b)`.

- Suppose column `j=a+d+k` is deleted in the right staircase, where `1<=k<=b`. Its height is `b+1-k`. The first move creates a zero at the right-hand increment indexed `a+1+k`. The perpendicular response deletes precisely the row corresponding to that zero increment. It merges the zero with the next 1, or drops the final zero when `k=b`, and gives `X_d(a,b-1)`.

- Suppose a row in the left staircase is deleted. If its bottom-to-top index is `t<a`, the first move merges two 1-increments into 2; the deleted row has length `t`, and column `t` lies in that new increment 2. Deleting it decrements 2 to 1. If `t=a`, the first move merges `1+d` into `d+1`, and column `a` lies in that merged increment; deleting it decrements `d+1` to `d`. Both responses give `X_d(a-1,b)`.

- Suppose a non-top row in the right staircase is deleted. If it is the central row and `b>0`, the first move merges `d+1` into `d+1`, and deleting column `a+d` decrements it back to `d`, giving `X_d(a,b-1)`. If it is farther up the right staircase, the first move creates a 2 from two adjacent 1-increments; the deleted row's length is the first column in that new 2-increment, so deleting that column decrements 2 to 1 and gives `X_d(a,b-1)`.

- Deleting the top row directly gives `X_d(a,b-1)` when `b>0`. When `b=0`, it gives `S_a`; there is no column of length `a+d` left in the resulting staircase, so this is the genuine exceptional boundary case.

This covers all non-central row and column moves. `QED`

## 4. The SG-zero witness is an infinite theorem

A useful source-theorem application is available for every odd spike, not just `d=3`.

**Lemma.** If `d>=3` is odd and `a+b` is odd, then `X_d(a,b)` is a P-position.

**Proof.** Put `N=a+b`. The partition is

```
lambda_d(a,b) = (N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

There are two parity cases.

- If `a` is even and `b` is odd, then the partition is OAE: every odd-indexed row has even length, and every odd-indexed column has even height. For rows, the upper block has lengths `N+d+1-i`; since `N+d` is even, these are even at odd `i`. In the lower block, `b+1` is even, so odd row indices correspond to odd offsets `t`, and `a+1-t` is even. For columns, the heights are `N+2-j` for `j<=a`, `b+1` for `a<j<=a+d`, and `N+d+1-j` for `j>a+d`; these are all even at odd `j`.
- If `a` is odd and `b` is even, then the partition is EAO: every even-indexed row has odd length, and every even-indexed column has odd height. The same formulas show this, since `b+1` is odd, `a+1` is even, and `N+d+1` is odd.

In the second case the Dyson rank is `d-1`, which is even. The paper's OAE theorem and its EAO-even-rank theorem therefore make both cases P-positions. This is an application of the source's theorems, not a new P/N result. `QED`

In particular, both `X_3(a,b)` and `X_5(a,b)` are P when `a+b` is odd.

## 5. Exact mex status and the logical gap

Take `N=a+b` odd, `N>=5`, and `Q(a,b)=X_4(a,b)`.

The SG-zero option is proved: decrement a central column to obtain `X_3(a,b)`, which is P by Section 4.

For the remaining mex requirements, the natural candidate families are:
- even-total `X_4(u,v)`, empirically SG 1 once `u+v>=6`;
- even-total `X_5(u,v)`, empirically SG 2 once `u+v>=6`.

The threshold matters. At total 4 there are exceptions: the `X_4` values by left parameter `u=0,...,4` are `1,1,1,2,2`; the `X_5` values are `2,2,4,1,1`. In particular, the split `X_5(2,2)` is SG 4, not SG 2. The boundary candidate moves therefore do not give a uniform witness for every total-5 Q split; the exceptional total-5 cases need their own exact option witnesses.

**Critical correction to the previous draft.** The perpendicular-response lemma says that a non-central child `Y` has a reply to an even-total `X_4` position. If that target is SG 1, this proves only
```
G(Y) != 1.
```
It does **not** prove `G(Y) != 3`. A position of Grundy value 3 is required to have an SG-1 option, so the earlier inference was logically invalid. The response lemma is still valid as a structural move-pairing statement; its previous use as the no-SG-3 proof is withdrawn.

The actual unresolved mex obligations are now stated without shortcuts:

1. Exhibit SG-1 and SG-2 options for every Q, including the total-5 exceptional splits.
2. Prove that **no** legal Q-option has SG 3. For each non-central child this needs a genuine SG-3 reply (or another independent certificate excluding 3), not merely an SG-1 reply.
3. Handle the one-sided top-row deletion `Q(a,0)->S_a`; the exact staircase conjecture cannot be assumed to discharge it.

Consequently, the odd-spike P lemma and the perpendicular-response geometry are proved, but **`G(Q(a,b))=3` remains unproved**. The next attack is to classify the zero-gap and two-spike child families created by Q moves and search for explicit SG-3 replies, while separately proving the even-total `X_4` and `X_5` formulas. Do not extend finite tables as a substitute.

## 6. Research hygiene

- The P/N statement for odd-spike `X_d` is an application of the paper's OAE/EAO theorems, not a new result. Source: Bašić–Gottlieb–Krnc, [CRIM: A Natural Game on Integer Partitions](https://arxiv.org/abs/2606.16828v1).
- The 40-parent / 840-child T audit remains finite evidence only.
- No Grundy value for `X_4`, `X_5`, or the Q family is claimed from finite recursion.
- PR #5 must remain Draft.
