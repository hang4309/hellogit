# Prior-art audit: CRIM staircase Sprague–Grundy Conjecture 4

**Checked:** 29 November 2026 (UTC+8)  
**Decision:** admitted for a fresh proof attempt; no public proof of the exact Grundy-value statement found in the bounded paper/GitHub search.

## Exact target

Source: Ina Bašić, Eric Gottlieb and Matjaž Krnc, [CRIM: A Natural Game on Integer Partitions](https://arxiv.org/abs/2606.16828v1), arXiv:2606.16828v1 (15 June 2026), Section 5, Conjecture 4.

Let `S_n=[n,n-1,...,1]` be the staircase partition and `G` its normal-play Sprague–Grundy value in CRIM. The conjecture states:
`G(S_n)=0` for even n; `G(S_n)=1` for n in {1,3,5}; and `G(S_n)=2` for odd n>=7.

The source already proves the P/N classification of staircases, so the even-n zero statement and odd-n nonzero statement are not the new content. The unproved content is the exact positive nimber: 1 for the first three odd staircases, then 2 for every odd n>=7. The source has only version v1 in the retrieved record; no journal version was located in the bounded title/author search.

## GitHub-first prior-art search

Queries included:
- `"SG(s_n)"`, `"SG(S_n)"`, `"staircases s_n" "Sprague"`
- `"CRIM" "staircase" "Grundy"`, `"Conjecture 4" "CRIM"`
- `"2606.16828" "staircase" "Grundy values"`
- Repository code, issue and PR searches for the exact statement and equivalent phrases.

### Public related work found

1. [raghavs1729/Research-Math, CRIM sweep](https://github.com/raghavs1729/Research-Math/tree/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep)
   - [CANDIDATES.md](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/CANDIDATES.md) explicitly says the CRIM Grundy-value conjectures remain unsettled, although the P/N main conjecture, thick-hook meld and stack conjecture are proved.
   - [crim_sgall.c](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/code/crim_sgall.c) computes exact SG values for all canonical boundary words up to a chosen finite length and tests the staircase formula. This is finite computation, not an infinite proof.
   - [RESULTS.md](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/RESULTS.md) lists the solved CRIM statements but does not list the staircase SG conjecture as proved.

2. [the-omega-institute/trureturing issue #34411](https://github.com/the-omega-institute/trureturing/issues/34411) is a preregistered investigation of **padded staircase** Conjecture 5, not this ordinary staircase Conjecture 4. Its finite search and parked proof attempt are relevant background, but do not settle this target.

3. [the-omega-institute/trureturing issue #23809](https://github.com/the-omega-institute/trureturing/issues/23809) concerns the four-part losing-position classification, not the staircase Grundy values. The resulting four-part classification likewise does not determine positive Grundy values of staircases.

4. Zeng's public boundary-word classification and the Raghav automaton settle the P/N losing-position conjecture. They do not classify all positive Grundy values and do not prove the exact staircase sequence.

5. Raghav's [R07 CRIM solution](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md) gives a complete 17-state automaton for P/N status. Its own novelty section records Zijian Zeng's earlier public boundary-word classification, so neither the P/N theorem nor the automaton is claimed as new here. Applying the known automaton to the four auxiliary families proves their SG-zero branches and proves that every one-domino (P(a,b)) is nonzero; see [the exact transition derivation](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md). This is strictly P/N information and does not determine the positive nimbers needed for the staircase proof.

No GitHub repository, Lean theorem, PR, issue or commit containing a proof of the exact staircase SG formula was found in the bounded search.

## Paper search and scope

- The original arXiv v1 source was checked through the exact extracted conjecture and its surrounding statement. The paper presents the exact SG values as a conjecture, while proving only the P/N staircase status.
- Exact title, author, arXiv identifier and statement searches did not locate a later paper proving the formula.
- The OpenConjecture extraction records this exact statement as an open conjecture (the extraction is metadata, not a proof of openness).
- This is not a comprehensive MathSciNet/zbMATH or unpublished-work search. Search-negative evidence does not establish global novelty.

## Initial independent computation and proof route

A fresh exact C implementation of the boundary-word deletion recursion was run for all canonical words up to length 24, reproducing:
`G(S_1),...,G(S_12)=1,0,1,0,1,0,2,0,2,0,2,0`.
This is only a small finite check and is not presented as a result beyond the known finite evidence.

A useful reduction is to classify the one-row-deletion followers
`L_{n,i}=[n,n-1,...,n-i+2,n-i,...,1]`
and their conjugate column-deletion followers. Finite data from the public CRIM search and our small independent check suggest, for odd n>=7:
- `G(L_{n,1})=0` (the even staircase `S_{n-1}`);
- `G(L_{n,i})=3` for `2<=i<=(n+1)/2`;
- `G(L_{n,i})=1` for `(n+3)/2<=i<=n`.

If this entire one-hole family classification were proved, the mex of the staircase's follower values would be `mex{0,1,3}=2`. For n=3,5 the observed follower set is `{0,3}`, giving mex 1. This is an unproved auxiliary lemma, not a claim of progress or a proof. The next attack must prove the family classification or replace it with a valid stronger invariant; finite checks alone are not an acceptable endpoint.

**Admission:** passed the bounded prior-art gate.  
**Status:** research target admitted; proof not yet obtained.

## Additional source relationship: Conjecture 2 contains Conjecture 4

The same paper's Section 5, Conjecture 2 (printed p. 18) states a formula for every square rectair
`R^k_{r,r}`, `0<=k<r`. By the paper's definition,
`R^{r-1}_{r,r}=[r,r-1,...,1]=S_r`.
Thus the staircase conjecture is exactly the `k=r-1` slice of the square-rectair conjecture, not an independent unrelated statement. The other square-rectair cases are not needed for the present target.

### GitHub evidence on the stronger square-rectair statement

- [the-omega-institute/trureturing, CrimRectairSquareBoundaryRefutation.lean](https://github.com/the-omega-institute/trureturing/blob/2515b7b3f46e7b116c7f02d7a67d2791931e3930/D5/S0/Certificates/Games/CrimRectairSquareBoundaryRefutation.lean) kernel-checks a refutation of the literal universal Conjecture 2 at `r=1,k=0`: `G([1])=1`, while the printed formula gives 2. It does not refute the staircase slice for `r>=2`.
- [the matching problem note](https://github.com/the-omega-institute/trureturing/blob/2515b7b3f46e7b116c7f02d7a67d2791931e3930/Problems/crim-rectair-square-conjecture-two-refutation.md) explicitly limits the result to that boundary case and makes no claim about `r>=2`.
- [raghavs1729/Research-Math, CRIM finite sweep](https://github.com/raghavs1729/Research-Math/tree/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep) computes all canonical boundary words up to length 30. Its certificate reports zero mismatches for the staircase formula through `n<=15` and for the square-rectair formula through `r<=15` apart from the known `r=1` boundary error. This is finite verification, not an infinite proof.
- The same sweep reports that the printed **near-square** Conjecture 3 has the wrong parity at `R^{r-2}_{r,r-1}` for `7<=r<=15`. That is a different family and does not refute the square-rectair/staircase conjecture. MathDB also records unverified reader calculations for the near-square conjecture; those are not treated as proofs.

### Updated novelty decision

The exact staircase claim remains a viable proof target in the bounded public search: the only exact formal refutation found concerns the unrelated `r=1` boundary of the broader square-rectair formula, while the public computations for the staircase slice are finite only. The search found no public infinite proof of `G(S_n)` for all n. This remains a bounded search, not a global priority certificate.

## Targeted search for the new one-domino reduction

After deriving `P(a,b)=S_a ⋄ [2] ⋄ S_b`, additional GitHub code searches were run for `"staircase-domino-staircase" CRIM`, `"S_a" "[2]" "S_b" CRIM Grundy`, `"P(a,b)" CRIM Grundy`, `"one-domino" CRIM Grundy`, and the missing-row notation `L_(n,i)`. No matching public proof, implementation or issue was found. This is a positive statement about the bounded search only; the finite Raghav sweep is still the closest public computation, not an infinite proof.

The new four-family reduction (`Z_L/Z_R`, `T`, `D`, and even-sum `P`) is therefore a project-specific proof plan derived from the exact move rules. Its parameter formulas are not being claimed as novel theorems; they remain conjectural pending proof.
