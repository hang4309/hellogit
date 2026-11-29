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

The options of `P(a,b)` introduce three new kinds of families:
- one-zero compositions;
- two-domino compositions;
- one-three compositions.

A proof must classify enough of these families to establish the required mex masks uniformly. It is not enough to compute more one-domino instances or to prove only the recurrence for the staircase positions.

The next attack is to find response pairings between these option families, ideally using the source's parallel/perpendicular response machinery and meld lemmas. Every proposed pairing must be checked against the exact option taxonomy above, including the edge cases `a=0`, `b=0`, `a=1`, and `b=1`.

## 5. Empirical child-family reduction (new proof target)

The exact option taxonomy splits the children of an odd-sum one-domino position into four structured families. Finite exact recursion suggests the following stronger family lemmas.

Define:
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)`, with `u>=1`;
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`, with `u>=0`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`;
- `T(a,b)=(1^a,3,1^b)`.

The parameter totals below count the number of 1-increments, not the sum of all increments.

### Candidate child-family lemmas

For even `m>=6):
1. Every `Z_L(u,v,w)` and `Z_R(u,v,w)` with `u+v+w=m` has Grundy value in `{0,2}`.
2. Every `T(a,b)` with `a+b=m` has Grundy value exactly 2.
3. For the even-sum one-domino positions `P(a,b)` with `a+b=m`:
   - `G(P(a,b))=1` if `a>b`;
   - `G(P(a,b))=3` if `a<b`;
   - `G(P(a,a))=5` when `m=6), and `4` for even `m>=8`.

For odd `m>=5), every `D(a,b,c)` with `a+b+c=m` appears to have Grundy value in `{0,2}`.

These are finite-data conjectures, not theorems. The C DP has now been extended to test the full parameter ranges that fit in its length-30 table; the independent Python checker tests the smaller cases.

### Why these lemmas would prove the odd one-domino formula

Let `P(a,b)) have odd `a+b>=7`.

- The central decrement gives an even staircase, hence SG 0.
- Every internal decrement of a 1 gives a `Z_L` or `Z_R` child, with SG in `{0,2}).
- Every merge of two 1s gives a `D) child, with SG in `{0,2}).
- Every merge of the central 2 with an adjacent 1 gives a `T) child, with SG 2.
- The remaining end decrement/top-row deletion moves are even-sum one-domino positions `P(a-1,b)` and `P(a,b-1)`, whose candidate formula determines whether they have SG 1 or avoid it.

If `a<b`, both even-sum P-children have no SG 1 (they are on the left-heavy/right-heavy side or diagonal), while the other child families have values only 0 or 2. Thus the mex is 1.

If `a>b`, the child `P(a,b-1)` is even-sum with first parameter larger, so it has SG 1; a `T)-child supplies SG 2, and the central decrement supplies SG 0. All child-family lemmas exclude SG 3, so the mex is 3.

This reduces the staircase proof to four explicit family lemmas. The remaining hard work is to prove the `Z`, `D`, `T`, and even-`P` classifications by parallel/perpendicular response strategies or another structural invariant.

## 6. The next induction layer: four child families

The option taxonomy suggests a stronger decomposition. For the odd-sum target `P(a,b)), the non-`P` children belong to four parameterized families:

- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)`, `u>=1`;
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`, `u>=0`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`;
- `T(a,b)=(1^a,3,1^b)`.

The finite data suggest the following exact classification on the parameter ranges generated by an odd-sum `P(a,b)` with `a+b>=7`:

1. **One-zero families:** if `u+v+w` is even and at least 6, then `G(Z_L),G(Z_R) in {0,2}`.
2. **One-three family:** if `a+b` is even and at least 6, then `G(T(a,b))=2`.
3. **Two-domino family:** if `a+b+c` is odd and at least 5, then `G(D(a,b,c)) in {0,2}`.
4. **Even one-domino family:** for even `m>=6`, `G(P(a,b))=1` if `a>b`, `=3` if `a<b`, and on the diagonal it is 5 at `m=6` and 4 for `m>=8`.

These four lemmas, if proved, close the odd-sum mex argument:
- The central `2 -> 1` decrement gives SG 0.
- The `Z` and `D` children have only SG 0 or 2.
- The `T` children have SG 2.
- The remaining even-sum `P` children are SG 3/4/5 when `a<b`, and include SG 1 when `a>b`.

Therefore `P(a,b)` has mex 1 for `a<b`, and mex 3 for `a>b`, provided the four family lemmas hold. This is a substantially narrower proof target than a direct classification of every follower from scratch.

### Current finite checks

The C bit-mask DP has been extended to enumerate every parameter split in the stated ranges that fits the length-30 table: `Z_L,Z_R` for even `u+v+w<=12`, `T` for even `a+b<=12`, `D` for odd `a+b+c<=11`, and even `P` through total 12. The independent Python string recursion checks the same families through the smaller total 8. Both are exact finite computations, not proofs for unbounded parameters.
