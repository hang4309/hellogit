import Narayanan50CoupledRestoration
import Mathlib.Tactic

/-!
Independent, specification-first wrapper.
Written before the delivered implementation was available to this verifier.
The public specification fixes mathematical hypotheses and conclusions; its
prose permits propositionally equivalent groupings of conjunctions. Each
wrapper consequently uses only the delivered public theorem and propositional
normalization to establish the fully explicit independently stated contract.
The definition checks are definitional equalities (`rfl`), not estimates.
-/

noncomputable section
open scoped BigOperators

namespace FreshR50Spec

noncomputable def withdrawalFraction (H h : ℝ) : ℝ := by
  classical
  exact if H = 0 then 0 else max 0 (H + h - 1) / H

def totalLoss {T : Type*} [DecidableEq T]
    (P : Finset T) (f rho : T → ℝ) : ℝ :=
  ∑ t ∈ P, rho t * f t

def uniformIncrement {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) : ℝ :=
  totalLoss P f rho / (A.card : ℝ)

def updatedRow {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) (t : T) : ℝ :=
  f t - (if t ∈ P then rho t * f t else 0)
    + (if t ∈ A then uniformIncrement P A f rho else 0)

-- Exact formula checks. These deliberately use rfl, not simp or theorem search.
example (H h : ℝ) :
    Narayanan50CoupledRestoration.withdrawalFraction H h =
      withdrawalFraction H h := by
  rfl

example {T : Type*} [DecidableEq T]
    (P : Finset T) (f rho : T → ℝ) :
    Narayanan50CoupledRestoration.totalLoss P f rho =
      totalLoss P f rho := by
  rfl

example {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) :
    Narayanan50CoupledRestoration.uniformIncrement P A f rho =
      uniformIncrement P A f rho := by
  rfl

example {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) (t : T) :
    Narayanan50CoupledRestoration.updatedRow P A f rho t =
      updatedRow P A f rho t := by
  rfl

set_option maxRecDepth 2048
set_option maxHeartbeats 1600000

