import Narayanan45RowRestoration

/-!
# R46: finite-row restoration with at most twice as many pool edges as repairs

The imported R45 definitions `withdrawnMass`, `repairIncrement`, and
`restoredRow` are used unchanged. In the application c is beta divided by the
COMPLETE old-row W. The graph argument separately establishes legality of P/A,
their disjointness, and their literal cardinalities; no graph-level common-flow
or column-capacity theorem is asserted here.

All R45 hypotheses are retained explicitly, including c >= 0 and 0 <= h <= 1.
Only |P| = |A| is relaxed to |P| <= 2|A|, with |A| > 0 unchanged. P may be
empty; its pointwise hypotheses are never used to infer the sign of c.
The bound on the combined loss is derived from the finite sum, not assumed.
-/
namespace Narayanan46RowRestoration

open scoped BigOperators
open Narayanan45RowRestoration

variable {T : Type*} [DecidableEq T]

/-- One actual row keeps its full mass and nonnegativity after withdrawing
from its pool edges and sharing their combined loss equally over the repairs.
At most twice as many pool edges as repairs gives the exact factor-two cap. -/
theorem finite_row_restoration_at_most_twice [Fintype T]
    (P A : Finset T) (f lambda : T → ℝ) (c h : ℝ)
    (hdisjoint : Disjoint P A)
    (hcard : P.card ≤ 2 * A.card) (hpositive : 0 < A.card)
    (hc : 0 ≤ c) (hh : 0 ≤ h ∧ h ≤ 1)
    (hlambda : ∀ t ∈ P, 0 ≤ lambda t ∧ lambda t ≤ h)
    (hfnonnegative : ∀ t, 0 ≤ f t)
    (hfpool : ∀ t ∈ P, f t = c) :
    0 ≤ repairIncrement P A lambda c ∧
    repairIncrement P A lambda c ≤ 2 * h * c ∧
    (∑ t ∈ P, lambda t * f t) =
      (A.card : ℝ) * repairIncrement P A lambda c ∧
    (∀ t ∈ P, restoredRow P A f lambda c t = (1 - lambda t) * f t) ∧
    (∀ t ∈ A, restoredRow P A f lambda c t = f t + repairIncrement P A lambda c) ∧
    (∀ t, t ∉ P → t ∉ A → restoredRow P A f lambda c t = f t) ∧
    (∀ t, 0 ≤ restoredRow P A f lambda c t) ∧
    (∑ t, restoredRow P A f lambda c t) = ∑ t, f t := by
  classical
  have hApos : 0 < (A.card : ℝ) := by exact_mod_cast hpositive
  have hAne : (A.card : ℝ) ≠ 0 := ne_of_gt hApos
  have hcardReal : (P.card : ℝ) ≤ 2 * (A.card : ℝ) := by exact_mod_cast hcard
  have hlossNonnegative : 0 ≤ withdrawnMass P lambda c := by
    unfold withdrawnMass
    exact Finset.sum_nonneg fun t ht => mul_nonneg (hlambda t ht).1 hc
  have hlossBound : withdrawnMass P lambda c ≤ (2 * h * c) * (A.card : ℝ) := by
    calc
      withdrawnMass P lambda c ≤ ∑ t ∈ P, h * c := by
        unfold withdrawnMass
        exact Finset.sum_le_sum fun t ht => mul_le_mul_of_nonneg_right (hlambda t ht).2 hc
      _ = (P.card : ℝ) * (h * c) := by simp
      _ ≤ (2 * (A.card : ℝ)) * (h * c) :=
        mul_le_mul_of_nonneg_right hcardReal (mul_nonneg hh.1 hc)
      _ = (2 * h * c) * (A.card : ℝ) := by ring
  have hdeltaNonnegative : 0 ≤ repairIncrement P A lambda c := by
    exact div_nonneg hlossNonnegative hApos.le
  have hdeltaBound : repairIncrement P A lambda c ≤ 2 * h * c := by
    exact (div_le_iff₀ hApos).mpr hlossBound
  have hmass : (∑ t ∈ P, lambda t * f t) = withdrawnMass P lambda c := by
    unfold withdrawnMass
    apply Finset.sum_congr rfl
    intro t ht
    rw [hfpool t ht]
  have hadded : (A.card : ℝ) * repairIncrement P A lambda c = withdrawnMass P lambda c := by
    unfold repairIncrement
    exact mul_div_cancel₀ _ hAne
  have hbalance : (∑ t ∈ P, lambda t * f t) =
      (A.card : ℝ) * repairIncrement P A lambda c := hmass.trans hadded.symm
  have hpool : ∀ t ∈ P, restoredRow P A f lambda c t = (1 - lambda t) * f t := by
    intro t ht
    have htA : t ∉ A := fun ha => Finset.disjoint_left.mp hdisjoint ht ha
    simp only [restoredRow, ht, htA, ↓reduceIte, add_zero]
    ring
  have hrepair : ∀ t ∈ A,
      restoredRow P A f lambda c t = f t + repairIncrement P A lambda c := by
    intro t ht
    have htP : t ∉ P := fun hp => Finset.disjoint_left.mp hdisjoint hp ht
    simp [restoredRow, ht, htP]
  have houtside : ∀ t, t ∉ P → t ∉ A → restoredRow P A f lambda c t = f t := by
    intro t htP htA
    simp [restoredRow, htP, htA]
  have hnewNonnegative : ∀ t, 0 ≤ restoredRow P A f lambda c t := by
    intro t
    by_cases htP : t ∈ P
    · rw [hpool t htP]
      exact mul_nonneg (by linarith [(hlambda t htP).2, hh.2]) (hfnonnegative t)
    · by_cases htA : t ∈ A
      · rw [hrepair t htA]
        exact add_nonneg (hfnonnegative t) hdeltaNonnegative
      · rw [houtside t htP htA]
        exact hfnonnegative t
  have hsum : (∑ t, restoredRow P A f lambda c t) = ∑ t, f t := by
    calc
      (∑ t, restoredRow P A f lambda c t) =
          (∑ t, f t) - (∑ t, if t ∈ P then lambda t * f t else 0) +
            (∑ t, if t ∈ A then repairIncrement P A lambda c else 0) := by
        simp only [restoredRow, Finset.sum_add_distrib, Finset.sum_sub_distrib]
      _ = (∑ t, f t) - (∑ t ∈ P, lambda t * f t) +
            (A.card : ℝ) * repairIncrement P A lambda c := by simp
      _ = ∑ t, f t := by rw [hbalance]; ring
  exact ⟨hdeltaNonnegative, hdeltaBound, hbalance, hpool, hrepair, houtside,
    hnewNonnegative, hsum⟩

end Narayanan46RowRestoration
