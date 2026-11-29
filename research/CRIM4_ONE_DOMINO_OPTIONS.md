# CRIM Conjecture 4: exact option decomposition of one-domino positions

**Status:** exact move decomposition proved from the composition encoding; Grundy classification remains conjectural.  
**Target source:** Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4.

## 1. The reduced family

Let
`P(a,b)=(1^a,2,1^b)`, for `a,b>=0`, in the increment-sequence model. It is the row-deletion follower
`L_(n,i)=S_(n-i) ⋄ [2] ⋄ S_(i-2)`
with
`a=n-i,quad b=i-2,quad a+b=n-2`.

The one-column-deletion followers of a staircase are conjugate to its one-row-deletion followers, and conjugation preserves Grundy value. Therefore the staircase's follower values are precisely the values of `S_(n-1)` and the family `P(a,b)` with `a+b=n-2`.

For odd `n), the position obtained by decrementing the central `2` in `P(a,b)` is the all-ones composition of length `a+b+1=n-1`, namely the even staircase `S_(n-1)`. The source proves even staircases are P-positions, so every odd staircase has a follower of Grundy value 0.

Consequently, the staircase conjecture follows from the following exact odd-sum family statement:

`G(P(a,b))=3` when `a+b=1` or `3`; and for odd `a+b>=5`,
`G(P(a,b))=3` if `a>b`, while `G(P(a,b))=1` if `a<b`.

Indeed:
- For n=3 or 5, the follower-value set is `{0,3}`, so the mex is 1.
- For odd n>=7, both orientations `a>b` and `a<b` occur, so the follower-value set is `{0,1,3}`, whose mex is 2.
- Even n are already P-positions by the source theorem, hence have Grundy value 0.

This is an equivalence/reduction target, not a proof of the family statement.

## 2. Complete option taxonomy for P(a,b)

All legal moves in the increment model are:
- decrement one positive increment;
- merge two adjacent increments by replacing them with their sum;
- delete the last increment.

For `P(a,b)=(1^a,2,1^b)`, the options fall into the following exact classes.

### Decrement options

1. Decrement the first left `1` (if `a>=1`): after trimming the leading zero, this is `P(a-1,b)`.
2. Decrement an internal left `1` at position `j`, `2<=j<=a`:
   `(1^(j-1),0,1^(a-j),2,1^b)`.
3. Decrement the central `2`: this gives the all-ones composition `(1^(a+b+1))`, i.e. `S_(a+b+1)`.
4. Decrement a right `1` at position `t`, `1<=t<=b`:
   `(1^a,2,1^(t-1),0,1^(b-t))`.

### Merge options

1. Merge two adjacent left `1`s, at `j,j+1`, `1<=j<a`:
   `(1^(j-1),2,1^(a-j-1),2,1^b)`.
2. Merge the last left `1` with the central `2` (if `a>=1`):
   `(1^(a-1),3,1^b)`.
3. Merge the central `2` with the first right `1` (if `b>=1`):
   `(1^a,3,1^(b-1))`.
4. Merge two adjacent right `1`s, at `t,t+1`, `1<=t<b`:
   `(1^a,2,1^(t-1),2,1^(b-t-1))`.

### Top-row deletion

- If `b>=1`, deleting the last increment gives `P(a,b-1)`.
- If `b=0`, it deletes the central `2` and gives `(1^a)`, the staircase `S_a` (empty when `a=0`).

This list is exhaustive because it enumerates every positive-increment decrement, every adjacent-pair merge, and the one last-increment deletion.

## 3. Exact mex obligations

For a position of Grundy value 1, its option set must contain 0 and omit 1.

For a position of Grundy value 3, its option set must contain 0, 1 and 2 and omit 3.

The strict CI now checks both the Grundy values and these option-mask conditions:
- C bit-mask DP: all canonical boundary words through length 30, testing `P(a,b)` through `a+b<=13`.
- Independent memoized string recursion: one-domino cases through `a+b<=8`.
- Staircases and their one-hole followers are checked through `n=15` in C and `n=8` in Python.

The finite data support the odd-sum formula, but they do not prove it for arbitrary `a,b`.

## 4. What is still missing

The options of `P(a,b)` introduce three structural defect families plus the even-sum one-domino family:
- one-zero compositions;
- two-domino compositions;
- one-three compositions.

A proof must classify enough of these families to establish the required mex masks uniformly. It is not enough to compute more one-domino instances or to prove only the recurrence for the staircase positions.

The next attack is to find response pairings between these option families, ideally using the source's parallel/perpendicular response machinery and meld lemmas. Every proposed pairing must be checked against the exact option taxonomy above, including the edge cases `a=0`, `b=0`, `a=1`, and `b=1`.

## 5. Four-family induction target

The exact option taxonomy splits the children of an odd-sum one-domino position into four parameterized families. Define:
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)), with `u>=1`;
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`, with `u>=0`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`;
- `T(a,b)=(1^a,3,1^b)`.

The parameter totals count the number of 1-increments, not the sum of all increments.

### Candidate child-family lemmas

For even `m>=6`:
1. For `Z_L(u,v,w)` with `u+v+w=m`, the value is 2 when `v` is even and 0 when `v` is odd; for `Z_R(u,v,w)`, the parity is reversed.
2. Every `T(a,b)` with `a+b=m` has Grundy value exactly 2.
3. For even-sum one-domino positions `P(a,b)` with `a+b=m`:
   - `G(P(a,b))=1` if `a>b`;
   - `G(P(a,b))=3` if `a<b`;
   - `G(P(a,a))=5` when `m=6`, and `4` for even `m>=8`.

For odd `m>=5`, every `D(a,b,c)` with `a+b+c=m` appears to have Grundy value 2 when the middle gap `b` is even and 0 when `b` is odd.

These are finite-data conjectures, not theorems.

### Why these lemmas would prove the odd one-domino formula

Let `P(a,b)` have odd `a+b>=7`.

- Decrementing the central `2` gives the even staircase `S_(a+b+1)`, hence SG 0.
- Every internal decrement of a `1` gives a `Z_L` or `Z_R) child, with SG in `{0,2}`.
- Every merge of two adjacent `1`s gives a `D) child, with SG in `{0,2}`.
- Every merge of the central `2` with an adjacent `1` gives a `T) child, with SG 2.
- The remaining first-increment decrement and last-increment deletion give even-sum one-domino positions `P(a-1,b)` and `P(a,b-1)` when those moves exist.

