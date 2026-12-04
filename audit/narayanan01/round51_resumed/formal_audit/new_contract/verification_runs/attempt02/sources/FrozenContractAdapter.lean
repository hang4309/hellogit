import Narayanan51ShiftedRoot
import IndependentDefinitions

/-!
Independent exact-definition and complete-type contract checks.
Frozen from the public specification before inspecting the implementation.
This file must not be edited to accommodate a delivered implementation.
-/

namespace Narayanan51IndependentAudit

open scoped BigOperators

theorem ordinaryTriples_rfl {n : ℕ} [NeZero n] (C : Finset (ZMod n)) :
    Narayanan51ShiftedRoot.ordinaryTriples C =
      Narayanan51IndependentSpec.ordinaryTriples C := rfl

theorem normalizedLoad_rfl {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) :
    Narayanan51ShiftedRoot.normalizedLoad S w W =
      Narayanan51IndependentSpec.normalizedLoad S w W := rfl

theorem addedLoad_rfl {I : Type*} [DecidableEq I] (S : Finset I) (d : I → ℝ) :
    Narayanan51ShiftedRoot.addedLoad S d =
      Narayanan51IndependentSpec.addedLoad S d := rfl

theorem completeSlack_rfl {I : Type*} [DecidableEq I]
    (S : Finset I) (w W : I → ℝ) :
    Narayanan51ShiftedRoot.completeSlack S w W =
      Narayanan51IndependentSpec.completeSlack S w W := rfl

theorem kappa_rfl (L : ℝ) :
    Narayanan51ShiftedRoot.kappa L = Narayanan51IndependentSpec.kappa L := rfl

theorem alpha_rfl (L : ℝ) :
    Narayanan51ShiftedRoot.alpha L = Narayanan51IndependentSpec.alpha L := rfl

theorem margin_rfl (L : ℝ) :
    Narayanan51ShiftedRoot.margin L = Narayanan51IndependentSpec.margin L := rfl

theorem two_exit_three_halves_bound_contract {T : Type*} [DecidableEq T]
    (P1 P2 A : Finset T) (f rho : T → ℝ) (c : ℝ)
    (hdisjoint : Disjoint P1 P2)
    (hdisjoint1A : Disjoint P1 A) (hdisjoint2A : Disjoint P2 A)
    (hcard1 : P1.card = 2) (hcard2 : P2.card = 2) (hcardA : A.card = 2)
    (hc : 0 ≤ c) (hfpool : ∀ t ∈ P1 ∪ P2, f t = c)
    (hrho1 : ∀ t ∈ P1, 0 ≤ rho t ∧ rho t ≤ 1)
    (hrho2 : ∀ t ∈ P2, 0 ≤ rho t ∧ rho t ≤ (1 / 2 : ℝ)) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement (P1 ∪ P2) A f rho ≤ 3 * c / 2 :=
  Narayanan51ShiftedRoot.two_exit_three_halves_bound P1 P2 A f rho c
    hdisjoint hdisjoint1A hdisjoint2A hcard1 hcard2 hcardA hc hfpool hrho1 hrho2

theorem ordinary_triples_count_contract {n : ℕ} [NeZero n]
    (C : Finset (ZMod n)) :
    n ≤ (Narayanan51IndependentSpec.ordinaryTriples C).card + 3 * C.card :=
  Narayanan51ShiftedRoot.ordinary_triples_count n C

theorem counted_uniform_increment_contract {T : Type*} [DecidableEq T]
    (P A : Finset T) (f rho : T → ℝ) (m b g : ℕ) (c : ℝ)
    (hm : 0 < m) (hg : 0 < g) (hc : 0 ≤ c)
    (hpool : P.card ≤ 4 * m * b) (hexits : 4 * m * g ≤ A.card)
    (hfpool : ∀ t ∈ P, f t = c)
    (hrho : ∀ t ∈ P, 0 ≤ rho t ∧ rho t ≤ 1) :
    0 ≤ Narayanan50CoupledRestoration.uniformIncrement P A f rho ∧
    Narayanan50CoupledRestoration.uniformIncrement P A f rho ≤
      ((b : ℝ) / (g : ℝ)) * c :=
  Narayanan51ShiftedRoot.counted_uniform_increment P A f rho m b g c
    hm hg hc hpool hexits hfpool hrho

theorem complete_weighted_column_contract {I : Type*} [DecidableEq I]
    (S : Finset I) (w W d : I → ℝ) (a k : ℝ)
    (hk : 1 ≤ k) (ha : 0 ≤ a)
    (hw : ∀ i ∈ S, 0 ≤ w i) (hW : ∀ i ∈ S, k ≤ W i)
    (hweight : (∑ i ∈ S, w i) ≤ 1)
    (hd : ∀ i ∈ S, 0 ≤ d i ∧ d i ≤ a * (w i / W i)) :
    0 ≤ Narayanan51IndependentSpec.normalizedLoad S w W ∧
    Narayanan51IndependentSpec.normalizedLoad S w W ≤ 1 / k ∧
    0 ≤ Narayanan51IndependentSpec.addedLoad S d ∧
    Narayanan51IndependentSpec.addedLoad S d ≤
      a * Narayanan51IndependentSpec.normalizedLoad S w W ∧
    Narayanan51IndependentSpec.normalizedLoad S w W +
      Narayanan51IndependentSpec.addedLoad S d ≤ (1 + a) / k ∧
    Narayanan51IndependentSpec.completeSlack S w W =
      1 - Narayanan51IndependentSpec.normalizedLoad S w W ∧
    0 ≤ Narayanan51IndependentSpec.completeSlack S w W ∧
    (1 + a ≤ k → Narayanan51IndependentSpec.addedLoad S d ≤
      Narayanan51IndependentSpec.completeSlack S w W) :=
  Narayanan51ShiftedRoot.complete_weighted_column S w W d a k hk ha hw hW hweight hd

