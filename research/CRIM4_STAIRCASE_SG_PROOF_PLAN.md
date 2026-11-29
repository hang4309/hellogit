# CRIM Conjecture 4: proof plan for staircase Grundy values

**Branch:** `crim4-staircase-sg-20261129`  
**Status:** admitted target; no proof yet.  
**Source:** Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4.

The unrestricted P/N reduction is now complete. The next positive-nimber mex obligations are tracked separately in [CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md](CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md).

## 1. Exact statement

Let `S_n=[n,n-1,...,1]`. In normal-play CRIM, a move removes one row or one column of the Young diagram and compresses the remainder. The target is:

`G(S_n)=0` for even n; `G(S_n)=1` for n in `{1,3,5}`; and `G(S_n)=2` for odd n>=7.

The source already proves the P/N status of staircases. The even case is therefore prior work; the new content is the exact positive Grundy value of odd staircases.

## 2. Reduce the mex to one-hole staircase followers

A row deletion from `S_n` at top-to-bottom index `i` gives

`L_(n,i) = [n,n-1,...,n-i+2,n-i,...,1]`

with the part `n-i+1` omitted. In the boundary word `(EN)^n`, row order is bottom-to-top, so top row `i` means deleting the `(n-i+1)`-st `N` from the left. For `i=1`, the result is `S_(n-1)`. For `2<=i<=n`, the canonical boundary word is

`(EN)^(n-i) E^2 N (EN)^(i-2)`.

Equivalently, with `S_0` the empty partition and `⋄` the source's meld operation,

`L_(n,i) = S_(n-i) ⋄ [2] ⋄ S_(i-2)`.

This factorization is a useful reduction: the remaining family is a staircase–domino–staircase meld, with the two staircase lengths summing to `n-2`. Since `S_n` is self-conjugate, column deletion at index `i` gives the conjugate follower and therefore the same Grundy value.

The staircase's Grundy value is the mex of the Grundy values of these one-row/one-column deletion followers. Thus it is enough to prove the following auxiliary family classification.

### Proposed auxiliary lemma H: staircase–domino–staircase meld

For odd n:
- `G(L_(n,1))=0` (this is the even staircase `S_(n-1)`).
- If n=3 or 5, then `G(L_(n,i))=3` for every `2<=i<=n`.
- If n>=7, then:
  - `G(L_(n,i))=3` for `2<=i<=(n+1)/2`;
  - `G(L_(n,i))=1` for `(n+3)/2<=i<=n`.

In meld coordinates, write `a=n-i` and `b=i-2`, so `a+b=n-2`. The same claim is:

- For `a+b=1` or `3`, `G(S_a ⋄ [2] ⋄ S_b)=3`.
- For odd `a+b>=5`, `G(S_a ⋄ [2] ⋄ S_b)=3` if `a>b`, and `=1` if `a<b`.

The comparison `a>b` is the key asymmetry: the horizontal domino sits between two staircases of unequal lengths. This is a sharper and more structured target than treating every missing-row shape separately.

If H is proved, then:
- n=3,5: follower values are exactly `{0,3}`, so mex is 1.
- odd n>=7: follower values are exactly `{0,1,3}`, so mex is 2.
- even n: use the source's proved P-position theorem to get SG value 0.

H is a conjectured reduction from finite computation, not a proved theorem. It is stronger than the original statement and may be replaced by a weaker sufficient classification.

## 3. Exact finite data

