import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

/-!
# R50: exact withdrawal and coupled finite-row restoration

This module implements the approved finite algebraic interface. The pool sets
contain actual target identities; their loss is summed once and shared over one
actual exit set. No graph reconstruction, exit-existence, or capacity claim is
part of these theorems.
-/
namespace Narayanan50CoupledRestoration

open scoped BigOperators

/-- The exact proportional withdrawal, including the zero-load boundary. -/
noncomputable def withdrawalFraction (H h : ℝ) : ℝ :=
  if H = 0 then 0 else max 0 (H + h - 1) / H

/-- The proportional withdrawal removes exactly the positive excess and leaves
an augmented load in the unit interval. -/
theorem withdrawal_fraction_contract (H h : ℝ)
    (hH0 : 0 ≤ H) (hH1 : H ≤ 1) (hh0 : 0 ≤ h) (hh1 : h ≤ 1) :
    0 ≤ withdrawalFraction H h ∧
    withdrawalFraction H h ≤ h ∧
    H * withdrawalFraction H h = max 0 (H + h - 1) ∧
    0 ≤ H * (1 - withdrawalFraction H h) + h ∧
    H * (1 - withdrawalFraction H h) + h ≤ 1 := by
  by_cases hHzero : H = 0
  · subst H
    have hexcess : max 0 (h - 1) = 0 := max_eq_left (by linarith)
    simp [withdrawalFraction, hexcess, hh0, hh1]
  · have hHpos : 0 < H := lt_of_le_of_ne hH0 (Ne.symm hHzero)
    have hexcessNonnegative : 0 ≤ max 0 (H + h - 1) := le_max_left _ _
    have hexcessBound : max 0 (H + h - 1) ≤ h * H := by
      apply max_le
      · exact mul_nonneg hh0 hH0
      · nlinarith [mul_nonneg (sub_nonneg.mpr hH1) (sub_nonneg.mpr hh1)]
    have hwithdrawalNonnegative : 0 ≤ withdrawalFraction H h := by
      unfold withdrawalFraction
      rw [if_neg hHzero]
      exact div_nonneg hexcessNonnegative hH0
    have hwithdrawalBound : withdrawalFraction H h ≤ h := by
      unfold withdrawalFraction
      rw [if_neg hHzero]
      exact (div_le_iff₀ hHpos).mpr hexcessBound
    have hmass : H * withdrawalFraction H h = max 0 (H + h - 1) := by
      unfold withdrawalFraction
      rw [if_neg hHzero]
      exact mul_div_cancel₀ _ hHzero
    have hupdatedNonnegative : 0 ≤ H * (1 - withdrawalFraction H h) + h := by
      exact add_nonneg
        (mul_nonneg hH0 (sub_nonneg.mpr (hwithdrawalBound.trans hh1))) hh0
    have hupdatedBound : H * (1 - withdrawalFraction H h) + h ≤ 1 := by
      have hexcessLower : H + h - 1 ≤ max 0 (H + h - 1) := le_max_right _ _
      nlinarith [hmass]
    exact ⟨hwithdrawalNonnegative, hwithdrawalBound, hmass,
      hupdatedNonnegative, hupdatedBound⟩

variable {T : Type*} [DecidableEq T]

/-- The actual combined mass removed from the finite set of pool targets. -/
noncomputable def totalLoss (P : Finset T) (f rho : T → ℝ) : ℝ :=
  ∑ t ∈ P, rho t * f t

/-- The one combined loss is divided by the number of actual repair targets. -/
noncomputable def uniformIncrement (P A : Finset T) (f rho : T → ℝ) : ℝ :=
  totalLoss P f rho / (A.card : ℝ)

/-- The complete row after its actual withdrawals and its common repair. -/
noncomputable def updatedRow (P A : Finset T) (f rho : T → ℝ) (t : T) : ℝ :=
  f t - (if t ∈ P then rho t * f t else 0) +
    (if t ∈ A then uniformIncrement P A f rho else 0)