-- Every hypothesis in public section 1, including the H = 0 boundary.
theorem withdrawal_fraction_contract
    (H h : ℝ)
    (hH0 : 0 ≤ H) (hH1 : H ≤ 1)
    (hh0 : 0 ≤ h) (hh1 : h ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.withdrawalFraction H h ∧
    Narayanan50CoupledRestoration.withdrawalFraction H h ≤ h ∧
    H * Narayanan50CoupledRestoration.withdrawalFraction H h =
      max 0 (H + h - 1) ∧
    0 ≤ H * (1 - Narayanan50CoupledRestoration.withdrawalFraction H h) + h ∧
    H * (1 - Narayanan50CoupledRestoration.withdrawalFraction H h) + h ≤ 1 := by
  have delivered := @Narayanan50CoupledRestoration.withdrawal_fraction_contract
  first
  | apply delivered <;> assumption
  | aesop (add safe forward delivered)

-- Complete ambient row sum; no weight uniformity or conservation premise.
theorem finite_combined_row_restoration
    {T : Type*} [DecidableEq T] [Fintype T]
    (P A : Finset T) (f rho : T → ℝ)
    (hPA : Disjoint P A)
    (hApos : 0 < A.card)
    (hf : ∀ t, 0 ≤ f t)
    (hrho0 : ∀ t ∈ P, 0 ≤ rho t)
    (hrho1 : ∀ t ∈ P, rho t ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    Narayanan50CoupledRestoration.totalLoss P f rho =
      (A.card : ℝ) * Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    (∀ t ∈ P,
      Narayanan50CoupledRestoration.updatedRow P A f rho t = (1 - rho t) * f t) ∧
    (∀ t ∈ A,
      Narayanan50CoupledRestoration.updatedRow P A f rho t =
        f t + Narayanan50CoupledRestoration.uniformIncrement P A f rho) ∧
    (∀ t, t ∉ P ∪ A →
      Narayanan50CoupledRestoration.updatedRow P A f rho t = f t) ∧
    (∀ t, 0 ≤ Narayanan50CoupledRestoration.updatedRow P A f rho t) ∧
    (∑ t : T, Narayanan50CoupledRestoration.updatedRow P A f rho t) =
      ∑ t : T, f t := by
  obtain ⟨hincrement, hbalance, hpool, hrepair, houtside, hnonnegative, hsum⟩ :=
    Narayanan50CoupledRestoration.finite_combined_row_restoration P A f rho
      hPA hApos hf (fun t ht => ⟨hrho0 t ht, hrho1 t ht⟩)
  refine ⟨hincrement, hbalance, hpool, hrepair, ?_, hnonnegative, hsum⟩
  intro t hnot
  exact houtside t
    (fun ht => hnot (Finset.mem_union_left A ht))
    (fun ht => hnot (Finset.mem_union_right P ht))

-- T has no Fintype assumption: only the three finite physical sets are summed.
theorem two_pool_increment_bound
    {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c a b : ℝ)
    (h12 : Disjoint P1 P2)
    (hUnionA : Disjoint (P1 ∪ P2) A)
    (hcard1 : P1.card = A.card)
    (hcard2 : P2.card = A.card)
    (hApos : 0 < A.card)
    (hc : 0 ≤ c)
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1)
    (hf : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho10 : ∀ t ∈ P1, 0 ≤ rho t)
    (hrho1a : ∀ t ∈ P1, rho t ≤ a)
    (hrho20 : ∀ t ∈ P2, 0 ≤ rho t)
    (hrho2b : ∀ t ∈ P2, rho t ≤ b) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤
      (a + b) * c := by
  exact Narayanan50CoupledRestoration.two_pool_increment_bound P1 P2 A f rho c a b
    h12 hUnionA hcard1 hcard2 hApos hc ⟨ha0, ha1⟩ ⟨hb0, hb1⟩ hf
    (fun t ht => ⟨hrho10 t ht, hrho1a t ht⟩)
    (fun t ht => ⟨hrho20 t ht, hrho2b t ht⟩)

-- Exact four-exit coefficient specialization, with explicit pairwise disjointness.
theorem four_exit_three_halves_bound
    {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c : ℝ)
    (h12 : Disjoint P1 P2)
    (h1A : Disjoint P1 A)
    (h2A : Disjoint P2 A)
    (hcard1 : P1.card = 4)
    (hcard2 : P2.card = 4)
    (hcardA : A.card = 4)
    (hc : 0 ≤ c)
    (hf : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho10 : ∀ t ∈ P1, 0 ≤ rho t)
    (hrho11 : ∀ t ∈ P1, rho t ≤ 1)
    (hrho20 : ∀ t ∈ P2, 0 ≤ rho t)
    (hrho2half : ∀ t ∈ P2, rho t ≤ (1 / 2 : ℝ)) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤
      3 * c / 2 := by
  exact Narayanan50CoupledRestoration.four_exit_three_halves_bound P1 P2 A f rho c
    h12 h1A h2A hcard1 hcard2 hcardA hc hf
    (fun t ht => ⟨hrho10 t ht, hrho11 t ht⟩)
    (fun t ht => ⟨hrho20 t ht, hrho2half t ht⟩)

end FreshR50Spec

-- Definition expansions, exact theorem signatures, and transitive axiom closures.
set_option pp.all true
#print Narayanan50CoupledRestoration.withdrawalFraction
#print Narayanan50CoupledRestoration.totalLoss
#print Narayanan50CoupledRestoration.uniformIncrement
#print Narayanan50CoupledRestoration.updatedRow
#check @Narayanan50CoupledRestoration.withdrawal_fraction_contract
#check @Narayanan50CoupledRestoration.finite_combined_row_restoration
#check @Narayanan50CoupledRestoration.two_pool_increment_bound
#check @Narayanan50CoupledRestoration.four_exit_three_halves_bound
#print axioms Narayanan50CoupledRestoration.withdrawal_fraction_contract
#print axioms Narayanan50CoupledRestoration.finite_combined_row_restoration
#print axioms Narayanan50CoupledRestoration.two_pool_increment_bound
#print axioms Narayanan50CoupledRestoration.four_exit_three_halves_bound
#check @FreshR50Spec.withdrawal_fraction_contract
#check @FreshR50Spec.finite_combined_row_restoration
#check @FreshR50Spec.two_pool_increment_bound
#check @FreshR50Spec.four_exit_three_halves_bound
#print axioms FreshR50Spec.withdrawal_fraction_contract
#print axioms FreshR50Spec.finite_combined_row_restoration
#print axioms FreshR50Spec.two_pool_increment_bound
#print axioms FreshR50Spec.four_exit_three_halves_bound
