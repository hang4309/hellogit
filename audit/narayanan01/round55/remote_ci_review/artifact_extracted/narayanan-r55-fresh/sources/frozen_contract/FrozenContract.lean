import Narayanan55TwoShort
import IndependentDefinitions

/-! Immutable full-type contracts prepared before the production source exists.
Every wrapper is the original constant at its entire independently fixed Pi type;
there is no theorem application, adapter, weakened conjunct, or proof search. -/

namespace Narayanan55IndependentAudit
open scoped BigOperators
open Narayanan55IndependentSpec

theorem Phi_rfl : @Narayanan55TwoShort.Phi = @Narayanan55IndependentSpec.Phi := rfl

theorem oneCoreOriginalK_rfl : @Narayanan55TwoShort.oneCoreOriginalK = @Narayanan55IndependentSpec.oneCoreOriginalK := rfl

theorem oneCoreW_rfl : @Narayanan55TwoShort.oneCoreW = @Narayanan55IndependentSpec.oneCoreW := rfl

theorem twoCoreOriginalK_rfl : @Narayanan55TwoShort.twoCoreOriginalK = @Narayanan55IndependentSpec.twoCoreOriginalK := rfl

theorem longOriginalK_rfl : @Narayanan55TwoShort.longOriginalK = @Narayanan55IndependentSpec.longOriginalK := rfl

theorem longK_rfl : @Narayanan55TwoShort.longK = @Narayanan55IndependentSpec.longK := rfl

theorem longAlpha_rfl : @Narayanan55TwoShort.longAlpha = @Narayanan55IndependentSpec.longAlpha := rfl

theorem longRawMass_rfl : @Narayanan55TwoShort.longRawMass = @Narayanan55IndependentSpec.longRawMass := rfl

theorem shortMassBound_rfl : @Narayanan55TwoShort.shortMassBound = @Narayanan55IndependentSpec.shortMassBound := rfl

theorem completeBound_rfl : @Narayanan55TwoShort.completeBound = @Narayanan55IndependentSpec.completeBound := rfl

theorem completeCeiling_rfl : @Narayanan55TwoShort.completeCeiling = @Narayanan55IndependentSpec.completeCeiling := rfl

theorem qualified_rfl : @Narayanan55TwoShort.qualified = @Narayanan55IndependentSpec.qualified := rfl

theorem withdrawalFraction_rfl : @Narayanan50CoupledRestoration.withdrawalFraction = @Narayanan55InheritedSpec.withdrawalFraction := rfl

theorem normalizedLoad_rfl : @Narayanan51ShiftedRoot.normalizedLoad = @Narayanan55InheritedSpec.normalizedLoad := rfl

theorem addedLoad_rfl : @Narayanan51ShiftedRoot.addedLoad = @Narayanan55InheritedSpec.addedLoad := rfl

theorem rawMass_rfl : @Narayanan52MixedProfiles.rawMass = @Narayanan55InheritedSpec.rawMass := rfl

theorem missingSlack_rfl : @Narayanan52MixedProfiles.missingSlack = @Narayanan55InheritedSpec.missingSlack := rfl

theorem gateSlack_rfl : @Narayanan52MixedProfiles.gateSlack = @Narayanan55InheritedSpec.gateSlack := rfl

theorem normalSlack_rfl : @Narayanan52MixedProfiles.normalSlack = @Narayanan55InheritedSpec.normalSlack := rfl

theorem parameter_certificate_contract :
    ∀ (x : ℝ) (hx : 28 ≤ x),
    Phi x = (11 * x - 8) / (6 * (x - 1)) ∧
    (11 / 6 : ℝ) < Phi x ∧ Phi x ≤ (50 / 27 : ℝ) ∧
    0 < Phi x ∧
    16 / (12 * Phi x) + longRawMass x = 1 ∧
    (∀ j : Fin 3, 0 < longK x j ∧ 0 ≤ longAlpha x j ∧
      completeBound x j ≤ completeCeiling j ∧ completeCeiling j < 1) ∧
    1 < longK x 1 ∧ 1 + longAlpha x 2 < longK x 2 :=
  @Narayanan55TwoShort.parameter_certificate