/-- Conservation and nonnegativity for one complete finite row, with arbitrary
old nonnegative weights and one combined physical loss sum. -/
theorem finite_combined_row_restoration [Fintype T]
    (P A : Finset T) (f rho : T → ℝ)
    (hdisjoint : Disjoint P A) (hpositive : 0 < A.card)
    (hfnonnegative : ∀ t, 0 ≤ f t)
    (hrho : ∀ t ∈ P, 0 ≤ rho t ∧ rho t ≤ 1) :
    0 ≤ uniformIncrement P A f rho ∧
    totalLoss P f rho = (A.card : ℝ) * uniformIncrement P A f rho ∧
    (∀ t ∈ P, updatedRow P A f rho t = (1 - rho t) * f t) ∧
    (∀ t ∈ A, updatedRow P A f rho t = f t + uniformIncrement P A f rho) ∧
    (∀ t, t ∉ P → t ∉ A → updatedRow P A f rho t = f t) ∧
    (∀ t, 0 ≤ updatedRow P A f rho t) ∧
    (∑ t, updatedRow P A f rho t) = ∑ t, f t := by
  classical
  have hApos : 0 < (A.card : ℝ) := by exact_mod_cast hpositive
  have hAne : (A.card : ℝ) ≠ 0 := ne_of_gt hApos
  have hlossNonnegative : 0 ≤ totalLoss P f rho := by
    unfold totalLoss
    exact Finset.sum_nonneg fun t ht => mul_nonneg (hrho t ht).1 (hfnonnegative t)
  have hincrementNonnegative : 0 ≤ uniformIncrement P A f rho :=
    div_nonneg hlossNonnegative hApos.le
  have hbalance : totalLoss P f rho =
      (A.card : ℝ) * uniformIncrement P A f rho := by
    unfold uniformIncrement
    exact (mul_div_cancel₀ _ hAne).symm
  have hpool : ∀ t ∈ P, updatedRow P A f rho t = (1 - rho t) * f t := by
    intro t ht
    have htA : t ∉ A := fun ha => Finset.disjoint_left.mp hdisjoint ht ha
    simp only [updatedRow, ht, htA, ↓reduceIte, add_zero]
    ring
  have hrepair : ∀ t ∈ A,
      updatedRow P A f rho t = f t + uniformIncrement P A f rho := by
    intro t ht
    have htP : t ∉ P := fun hp => Finset.disjoint_left.mp hdisjoint hp ht
    simp [updatedRow, ht, htP]
  have houtside : ∀ t, t ∉ P → t ∉ A → updatedRow P A f rho t = f t := by
    intro t htP htA
    simp [updatedRow, htP, htA]
  have hnewNonnegative : ∀ t, 0 ≤ updatedRow P A f rho t := by
    intro t
    by_cases htP : t ∈ P
    · rw [hpool t htP]
      exact mul_nonneg (sub_nonneg.mpr (hrho t htP).2) (hfnonnegative t)
    · by_cases htA : t ∈ A
      · rw [hrepair t htA]
        exact add_nonneg (hfnonnegative t) hincrementNonnegative
      · rw [houtside t htP htA]
        exact hfnonnegative t
  have hsum : (∑ t, updatedRow P A f rho t) = ∑ t, f t := by
    calc
      (∑ t, updatedRow P A f rho t) =
          (∑ t, f t) - (∑ t, if t ∈ P then rho t * f t else 0) +
            (∑ t, if t ∈ A then uniformIncrement P A f rho else 0) := by
        simp only [updatedRow, Finset.sum_add_distrib, Finset.sum_sub_distrib]
      _ = (∑ t, f t) - totalLoss P f rho +
            (A.card : ℝ) * uniformIncrement P A f rho := by simp [totalLoss]
      _ = ∑ t, f t := by rw [hbalance]; ring
  exact ⟨hincrementNonnegative, hbalance, hpool, hrepair, houtside,
    hnewNonnegative, hsum⟩

