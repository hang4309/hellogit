# CRIM as a merge-and-decrement game on compositions

**Purpose:** exact structural encoding for the staircase Grundy conjecture (Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4).  
**Status:** the encoding is proved directly from the move definition; the Grundy formulas below are conjectured from finite data only.

## 1. Increment encoding

Let a partition have row lengths listed from bottom to top:
`1 <= s_1 <= s_2 <= ... <= s_r`.

Define its increment sequence:
- `c_1=s_1`;
- `c_i=s_i-s_(i-1)` for `i>=2`.

Then `c_1>0`, while `c_i>=0` for every later index. The partition is reconstructed from the cumulative sums `s_t=c_1+...+c_t`.

Its canonical boundary word is exactly
`E^(c_1) N E^(c_2) N ... E^(c_r) N`.

Zero increments are allowed: they encode repeated row lengths and hence consecutive N's in the boundary word.

## 2. Exact translation of legal moves

### Column deletion

Choose a column j. There is a unique index t such that
`s_(t-1) < j <= s_t`, with `s_0=0`.

Deleting column j decreases every row length `s_t,...,s_r` by one and leaves all lower rows unchanged. In increment coordinates this changes only
`c_t -> c_t-1`.

If t=1 and c_1 becomes zero, the bottom zero-length rows disappear; equivalently, trim all leading zero increments. If t>1, a newly created zero increment remains in the sequence because it represents equal adjacent row lengths.

### Row deletion

Delete the row with bottom-to-top index t.

- If `t<r`, the cumulative sum `s_t` disappears. The two neighboring gaps combine, so replace adjacent increments `c_t,c_(t+1)` by their sum `c_t+c_(t+1)`.
- If `t=r`, the top row disappears, so drop the last increment `c_r`.

These are all legal moves. Thus CRIM is exactly the following impartial game on finite increment sequences with `c_1>0` and `c_i>=0`:

1. Decrease any positive increment by one, trimming leading zeros if the first increment becomes zero.
2. Merge any adjacent pair of increments by replacing them with their sum.
3. Delete the last increment.

This is a merge-and-decrement composition game. It is **not** a disjunctive sum of independent component games.

## 3. Staircases and one-hole followers

The staircase `S_n=[n,n-1,...,1]` has increment sequence
`(1,1,...,1)` (n copies).

Deleting the row at top-to-bottom index i:
- for `i=1`, drops the final increment and gives `S_(n-1)`;
- for `2<=i<=n`, merges two adjacent ones into a two:
`(1^(n-i), 2, 1^(i-2))`.

Equivalently, in partition/meld notation:
`L_(n,i)=S_(n-i) ⋄ [2] ⋄ S_(i-2)`.

Write `P(a,b)=(1^a,2,1^b)`. Then `a+b=n-2), and the staircase conjecture reduces to the Grundy values of `P(a,b)` when `a+b` is odd.

## 4. Stronger empirical pattern

The strict finite verifier in [GitHub Actions run 46200943900](https://github.com/hang4309/open-math-research/actions/runs/46200943900) checked every canonical boundary word through length 26. It therefore verifies all `P(a,b)` with `a+b<=11`, in addition to the staircase values through n=13. An independent memoized string recursion checks through `a+b<=7`.

The observed values suggest the following stronger classification:

- `a+b=1` or `3`: `G(P(a,b))=3` for every split.
- `a+b=5`: `G(P(a,b))=3` when `a>b`, and `1` when `a<b`.
- For `a+b>=7` and `a!=b`:
  - `G(P(a,b))=1` if `(a-b)*(-1)^(a+b)>0`;
  - `G(P(a,b))=3` otherwise.
- For `a=b` and `a+b>=8`: `G(P(a,b))=4`.

There are small even-sum exceptions outside this stable range: for `a+b=6`, the diagonal case `a=b=3` has observed value 5; for `a+b=4`, the observed values are 2,4,5 according as `a>b`, `a=b`, or `a<b`. The cases `a+b=0,2` have value 2.

The odd-sum portion of this pattern implies the proposed auxiliary lemma H, and hence the original staircase conjecture, if proved.

## 5. Proof target and response obligations

For a position of Grundy value k, every option must avoid k and the options must include each value 0,...,k-1. The finite option masks show:
- tested `P(a,b)` with SG 1 have an option of SG 0 and no option of SG 1;
- tested `P(a,b)` with SG 3 have options of SG 0, 1, 2 and no option of SG 3.

A proof needs an invariant or response pairing for the entire merge-and-decrement composition game. Merely proving the recurrence for the special `(1^a,2,1^b)` family is not enough unless the values of all its child compositions are controlled.

**Next attack:** classify the options after (i) decrementing one of the surrounding 1s, (ii) merging two adjacent 1s, (iii) merging the central 2 with a neighboring 1, and (iv) deleting the final increment. Seek a pairing of moves that forces the required mex sets. Do not treat the empirical formula as a theorem until all response cases are proved.
