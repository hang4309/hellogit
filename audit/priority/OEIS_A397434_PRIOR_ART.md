# Prior-art audit: OEIS A397434 adjacent ANF counts

**Checked:** 29 November 2026 (UTC+8)  
**Decision:** KILL — the exact conjecture already has multiple public proofs, including Lean formalizations. No proof work should be duplicated.

## Exact target

OEIS A397434 counts monomials in the algebraic normal form over GF(2) of the Boolean majority-threshold function on n variables (output 1 iff at least ceil(n/2) inputs are 1). The conjecture is:

`a(n)=a(n+1) iff n ≡ 2 (mod 4)`, for every `n>=1`.

## Public proof artifacts found

1. [HorneSci/oeis-proofs](https://github.com/HorneSci/oeis-proofs)
   - [proofs.md, Theorem 9](https://github.com/HorneSci/oeis-proofs/blob/edaf348e4496629256974523f0d1b8668bb81633/proofs.md) gives a complete Lucas-theorem / Boolean Möbius inversion proof.
   - [code/misc.py](https://github.com/HorneSci/oeis-proofs/blob/edaf348e4496629256974523f0d1b8668bb81633/code/misc.py) provides exact finite checks.
   - README indexes A397434 among the proved conjectures.

2. [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents)
   - [proofs/oeis-a397434.lean](https://github.com/lefttosolve2/open-math-agents/blob/18d507e40cd6b5c90beb632e55091f5a863092eb/proofs/oeis-a397434.lean) proves the exact statement, including the even-index equality case, odd-index strict inequality and final iff modulo four.
   - [statements/oeis-a397434.lean](https://github.com/lefttosolve2/open-math-agents/blob/18d507e40cd6b5c90beb632e55091f5a863092eb/statements/oeis-a397434.lean) freezes the target definition.

3. [the-omega-institute/trureturing](https://github.com/the-omega-institute/trureturing)
   - [D5/S3/ArithSums/A397434ThresholdAnf.lean](https://github.com/the-omega-institute/trureturing/blob/3ff178790cfaddafb2ac686af0a50b968c8cbd0e/D5/S3/ArithSums/A397434ThresholdAnf.lean) proves `a_eq_succ_iff_mod_four` for every positive n.
   - The module's theorem is exactly the OEIS conjecture, not merely a finite check.

## Conclusion

This is a positive prior-art finding, not a search-negative result. The exact conjecture is already proved in ordinary mathematics and in multiple public Lean repositories. It is removed from the active candidate pool. No new proof, duplicate Lean formalization or priority claim should be made.
