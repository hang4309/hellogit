# Independent review of the proposed R51 public Lean contracts

**Verdict: APPROVED.** All seven quantified theorem contracts are
mathematically valid as written. No additional mathematical hypothesis is
needed. This approves the public specification, not any implementation or
compiler execution. The reviewer did not read a new R51 implementation.

The specification was hash-verified before reading, then frozen as
`public_spec_reviewed.md`, SHA256
`8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d`.
The seven public definitions and seven theorem names are explicitly present;
the stated analytical/formalization boundary is appropriate.

## Contract-by-contract review

1. **two_exit_three_halves_bound.** Disjoint pool sets of size two have total
   loss at most 2c+c=3c under the two pointwise rho bounds. The actual repair
   set has size two, so uniformIncrement is between zero and 3c/2. The
   assumptions guarantee a nonzero divisor. The declaration is the two-element
   corollary and does not silently instantiate a four-element corollary.

2. **ordinary_triples_count.** The complement of ordinaryTriples is contained
   in the union of C and its translations by +1 and -1. Each translation is a
   bijection of ZMod n, so that union has cardinality at most 3|C|. This works
   at n=1 and n=2 as well: overlapping translated bad sets only improve the
   bound. NeZero n gives the intended finite cardinality n. No lower bound
   on n or upper bound on |C| is missing.

3. **counted_uniform_increment.** Pointwise assumptions give
   `0<=totalLoss<=|P|c<=4mbc`. Because m,g are positive naturals,
   `|A|>=4mg>0`. Dividing gives `uniformIncrement<=(b/g)c`. The case b=0
   forces P empty and gives the asserted zero bound; c=0 is also covered.
   Disjointness of P and A is unnecessary for this arithmetic theorem and is
   correctly reserved for the separate row-conservation application.

4. **complete_weighted_column.** Since W_i>=k>=1, all relevant denominators
   are positive. The hypotheses imply
   `0<=H<=sum w_i/k<=1/k` and `0<=Delta<=aH`.
   Therefore H+Delta<=(1+a)/k. Expanding the exact completeSlack definition
   gives 1-H, without equal weights or a common W assumption. If 1+a<=k,
   then H+Delta<=1 and Delta<=completeSlack. Empty S and zero weights satisfy
   all conclusions. The theorem treats actual inverse indices jointly;
   it does not allocate a separate budget by circle/type labels.

5. **original_gate_arithmetic.** This is the most important denominator and
   monotonicity check. The hypotheses imply

       ell >= L-1 >= 127 > 0,
       m-r/ell >= 3-36/(L-1) > 0,
       0 < A <= 5L/[2(L-1)].

   The numerator is positive, so replacing A by its stated upper bound is
   in the correct direction. Consequently

       max(0,m-r/ell)/A
         >= [3-36/(L-1)] / [5L/(2(L-1))]
          = (6L-78)/(5L) = kappa L.

   Nonnegativity of r is explicitly present and justifies comparison of
   r/ell to r/(L-1). The result concerns the original gate expression; it
   does not replace original admission by a lower bound on W.

6. **long_circle_parameter_certificate.** For L>=128 the two denominator
   factors, 6L-78 and L-25, are positive. The numerator of margin is
   `(L-128)(L-15)+30>0`. Expansion gives the exact identity
   `(1+alpha L)/(kappa L)=1-margin L`. Also kappa>1 and alpha>=0 at this
   threshold. All six conclusions hold for real, not merely integral, L.

7. **threshold_values.** Independent Fraction arithmetic gives
   kappa(128)=69/64, alpha(128)=8/103,
   margin(128)=1/2369 and final cap 2368/2369.
   The actual small exact-check execution is separately retained in
   `support_checks_execution_receipt.json`; it is numerical corroboration of
   these exact constants, not a replacement for the unbounded theorem.

## Implementation boundary

No theorem assumes its desired final capacity inequality. The pointwise
weights, complete finite sums, positive denominators, cardinalities and
original-gate scalar hypotheses are explicit. The application must still
prove the actual graph bounds, source/target identities, all-channel
normalizations, legal exits, absence of new pool traffic at receivers and
embedding of every inverse direction into the finite index set. A compiled
implementation of these contracts will certify the stated finite/scalar
claims only. It will not itself certify those analytical graph steps or the
arbitrary-n permanent inequality.

No P0 or P1 defect was found. Proof-engineering details such as natural-to-real
casts and the exact association of division must preserve these signatures;
they do not authorize weakening their quantifiers or adding capacity premises.