theorem original_gate_arithmetic_contract (L ell m r A : ℝ)
    (hL : 128 ≤ L) (hell : L - 1 ≤ ell) (hm : 3 ≤ m)
    (hr0 : 0 ≤ r) (hr36 : r ≤ 36) (hA0 : 0 < A)
    (hA : A ≤ 5 * L / (2 * (L - 1))) :
    Narayanan51IndependentSpec.kappa L ≤ max 0 (m - r / ell) / A :=
  Narayanan51ShiftedRoot.original_gate_arithmetic L ell m r A
    hL hell hm hr0 hr36 hA0 hA

theorem long_circle_parameter_certificate_contract (L : ℝ) (hL : 128 ≤ L) :
    0 < L - 25 ∧
    1 < Narayanan51IndependentSpec.kappa L ∧
    0 ≤ Narayanan51IndependentSpec.alpha L ∧
    0 < Narayanan51IndependentSpec.margin L ∧
    (1 + Narayanan51IndependentSpec.alpha L) / Narayanan51IndependentSpec.kappa L =
      1 - Narayanan51IndependentSpec.margin L ∧
    (1 + Narayanan51IndependentSpec.alpha L) / Narayanan51IndependentSpec.kappa L < 1 :=
  Narayanan51ShiftedRoot.long_circle_parameter_certificate L hL

theorem threshold_values_contract :
    Narayanan51IndependentSpec.kappa 128 = (69 / 64 : ℝ) ∧
    Narayanan51IndependentSpec.alpha 128 = (8 / 103 : ℝ) ∧
    Narayanan51IndependentSpec.margin 128 = (1 / 2369 : ℝ) ∧
    (1 + Narayanan51IndependentSpec.alpha 128) / Narayanan51IndependentSpec.kappa 128 =
      (2368 / 2369 : ℝ) :=
  Narayanan51ShiftedRoot.threshold_values

end Narayanan51IndependentAudit

#print Narayanan51ShiftedRoot.ordinaryTriples
#print Narayanan51ShiftedRoot.normalizedLoad
#print Narayanan51ShiftedRoot.addedLoad
#print Narayanan51ShiftedRoot.completeSlack
#print Narayanan51ShiftedRoot.kappa
#print Narayanan51ShiftedRoot.alpha
#print Narayanan51ShiftedRoot.margin

#check Narayanan51ShiftedRoot.two_exit_three_halves_bound
#check Narayanan51ShiftedRoot.ordinary_triples_count
#check Narayanan51ShiftedRoot.counted_uniform_increment
#check Narayanan51ShiftedRoot.complete_weighted_column
#check Narayanan51ShiftedRoot.original_gate_arithmetic
#check Narayanan51ShiftedRoot.long_circle_parameter_certificate
#check Narayanan51ShiftedRoot.threshold_values

#print axioms Narayanan51ShiftedRoot.ordinaryTriples
#print axioms Narayanan51ShiftedRoot.normalizedLoad
#print axioms Narayanan51ShiftedRoot.addedLoad
#print axioms Narayanan51ShiftedRoot.completeSlack
#print axioms Narayanan51ShiftedRoot.kappa
#print axioms Narayanan51ShiftedRoot.alpha
#print axioms Narayanan51ShiftedRoot.margin
#print axioms Narayanan51ShiftedRoot.two_exit_three_halves_bound
#print axioms Narayanan51ShiftedRoot.ordinary_triples_count
#print axioms Narayanan51ShiftedRoot.counted_uniform_increment
#print axioms Narayanan51ShiftedRoot.complete_weighted_column
#print axioms Narayanan51ShiftedRoot.original_gate_arithmetic
#print axioms Narayanan51ShiftedRoot.long_circle_parameter_certificate
#print axioms Narayanan51ShiftedRoot.threshold_values

#print axioms Narayanan51IndependentAudit.ordinaryTriples_rfl
#print axioms Narayanan51IndependentAudit.normalizedLoad_rfl
#print axioms Narayanan51IndependentAudit.addedLoad_rfl
#print axioms Narayanan51IndependentAudit.completeSlack_rfl
#print axioms Narayanan51IndependentAudit.kappa_rfl
#print axioms Narayanan51IndependentAudit.alpha_rfl
#print axioms Narayanan51IndependentAudit.margin_rfl
#print axioms Narayanan51IndependentAudit.two_exit_three_halves_bound_contract
#print axioms Narayanan51IndependentAudit.ordinary_triples_count_contract
#print axioms Narayanan51IndependentAudit.counted_uniform_increment_contract
#print axioms Narayanan51IndependentAudit.complete_weighted_column_contract
#print axioms Narayanan51IndependentAudit.original_gate_arithmetic_contract
#print axioms Narayanan51IndependentAudit.long_circle_parameter_certificate_contract
#print axioms Narayanan51IndependentAudit.threshold_values_contract