A strict public CI workflow now runs a from-scratch C bit-mask dynamic program over every canonical word through length 26, checking staircases and all one-hole followers through n=13. A second memoized string-recursion implementation independently checks the same family through n=8. Both passed in [GitHub Actions run 46200943900](https://github.com/hang4309/open-math-research/actions/runs/46200943900). The exact observed one-hole values are:

| n | `G(L_(n,1)),...,G(L_(n,n))` |
|---:|---|
| 3 | `0,3,3` |
| 5 | `0,3,3,3,3` |
| 7 | `0,3,3,3,1,1,1` |
| 9 | `0,3,3,3,3,1,1,1,1` |
| 11 | `0,3,3,3,3,3,1,1,1,1,1` |
| 13 | `0,3,3,3,3,3,3,1,1,1,1,1,1` |

These checks are exploratory only. Raghav's public `crim_sgall.c` already tests the staircase conjecture over a larger finite range; no finite data are claimed as an original result. The useful extra certificate is the full set of option Grundy values for each one-hole follower. For n=7,9,11,13, every SG-1 follower has 0 among its options and lacks 1; every SG-3 follower has 0,1,2 among its options and lacks 3. This exactly verifies the local mex conditions needed by H on the tested instances.

## 4. Boundary-word representation

Encode East as 1 and North as 0. The staircase boundary word is

`w(S_n)=(EN)^n`.

Deleting a row corresponds to deleting one N and canonicalizing the boundary word; deleting a column corresponds to deleting one E. A row-deletion follower with top-to-bottom index `i=1` is `(EN)^(n-1)` after canonicalization. For `2<=i<=n`, its exact canonical word is

`(EN)^(n-i) E^2 N (EN)^(i-2)`.

Its conjugate has the corresponding doubled N-run. The factorization into `S_(n-i) ⋄ [2] ⋄ S_(i-2)` is therefore literal, not just an analogy.

The P/N DFA in the public CRIM literature recognizes Grundy-zero positions, but does not determine whether a nonzero position has Grundy value 1, 2 or 3. The missing work is therefore a positive-nimber classification for this one-defect word family.


See also the standalone [composition-game note](CRIM4_COMPOSITION_GAME.md), which records the exact move translation and the stronger finite pattern for all one-domino compositions.

## 5. Exact composition-game encoding

There is a second exact encoding that may be more useful for an induction than boundary words. Write the row lengths from bottom to top as

`1 <= s_1 <= s_2 <= ... <= s_r`,

and define the nonnegative increment sequence

`c_1=s_1`, `c_i=s_i-s_(i-1)` for `i>=2`.

Then `c_1>0`, all later `c_i>=0`, and the boundary word is exactly

`E^(c_1) N E^(c_2) N ... E^(c_r) N`.

The CRIM moves become the following moves on increment sequences:

1. **Column deletion:** choose a positive increment `c_t` and decrease it by one. If `t=1` and it becomes zero, remove all leading zero increments, matching canonicalization of leading N's.
2. **Row deletion:** if the deleted row is not the top row, replace adjacent increments `c_t,c_(t+1)` by their sum. If it is the top row, delete the last increment `c_r`.

Proof of the encoding: a column `j` lies in the increment interval `s_(t-1)<j<=s_t`; deleting it decreases exactly the suffix of row lengths `s_t,...,s_r` by one, hence only `c_t` decreases. Deleting row `t<r` removes cumulative sum `s_t`, so the two neighboring gaps add; deleting the top row removes the final cumulative sum and therefore drops `c_r`.

In this representation:
- The staircase `S_n` is the all-ones sequence `(1,1,...,1)` of length n.
- The one-hole follower `L_(n,i)` is `(1^(n-i),2,1^(i-2))` for `2<=i<=n`; `L_(n,1)` is `(1^(n-1))`.

Thus the open subproblem is the exact Grundy classification of a **merge-and-decrement composition game** starting from a string of ones with one 2. This is an equivalent encoding of CRIM, not a reduction to a disjunctive sum: merging adjacent increments is a genuine move and components are not independent.

## 6. Exact option taxonomy and mex reduction

The standalone [one-domino option decomposition](CRIM4_ONE_DOMINO_OPTIONS.md) now lists every legal decrement, adjacent merge and top-row deletion from `P(a,b)=(1^a,2,1^b)`. The exact children reduce to four families: one-zero `Z_L/Z_R`, two-domino `D`, one-three `T`, and even-sum one-domino `P`.

The central decrement `2->1` always gives the even staircase `S_(a+b+1)` when `a+b` is odd, so every odd-sum `P(a,b)` has an SG-0 option. The remaining proof obligations are exactly the missing mex values:
- SG-1 case (`a<b`): prove no option has SG 1.
- SG-3 case (`a>b`): prove options of SG 1 and 2 exist and no option has SG 3.

The strict finite workflow checks these option masks directly and now also tests the four child-family conjectures: `Z_L/Z_R` and `T` for even one-counts 6 through 12, `D` for odd one-counts 5 through 11, and even-sum `P` through total 12. The C run checks all such parameter splits in the length-30 table; an independent Python recursion checks the smaller range. See the exact middle-gap parity [C run](https://github.com/hang4309/open-math-research/actions/runs/46205562280) and [independent Python run](https://github.com/hang4309/open-math-research/actions/runs/46205578532).

## 7. Next proof obligations

1. Prove the exact one-zero parity rules for even `u+v+w>=6`: `G(Z_L)=2` iff the middle gap `v` is even, while `G(Z_R)=2` iff `v` is odd.
2. Prove `G(T(a,b))=2` for even `a+b>=6`.
3. Prove the exact two-domino parity rule for odd `a+b+c>=5`: `G(D(a,b,c))=2` iff the middle gap `b` is even.
4. Prove the even-sum one-domino classification: for even `m>=6`, `G(P(a,b))=1` if `a>b`, `=3` if `a<b`, and diagonal value 5 at `m=6` / 4 at `m>=8`.
5. Use the four lemmas to prove the odd-sum one-domino formula by mex, then derive Conjecture 4 as the staircase mex corollary.
6. Check whether the source's parallel/perpendicular responses, balanced-rectair meld theorem, or Conway-pair methods prove the four child-family lemmas. Finite pattern matching is not a substitute for a response proof.
7. Formalize the resulting family theorem in Lean after the combinatorial proof is stable.

**Kill criteria:** if any of the four child-family lemmas fails at a larger exact instance, discard that lemma and revise the decomposition; if a public proof of Conjecture 4 is found, kill the candidate immediately. Do not promote finite tables or auxiliary lemmas to theorems without an infinite proof.

## 8. Existing CRIM theorems checked against the four families

The source's Theorem 3 says that a meld of balanced rectairs is P. Its balanced condition uses the standard partition rank `λ_1 - ℓ(λ)` being even, together with `r,c>=2` and the stated odd-`r,c` restriction. This is not enough by itself for the current four families:

- Splitting `Z_L` as `(1^u,0) ⋄ P(v,w)` isolates one rectair block `(1^u,0)=R^(u-1)_(u+1,u)` of rank `-1`; the remaining one-domino block `P(v,w)` is not generally a rectair. Thus Theorem 3 does not cover the full `Z_L` family.
- `Z_R` has a useful split `S_u ⋄ R^v_(v+2,v+2) ⋄ S_w`. The middle square rectair is balanced for every `v>=0`; Theorem 3 proves the subcase `u,w` both even with arbitrary `v`, but not the subcase `u,w` both odd.
- `D` contains two row factors `[2]`, which are not balanced rectairs; the obvious five-block split therefore does not satisfy Theorem 3's hypotheses.
- `T` contains a row `[3]`, also not a balanced rectair.

Theorem 1 (OAE partitions are P) and Theorem 2 (EAO P iff even rank) were also checked. The sample `Z`, `D` and `T` positions are generally neither OAE nor EAO, so those criteria do not settle the full families. They may still cover special parameter slices.

**Research implication:** do not cite the balanced-rectair meld theorem as a proof of the four-family formulas. A new response pairing or a refined meld/Conway-pair lemma is required for the unbalanced cases.
### Partial application of the balanced-rectair meld theorem

The source's Theorem 3 does prove one nontrivial slice of the `Z_R` parity lemma. If `u,w` are both even and `v>=0` is arbitrary, then

`Z_R(u,v,w) = S_u ⋄ R^v_(v+2,v+2) ⋄ S_w`,

where the middle block has increment sequence `(2,1^v,0)` and is the square rectair `R^v_(v+2,v+2)`. The nonempty factors are balanced: the staircase factors have even side lengths (an empty `S_0` factor is omitted), and the middle square rectair has rank `0` with `r=c=v+2>=2`; when `v` is odd, the additional restriction is `v<v+1`. Hence Theorem 3 gives `G(Z_R)=0` in this subcase, agreeing with the parity formula.

The case `u,w` both odd remains uncovered by this decomposition. The other three family lemmas are also not direct applications of Theorem 3: their obvious blocks include unbalanced rectairs or single-row factors `[2]`/`[3]`.


## 9. Newly proved subfamilies

A separate proof note, [CRIM4_PROVED_SUBFAMILIES.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_PROVED_SUBFAMILIES.md), records four exact consequences of the source's OAE theorem, EAO even-rank corollary, and balanced-rectair meld theorem:

- (G(T(a,b))=0) whenever (a+b) is odd, by the OAE theorem when (a) is even and the EAO even-rank corollary when (a) is odd.
- (G(Z_R(u,v,w))=0) whenever (u,w) are even, for arbitrary (v), by the balanced-rectair meld theorem: (S_u), (R^v_{v+2,v+2}), and (S_w) are all balanced rectairs.
- (G(Z_R(u,0,w))=0) whenever (u,w) are odd, by the EAO even-rank corollary.
- (G(D(0,b,0))=0) for odd (b), by the EAO even-rank corollary (rank 2).

The zero-middle-gap result combines the two `Z_R` cases above to cover all same-parity `(u,w)` at `v=0`. These direct source-theorem proofs are retained as independent checks. The stronger automaton derivation below supersedes their limited parameter coverage for SG-zero classification.


A stronger [automaton-based family reduction](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md) applies Raghav's public 17-state P/N DFA to all four families. It proves the full SG-zero branches without any total-parity restrictions: `Z_L` iff its outer lengths `u,w` have opposite parity; `Z_R` iff `u,w` have the same parity; `D` iff its outer lengths `a,c` have the same parity; and `T` iff `a,b` have opposite parity. It also proves `P(a,b)` is never SG zero. This settles P/N status only, not the exact positive nimbers. The transition transcription is independently checked by [crim4_family_automaton_check.py](crim4_family_automaton_check.py); [CI run 46212083008](https://github.com/hang4309/open-math-research/actions/runs/46212083008) is being expanded to test every total-parity class through total 40.