theorem one_core_gate_and_normalization_contract :
    ∀ (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m),
    oneCoreOriginalK x m d = oneCoreW x m d ∧
    (1 ≤ oneCoreOriginalK x m d ↔ 6 ≤ m + d) ∧
    (1 / (12 * Phi x)) / oneCoreW x m d =
      1 / (4 * ((m : ℝ) + (d : ℝ))) :=
  @Narayanan55TwoShort.one_core_gate_and_normalization

theorem two_core_original_exclusion_contract :
    ∀ (x : ℝ) (m a b : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (ha : a ≤ 4) (hb : b ≤ 4),
    twoCoreOriginalK x m a b < 1 :=
  @Narayanan55TwoShort.two_core_original_exclusion

theorem shared_pool_loss_contract :
    ∀ {P V I : Type*} [DecidableEq P] [DecidableEq V] [DecidableEq I]
    (pairs : Finset P) (roots : Finset V) (S : Finset I)
    (B : P → V → Finset I) (h : P → V → ℝ) (rho : I → ℝ) (f : ℝ)
    (hf : 0 ≤ f)
    (hpartition : S = (pairs.product roots).biUnion (fun z => B z.1 z.2))
    (hdisjoint : ∀ z ∈ pairs.product roots, ∀ z' ∈ pairs.product roots,
      z ≠ z' → Disjoint (B z.1 z.2) (B z'.1 z'.2))
    (hcard : ∀ p ∈ pairs, ∀ v ∈ roots, (B p v).card ≤ 4)
    (hh : ∀ p ∈ pairs, ∀ v ∈ roots, 0 ≤ h p v)
    (hsum : ∀ p ∈ pairs, (∑ v ∈ roots, h p v) ≤ 1)
    (hrho : ∀ p ∈ pairs, ∀ v ∈ roots, ∀ t ∈ B p v,
      0 ≤ rho t ∧ rho t ≤ h p v),
    0 ≤ (∑ t ∈ S, rho t * f) ∧
    (∑ t ∈ S, rho t * f) ≤ 4 * (pairs.card : ℝ) * f :=
  @Narayanan55TwoShort.shared_pool_loss

theorem two_circle_counted_missing_repair_contract :
    ∀ {I : Type*} [DecidableEq I]
    (U L Q : Finset I) (B N : Fin 2 → Finset I)
    (w W delta : I → ℝ) (c : Fin 2 → ℕ) (w0 : ℝ)
    (hL : L ⊆ U) (hQ : Q ⊆ L)
    (hw : ∀ i ∈ U, 0 ≤ w i) (hw0 : 0 ≤ w0)
    (hW : ∀ i ∈ Q, 1 ≤ W i)
    (hraw : Narayanan52MixedProfiles.rawMass U w = 1)
    (hB : ∀ j : Fin 2, B j ⊆ Q)
    (hBd : ∀ j k : Fin 2, j ≠ k → Disjoint (B j) (B k))
    (hN : ∀ j : Fin 2, N j ⊆ U \ L)
    (hNd : ∀ j k : Fin 2, j ≠ k → Disjoint (N j) (N k))
    (hBc : ∀ j : Fin 2, (B j).card ≤ 2)
    (hNc : ∀ j : Fin 2, 2 * c j ≤ (N j).card)
    (hwN : ∀ j : Fin 2, ∀ i ∈ N j, w i = w0)
    (hd : ∀ i ∈ Q, 0 ≤ delta i)
    (hdzero : ∀ i ∈ Q, (∀ j : Fin 2, i ∉ B j) → delta i = 0)
    (hdcap : ∀ j : Fin 2, ∀ i ∈ B j,
      delta i ≤ (c j : ℝ) * w0),
    1 - Narayanan51ShiftedRoot.normalizedLoad Q w W =
      Narayanan52MixedProfiles.missingSlack U L w +
      Narayanan52MixedProfiles.gateSlack L Q w +
      Narayanan52MixedProfiles.normalSlack Q w W ∧
    Narayanan51ShiftedRoot.addedLoad Q delta ≤
      Narayanan52MixedProfiles.missingSlack U L w ∧
    Narayanan51ShiftedRoot.normalizedLoad Q w W +
      Narayanan51ShiftedRoot.addedLoad Q delta ≤ 1 :=
  @Narayanan55TwoShort.two_circle_counted_missing_repair

theorem actual_long_gate_lower_contract :
    ∀ (x m r : ℝ) (j : Fin 3) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hr : 0 ≤ r)
    (hrcap : r ≤ if j = 0 then 36 else if j = 1 then 30 else 25),
    longK x j ≤ longOriginalK x m r ∧
    (j ≠ 0 → 1 < longK x j) :=
  @Narayanan55TwoShort.actual_long_gate_lower

theorem one_core_short_baseline_contract :
    ∀ (x : ℝ) (m d : ℕ) (hx : 28 ≤ x) (hm : 3 ≤ m)
    (hd : m + 2 ≤ d),
    (1 ≤ (d : ℝ) / (3 * Phi x) ↔ 6 ≤ d) ∧
    0 ≤ shortMassBound x 1 m d ∧
    shortMassBound x 1 m d ≤ (1 / 2 : ℝ) :=
  @Narayanan55TwoShort.one_core_short_baseline

theorem complete_long_column_contract :
    ∀ {I : Type*} [DecidableEq I]
    (U : Finset I) (K W w delta r : I → ℝ)
    (x C : ℝ) (j : Fin 3) (m d : ℕ)
    (hx : 28 ≤ x) (hm : 3 ≤ m) (hd : m + 2 ≤ d)
    (hC0 : 0 ≤ C) (hC : C ≤ shortMassBound x j m d)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hraw : Narayanan52MixedProfiles.rawMass U w = longRawMass x)
    (hr : ∀ i ∈ U, 0 ≤ r i ∧
      r i ≤ if j = 0 then 36 else if j = 1 then 30 else 25)
    (hK : ∀ i ∈ U, K i = longOriginalK x (m : ℝ) (r i))
    (hW : ∀ i ∈ qualified U K, K i ≤ W i)
    (hd0 : ∀ i ∈ qualified U K, 0 ≤ delta i)
    (hdelta : ∀ i ∈ qualified U K,
      delta i ≤ longAlpha x j * (w i / W i)),
    1 - (C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W) =
      (4 / (3 * Phi x) - C) +
      Narayanan52MixedProfiles.gateSlack U (qualified U K) w +
      Narayanan52MixedProfiles.normalSlack (qualified U K) w W ∧
    0 ≤ 4 / (3 * Phi x) - C ∧
    Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤
      1 - (C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W) ∧
    C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W +
      Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤ completeBound x j ∧
    C + Narayanan51ShiftedRoot.normalizedLoad (qualified U K) w W +
      Narayanan51ShiftedRoot.addedLoad (qualified U K) delta ≤ completeCeiling j ∧
    completeCeiling j < 1 :=
  @Narayanan55TwoShort.complete_long_column

