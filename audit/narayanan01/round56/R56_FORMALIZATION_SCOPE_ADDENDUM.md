# R56 formalization-scope addendum — 2026-12-05 (UTC+8)

This addendum supplements, and does not alter, the frozen
R56 success receipt
[r56_success_receipt.json](reproduction/r56_success_receipt.json).

The receipt's formalized entry
"three physically separate circle reserves add without duplication"
overstates the actual Lean theorem
Narayanan56.three_actual_circle_reserves_are_additive.

That theorem has only the following contract:
for delta,reserve : Fin 3 -> ℝ, if delta i <= reserve i
for each of the three indices, then
sum_i delta i <= sum_i reserve i.
Its proof is Finset.sum_le_sum.

It does NOT define circles, prove that three graph-theoretic circles
are physically distinct, identify their missing-slot sets, or prove
that no physical reserve is counted twice. Those are analytic
graph-level obligations in the R56 proof and remain NOT FORMALIZED.

Corrected formalization classification:
- Lean: termwise sum of three reserve inequalities via
  Finset.sum_le_sum.
- Analytic only: the three actual circles are distinct physical
  channels and their reserve sets are nonduplicated.

The original receipt bytes and SHA are intentionally unchanged.
