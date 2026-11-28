# CRIM Conjecture 4: proof plan for staircase Grundy values

**Branch:** `crim4-staircase-sg-20261129`  
**Status:** admitted target; no proof yet.  
**Source:** Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4.

## 1. Exact statement

Let `S_n=[n,n-1,...,1]`. In normal-play CRIM, a move removes one row or one column of the Young diagram and compresses the remainder. The target is:

`G(S_n)=0` for even n; `G(S_n)=1` for n in `{1,3,5}`; and `G(S_n)=2` for odd n>=7.

The source already proves the P/N status of staircases. The even case is therefore prior work; the new content is the exact positive Grundy value of odd staircases.

## 2. Reduce the mex to one-hole staircase followers

A row deletion from `S_n` at top-to-bottom index `i` gives

`L_(n,i) = [n,n-1,...,n-i+2,n-i,n-i-1,...,1]`

with the part `n-i+1` omitted. Since `S_n` is self-conjugate, column deletion at index `i` gives the conjugate follower and therefore the same Grundy value.

The staircase's Grundy value is the mex of the Grundy values of these one-row/one-column deletion followers. Thus it is enough to prove the following auxiliary family classification.

### Proposed auxiliary lemma H

For odd n:
- If n=3 or 5, then `G(L_(n,1))=0` and `G(L_(n,i))=3` for every `2<=i<=n`.
- If n>=7, then:
  - `G(L_(n,1))=0`;
  - `G(L_(n,i))=3` for `2<=i<=(n+1)/2`;
  - `G(L_(n,i))=1` for `(n+3)/2<=i<=n`.

If H is proved, then:
- n=3,5: follower values are exactly `{0,3}`, so mex is 1.
- odd n>=7: follower values are exactly `{0,1,3}`, so mex is 2.
- even n: use the source's proved P-position theorem to get SG value 0.

H is a conjectured reduction from finite computation, not a proved theorem. It is stronger than the original statement and may be replaced by a weaker sufficient classification.

## 3. Exact finite data

A local C implementation of the canonical boundary-word deletion recursion was run for all canonical words through length 24. It reproduced the staircase values through n=12. The one-hole follower values were inspected for n=3,5,7,9,11:

| n | `G(L_(n,1)),...,G(L_(n,n))` |
|---:|---|
| 3 | `0,3,3` |
| 5 | `0,3,3,3,3` |
| 7 | `0,3,3,3,1,1,1` |
| 9 | `0,3,3,3,3,1,1,1,1` |
| 11 | `0,3,3,3,3,3,1,1,1,1,1` |

These checks are exploratory only. Raghav's public `crim_sgall.c` already tests the staircase conjecture over a larger finite range; no finite data are claimed as an original result.

## 4. Boundary-word representation

Encode East as 1 and North as 0. The staircase boundary word is

`w(S_n)=(EN)^n`.

Deleting a row corresponds to deleting one N and canonicalizing the boundary word; deleting a column corresponds to deleting one E. A row-deletion follower has one doubled E-run:

`(EN)^(i-1) E E N (EN)^(n-i-1)`

up to the source's boundary indexing convention. Its conjugate has the corresponding doubled N-run.

The P/N DFA in the public CRIM literature recognizes Grundy-zero positions, but does not determine whether a nonzero position has Grundy value 1, 2 or 3. The missing work is therefore a positive-nimber classification for this one-defect word family.

## 5. Next proof obligations

1. Derive the exact option families of `L_(n,i)` under row and column deletion, including boundary cases where a zero row disappears.
2. Find a finite set of structural types for the resulting two-defect boundary words, or a direct pairing/involution that controls their Grundy values.
3. Prove the exact mex conditions for H by strong induction on the number of cells.
4. Formalize the resulting family theorem and then derive the staircase conjecture as a short mex corollary.

**Kill criteria:** if H fails at a larger exact instance, discard H and retain the original target; if a public proof of Conjecture 4 is found, kill the candidate immediately. Do not promote the finite table or the auxiliary lemma to a theorem without a proof.