If `a<b`, every existing even-sum `P)-child is either on the `a<b` side (SG 3) or on the diagonal (SG 4 or 5); none has SG 1. The other child families have values only 0 or 2. Thus the mex is 1.

If `a>b` and `b>=1`, the child `P(a,b-1)` has even total at least 6 and first parameter larger, so it has SG 1. If `b=0`, then `a>=7` and the first-increment decrement gives `P(a-1,0)`, an even-sum off-diagonal position with SG 1. A `T)-child supplies SG 2, and the central decrement supplies SG 0. All child-family lemmas exclude SG 3, so the mex is 3.

This reduces the staircase proof to four explicit family lemmas. The remaining hard work is to prove the `Z`, `D`, `T`, and even-`P` classifications by parallel/perpendicular response strategies, balanced-rectair meld results, or another structural invariant.

## 6. Current finite checks

The C bit-mask DP enumerates every parameter split in these ranges within its length-30 table:
- `Z_L,Z_R`: even `u+v+w` from 6 through 12;
- `T): even `a+b` from 6 through 12;
- `D): odd `a+b+c` from 5 through 11;
- even `P): totals 6, 8, 10 and 12.

The independent Python string recursion checks the same families through total 8. The C and Python child-family sweeps passed in [run 46204906609](https://github.com/hang4309/open-math-research/actions/runs/46204906609) and [run 46204938521](https://github.com/hang4309/open-math-research/actions/runs/46204938521); Python checked 219 child-family positions.

Both are exact finite computations, not proofs for unbounded parameters.
