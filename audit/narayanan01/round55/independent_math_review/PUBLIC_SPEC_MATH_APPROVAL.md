# R55 public specification: independent mathematical approval

## Approved version and boundary

**APPROVED for pre-implementation freezing.** The canonical reviewed file is
`audit/narayanan01/round55/PUBLIC_SPEC.md`, SHA256
`7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0`.
Its hash was read directly after the editorial correction from eight reused
definitions to seven. The twelve public definition bodies and nine complete
typed theorem contracts are mathematically sound as written.

This approval is a review of the mathematical specification. It is not a
Lean elaboration, kernel check, axiom audit, or claim that the graph/source
union has been encoded. No production R55 implementation was used to reach
this verdict, and this reviewer wrote no Lean implementation or proof repair.

## Definition and theorem checks

The seven reused bodies were read directly in the root R50--R52 Lean
modules: withdrawalFraction, normalizedLoad, addedLoad, rawMass,
missingSlack, gateSlack and normalSlack. They have the displayed intended
finite-sum and max-withdrawal meanings. The exact_slot_ledger contract has
the required Q subset L subset U assumptions and complete raw mass one.

1. **parameter_certificate.** Phi is the correct two-C4 normalization.
   Its closed form and strict lower/upper bounds hold for all real x>=28.
   The raw mass identity includes sixteen short directions. All three
   complete ceilings and their positive differences from the corresponding
   bounds were independently expanded symbolically. Their values at 28
   are 116/135, 251/306 and 449/450. The contract correctly omits any claim
   that longK x 0>=1; its value at 28 is 9/10.

2. **one_core_gate_and_normalization.** The Real numerator simplifies to
   `(m+d)/3`, which is positive under m>=3. Consequently original K equals
   the complete W. Since `11/2 < 3Phi <= 50/9 < 6`, integrality makes the
   original gate equivalent to `m+d>=6`. The normalized fraction has a
   nonzero denominator and simplifies to `1/[4(m+d)]`. No subtraction is
   accidentally performed in Nat.

3. **two_core_original_exclusion.** The Real numerator is
   `(a+b-m)/3`; under a,b<=4 and m>=3 its positive part is at most 5/3.
   Since Phi>11/6, the conclusion follows strictly. The contract states
   these geometric degree hypotheses rather than asserting that they hold
   at every receiving column.

4. **shared_pool_loss.** The exact partition plus pairwise disjointness
   permits summing actual edges by the actual pair/root pair. At most four
   terms each bounded by h(p,v)f give at most 4h(p,v)f per cell. The root
   sum is at most one for each pair, yielding `4*card(pairs)*f`. The zero
   lower bound follows from hrho and hf. The desired shared bound is not
   assumed; the hypotheses contain the independently proved allocation
   and actual output-count facts.

5. **two_circle_counted_missing_repair.** All nonzero increments occur
   in the two disjoint B sets. Each contains at most two directions, so
   its total increment is at most `2c(j)w0`. The actual disjoint N sets
   lie in U\L and carry constant weight w0; their cardinality hypotheses
   pay these amounts. Monotonicity of nonnegative finite sums bounds the
   combined charge by the single missingSlack. The exact full ledger then
   proves the complete column bound. No final residual or total increment
   bound appears as a hypothesis. U explicitly includes the long channel.

6. **actual_long_gate_lower.** The three bounds r<=36,30,25 combine with
   m>=3 and x>=28 to give precisely the three longK expressions. Their
   numerators are positive. The strict qualification conclusion is correctly
   restricted to the nonzero branches.

7. **one_core_short_baseline.** The actual gate `d/(3Phi)>=1` is exactly
   d>=6. With d>=m+2 and m>=3, the branch containing 1/d is bounded by
   `1/m+1/max(6,m+2)<=1/2`; the rejected branch is at most 1/3. The twelve
   always admitted short directions remain in the 1/m term.

8. **complete_long_column.** Qualified is the filter of the actual
   original K, and hK ties every formal slot to the literal Real gate.
   On qualified slots hW gives W>=K>=1 and also W>=longK. Their normalized
   sum is bounded by longRawMass/longK and their added sum by longAlpha
   times that complete normalized sum. The C hypotheses give the appropriate
   complete short bound for each branch. They also imply C<=4/(3Phi):
   the first two branches are at most 4/9 and 1/2, while the raw short mass
   is at least 18/25; the third branch assumes exactly that raw bound.
   Thus the stated nonnegative short reserve follows, rather than being
   smuggled in. The finite-sum identity yields the displayed full residual
   ledger. The previously checked strict complete ceiling pays the entire
   added load. In particular rejected j=0 directions remain outside Q.

9. **double_channel_positive.** The lower bound exceeds 1/2 by
   `(3x-68)/[84(x-4)]>0`. It therefore makes H positive and selects the
   positive branch of withdrawalFraction. With H<=1, rho is in (0,1/2].
   All displayed loss and increment inequalities follow, including the
   strict extra V contribution and the upper bound 3/28. The actual
   geometric derivation of the lower bound was separately reviewed in
   the full mathematical report; the scalar theorem does not assert that
   any arbitrary occupation number belongs to a real graph.

## Noncircularity and scope finding

No conclusion has been included as its own hypothesis. The three essential
input obligations are explicit: the actual pool partition/allocation facts,
the actual missing-direction sets and cardinalities, and the full original
short baseline plus long cross-incidence bounds. These are supplied by
the analytic graph proof. The specification proves their finite-weight and
unbounded-parameter consequences; it does not claim to formalize those
geometric inputs. Keeping that boundary in publication is essential.

There are no blocking findings. The independent formal verifier should
freeze this exact version and later check all twelve bodies, all nine full
typed statements, the seven reused bodies, actual dependencies and axioms.
