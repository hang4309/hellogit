import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

/-!
# R45: finite normalized-row withdrawal and restoration

This module proves the actual finite row accounting used by the common-interior-
root allocation. In the application `c = beta / W` uses the COMPLETE row W;
P contains the actual pool edges and A the actual designated repair edges.
The graph argument proves these are legal and disjoint and that their counts
are equal (four or eight). Those graph/selector facts are not formalized here.

The theorem derives its increment bound from the finite sum of withdrawals;
it does not assume a final column inequality or a final row-conservation equation.
It is deliberately scoped to |P| = |A| > 0, not the separate uniform-root twin
recipes that may have more exits than pool edges.
-/
namespace Narayanan45RowRestoration

open scoped BigOperators

variable {T : Type*} [DecidableEq T]

/-- Actual mass removed from the pool edges, whose old weights are all c. -/
noncomputable def withdrawnMass (P : Finset T) (lambda : T → ℝ) (c : ℝ) : ℝ :=
  ∑ t ∈ P, lambda t * c

/-- The one combined row loss is shared equally among all designated repairs. -/
noncomputable def repairIncrement (P A : Finset T) (lambda : T → ℝ) (c : ℝ) : ℝ :=
  withdrawnMass P lambda c / (A.card : ℝ)

/-- The full old row is retained except for the specified withdrawals and repairs. -/
noncomputable def restoredRow (P A : Finset T) (f lambda : T → ℝ) (c : ℝ)
    (t : T) : ℝ :=
  f t - (if t ∈ P then lambda t * f t else 0) +
    (if t ∈ A then repairIncrement P A lambda c else 0)

/-- Exact finite-row restoration, including the increment cap, balance of the
actual removed and added masses, edgewise updates, nonnegativity and conservation
of the COMPLETE row sum. A unit old row therefore stays a unit row. -/
theorem finite_row_restoration [Fintype T]
    (P A : Finset T) (f lambda : T → ℝ) (c h : ℝ)
    (hdisjoint : Disjoint P A)
    (hcard : P.card = A.card) (hpositive : 0 < A.card)
    (hc : 0 ≤ c) (hh : 0 ≤ h ∧ h ≤ 1)
    (hlambda : ∀ t ∈ P, 0 ≤ lambda t ∧ lambda t ≤ h)
    (hfnonnegative : ∀ t, 0 ≤ f t)
    (hfpool : ∀ t ∈ P, f t = c) :
    0 ≤ repairIncrement P A lambda c ∧
    repairIncrement P A lambda c ≤ h * c ∧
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
  have hlossNonnegative : 0 ≤ withdrawnMass P lambda c := by
    unfold withdrawnMass
    exact Finset.sum_nonneg fun t ht => mul_nonneg (hlambda t ht).1 hc
  have hlossBound : withdrawnMass P lambda c ≤ (h * c) * (A.card : ℝ) := by
    calc
      withdrawnMass P lambda c ≤ ∑ t ∈ P, h * c := by
        unfold withdrawnMass
        exact Finset.sum_le_sum fun t ht => mul_le_mul_of_nonneg_right (hlambda t ht).2 hc
      _ = (P.card : ℝ) * (h * c) := by simp
      _ = (h * c) * (A.card : ℝ) := by rw [hcard]; ring
  have hdeltaNonnegative : 0 ≤ repairIncrement P A lambda c := by
    exact div_nonneg hlossNonnegative hApos.le
  have hdeltaBound : repairIncrement P A lambda c ≤ h * c := by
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

end Narayanan45RowRestoration

#check Narayanan45RowRestoration.finite_row_restoration
#print axioms Narayanan45RowRestoration.finite_row_restoration