/-- Two disjoint actual pools contribute their separate losses exactly once to
the increment on one common exit set. -/
theorem two_pool_increment_bound
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c a b : ℝ)
    (hdisjoint : Disjoint P1 P2) (_hrepairDisjoint : Disjoint (P1 ∪ P2) A)
    (hcard1 : P1.card = A.card) (hcard2 : P2.card = A.card)
    (hpositive : 0 < A.card) (hc : 0 ≤ c)
    (_ha : 0 ≤ a ∧ a ≤ 1) (_hb : 0 ≤ b ∧ b ≤ 1)
    (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ a)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ b) :
    0 ≤ uniformIncrement (P1 ∪ P2) A f rho ∧
    uniformIncrement (P1 ∪ P2) A f rho ≤ (a + b) * c := by
  have hApos : 0 < (A.card : ℝ) := by exact_mod_cast hpositive
  have hsplit : totalLoss (P1 ∪ P2) f rho =
      totalLoss P1 f rho + totalLoss P2 f rho := by
    unfold totalLoss
    exact Finset.sum_union hdisjoint
  have hloss1Nonnegative : 0 ≤ totalLoss P1 f rho := by
    unfold totalLoss
    apply Finset.sum_nonneg
    intro t ht
    rw [hfpool t (Finset.mem_union_left P2 ht)]
    exact mul_nonneg (hrho1 t ht).1 hc
  have hloss2Nonnegative : 0 ≤ totalLoss P2 f rho := by
    unfold totalLoss
    apply Finset.sum_nonneg
    intro t ht
    rw [hfpool t (Finset.mem_union_right P1 ht)]
    exact mul_nonneg (hrho2 t ht).1 hc
  have hloss1Bound : totalLoss P1 f rho ≤ (A.card : ℝ) * (a * c) := by
    calc
      totalLoss P1 f rho ≤ ∑ t ∈ P1, a * c := by
        unfold totalLoss
        apply Finset.sum_le_sum
        intro t ht
        rw [hfpool t (Finset.mem_union_left P2 ht)]
        exact mul_le_mul_of_nonneg_right (hrho1 t ht).2 hc
      _ = (P1.card : ℝ) * (a * c) := by simp
      _ = (A.card : ℝ) * (a * c) := by rw [hcard1]
  have hloss2Bound : totalLoss P2 f rho ≤ (A.card : ℝ) * (b * c) := by
    calc
      totalLoss P2 f rho ≤ ∑ t ∈ P2, b * c := by
        unfold totalLoss
        apply Finset.sum_le_sum
        intro t ht
        rw [hfpool t (Finset.mem_union_right P1 ht)]
        exact mul_le_mul_of_nonneg_right (hrho2 t ht).2 hc
      _ = (P2.card : ℝ) * (b * c) := by simp
      _ = (A.card : ℝ) * (b * c) := by rw [hcard2]
  have hlossNonnegative : 0 ≤ totalLoss (P1 ∪ P2) f rho := by
    rw [hsplit]
    exact add_nonneg hloss1Nonnegative hloss2Nonnegative
  have hlossBound : totalLoss (P1 ∪ P2) f rho ≤ ((a + b) * c) * (A.card : ℝ) := by
    calc
      totalLoss (P1 ∪ P2) f rho = totalLoss P1 f rho + totalLoss P2 f rho := hsplit
      _ ≤ (A.card : ℝ) * (a * c) + (A.card : ℝ) * (b * c) :=
        add_le_add hloss1Bound hloss2Bound
      _ = ((a + b) * c) * (A.card : ℝ) := by ring
  exact ⟨div_nonneg hlossNonnegative hApos.le, (div_le_iff₀ hApos).mpr hlossBound⟩

/-- For two four-element pools with coefficient caps one and one half, the
single common four-exit repair increment is bounded by three halves of c. -/
theorem four_exit_three_halves_bound
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c : ℝ)
    (hdisjoint : Disjoint P1 P2) (hdisjoint1A : Disjoint P1 A)
    (hdisjoint2A : Disjoint P2 A)
    (hcard1 : P1.card = 4) (hcard2 : P2.card = 4) (hcardA : A.card = 4)
    (hc : 0 ≤ c) (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ 1)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ (1 / 2 : ℝ)) :
    0 ≤ uniformIncrement (P1 ∪ P2) A f rho ∧
    uniformIncrement (P1 ∪ P2) A f rho ≤ 3 * c / 2 := by
  have hrepairDisjoint : Disjoint (P1 ∪ P2) A := by
    apply Finset.disjoint_left.mpr
    intro t ht htA
    rcases Finset.mem_union.mp ht with ht1 | ht2
    · exact Finset.disjoint_left.mp hdisjoint1A ht1 htA
    · exact Finset.disjoint_left.mp hdisjoint2A ht2 htA
  have hpositive : 0 < A.card := by omega
  obtain ⟨hincrementNonnegative, hincrementBound⟩ :=
    two_pool_increment_bound P1 P2 A f rho c 1 (1 / 2)
      hdisjoint hrepairDisjoint (hcard1.trans hcardA.symm) (hcard2.trans hcardA.symm)
      hpositive hc (by norm_num) (by norm_num) hfpool hrho1 hrho2
  refine ⟨hincrementNonnegative, ?_⟩
  calc
    uniformIncrement (P1 ∪ P2) A f rho ≤ (1 + 1 / 2) * c := hincrementBound
    _ = 3 * c / 2 := by ring

end Narayanan50CoupledRestoration