theorem double_channel_positive_contract :
    ∀ (x H : ℝ) (hx : 28 ≤ x) (hH : H ≤ 1)
    (hlower : (31 / 84 : ℝ) + (x - 8) / (6 * (x - 4)) ≤ H),
    (1 / 2 : ℝ) < H ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ∧
    Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) ≤ (1 / 2 : ℝ) ∧
    0 < Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2) / 7 ∧
    (1 / 14 : ℝ) <
      (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ∧
    (1 + Narayanan50CoupledRestoration.withdrawalFraction H (1 / 2)) / 14 ≤
      (3 / 28 : ℝ) :=
  @Narayanan55TwoShort.double_channel_positive

end Narayanan55IndependentAudit

set_option pp.universes true
set_option pp.fullNames true

#check Narayanan55TwoShort.Phi
#check Narayanan55TwoShort.oneCoreOriginalK
#check Narayanan55TwoShort.oneCoreW
#check Narayanan55TwoShort.twoCoreOriginalK
#check Narayanan55TwoShort.longOriginalK
#check Narayanan55TwoShort.longK
#check Narayanan55TwoShort.longAlpha
#check Narayanan55TwoShort.longRawMass
#check Narayanan55TwoShort.shortMassBound
#check Narayanan55TwoShort.completeBound
#check Narayanan55TwoShort.completeCeiling
#check Narayanan55TwoShort.qualified
#check Narayanan50CoupledRestoration.withdrawalFraction
#check Narayanan51ShiftedRoot.normalizedLoad
#check Narayanan51ShiftedRoot.addedLoad
#check Narayanan52MixedProfiles.rawMass
#check Narayanan52MixedProfiles.missingSlack
#check Narayanan52MixedProfiles.gateSlack
#check Narayanan52MixedProfiles.normalSlack
#check Narayanan55TwoShort.parameter_certificate
#check Narayanan55TwoShort.one_core_gate_and_normalization
#check Narayanan55TwoShort.two_core_original_exclusion
#check Narayanan55TwoShort.shared_pool_loss
#check Narayanan55TwoShort.two_circle_counted_missing_repair
#check Narayanan55TwoShort.actual_long_gate_lower
#check Narayanan55TwoShort.one_core_short_baseline
#check Narayanan55TwoShort.complete_long_column
#check Narayanan55TwoShort.double_channel_positive
#check Narayanan55IndependentSpec.Phi
#check Narayanan55IndependentSpec.oneCoreOriginalK
#check Narayanan55IndependentSpec.oneCoreW
#check Narayanan55IndependentSpec.twoCoreOriginalK
#check Narayanan55IndependentSpec.longOriginalK
#check Narayanan55IndependentSpec.longK
#check Narayanan55IndependentSpec.longAlpha
#check Narayanan55IndependentSpec.longRawMass
#check Narayanan55IndependentSpec.shortMassBound
#check Narayanan55IndependentSpec.completeBound
#check Narayanan55IndependentSpec.completeCeiling
#check Narayanan55IndependentSpec.qualified
#check Narayanan55InheritedSpec.withdrawalFraction
#check Narayanan55InheritedSpec.normalizedLoad
#check Narayanan55InheritedSpec.addedLoad
#check Narayanan55InheritedSpec.rawMass
#check Narayanan55InheritedSpec.missingSlack
#check Narayanan55InheritedSpec.gateSlack
#check Narayanan55InheritedSpec.normalSlack
#check Narayanan55IndependentAudit.Phi_rfl
#check Narayanan55IndependentAudit.oneCoreOriginalK_rfl
#check Narayanan55IndependentAudit.oneCoreW_rfl
#check Narayanan55IndependentAudit.twoCoreOriginalK_rfl
#check Narayanan55IndependentAudit.longOriginalK_rfl
#check Narayanan55IndependentAudit.longK_rfl
#check Narayanan55IndependentAudit.longAlpha_rfl
#check Narayanan55IndependentAudit.longRawMass_rfl
#check Narayanan55IndependentAudit.shortMassBound_rfl
#check Narayanan55IndependentAudit.completeBound_rfl
#check Narayanan55IndependentAudit.completeCeiling_rfl
#check Narayanan55IndependentAudit.qualified_rfl
#check Narayanan55IndependentAudit.withdrawalFraction_rfl
#check Narayanan55IndependentAudit.normalizedLoad_rfl
#check Narayanan55IndependentAudit.addedLoad_rfl
#check Narayanan55IndependentAudit.rawMass_rfl
#check Narayanan55IndependentAudit.missingSlack_rfl
#check Narayanan55IndependentAudit.gateSlack_rfl
#check Narayanan55IndependentAudit.normalSlack_rfl
#check Narayanan55IndependentAudit.parameter_certificate_contract
#check Narayanan55IndependentAudit.one_core_gate_and_normalization_contract
#check Narayanan55IndependentAudit.two_core_original_exclusion_contract
#check Narayanan55IndependentAudit.shared_pool_loss_contract
#check Narayanan55IndependentAudit.two_circle_counted_missing_repair_contract
#check Narayanan55IndependentAudit.actual_long_gate_lower_contract
#check Narayanan55IndependentAudit.one_core_short_baseline_contract
#check Narayanan55IndependentAudit.complete_long_column_contract
#check Narayanan55IndependentAudit.double_channel_positive_contract

#print Narayanan55TwoShort.Phi
#print Narayanan55TwoShort.oneCoreOriginalK
#print Narayanan55TwoShort.oneCoreW
#print Narayanan55TwoShort.twoCoreOriginalK
#print Narayanan55TwoShort.longOriginalK
#print Narayanan55TwoShort.longK
#print Narayanan55TwoShort.longAlpha
#print Narayanan55TwoShort.longRawMass
#print Narayanan55TwoShort.shortMassBound
#print Narayanan55TwoShort.completeBound
#print Narayanan55TwoShort.completeCeiling
#print Narayanan55TwoShort.qualified
#print Narayanan50CoupledRestoration.withdrawalFraction
#print Narayanan51ShiftedRoot.normalizedLoad
#print Narayanan51ShiftedRoot.addedLoad
#print Narayanan52MixedProfiles.rawMass
#print Narayanan52MixedProfiles.missingSlack
#print Narayanan52MixedProfiles.gateSlack
#print Narayanan52MixedProfiles.normalSlack
#print Narayanan55IndependentSpec.Phi
#print Narayanan55IndependentSpec.oneCoreOriginalK
#print Narayanan55IndependentSpec.oneCoreW
#print Narayanan55IndependentSpec.twoCoreOriginalK
#print Narayanan55IndependentSpec.longOriginalK
#print Narayanan55IndependentSpec.longK
#print Narayanan55IndependentSpec.longAlpha
#print Narayanan55IndependentSpec.longRawMass
#print Narayanan55IndependentSpec.shortMassBound
#print Narayanan55IndependentSpec.completeBound
#print Narayanan55IndependentSpec.completeCeiling
#print Narayanan55IndependentSpec.qualified
#print Narayanan55InheritedSpec.withdrawalFraction
#print Narayanan55InheritedSpec.normalizedLoad
#print Narayanan55InheritedSpec.addedLoad
#print Narayanan55InheritedSpec.rawMass
#print Narayanan55InheritedSpec.missingSlack
#print Narayanan55InheritedSpec.gateSlack
#print Narayanan55InheritedSpec.normalSlack

#print axioms Narayanan55TwoShort.Phi
#print axioms Narayanan55TwoShort.oneCoreOriginalK
#print axioms Narayanan55TwoShort.oneCoreW
#print axioms Narayanan55TwoShort.twoCoreOriginalK
#print axioms Narayanan55TwoShort.longOriginalK
#print axioms Narayanan55TwoShort.longK
#print axioms Narayanan55TwoShort.longAlpha
#print axioms Narayanan55TwoShort.longRawMass
#print axioms Narayanan55TwoShort.shortMassBound
#print axioms Narayanan55TwoShort.completeBound
#print axioms Narayanan55TwoShort.completeCeiling
#print axioms Narayanan55TwoShort.qualified
#print axioms Narayanan50CoupledRestoration.withdrawalFraction
#print axioms Narayanan51ShiftedRoot.normalizedLoad
#print axioms Narayanan51ShiftedRoot.addedLoad
#print axioms Narayanan52MixedProfiles.rawMass
#print axioms Narayanan52MixedProfiles.missingSlack
#print axioms Narayanan52MixedProfiles.gateSlack
#print axioms Narayanan52MixedProfiles.normalSlack
#print axioms Narayanan55TwoShort.parameter_certificate
#print axioms Narayanan55TwoShort.one_core_gate_and_normalization
#print axioms Narayanan55TwoShort.two_core_original_exclusion
#print axioms Narayanan55TwoShort.shared_pool_loss
#print axioms Narayanan55TwoShort.two_circle_counted_missing_repair
#print axioms Narayanan55TwoShort.actual_long_gate_lower
#print axioms Narayanan55TwoShort.one_core_short_baseline
#print axioms Narayanan55TwoShort.complete_long_column
#print axioms Narayanan55TwoShort.double_channel_positive
#print axioms Narayanan55IndependentSpec.Phi
#print axioms Narayanan55IndependentSpec.oneCoreOriginalK
#print axioms Narayanan55IndependentSpec.oneCoreW
#print axioms Narayanan55IndependentSpec.twoCoreOriginalK
#print axioms Narayanan55IndependentSpec.longOriginalK
#print axioms Narayanan55IndependentSpec.longK
#print axioms Narayanan55IndependentSpec.longAlpha
#print axioms Narayanan55IndependentSpec.longRawMass
#print axioms Narayanan55IndependentSpec.shortMassBound
#print axioms Narayanan55IndependentSpec.completeBound
#print axioms Narayanan55IndependentSpec.completeCeiling
#print axioms Narayanan55IndependentSpec.qualified
#print axioms Narayanan55InheritedSpec.withdrawalFraction
#print axioms Narayanan55InheritedSpec.normalizedLoad
#print axioms Narayanan55InheritedSpec.addedLoad
#print axioms Narayanan55InheritedSpec.rawMass
#print axioms Narayanan55InheritedSpec.missingSlack
#print axioms Narayanan55InheritedSpec.gateSlack
#print axioms Narayanan55InheritedSpec.normalSlack
#print axioms Narayanan55IndependentAudit.Phi_rfl
#print axioms Narayanan55IndependentAudit.oneCoreOriginalK_rfl
#print axioms Narayanan55IndependentAudit.oneCoreW_rfl
#print axioms Narayanan55IndependentAudit.twoCoreOriginalK_rfl
#print axioms Narayanan55IndependentAudit.longOriginalK_rfl
#print axioms Narayanan55IndependentAudit.longK_rfl
#print axioms Narayanan55IndependentAudit.longAlpha_rfl
#print axioms Narayanan55IndependentAudit.longRawMass_rfl
#print axioms Narayanan55IndependentAudit.shortMassBound_rfl
#print axioms Narayanan55IndependentAudit.completeBound_rfl
#print axioms Narayanan55IndependentAudit.completeCeiling_rfl
#print axioms Narayanan55IndependentAudit.qualified_rfl
#print axioms Narayanan55IndependentAudit.withdrawalFraction_rfl
#print axioms Narayanan55IndependentAudit.normalizedLoad_rfl
#print axioms Narayanan55IndependentAudit.addedLoad_rfl
#print axioms Narayanan55IndependentAudit.rawMass_rfl
#print axioms Narayanan55IndependentAudit.missingSlack_rfl
#print axioms Narayanan55IndependentAudit.gateSlack_rfl
#print axioms Narayanan55IndependentAudit.normalSlack_rfl
#print axioms Narayanan55IndependentAudit.parameter_certificate_contract
#print axioms Narayanan55IndependentAudit.one_core_gate_and_normalization_contract
#print axioms Narayanan55IndependentAudit.two_core_original_exclusion_contract
#print axioms Narayanan55IndependentAudit.shared_pool_loss_contract
#print axioms Narayanan55IndependentAudit.two_circle_counted_missing_repair_contract
#print axioms Narayanan55IndependentAudit.actual_long_gate_lower_contract
#print axioms Narayanan55IndependentAudit.one_core_short_baseline_contract
#print axioms Narayanan55IndependentAudit.complete_long_column_contract
#print axioms Narayanan55IndependentAudit.double_channel_positive_contract
